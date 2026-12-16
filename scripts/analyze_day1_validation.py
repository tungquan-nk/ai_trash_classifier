"""Verify the Day 1 ranking and compare predictions on the same validation images."""
import csv
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import BASE, LOCK, RUNS, split_paths


OUT = Path('results')
CLASSES = BASE['classes']
RUN_IDS = ('v0', 'v1a', 'v1')
REPEATS = 10_000


def read_csv(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))


def confusion(actual, predicted):
    n = len(CLASSES)
    return np.bincount(n * actual + predicted, minlength=n * n).reshape(n, n)


def class_f1(matrix):
    return 2 * matrix.diagonal() / (matrix.sum(axis=1) + matrix.sum(axis=0))


def verify_run(row, paths, actual):
    folder = OUT / RUNS[row['run']]
    metrics = json.loads((folder / 'val_metrics.json').read_text())
    if metrics['split'] != 'val' or metrics['samples'] != len(paths):
        raise ValueError(f'{folder}: unexpected split or sample count')
    # The evaluator saves every wrong prediction, irrespective of its image-copy limit.
    errors = {}
    for item in read_csv(folder / 'val_mistakes.csv'):
        path, label, guess = item['path'], item['true'], item['predicted']
        if path in errors or not path.startswith(f'val/{label}/') or guess == label:
            raise ValueError(f'{folder}: invalid mistake for {path}')
        errors[path] = CLASSES.index(guess)
    if errors.keys() - set(paths):
        raise ValueError(f'{folder}: mistakes outside validation')
    pred = np.array([errors.get(p, y) for p, y in zip(paths, actual, strict=True)])
    matrix = confusion(actual, pred)
    with (folder / 'val_confusion_matrix.csv').open() as stream:
        if next(csv.reader(stream)) != CLASSES:
            raise ValueError(f'{folder}: unexpected class order')
        np.testing.assert_array_equal(matrix, np.loadtxt(stream, delimiter=',', dtype=int))
    metal = CLASSES.index('metal')
    f1 = class_f1(matrix)
    scores = {'accuracy': matrix.trace() / len(paths), 'macro_f1': f1.mean(),
              'trash_f1': f1[CLASSES.index('trash')],
              'metal_precision': matrix[metal, metal] / matrix[:, metal].sum()}
    for key, score in scores.items():
        np.testing.assert_allclose([metrics[key], float(row[key + '_pct']) / 100],
                                   score, rtol=0, atol=1e-12, err_msg=f'{folder}: {key}')
    return pred, matrix


def paired_differences(actual, predictions):
    # Preserve class counts and draw the same image indices for every checkpoint.
    rng = np.random.default_rng(BASE['seed'])
    groups = [np.flatnonzero(actual == i) for i in range(len(CLASSES))]
    sampled_labels = actual[np.concatenate(groups)]
    scores = np.empty((REPEATS, len(predictions)))
    for i in range(REPEATS):
        indices = np.concatenate([rng.choice(group, len(group)) for group in groups])
        for j, pred in enumerate(predictions):
            scores[i, j] = class_f1(confusion(sampled_labels, pred[indices])).mean()
    return np.percentile(100 * (scores[:, :1] - scores[:, 1:]), [2.5, 97.5], axis=0).T


def main():
    rules = LOCK['selection']
    rows = read_csv(OUT / 'day1_comparison.csv')
    order = [row['run'] for row in rows]
    if rules['split'] != 'val' or sorted(order) != sorted(RUN_IDS):
        raise ValueError('Expected the three Day 1 validation runs')
    keys = [rules[k] + '_pct' for k in ('primary_metric', 'secondary_metric')]
    if rows != sorted(rows, key=lambda r: tuple(float(r[k]) for k in keys), reverse=True):
        raise ValueError('Ranking disagrees with day1.lock.json')
    paths = [p for p in split_paths() if p.startswith('val/')]
    actual = np.array([CLASSES.index(p.split('/')[1]) for p in paths])
    preds, matrices = zip(*(verify_run(row, paths, actual) for row in rows))
    intervals = paired_differences(actual, preds)
    chosen = order[0]
    comparisons = {}
    for run, pred, matrix, interval in zip(order[1:], preds[1:], matrices[1:], intervals, strict=True):
        comparisons[run] = {
            'fixed': int(((pred != actual) & (preds[0] == actual)).sum()),
            'new_errors': int(((pred == actual) & (preds[0] != actual)).sum()),
            'delta_macro_f1_pp': float(100 * (class_f1(matrices[0]).mean() - class_f1(matrix).mean())),
            'percentile_95_pp': interval.tolist(),
        }
    result = {**rules, 'samples': len(paths), 'ranking': order, 'v2_base': chosen,
              'correct': {run: int(m.trace()) for run, m in zip(order, matrices, strict=True)},
              'bootstrap': {'method': 'paired_stratified_by_true_class', 'repeats': REPEATS,
                            'seed': BASE['seed']}, 'selected_vs': comparisons}
    with (OUT / 'day1_class_f1.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['class', 'support', *(run + '_f1_pct' for run in order)])
        for i, label in enumerate(CLASSES):
            writer.writerow([label, matrices[0][i].sum(), *(100 * class_f1(m)[i] for m in matrices)])
    output = json.dumps(result, indent=2, allow_nan=False)
    (OUT / 'day1_selection.json').write_text(output + '\n')
    print(output)


if __name__ == '__main__':
    main()
