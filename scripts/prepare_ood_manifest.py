"""Initialize and validate the Vietnamese OOD test dataset manifest (T10).

Supports two layouts under ``datasets/ood_vn_test``:
1. Class-subfolder layout: ``datasets/ood_vn_test/<class_name>/*.jpg``
2. Existing ``manifest.csv`` with ``relative_path`` and ``true_label`` columns.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageOps

try:
    import pillow_heif

    pillow_heif.register_heif_opener()
except ImportError:
    pass

CLASSES = [
    "battery",
    "biological",
    "cardboard",
    "clothes",
    "glass",
    "metal",
    "paper",
    "plastic",
    "shoes",
    "trash",
]

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic", ".heif"}
MANIFEST_FIELDS = [
    "relative_path",
    "true_label",
    "width",
    "height",
    "sha256",
    "is_ambiguous",
    "multi_object",
    "context",
    "notes",
]


def file_sha256(path: Path) -> str:
    """Compute SHA-256 hex digest for an image file."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def init_class_dirs(ood_dir: Path) -> None:
    """Create the 10 standard class subdirectories under ``ood_dir``."""
    ood_dir.mkdir(parents=True, exist_ok=True)
    for cls_name in CLASSES:
        (ood_dir / cls_name).mkdir(exist_ok=True)


def inspect_image(path: Path) -> tuple[int, int]:
    """Verify image integrity and return (width, height) after EXIF orientation."""
    with Image.open(path) as img:
        img.verify()
    with Image.open(path) as img:
        img = ImageOps.exif_transpose(img)
        return img.size


def load_existing_metadata(manifest_path: Path) -> dict[str, dict[str, str]]:
    """Preserve manual annotations (is_ambiguous, multi_object, context, notes) if manifest exists."""
    if not manifest_path.is_file():
        return {}
    existing: dict[str, dict[str, str]] = {}
    with manifest_path.open("r", newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            rel = (row.get("relative_path") or "").strip()
            if rel:
                existing[rel] = row
    return existing


def build_manifest(ood_dir: Path, manifest_path: Path) -> tuple[list[dict[str, str]], list[str]]:
    """Scan class folders under ``ood_dir`` and build validated manifest rows."""
    existing = load_existing_metadata(manifest_path)
    rows: list[dict[str, str]] = []
    errors: list[str] = []

    for cls_name in CLASSES:
        cls_dir = ood_dir / cls_name
        if not cls_dir.is_dir():
            continue
        for img_path in sorted(cls_dir.rglob("*")):
            if not img_path.is_file() or img_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            rel = img_path.relative_to(ood_dir).as_posix()
            try:
                width, height = inspect_image(img_path)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{rel}: {exc}")
                continue
            prev = existing.get(rel, {})
            rows.append(
                {
                    "relative_path": rel,
                    "true_label": cls_name,
                    "width": str(width),
                    "height": str(height),
                    "sha256": file_sha256(img_path),
                    "is_ambiguous": prev.get("is_ambiguous", "false"),
                    "multi_object": prev.get("multi_object", "false"),
                    "context": prev.get("context", ""),
                    "notes": prev.get("notes", ""),
                }
            )
    return rows, errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--ood-dir",
        type=Path,
        default=Path("datasets/ood_vn_test"),
        help="Root directory of the Vietnamese OOD dataset.",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=None,
        help="Output CSV manifest path (defaults to <ood-dir>/manifest.csv).",
    )
    parser.add_argument(
        "--init-dirs",
        action="store_true",
        help="Create the 10 class subdirectories under --ood-dir.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    ood_dir = args.ood_dir
    manifest_path = args.manifest or (ood_dir / "manifest.csv")

    if args.init_dirs:
        init_class_dirs(ood_dir)
        print(f"Initialized 10 class folders under {ood_dir}")

    if not ood_dir.is_dir():
        print(f"OOD directory does not exist: {ood_dir}", file=sys.stderr)
        return 1

    rows, errors = build_manifest(ood_dir, manifest_path)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    counts = Counter(row["true_label"] for row in rows)
    print(f"Manifest written: {manifest_path} ({len(rows)} valid images)")
    for cls_name in CLASSES:
        print(f"  {cls_name:12s}: {counts[cls_name]}")

    if errors:
        print(f"\nFound {len(errors)} invalid/unreadable images:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
