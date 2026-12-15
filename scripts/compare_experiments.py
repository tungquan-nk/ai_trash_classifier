"""Compare Day 1 validation metrics in percent, ranked by macro F1 then accuracy."""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import RUNS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=Path('results/day1_comparison.csv'))
    args = parser.parse_args()
    rows = []
    for run in ('v0', 'v1a', 'v1'):
        metrics = Path('results') / RUNS[run] / 'val_metrics.json'
        if not metrics.is_file():
            parser.error(f'Missing {metrics}. Run scripts/evaluate_validation.py --run {run} first.')
        scores = json.loads(metrics.read_text())
        row = {'run': run}
        for key in ('accuracy', 'macro_f1', 'trash_f1', 'metal_precision'):
            row[key + '_pct'] = 100 * scores[key]
        rows.append(row)
    rows.sort(key=lambda row: (row['macro_f1_pct'], row['accuracy_pct']), reverse=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(args.out.read_text())


if __name__ == '__main__':
    main()
