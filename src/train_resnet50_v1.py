"""Train V1 on the full split with weighted CE, or V1a with --unweighted."""
import argparse
import csv
import json
import math
import random
import time
from pathlib import Path

import torch
from torch import nn
from torch.utils.data import Subset
from sklearn.metrics import f1_score
from tqdm import tqdm

import train_resnet50_baseline as v0
from day1 import BASE, RUNS, verify


def training_parser(description, batch_size, accum_steps):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--batch-size', type=int, default=batch_size)
    parser.add_argument('--accum-steps', type=int, default=accum_steps)
    parser.add_argument('--epochs', type=int, default=BASE['epochs'])
    parser.add_argument('--workers', type=int, default=BASE['workers'])
    return parser


def training_data(strategy, train_transform=None):
    train = v0.dataset('train')
    if train_transform is not None:
        train.transform = train_transform
    if strategy == 'v0':
        indices = {Path(name).relative_to(v0.ROOT).as_posix(): i
                   for i, (name, _) in enumerate(train.samples)}
        names = json.loads((v0.OUT / 'train_subset.json').read_text())
        return Subset(train, [indices[name] for name in names]), None
    if strategy == 'v1':
        counts = torch.bincount(torch.tensor(train.targets), minlength=len(v0.CLASSES))
        return train, len(train) / (len(v0.CLASSES) * counts.float())
    return train, None


def train_epoch(model, loader, args, optimizer, scaler, weights):
    # Keep BatchNorm statistics fixed for small batches, including during fine-tuning.
    model.eval()
    model.fc.train()
    criterion = nn.CrossEntropyLoss(weight=weights, reduction='sum')
    optimizer.zero_grad(set_to_none=True)
    total, mass, group_mass = 0., 0., 0.
    ys, ps = [], []
    for step, (x, y) in enumerate(tqdm(loader, desc='train', leave=False), 1):
        ys.extend(y.tolist())
        x, y = x.cuda(non_blocking=True), y.cuda(non_blocking=True)
        with torch.autocast('cuda'):
            logits = model(x)
            loss = criterion(logits, y)
        value = loss.item()
        if not math.isfinite(value):
            raise FloatingPointError('Non-finite training loss')
        total += value
        batch_mass = len(y) if weights is None else weights[y].sum().item()
        group_mass += batch_mass
        mass += batch_mass
        # Use the actual sum of target weights across the whole accumulation group.
        # Pre-scale to keep the mixed-precision backward pass near a mean loss.
        nominal = args.batch_size * args.accum_steps
        scaler.scale(loss / nominal).backward()
        if step % args.accum_steps == 0 or step == len(loader):
            scaler.unscale_(optimizer)
            for param in model.parameters():
                if param.grad is not None:
                    param.grad.mul_(nominal / group_mass)
            scaler.step(optimizer)
            scaler.update()
            optimizer.zero_grad(set_to_none=True)
            group_mass = 0.
        ps.extend(logits.detach().argmax(dim=1).tolist())
    return {'loss': total / mass, 'accuracy': sum(y == p for y, p in zip(ys, ps)) / len(ys),
            'macro_f1': float(f1_score(ys, ps, labels=range(len(v0.CLASSES)),
                                      average='macro', zero_division=0))}


def make_optimizer(model, layers, head_lr, backbone_lr):
    groups = [{'params': model.fc.parameters(), 'lr': head_lr}]
    for layer in layers:
        module = getattr(model, layer)
        module.requires_grad_(True)
        groups.append({'params': module.parameters(), 'lr': backbone_lr})
    return torch.optim.Adam(groups, eps=1e-7)


def fit(args, name, strategy, stages, sanity=False, *, train_transform=None):
    if min(args.epochs, args.batch_size, args.accum_steps) < 1 or args.workers < 0:
        raise ValueError('Invalid training parameters')
    if not torch.cuda.is_available():
        raise RuntimeError('CUDA unavailable. Run src/check_gpu.py first.')
    verify()
    out, ckpt = Path('results') / name, Path('checkpoints') / name
    if (out / 'history.csv').exists() or any(ckpt.glob('*.pth')):
        raise FileExistsError(f'Archive {out} and {ckpt} before starting a new run.')
    v0.seed_everything(v0.SEED)
    train, weights = training_data(strategy, train_transform)
    val = v0.dataset('val')
    if sanity:
        # ImageFolder is sorted by class. Sample across the split for a short run.
        rng = random.Random(v0.SEED)
        train = Subset(train, rng.sample(range(len(train)), 32))
        val = Subset(val, rng.sample(range(len(val)), 16))
    config = {**vars(args), 'name': name, 'strategy': strategy, 'stages': stages,
              'seed': v0.SEED, 'size': v0.SIZE, 'classes': v0.CLASSES, 'train_images': len(train),
              'class_weights': None if weights is None else weights.tolist(),
              'pretrained': BASE['pretrained'], 'optimizer': 'adam', 'torch_version': str(torch.__version__)}
    out.mkdir(parents=True, exist_ok=True)
    ckpt.mkdir(parents=True, exist_ok=True)
    (out / 'config.json').write_text(json.dumps(config, indent=2))
    model = v0.build_model(True)
    if weights is not None:
        weights = weights.cuda()
    epoch, best_acc = 0, -1.
    for stage in stages:
        optimizer = make_optimizer(model, stage['layers'], stage['head_lr'], stage['backbone_lr'])
        scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
            optimizer, factor=0.2, patience=1, threshold=1e-4, threshold_mode='abs',
            min_lr=[min(1e-5, group['lr'] * 0.1) for group in optimizer.param_groups])
        scaler = torch.amp.GradScaler('cuda')
        best_loss, bad = float('inf'), 0
        for _ in range(stage['epochs']):
            epoch += 1
            v0.seed_everything(v0.SEED + epoch)
            start = time.perf_counter()
            lr = optimizer.param_groups[0]['lr']
            dl = v0.loader(train, args, True, v0.SEED + epoch)
            tr = train_epoch(model, dl, args, optimizer, scaler, weights)
            va, _, _ = v0.run_epoch(model, v0.loader(val, args), args)
            if not math.isfinite(va['loss']):
                raise FloatingPointError('Non-finite validation loss')
            scheduler.step(va['loss'])
            bad = 0 if va['loss'] < best_loss else bad + 1
            best_loss = min(best_loss, va['loss'])
            row = {'epoch': epoch, 'stage': stage['name'], 'lr': lr,
                   'train_loss': tr['loss'], 'train_acc': tr['accuracy'], 'train_macro_f1': tr['macro_f1'],
                   'val_loss': va['loss'], 'val_acc': va['accuracy'], 'val_macro_f1': va['macro_f1'],
                   'seconds': time.perf_counter() - start}
            state = {'epoch': epoch, 'model': model.state_dict(), 'config': config,
                     'classes': v0.CLASSES, 'val_metrics': va}
            if va['accuracy'] > best_acc:
                best_acc = va['accuracy']
                v0.atomic_save(state, ckpt / 'best.pth')
            v0.atomic_save({**state, 'optimizer': optimizer.state_dict(), 'scheduler': scheduler.state_dict(),
                            'scaler': scaler.state_dict()}, ckpt / 'last.pth')
            with (out / 'history.csv').open('a', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=row.keys())
                if epoch == 1:
                    writer.writeheader()
                writer.writerow(row)
            print(json.dumps(row), flush=True)
            if bad >= 3:
                break


def main():
    parser = training_parser(__doc__, BASE['batch_size'], BASE['accum_steps'])
    parser.add_argument('--unweighted', action='store_true', help='Use ordinary CE on all images (V1a)')
    args = parser.parse_args()
    strategy = 'v1a' if args.unweighted else 'v1'
    stages = [{'name': 'head', 'layers': [], 'epochs': args.epochs,
               'head_lr': BASE['lr'], 'backbone_lr': None}]
    fit(args, RUNS[strategy], strategy, stages)


if __name__ == '__main__':
    main()
