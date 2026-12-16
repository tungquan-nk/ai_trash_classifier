"""Rank the seven saved best.pth files on validation only, with paired comparisons."""
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import torch

from analyze_day1_validation import (BASE, CLASSES, LOCK, OUT, REPEATS, RUNS, class_f1,
                                    paired_differences, read_csv, split_paths, verify_run)

MODELS = ('v0', 'v1a', 'v1', 'v2a', 'v2b', 'v3', 'v4')


def inspect(run, paths, actual):
    folder = OUT / RUNS[run]
    file = Path('checkpoints') / RUNS[run] / 'best.pth'
    state = torch.load(file, weights_only=True, map_location='cpu')
    metrics = json.loads((folder / 'val_metrics.json').read_text())
    history = read_csv(folder / 'history.csv')
    epoch = metrics['checkpoint_epoch']
    best = max(history, key=lambda row: float(row['val_acc']))
    peak = max(history, key=lambda row: float(row['val_macro_f1']))
    cfg = json.loads((folder / 'config.json').read_text())
    if (cfg.get('sanity') or cfg['seed'] != BASE['seed'] or state['classes'] != CLASSES
            or state['epoch'] != epoch or int(best['epoch']) != epoch
            or not all(torch.isfinite(t).all() for t in state['model'].values())):
        raise ValueError(f'{run}: invalid checkpoint or history')
    for key, field in [('accuracy', 'val_acc'), ('macro_f1', 'val_macro_f1')]:
        if not all(math.isclose(metrics[key], x, abs_tol=1e-10)
                   for x in (state['val_metrics'][key], float(best[field]))):
            raise ValueError(f'{run}: inconsistent {key}')
    row = {'run': run, 'epoch': epoch, 'epochs_run': len(history)}
    for key in ('macro_f1', 'accuracy', 'trash_f1', 'metal_precision'):
        row[key + '_pct'] = metrics[key] * 100
    preds, cm = verify_run(row, paths, actual)
    row.update(errors=int((preds != actual).sum()), peak_f1_epoch=int(peak['epoch']),
               peak_f1_pct=100 * float(peak['val_macro_f1']))
    for a, b in [('glass', 'plastic'), ('cardboard', 'paper'), ('glass', 'metal')]:
        i, j = CLASSES.index(a), CLASSES.index(b)
        row[a + '_' + b] = int(cm[i, j] + cm[j, i])
    row['checkpoint'] = str(file)
    row['sha256'] = hashlib.sha256(file.read_bytes()).hexdigest()
    return row, preds, cm


def write_rows(filename, rows):
    with (OUT / filename).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def plot_history(rows):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.6))
    fig.subplots_adjust(left=.07, right=.97, top=.74, bottom=.19, wspace=.23)
    fig.text(.04, .91, 'ResNet50  |  Macro F1 trên 1.221 ảnh xác thực',
             fontsize=19, weight='bold', color='#183349')
    fig.text(.04, .84, 'Dấu tròn lớn chỉ checkpoint được lưu theo accuracy. '
             'Đường đứt đoạn đánh dấu lúc bắt đầu tinh chỉnh V2 và V4.', fontsize=11, color='#435967')
    colors = {'v4': '#037c67', 'v2a': '#bf5921', 'v2b': '#3667af', 'v3': '#825587'}
    for row in rows:
        run = row['run']
        if run not in colors:
            continue
        history = read_csv(OUT / RUNS[run] / 'history.csv')
        for ax, start in zip(axes, (1, 12)):
            part = [r for r in history if int(r['epoch']) >= start]
            ax.plot([int(r['epoch']) for r in part], [float(r['val_macro_f1']) * 100 for r in part],
                    label=run.capitalize(), color=colors[run], lw=2, marker='o', ms=3)
            if row['epoch'] >= start:
                ax.scatter(row['epoch'], row['macro_f1_pct'], s=100, color=colors[run],
                           edgecolors='white', zorder=4)
    for ax, title in zip(axes, ['Toàn bộ quá trình', 'Từ epoch 12']):
        ax.set_axisbelow(True)
        ax.grid(axis='y', color='#dfe5e9')
        ax.spines[['top', 'right', 'left']].set_visible(False)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}%'.replace('.', ',')))
        ax.set_xlabel('Epoch')
        ax.set_title(title, loc='left', weight='bold')
    axes[0].axvline(5.5, ls='--', color='#9aa6af')
    axes[0].set_xticks(range(1, max(r['epochs_run'] for r in rows if r['run'] in colors)+1, 2))
    fig.legend(*axes[0].get_legend_handles_labels(), loc='lower center', frameon=False, ncol=4)
    fig.savefig(OUT / 'day2_curves.png', dpi=120)
    plt.close(fig)


def main():
    torch.set_num_threads(2)
    paths = [p for p in split_paths() if p.startswith('val/')]
    actual = np.array([CLASSES.index(p.split('/')[1]) for p in paths])
    data = [inspect(run, paths, actual) for run in MODELS]
    rules = LOCK['selection']
    keys = [rules[k] + '_pct' for k in ('primary_metric', 'secondary_metric')]
    data.sort(key=lambda item: tuple(item[0][k] for k in keys), reverse=True)
    rows, predictions, matrices = zip(*data)
    intervals = paired_differences(actual, predictions)
    correct = predictions[0] == actual
    comparisons = {}
    for (row, pred, _), interval in zip(data[1:], intervals, strict=True):
        comparisons[row['run']] = {
            'fixed': int((correct & (pred != actual)).sum()),
            'new_errors': int((~correct & (pred == actual)).sum()),
            'both_wrong': int((~correct & (pred != actual)).sum()),
            'delta_macro_f1_pp': rows[0]['macro_f1_pct'] - row['macro_f1_pct'],
            'percentile_95_pp': interval.tolist()}
    result = {**rules, 'samples': len(paths), 'winner': rows[0], 'selected_vs': comparisons,
              'bootstrap': {'method': 'paired_stratified_by_true_class', 'repeats': REPEATS,
                            'seed': BASE['seed']}}
    write_rows('day2_comparison.csv', rows)
    write_rows('day2_class_f1.csv', [
        {'class': c, 'support': matrices[0][i].sum(),
         **{r['run'] + '_pct': 100 * class_f1(m)[i] for r, m in zip(rows, matrices, strict=True)}}
        for i, c in enumerate(CLASSES)])
    write_rows('day2_errors.csv', [
        {'path': paths[i], 'true': CLASSES[actual[i]],
         **{r['run']: CLASSES[p[i]] for r, p in zip(rows, predictions, strict=True)}}
        for i in np.flatnonzero(np.any(np.array(predictions) != actual, axis=0))])
    (OUT / 'day2_selection.json').write_text(json.dumps(result, indent=2, allow_nan=False) + '\n')
    plot_history(rows)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
