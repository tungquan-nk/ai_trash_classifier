"""Flag cross-split pHash matches for human review. Never modify dataset files."""
import argparse
import csv
import json
import sys
from itertools import combinations
from pathlib import Path

import imagehash
import numpy as np
from PIL import Image
from scipy.spatial.distance import cdist
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import LOCK, ROOT, split_paths

OUT = Path('results/data_audit')


def matches(left, right, threshold):
    if not left or not right:
        return
    other = np.stack([bits for _, bits in right])
    for start in range(0, len(left), 128):
        chunk = left[start:start + 128]
        distances = cdist(np.stack([bits for _, bits in chunk]), other, metric='hamming') * 64
        for i, j in zip(*np.where(distances <= threshold)):
            yield chunk[i][0], right[j][0], int(distances[i, j])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--distance', type=int, default=5, help='Maximum differing bits out of 64')
    args = parser.parse_args()
    if not 0 <= args.distance <= 64:
        parser.error('--distance must be between 0 and 64')
    groups = {name: [] for name in LOCK['dataset']['counts']}
    errors = []
    for name in tqdm(split_paths(), desc='pHash'):
        try:
            with Image.open(ROOT / name) as img:
                bits = imagehash.phash(img.convert('RGB'), hash_size=8).hash.ravel()
            groups[name.split('/')[0]].append((name, bits))
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            errors.append({'path': name, 'error': str(exc)})
    OUT.mkdir(parents=True, exist_ok=True)
    counts = {}
    with (OUT / 'suspected_pairs.csv').open('w', newline='') as out:
        writer = csv.writer(out)
        writer.writerow(['path_a', 'path_b', 'hamming_distance'])
        for a, b in combinations(groups, 2):
            key = f'{a}-{b}'
            counts[key] = 0
            for pair in matches(groups[a], groups[b], args.distance):
                writer.writerow(pair)
                counts[key] += 1
    report = {'hash_bits': 64, 'max_distance': args.distance,
              'images_hashed': {k: len(v) for k, v in groups.items()},
              'suspected_pairs': sum(counts.values()), 'pairs_by_split': counts,
              'invalid_images': errors, 'manual_review_required': bool(errors or any(counts.values()))}
    (OUT / 'leakage_phash_report.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    if errors:
        raise SystemExit('Incomplete audit: review unreadable images.')


if __name__ == '__main__':
    main()
