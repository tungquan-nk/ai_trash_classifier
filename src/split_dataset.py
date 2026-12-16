from pathlib import Path
from collections import Counter
import hashlib
import json

import pandas as pd
import splitfolders


# ==========================================
# CONFIGURATION
# ==========================================

SEED = 42

RATIO = (0.8, 0.1, 0.1)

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
    "trash"
]

EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png"
}

SOURCE_DIR = Path(
    Path("datasets/original_path.txt")
    .read_text()
    .strip()
).resolve()

OUTPUT_DIR = Path(
    "datasets/processed/gd_original"
)

MANIFEST_DIR = Path(
    "datasets/splits"
)

MANIFEST_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ==========================================
# CHECK DATASET
# ==========================================

if not SOURCE_DIR.is_dir():
    raise FileNotFoundError(SOURCE_DIR)

for class_name in CLASSES:
    if not (SOURCE_DIR / class_name).is_dir():
        raise RuntimeError(
            f"Missing class: {class_name}"
        )

if OUTPUT_DIR.exists():
    raise RuntimeError(
        f"Output already exists: {OUTPUT_DIR}\n"
        "Do not overwrite the fixed dataset split."
    )

print("=" * 65)
print("GARBAGE DATASET SPLITTING")
print("=" * 65)

print("Source:", SOURCE_DIR)
print("Output:", OUTPUT_DIR)
print("Seed:", SEED)
print("Ratio:", RATIO)


# ==========================================
# SPLIT DATASET
# ==========================================

splitfolders.ratio(
    str(SOURCE_DIR),
    output=str(OUTPUT_DIR),
    seed=SEED,
    ratio=RATIO,
    group_prefix=None
)


# ==========================================
# CREATE MANIFEST
# ==========================================

records = []

for split in ["train", "val", "test"]:

    split_dir = OUTPUT_DIR / split

    for class_name in CLASSES:

        class_dir = split_dir / class_name

        for image_path in sorted(
            class_dir.rglob("*")
        ):

            if not image_path.is_file():
                continue

            if image_path.suffix.lower() not in EXTENSIONS:
                continue

            records.append({
                "path": str(image_path.resolve()),
                "class": class_name,
                "class_id": CLASSES.index(class_name),
                "split": split
            })

df = pd.DataFrame(records)

df.to_csv(
    MANIFEST_DIR / "split_manifest.csv",
    index=False
)


# ==========================================
# SAVE INDIVIDUAL SPLITS
# ==========================================

for split in ["train", "val", "test"]:

    split_df = df[df["split"] == split]

    split_df.to_csv(
        MANIFEST_DIR / f"{split}.csv",
        index=False
    )


# ==========================================
# SAVE CLASS MAPPING
# ==========================================

class_to_idx = {
    name: i
    for i, name in enumerate(CLASSES)
}

with open(
    MANIFEST_DIR / "classes.json",
    "w"
) as file:

    json.dump(
        class_to_idx,
        file,
        indent=4
    )


# ==========================================
# DATASET STATISTICS
# ==========================================

statistics = pd.crosstab(
    df["class"],
    df["split"]
)

statistics = statistics.reindex(
    index=CLASSES,
    columns=["train", "val", "test"],
    fill_value=0
)

statistics["total"] = statistics.sum(axis=1)

statistics.loc["TOTAL"] = statistics.sum()

print("\nDATASET STATISTICS")
print("=" * 65)

print(statistics.to_string())

statistics.to_csv(
    MANIFEST_DIR / "split_statistics.csv"
)


# ==========================================
# CHECK EXACT DATA LEAKAGE
# ==========================================

print("\nChecking exact duplicate images...")

hash_map = {}

for row in df.itertuples(index=False):

    image_hash = hashlib.sha256(
        Path(row.path).read_bytes()
    ).hexdigest()

    hash_map.setdefault(
        image_hash,
        []
    ).append({
        "path": row.path,
        "split": row.split,
        "class": row._asdict()["class"]
        if "class" in row._asdict()
        else CLASSES[row.class_id]
    })

leakage_groups = []

for image_hash, images in hash_map.items():

    splits = {
        image["split"]
        for image in images
    }

    if len(splits) > 1:

        leakage_groups.append({
            "hash": image_hash,
            "images": images
        })

with open(
    MANIFEST_DIR / "leakage_report.json",
    "w"
) as file:

    json.dump(
        leakage_groups,
        file,
        indent=4
    )

print(
    "Cross-split duplicate groups:",
    len(leakage_groups)
)

print("\n" + "=" * 65)

if leakage_groups:

    print(
        "WARNING: Data leakage detected!"
    )

    print(
        "Review leakage_report.json before training."
    )

else:

    print(
        "No exact duplicates detected across splits."
    )

print("Total images:", len(df))

print("Dataset splitting completed.")

print("=" * 65)
