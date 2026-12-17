"""Freeze an independently reviewed collection in datasets/ood_vn_test/<label>/."""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from day3 import CLASSES, read_image, save_rows
from evaluate_day3 import External


def prepare(root):
    rows = []
    if not root.is_dir():
        raise FileNotFoundError(f'Missing independent collection: {root}')
    for folder in sorted(root.iterdir()):
        if not folder.is_dir():
            continue
        if folder.name not in CLASSES:
            raise ValueError(f'Unknown class {folder.name}')
        for path in sorted(folder.iterdir()):
            if path.name.startswith('.'):
                continue
            if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
                raise ValueError('Expected a local image')
            read_image(path)
            rows.append(dict(path=path.relative_to(root).as_posix(), label=folder.name,
                             sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    if not 30 <= len(rows) <= 50:
        raise ValueError(f'Expected 30–50 reviewed photos, got {len(rows)}')
    dest = root / 'manifest.csv'
    candidate = root / 'manifest.pending.csv'
    if dest.exists() or candidate.exists():
        raise FileExistsError('Check existing manifest before creating one')
    save_rows(candidate, rows)
    try:
        External(candidate)
        candidate.rename(dest)
    finally:
        candidate.unlink(missing_ok=True)
    print(f'{len(rows)} photos in {dest}')


if __name__ == '__main__':
    prepare(Path('datasets/ood_vn_test'))
