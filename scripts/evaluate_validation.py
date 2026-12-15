"""Evaluate a saved checkpoint on validation only and export mistakes for review."""
import argparse
import csv
import json
import shutil
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import torch
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import train_resnet50_baseline as v0
from day1 import BASE, RUNS, split_paths


@torch.inference_mode()
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', required=True, choices=RUNS)
    parser.add_argument('--batch-size', type=int, default=BASE['batch_size'])
    parser.add_argument('--workers', type=int, default=BASE['workers'])
    parser.add_argument('--examples', type=int, default=10, help='Maximum examples per true class')
    args = parser.parse_args()
    if args.batch_size < 1 or min(args.workers, args.examples) < 0:
        parser.error('Invalid batch size, worker count or example limit.')
    run = RUNS[args.run]
    path = Path('checkpoints') / run / 'best.pth'
    if not path.is_file():
        parser.error(f'Missing checkpoint: {path}')
    split_paths()
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    state = torch.load(path, map_location='cpu', weights_only=True)
    if state['classes'] != v0.CLASSES:
        raise ValueError('Checkpoint class order differs from V0.')
    model = v0.build_model(False, device)
    model.load_state_dict(state['model'])
    model.eval()
    val = v0.dataset('val')
    labels, guesses, confidence = [], [], []
    for images, targets in v0.loader(val, args):
        with torch.autocast('cuda', enabled=device == 'cuda'):
            logits = model(images.to(device))
        scores, indices = logits.float().softmax(dim=1).max(dim=1)
        labels.extend(targets.tolist())
        guesses.extend(indices.tolist())
        confidence.extend(scores.tolist())
    ids = list(range(len(v0.CLASSES)))
    report = classification_report(labels, guesses, labels=ids, target_names=v0.CLASSES,
                                   output_dict=True, zero_division=0)
    metrics = {'split': 'val', 'samples': len(labels), 'checkpoint_epoch': state['epoch'],
               'accuracy': report['accuracy'], 'macro_f1': report['macro avg']['f1-score'],
               'trash_f1': report['trash']['f1-score'], 'metal_precision': report['metal']['precision']}
    out = Path('results') / run
    out.mkdir(parents=True, exist_ok=True)
    (out / 'val_classification_report.json').write_text(json.dumps(report, indent=2))
    cm = confusion_matrix(labels, guesses, labels=ids)
    np.savetxt(out / 'val_confusion_matrix.csv', cm, fmt='%d', delimiter=',',
               header=','.join(v0.CLASSES), comments='')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(10, 9))
    ConfusionMatrixDisplay(cm, display_labels=v0.CLASSES).plot(ax=ax, xticks_rotation=45, cmap='Blues')
    fig.tight_layout()
    fig.savefig(out / 'val_confusion_matrix.png', dpi=160)
    plt.close(fig)

    examples = out / 'val_mistakes_examples'
    examples.mkdir(exist_ok=True)
    counts = Counter()
    with (out / 'val_mistakes.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['path', 'true', 'predicted', 'confidence'])
        for (filename, actual), guess, score in zip(val.samples, guesses, confidence, strict=True):
            if actual == guess:
                continue
            src = Path(filename)
            true, pred = v0.CLASSES[actual], v0.CLASSES[guess]
            writer.writerow([src.relative_to(v0.ROOT).as_posix(), true, pred, score])
            if counts[true] < args.examples:
                shutil.copyfile(src, examples / f'{true}_as_{pred}_{src.name}')
                counts[true] += 1
    (out / 'val_metrics.json').write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))


if __name__ == '__main__':
    main()
