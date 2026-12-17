"""Measure forward-only latency, batch 1, in the app's FP32 mode."""
import argparse
import sys
import time
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import RUNS
from day3 import OUT, base, checkpoint, load_model, save_rows


@torch.inference_mode()
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runs', nargs='+', choices=RUNS, default=['v0', 'v4'])
    parser.add_argument('--out', type=Path, default=OUT / 'benchmark.csv')
    args = parser.parse_args()
    if args.out.exists():
        parser.error('Choose a new output with --out')
    torch.set_num_threads(4)
    ds = base.dataset('val')
    cpu = next(line.split(':')[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines()
               if line.startswith('model name'))
    rows = []
    for device in (['cuda', 'cpu'] if torch.cuda.is_available() else ['cpu']):
        images = [ds[i*120][0].unsqueeze(0).to(device) for i in range(10)]
        for run in args.runs:
            model = load_model(run, device)
            latency = []
            for i in range(110):
                x = images[i % len(images)]
                if device == 'cuda':
                    torch.cuda.synchronize()
                start = time.perf_counter_ns()
                model(x)
                if device == 'cuda':
                    torch.cuda.synchronize()
                if i >= 10:
                    latency.append((time.perf_counter_ns() - start) / 1e6)
            row = dict(run=run, device=device, hardware=cpu if device=='cpu' else torch.cuda.get_device_name(),
                       precision='FP32', batch=1, warmup=10, repeats=100, threads=torch.get_num_threads(),
                       p50_ms=np.median(latency), p95_ms=np.percentile(latency,95),
                       mean_ms=np.mean(latency), checkpoint_bytes=checkpoint(run).stat().st_size,
                       parameters=sum(p.numel() for p in model.parameters()))
            rows.append(row)
            print(row, flush=True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    save_rows(args.out, rows)


if __name__ == '__main__':
    main()
