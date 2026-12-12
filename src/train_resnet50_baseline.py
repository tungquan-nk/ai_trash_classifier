"""PyTorch paper-inspired ResNet50 baseline. Run from the project root."""
import argparse
import csv
import json
import random
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch import nn
from torch.utils.data import DataLoader, Subset
from torch.utils.tensorboard import SummaryWriter
from torchvision import datasets, transforms
from torchvision.models import resnet50, ResNet50_Weights
from torchvision.transforms import InterpolationMode
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix
from tqdm import tqdm

ROOT = Path('datasets/processed/gd_original')
OUT = Path('results/resnet50_baseline')
CKPT = Path('checkpoints/resnet50_baseline')
CLASSES = ['battery', 'biological', 'cardboard', 'clothes', 'glass', 'metal', 'paper', 'plastic', 'shoes', 'trash']
SEED = 42
SIZE = 400
CAP = 1000
MEAN = [0.485, 0.456, 0.406]
STD = [0.229, 0.224, 0.225]
EXPECTED = {'train': 9802, 'val': 1221, 'test': 1236}


def args_parser():
    p = argparse.ArgumentParser()
    p.add_argument('--batch-size', type=int, default=8)
    p.add_argument('--accum-steps', type=int, default=4)
    p.add_argument('--workers', type=int, default=2)
    p.add_argument('--epochs', type=int, default=20)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument('--resume', action='store_true', help='Continue training from last.pth')
    mode.add_argument('--evaluate', action='store_true', help='Evaluate best.pth on the test split')
    mode.add_argument('--predict', type=Path, metavar='IMAGE', help='Classify one image with best.pth')
    a = p.parse_args()
    if min(a.batch_size, a.accum_steps, a.epochs) < 1 or a.workers < 0:
        p.error('Invalid training arguments')
    return a


def seed_everything(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def transform(train=False):
    # Approximation to the Keras geometric augmentations, not an exact port.
    ops = [transforms.Resize((SIZE, SIZE), interpolation=InterpolationMode.BILINEAR)]
    if train:
        ops += [transforms.RandomHorizontalFlip(),
                transforms.RandomAffine(degrees=72, scale=(0.8, 1.2),
                                        interpolation=InterpolationMode.BILINEAR)]
    return transforms.Compose(ops + [transforms.ToTensor(), transforms.Normalize(MEAN, STD)])


def dataset(split):
    ds = datasets.ImageFolder(ROOT / split, transform=transform(split == 'train'))
    if ds.classes != CLASSES or len(ds) != EXPECTED[split]:
        raise RuntimeError(f'{split}: unexpected classes/count: {ds.classes}, {len(ds)}')
    return ds


def capped_subset(ds):
    rng = random.Random(SEED)
    selected = []
    for c, name in enumerate(CLASSES):
        ids = [i for i, y in enumerate(ds.targets) if y == c]
        ids.sort(key=lambda i: ds.samples[i][0])
        chosen = rng.sample(ids, min(CAP, len(ids)))
        selected.extend(chosen)
        print(f'{name:12s}: {len(ids):4d} -> {len(chosen):4d}')
    paths = [str(Path(ds.samples[i][0]).relative_to(ROOT)) for i in selected]
    path = OUT / 'train_subset.json'
    if path.exists():
        if json.loads(path.read_text()) != paths:
            raise RuntimeError('Training subset changed; do not overwrite experiment.')
    else:
        path.write_text(json.dumps(paths, indent=2))
    return Subset(ds, selected)


def loader(ds, a, shuffle=False, seed=SEED):
    return DataLoader(ds, batch_size=a.batch_size, shuffle=shuffle,
                      num_workers=a.workers, pin_memory=True,
                      generator=torch.Generator().manual_seed(seed))


def build_model(pretrained, device='cuda'):
    m = resnet50(weights=ResNet50_Weights.IMAGENET1K_V1 if pretrained else None)
    for p in m.parameters():
        p.requires_grad = False
    m.fc = nn.Sequential(nn.Linear(m.fc.in_features, 128), nn.ReLU(),
                         nn.Dropout(0.2), nn.Linear(128, len(CLASSES)))
    return m.to(device)


def run_epoch(model, dl, a, optimizer=None, scaler=None):
    training = optimizer is not None
    # Keep all frozen BatchNorm layers in eval mode; only head uses dropout.
    model.eval()
    if training:
        model.fc.train()
        optimizer.zero_grad(set_to_none=True)
    criterion = nn.CrossEntropyLoss(reduction='sum')
    total_loss = 0.0
    ys, ps = [], []
    with torch.set_grad_enabled(training):
        for i, (x, y) in enumerate(tqdm(dl, desc='train' if training else 'eval', leave=False)):
            x, y = x.cuda(non_blocking=True), y.cuda(non_blocking=True)
            with torch.autocast(device_type='cuda', dtype=torch.float16):
                logits = model(x)
                loss = criterion(logits, y)
            if training:
                group_start = (i // a.accum_steps) * a.accum_steps * a.batch_size
                group_n = min(a.accum_steps * a.batch_size, len(dl.dataset) - group_start)
                scaler.scale(loss / group_n).backward()
                if (i + 1) % a.accum_steps == 0 or i + 1 == len(dl):
                    scaler.step(optimizer)
                    scaler.update()
                    optimizer.zero_grad(set_to_none=True)
            total_loss += loss.detach().item()
            ys.extend(y.cpu().tolist())
            ps.extend(logits.detach().argmax(1).cpu().tolist())
    return {'loss': total_loss / len(ys), 'accuracy': float(accuracy_score(ys, ps)),
            'macro_f1': float(f1_score(ys, ps, labels=list(range(10)), average='macro', zero_division=0))}, ys, ps


def atomic_save(obj, path):
    tmp = path.with_suffix('.tmp')
    torch.save(obj, tmp)
    tmp.replace(path)


def write_history(history):
    path = OUT / 'history.csv'
    tmp = path.with_suffix('.tmp')
    with tmp.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(history[0]))
        w.writeheader()
        w.writerows(history)
    tmp.replace(path)


def load_best(device):
    path = CKPT / 'best.pth'
    if not path.is_file():
        raise FileNotFoundError(f'Missing {path}. Train the model first.')
    state = torch.load(path, map_location='cpu', weights_only=True)
    if state['classes'] != CLASSES:
        raise ValueError('Unexpected class order in best.pth.')
    model = build_model(False, device)
    model.load_state_dict(state['model'])
    return model.eval(), state['epoch']


@torch.inference_mode()
def predict(image_path):
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    with Image.open(image_path) as image:
        x = transform()(image.convert('RGB')).unsqueeze(0).to(device)
    model, _ = load_best(device)
    score, index = model(x).softmax(dim=1)[0].max(dim=0)
    print(f'{CLASSES[index.item()]}: {score.item():.2%}')


def evaluate(a):
    model, epoch = load_best('cuda')
    scores, y, pred = run_epoch(model, loader(dataset('test'), a), a)
    report = classification_report(y, pred, labels=list(range(10)), target_names=CLASSES,
                                   zero_division=0, output_dict=True)
    scores.update({'weighted_f1': report['weighted avg']['f1-score'],
                   'macro_recall': report['macro avg']['recall'],
                   'trash_f1': report['trash']['f1-score'], 'checkpoint_epoch': epoch})
    (OUT / 'test_metrics.json').write_text(json.dumps(scores, indent=2))
    (OUT / 'classification_report.json').write_text(json.dumps(report, indent=2))
    cm = confusion_matrix(y, pred, labels=list(range(10)))
    np.savetxt(OUT / 'confusion_matrix.csv', cm, delimiter=',', fmt='%d',
               header=','.join(CLASSES), comments='')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from sklearn.metrics import ConfusionMatrixDisplay
    fig, ax = plt.subplots(figsize=(10, 9))
    ConfusionMatrixDisplay(cm, display_labels=CLASSES).plot(ax=ax, xticks_rotation=45, cmap='Blues')
    fig.tight_layout()
    fig.savefig(OUT / 'confusion_matrix.png', dpi=160)
    plt.close(fig)
    print(classification_report(y, pred, labels=list(range(10)), target_names=CLASSES, zero_division=0))
    print(json.dumps(scores, indent=2))


def main():
    a = args_parser()
    if a.predict is not None:
        predict(a.predict)
        return
    if not torch.cuda.is_available():
        raise RuntimeError('CUDA unavailable; run src/check_gpu.py first.')
    print('GPU:', torch.cuda.get_device_name(0))
    OUT.mkdir(parents=True, exist_ok=True)
    CKPT.mkdir(parents=True, exist_ok=True)
    if a.evaluate:
        evaluate(a)
        return
    last = CKPT / 'last.pth'
    if a.resume and not last.exists():
        raise RuntimeError('No last.pth to resume.')
    if not a.resume and (last.exists() or (CKPT / 'best.pth').exists()):
        raise RuntimeError('Checkpoint exists. Use --resume or archive the existing experiment.')
    config = {'seed': SEED, 'size': SIZE, 'cap': CAP, 'classes': CLASSES,
              'batch_size': a.batch_size, 'accum_steps': a.accum_steps, 'epochs': a.epochs,
              'pretrained': 'IMAGENET1K_V1', 'augmentation': 'flip + affine approximation',
              'normalization': 'ImageNet RGB', 'optimizer': 'Adam', 'lr': 0.001,
              'torch_version': str(torch.__version__)}
    seed_everything(SEED)
    train = capped_subset(dataset('train'))
    val = dataset('val')
    print(f'Train={len(train)} Val={len(val)} (test held out)')
    model = build_model(not a.resume)
    opt = torch.optim.Adam(model.fc.parameters(), lr=0.001, eps=1e-7)
    # PyTorch patience=1 reduces after two consecutive non-improving epochs.
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, mode='min', factor=0.2,
                           patience=1, threshold=1e-4, threshold_mode='abs', min_lr=1e-5)
    scaler = torch.amp.GradScaler('cuda')
    start, best_acc, best_loss, bad, history = 1, -1.0, float('inf'), 0, []
    if a.resume:
        s = torch.load(last, map_location='cpu', weights_only=True)
        if s['config'] != config:
            raise RuntimeError('Resume requires the same experiment configuration.')
        model.load_state_dict(s['model'])
        opt.load_state_dict(s['optimizer'])
        scheduler.load_state_dict(s['scheduler'])
        scaler.load_state_dict(s['scaler'])
        start, best_acc, best_loss, bad, history = (s['epoch'] + 1, s['best_acc'], s['best_loss'], s['bad'], s['history'])
        if history:
            write_history(history)
        print('Resume from epoch', start)
    (OUT / 'config.json').write_text(json.dumps(config, indent=2))
    if start > a.epochs or bad >= 3:
        print('Training already completed or stopped early.')
        return
    writer = SummaryWriter(log_dir=str(OUT / 'tensorboard'), purge_step=start if a.resume else None)
    try:
        for epoch in range(start, a.epochs + 1):
            seed_everything(SEED + epoch)
            t0 = time.perf_counter()
            lr = opt.param_groups[0]['lr']
            tr, _, _ = run_epoch(model, loader(train, a, True, SEED + epoch), a, opt, scaler)
            va, _, _ = run_epoch(model, loader(val, a), a)
            scheduler.step(va['loss'])
            if va['loss'] < best_loss:
                best_loss, bad = va['loss'], 0
            else:
                bad += 1
            row = {'epoch': epoch, 'lr': lr, 'next_lr': opt.param_groups[0]['lr'],
                   'train_loss': tr['loss'], 'train_acc': tr['accuracy'], 'train_macro_f1': tr['macro_f1'],
                   'val_loss': va['loss'], 'val_acc': va['accuracy'], 'val_macro_f1': va['macro_f1'],
                   'seconds': time.perf_counter() - t0}
            history.append(row)
            if va['accuracy'] > best_acc:
                best_acc = va['accuracy']
                atomic_save({'epoch': epoch, 'model': model.state_dict(), 'classes': CLASSES, 'config': config,
                             'val_metrics': va}, CKPT / 'best.pth')
            atomic_save({'epoch': epoch, 'model': model.state_dict(), 'optimizer': opt.state_dict(),
                         'scheduler': scheduler.state_dict(), 'scaler': scaler.state_dict(),
                         'best_acc': best_acc, 'best_loss': best_loss, 'bad': bad,
                         'history': history, 'config': config}, last)
            write_history(history)
            for key, value in row.items():
                if key != 'epoch':
                    writer.add_scalar(key, value, epoch)
            writer.flush()
            print(f"Epoch {epoch:02d}/{a.epochs} | train_loss={tr['loss']:.4f} train_acc={tr['accuracy']:.4f} | "
                  f"val_loss={va['loss']:.4f} val_acc={va['accuracy']:.4f} val_f1={va['macro_f1']:.4f} | "
                  f"lr={lr:.2g} | {row['seconds']:.1f}s", flush=True)
            if bad >= 3:
                print('Early stopping: validation loss did not improve for 3 epochs.')
                break
    finally:
        writer.close()
    print('Best validation accuracy:', best_acc)
    print('Best checkpoint:', CKPT / 'best.pth')


if __name__ == '__main__':
    main()
