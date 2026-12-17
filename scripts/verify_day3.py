"""Audit the saved test predictions and generate the validation/test figure."""
import csv
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import ROOT, RUNS, split_paths
from day3 import OUT, CLASSES, CANDIDATES, digest
from evaluate_day3 import lock


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def main():
    if not __debug__:
        raise RuntimeError('Run without -O to enable verification')
    root = OUT / 'test'
    manifest = Path('configs/day3.lock.json')
    assert lock() == json.loads(manifest.read_text())
    assert digest(manifest) == json.loads((root / 'run.json').read_text())['lock']
    paths = {str(ROOT / p) for p in split_paths() if p.startswith('test/')}
    rows = read(root / 'comparison.csv')
    assert [r['run'] for r in rows] == list(RUNS)
    for row in rows:
        run = row['run']
        folder = root / run
        predictions = read(folder / 'predictions.csv')
        assert len(predictions) == len(paths) == 1236
        assert {r['path'] for r in predictions} == paths
        assert all(Path(r['path']).parent.name == r['actual'] and r['predicted'] in CLASSES
                   and 0 <= float(r['confidence']) <= 1 for r in predictions)
        y = [r['actual'] for r in predictions]
        yp = [r['predicted'] for r in predictions]
        cm = confusion_matrix(y, yp, labels=CLASSES)
        assert np.array_equal(cm, np.loadtxt(folder/'confusion_matrix.csv', delimiter=',', skiprows=1))
        report = classification_report(y, yp, labels=CLASSES, output_dict=True, zero_division=0)
        assert report == json.loads((folder/'classification_report.json').read_text())
        metrics = json.loads((folder/'metrics.json').read_text())
        assert row == {k: str(v) for k,v in metrics.items()}
        assert int(row['correct']) == cm.trace() and int(row['samples']) == len(y)
        assert row['epoch'] == CANDIDATES[run]['epoch'] and row['split'] == 'test'
        for key, value in [('accuracy',report['accuracy']), ('macro_f1',report['macro avg']['f1-score']),
                           ('trash_f1',report['trash']['f1-score']), ('weighted_f1',report['weighted avg']['f1-score']),
                           ('metal_precision', report['metal']['precision']), ('macro_recall', report['macro avg']['recall'])]:
            assert math.isclose(float(row[key]), value)
    print('Verified 7 checkpoints, 8652 predictions, reports, confusion matrices and metrics.')
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), layout='constrained')
    for ax,key,title in zip(axes, ['accuracy','macro_f1'], ['Accuracy (%)', 'Macro F1 (%)']):
        y = np.arange(len(rows))
        for name, values, offset, color in [
            ('Validation', [float(CANDIDATES[r['run']][key+'_pct']) for r in rows], -.16, '#245aa2'),
            ('Test', [float(r[key])*100 for r in rows], .16, '#b44b18')]:
            ax.scatter(values, y+offset, label=name, c=color, s=44)
            for i,v in enumerate(values):
                ax.text(v+.13, i+offset, f'{v:.2f}', va='center', fontsize=9, color=color)
        ax.set_yticks(y, [r['run'].upper().replace('A','a').replace('B','b') for r in rows])
        ax.set_xlim(91.5,98.6)
        ax.invert_yaxis()
        ax.set_title(title, loc='left', fontweight='bold')
        ax.grid(axis='x', alpha=.23)
        ax.spines[['right','top']].set_visible(False)
        ax.legend(loc='lower center', bbox_to_anchor=(.5,-.20), ncol=2, frameon=False)
    fig.savefig(OUT / 'comparison.png', dpi=160)


if __name__ == '__main__':
    main()
