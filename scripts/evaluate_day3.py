"""Run from project root. Lock all seven checkpoints before a common test run."""
import argparse
import csv
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import torch
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import RUNS, LOCK, verify
from day3 import (base, OUT, CANDIDATES, CLASSES, WINNER, checkpoint, digest, load_model,
                  logits, save_json, save_rows, read_image, TRANSFORM)


def lock():
    for run in RUNS:
        checkpoint(run)
    return dict(winner=WINNER['run'], selected_on='val', seed=42, classes=CLASSES,
                input='RGB, resize 400x400 bilinear, ImageNet normalization',
                tta=False, rejection_threshold=None, batch_size=8, cuda_amp=True,
                split_sha256=LOCK['dataset']['sorted_relative_paths_sha256'],
                checkpoints={r: {k: CANDIDATES[r][k] for k in ('checkpoint','epoch','sha256')}
                             for r in RUNS})


class External(torch.utils.data.Dataset):
    """Use only an explicit manifest of independently labeled images."""
    def __init__(self, manifest):
        self.samples = []
        seen = set()
        with manifest.open(encoding='utf-8-sig') as f:
            for row in csv.DictReader(f):
                path = (manifest.parent / row['path']).resolve()
                if not path.is_relative_to(manifest.parent.resolve()):
                    raise ValueError('Image outside OOD folder')
                sha = digest(path)
                if sha in seen or sha != row['sha256']:
                    raise ValueError('Duplicate or changed OOD image')
                seen.add(sha)
                self.samples.append((row['path'], CLASSES.index(row['label'])))
        self.root = manifest.parent
        if not seen or set(y for _, y in self.samples) != set(range(len(CLASSES))):
            raise ValueError('Need a labeled OOD set covering all classes')
        for p in base.ROOT.rglob('*'):
            if p.is_file() and digest(p) in seen:
                raise ValueError('Image already used in locked dataset')

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, i):
        path, target = self.samples[i]
        return TRANSFORM(read_image(self.root / path)), target


@torch.inference_mode()
def evaluate(run, device, loader, out, split):
    model = load_model(run, device)
    scores = torch.cat([logits(model, x.to(device)).cpu() for x, _ in loader])
    if not scores.isfinite().all():
        raise ValueError('Invalid logits')
    conf, pred = scores.softmax(1).max(1)
    samples = loader.dataset.samples
    y = [target for _, target in samples]
    labels = list(range(len(CLASSES)))
    report = classification_report(y, pred.tolist(), labels=labels, target_names=CLASSES,
                                   output_dict=True, zero_division=0)
    matrix = confusion_matrix(y, pred.tolist(), labels=labels)
    row = dict(run=run, split=split, epoch=int(CANDIDATES[run]['epoch']), samples=len(y),
               correct=int(matrix.trace()), accuracy=report['accuracy'],
               macro_f1=report['macro avg']['f1-score'], weighted_f1=report['weighted avg']['f1-score'],
               macro_recall=report['macro avg']['recall'], trash_f1=report['trash']['f1-score'],
               metal_precision=report['metal']['precision'],
               loss=torch.nn.functional.cross_entropy(scores, torch.tensor(y)).item())
    dest = out / run
    dest.mkdir()
    save_json(dest / 'metrics.json', row)
    save_json(dest / 'classification_report.json', report)
    save_rows(dest / 'predictions.csv',
              [dict(path=str(p), actual=CLASSES[t], predicted=CLASSES[g], confidence=c)
               for (p,t),g,c in zip(samples, pred.tolist(), conf.tolist(), strict=True)])
    np.savetxt(dest / 'confusion_matrix.csv', matrix, fmt='%d', delimiter=',',
               header=','.join(CLASSES), comments='')
    fig, ax = plt.subplots(figsize=(10, 9))
    ConfusionMatrixDisplay(matrix, display_labels=CLASSES).plot(ax=ax, xticks_rotation=45,
                                                               cmap='Blues', colorbar=False)
    ax.set_title(f'{run.upper()} · {split} · {len(y)} images')
    fig.tight_layout()
    fig.savefig(dest / 'confusion_matrix.png', dpi=125)
    plt.close(fig)
    print(row, flush=True)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--lock', action='store_true')
    mode.add_argument('--test', action='store_true')
    mode.add_argument('--ood', type=Path)
    args = parser.parse_args()
    verify()
    manifest = Path('configs/day3.lock.json')
    plan = lock()
    if args.lock:
        if manifest.exists():
            raise FileExistsError(manifest)
        save_json(manifest, plan)
        return
    if plan != json.loads(manifest.read_text()):
        raise ValueError('Day 3 plan changed')
    split = 'ood' if args.ood else 'test'
    ds = External(args.ood) if args.ood else base.dataset('test')
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    out = OUT / split
    out.mkdir(parents=True, exist_ok=False)
    loader = torch.utils.data.DataLoader(ds, batch_size=plan['batch_size'], num_workers=2,
                                         persistent_workers=True, pin_memory=device == 'cuda')
    save_json(out / 'run.json', dict(split=split, lock=digest(manifest), torch=torch.__version__,
              device=torch.cuda.get_device_name() if device == 'cuda' else 'cpu',
              precision='cuda_amp' if device == 'cuda' else 'fp32',
              manifest_sha256=digest(args.ood) if args.ood else None))
    rows = [evaluate(run, device, loader, out, split)
            for run in (['v0', WINNER['run']] if args.ood else RUNS)]
    save_rows(out / 'comparison.csv', rows)


if __name__ == '__main__':
    main()
