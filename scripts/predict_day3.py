"""Predict one local image with a verified checkpoint (V4 by default)."""
import argparse
import json
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import RUNS
from day3 import WINNER, load_model, predict, read_image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    parser.add_argument('--run', choices=RUNS, default=WINNER['run'])
    args = parser.parse_args()
    torch.set_num_threads(4)
    image = read_image(args.image)
    model = load_model(args.run, 'cuda' if torch.cuda.is_available() else 'cpu')
    print(json.dumps(dict(run=args.run, top3=dict(predict(model, image)[:3])), indent=2))


if __name__ == '__main__':
    main()
