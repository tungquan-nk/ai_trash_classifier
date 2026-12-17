"""Shared Day 1 configuration. Run directly from the project root to check the lock."""
import hashlib
import json
import platform
from collections import Counter
from importlib.metadata import version
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
LOCK = json.loads((PROJECT / 'configs/day1.lock.json').read_text())
BASE = LOCK['baseline']
ROOT = Path(LOCK['dataset']['root'])
RUNS = {'v0': 'resnet50_baseline', 'v1a': 'resnet50_full_unweighted',
        'v1': 'resnet50_v1', 'v2a': 'resnet50_v2a', 'v2b': 'resnet50_v2b',
        'v3': 'resnet50_v3', 'v4': 'resnet50_v4'}


def split_paths():
    """Check class directories and split membership without reading image contents."""
    paths = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file())
    counts = Counter(name.split('/')[0] for name in paths)
    digest = hashlib.sha256(('\n'.join(paths) + '\n').encode()).hexdigest()
    if counts != LOCK['dataset']['counts'] or digest != LOCK['dataset']['sorted_relative_paths_sha256']:
        raise RuntimeError(f'Split differs from day1.lock.json: {dict(counts)}. Check {ROOT}.')
    return paths


def verify():
    if Path.cwd() != PROJECT:
        raise RuntimeError(f'Run from {PROJECT}')
    # main appended unpinned backend extras after the exact Day 1 environment.
    pinned = Path('requirements.txt').read_bytes().split(b'\n# Backend & Test dependencies\n', 1)[0]
    for filename, digest in LOCK['sha256'].items():
        data = pinned if filename == 'requirements.txt' else Path(filename).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise RuntimeError(f'File changed: {filename}')
    for line in pinned.decode().splitlines():
        package, expected = line.split('==')
        if version(package) != expected:
            raise RuntimeError(f'{package}: expected {expected}, found {version(package)}')
    if platform.python_version() != LOCK['environment']['python']:
        raise RuntimeError(f'Python version changed: {platform.python_version()}')
    reference = Path('results') / RUNS['v0']
    saved = json.loads((reference / 'config.json').read_text())
    if any(BASE.get(key) != value for key, value in saved.items()):
        raise RuntimeError('Baseline settings differ from the saved V0 configuration.')
    paths = split_paths()
    subset = json.loads((reference / 'train_subset.json').read_text())
    if len(set(subset)) != BASE['train_images'] or not set(subset) <= {p for p in paths if p.startswith('train/')}:
        raise RuntimeError('V0 subset does not match train.')
    print(f"OK: Python {platform.python_version()}, pinned packages, V0 artifacts, "
          f"{len(paths)} split paths, {len(subset)} V0 train images.")


if __name__ == '__main__':
    verify()
