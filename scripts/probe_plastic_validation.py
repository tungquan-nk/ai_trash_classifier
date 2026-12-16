"""Check V0 sensitivity to brightness on the plastic validation images only.

The outer 10% on each side is a location proxy, not a background mask.
Inputs are modified only in memory. Keep probe results separate from metrics.
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import torch
from torch.utils.data import DataLoader, Subset

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import train_resnet50_baseline as v0
from day1 import verify


def variants(x):
    mean = x.new_tensor(v0.MEAN).view(1, 3, 1, 1)
    std = x.new_tensor(v0.STD).view(1, 3, 1, 1)
    rgb = (x * std + mean).clamp(0, 1)
    border = round(v0.SIZE * 0.10)
    yield 'original', x
    for factor, suffix in ((0.8, '080'), (1.2, '120')):
        changed = ((rgb * factor).clamp(0, 1) - mean) / std
        yield 'full_' + suffix, changed
        edge = changed.clone()
        edge[:, :, border:-border, border:-border] = x[:, :, border:-border, border:-border]
        yield 'edge_' + suffix, edge


@torch.inference_mode()
def main():
    verify()
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    model, epoch = v0.load_best(device)
    val = v0.dataset('val')
    idx = [i for i, target in enumerate(val.targets) if val.classes[target] == 'plastic']
    names = [Path(val.samples[i][0]).relative_to(v0.ROOT).as_posix() for i in idx]
    with (v0.OUT / 'val_mistakes.csv').open() as stream:
        errors = {r['path']: r['predicted'] for r in csv.DictReader(stream) if r['true'] == 'plastic'}
    predictions = {}
    for images, _ in DataLoader(Subset(val, idx), batch_size=8, num_workers=2, shuffle=False):
        for name, batch in variants(images.to(device)):
            with torch.autocast('cuda', enabled=device == 'cuda'):
                logits = model(batch)
            labels = [val.classes[i] for i in logits.float().argmax(dim=1).tolist()]
            predictions.setdefault(name, []).extend(labels)
    baseline = predictions['original']
    if {p: y for p, y in zip(names, baseline, strict=True) if y != 'plastic'} != errors:
        raise RuntimeError('Control predictions differ from the saved validation results.')
    report = {'run': 'v0', 'checkpoint_epoch': epoch, 'split': 'val', 'class': 'plastic',
              'samples': len(idx), 'rgb_multipliers': [0.8, 1.2], 'edge_width_px': round(v0.SIZE * 0.1),
              'resize_px': v0.SIZE, 'device': device, 'variants': {}}
    for name, labels in predictions.items():
        counts = Counter(labels)
        report['variants'][name] = {
            'correct': counts['plastic'], 'recall': counts['plastic'] / len(idx),
            'changed': sum(a != b for a, b in zip(baseline, labels)),
            'correct_to_wrong': sum(a == 'plastic' and b != a for a, b in zip(baseline, labels)),
            'wrong_to_correct': sum(a != 'plastic' and b == 'plastic' for a, b in zip(baseline, labels)),
            'predicted_counts': dict(counts),
        }
    with (v0.OUT / 'val_plastic_probe.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['path', *predictions])
        writer.writerows(zip(names, *predictions.values(), strict=True))
    summary = json.dumps(report, indent=2)
    (v0.OUT / 'val_plastic_probe.json').write_text(summary + '\n')
    print(summary)


if __name__ == '__main__':
    main()
