"""Generate Grad-CAM visualizations for ResNet50 checkpoints (T11).

Reusable across V0 (baseline) and V1-V4 checkpoints. Supports either:
- a folder of images (class subfolders or flat), or
- a CSV manifest (such as ``datasets/ood_vn_test/manifest.csv`` or
  ``results/resnet50_baseline/val_mistakes.csv``).
"""
from __future__ import annotations

"""Compare predicted-class Grad-CAM on the same hard validation images."""
import argparse
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import torch
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import RUNS, split_paths
from day3 import OUT, base, CLASSES, TRANSFORM, load_model, save_rows


def examples():
    with (base.OUT / 'val_mistakes.csv').open() as f:
        mistakes = sorted(csv.DictReader(f), key=lambda r: -float(r['confidence']))
    selected = {}
    for row in mistakes:
        selected.setdefault(row['true'], row['path'])
    return list(dict.fromkeys([*selected.values(), *(r['path'] for r in mistakes)]))[:12]


def explain(model, x):
    features = []
    handle = model.layer4.register_forward_hook(lambda _, __, output: features.append(output))
    try:
        scores = model(x.requires_grad_())
        idx = int(scores.argmax(1))
        grad, = torch.autograd.grad(scores[0, idx], features[0])
        heat = (features[0] * grad.mean((2,3), keepdim=True)).sum(1).relu().detach()
        heat = torch.nn.functional.interpolate(heat[:, None], size=(400,400),
                                               mode='bilinear', align_corners=False)
        heat = heat[0,0].cpu()
        if not heat.isfinite().all() or heat.max() <= 0:
            raise ValueError('Empty or non-finite heatmap')
        return CLASSES[idx], (heat / heat.max()).numpy()
    finally:
        handle.remove()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runs', nargs='+', choices=RUNS, default=['v0','v4'])
    parser.add_argument('--images', nargs='+', help='Relative paths starting with val/')
    parser.add_argument('--out', type=Path, default=OUT / 'gradcam')
    args = parser.parse_args()
    paths = args.images or examples()
    allowed = set(split_paths())
    if any(p not in allowed or not p.startswith('val/') for p in paths):
        parser.error('Only locked validation images are accepted')
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    models = {r: load_model(r, device) for r in args.runs}
    args.out.mkdir(parents=True, exist_ok=False)
    rows = []
    for i,p in enumerate(paths, 1):
        with Image.open(base.ROOT / p) as im:
            image = im.convert('RGB')
        actual = Path(p).parts[1]
        row = dict(path=p, actual=actual, figure=f'case_{i:02}.png')
        fig, axes = plt.subplots(1, len(models)+1, figsize=(3.5*(1+len(models)), 3.85))
        for ax in axes:
            ax.imshow(image.resize((400,400)))
            ax.axis('off')
        axes[0].set_title(f'Label: {actual}')
        for ax,(run,model) in zip(axes[1:], models.items()):
            label, heat = explain(model, TRANSFORM(image).unsqueeze(0).to(device))
            row[run] = label
            ax.imshow(heat, cmap='inferno', alpha=0.52, vmin=0, vmax=1)
            ax.set_title(f'{run.upper()}: {label}', color='#096447' if label==actual else '#ac331d')
        fig.tight_layout()
        fig.savefig(args.out / row['figure'], dpi=106)
        plt.close(fig)
        rows.append(row)
    save_rows(args.out / 'cases.csv', rows)


if __name__ == '__main__':
    main()
