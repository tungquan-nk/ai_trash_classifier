"""Check the Day 2 presets or run a single ResNet50 experiment from the project root."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day1 import BASE, LOCK, RUNS, verify
import train_resnet50_v2 as v2
import train_resnet50_v3 as v3
import train_resnet50_v4 as v4


TRAINERS = {'v2a': v2, 'v2b': v2, 'v3': v3, 'v4': v4}


def experiment(config, run, sanity=False):
    options = dict(config['common'])
    if run in ('v2a', 'v2b', 'v4'):
        options.update(config['v2'])
    options.update(config[run])
    argv = []
    for key, value in options.items():
        argv.extend(['--' + key.replace('_', '-'), str(value)])
    if sanity:
        argv.append('--sanity')
    trainer = TRAINERS[run]
    args, name, stages = trainer.plan(argv)
    if name != RUNS[run] + ('_sanity' if sanity else '') or args.base != 'v1a':
        raise ValueError(f'{run}: expected the V1a strategy and matching output directory')
    if min(args.batch_size, args.accum_steps, args.epochs) < 1 or args.workers < 0:
        raise ValueError(f'{run}: invalid training parameters')
    if args.batch_size * args.accum_steps != BASE['batch_size'] * BASE['accum_steps']:
        raise ValueError(f'{run}: effective batch size differs from V1a')
    train = [sys.executable, '-u', f'src/{trainer.__name__}.py', *argv]
    return args, name, stages, train


def logged(command, path):
    """Stream the subprocess output to the terminal and retain failures in the log."""
    with path.open('ab') as log, subprocess.Popen(
            command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, bufsize=0) as process:
        while chunk := process.stdout.read(8192):
            log.write(chunk)
            log.flush()
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()
        if process.wait():
            raise SystemExit(process.returncode)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='Check all presets without training')
    mode.add_argument('--sanity', choices=TRAINERS, help='Run a small, isolated training check')
    mode.add_argument('--train', choices=TRAINERS, help='Train one model, then evaluate validation only')
    cli = parser.parse_args()
    config = json.loads(Path('configs/day2.json').read_text())
    if cli.check:
        verify()
        for run in TRAINERS:
            args, name, stages, _ = experiment(config, run)
            print(json.dumps({'run': name, 'args': vars(args), 'stages': stages}))
        return

    run = cli.train or cli.sanity
    args, name, _, train = experiment(config, run, sanity=bool(cli.sanity))
    out = Path('results') / name
    if (out / 'history.csv').exists() or any((Path('checkpoints') / name).glob('*.pth')):
        parser.error(f'{name} already exists. Archive its results and checkpoints before rerunning.')
    logs = Path('logs')
    logs.mkdir(exist_ok=True)
    if cli.train:
        train = [sys.executable, '-u', 'scripts/measure_training.py', '--out', str(out), '--', *train]
    logged(train, logs / f'{name}.log')
    if cli.train:
        logged([sys.executable, '-u', 'scripts/evaluate_validation.py', '--run', run,
                '--batch-size', str(args.batch_size), '--workers', str(args.workers),
                '--examples', str(LOCK['dataset']['counts']['val'])], logs / f'{name}_val.log')


if __name__ == '__main__':
    main()
