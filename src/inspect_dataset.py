from pathlib import Path
from collections import Counter

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from PIL import Image
from tqdm import tqdm


EXPECTED = {
    "battery": 756,
    "biological": 699,
    "cardboard": 1411,
    "clothes": 1892,
    "glass": 1736,
    "metal": 930,
    "paper": 1336,
    "plastic": 1597,
    "shoes": 1449,
    "trash": 453
}

CLASSES = set(EXPECTED)

EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}

dataset_path = Path(
    "datasets/dataset_path.txt"
).read_text().strip()

ROOT = Path(dataset_path)

OUTPUT = Path("results/dataset_analysis")
OUTPUT.mkdir(parents=True, exist_ok=True)

# Tìm các thư mục chứa đủ 10 lớp
candidates = []

for folder in [ROOT, *ROOT.rglob("*")]:
    if not folder.is_dir():
        continue

    subfolders = {
        p.name.lower()
        for p in folder.iterdir()
        if p.is_dir()
    }

    if CLASSES.issubset(subfolders):
        candidates.append(folder)

if not candidates:
    raise RuntimeError(
        "Cannot find folder containing 10 classes."
    )

print("\nDATASET VERSIONS FOUND:")

for i, folder in enumerate(candidates):
    print(f"[{i}] {folder}")

if len(candidates) == 1:
    dataset = candidates[0]
else:
    index = int(
        input("Select Original dataset index: ")
    )
    dataset = candidates[index]

Path("datasets/original_path.txt").write_text(
    str(dataset.resolve())
)

print("\nSelected dataset:", dataset)

records = []
invalid_images = []

class_dirs = {
    p.name.lower(): p
    for p in dataset.iterdir()
    if p.is_dir()
}

for class_name in sorted(CLASSES):

    class_dir = class_dirs[class_name]

    images = sorted([
        p for p in class_dir.rglob("*")
        if p.is_file()
        and p.suffix.lower() in EXTENSIONS
    ])

    for image_path in tqdm(
        images,
        desc=class_name
    ):
        relative_path = image_path.relative_to(dataset).as_posix()
        try:
            with Image.open(image_path) as img:
                img.verify()

            with Image.open(image_path) as img:
                img.load()

                width, height = img.size

                records.append({
                    "path": relative_path,
                    "class": class_name,
                    "width": width,
                    "height": height,
                    "mode": img.mode,
                    "format": img.format
                })

        except Exception as error:
            invalid_images.append({
                "path": relative_path,
                "error": str(error).replace(str(image_path), relative_path)
            })

df = pd.DataFrame(records)

if df.empty:
    raise RuntimeError("No valid images found.")

df.to_csv(
    OUTPUT / "dataset_manifest.csv",
    index=False
)

counts = Counter(df["class"])

print("\n" + "=" * 60)
print("DATASET STATISTICS")
print("=" * 60)

print(
    f"{'Class':<15}"
    f"{'Actual':>10}"
    f"{'Expected':>12}"
    f"{'Difference':>12}"
)

for name in sorted(CLASSES):
    actual = counts[name]
    expected = EXPECTED[name]

    print(
        f"{name:<15}"
        f"{actual:>10}"
        f"{expected:>12}"
        f"{actual - expected:>12}"
    )

print("-" * 60)

print("Total valid images:", len(df))
print("Expected images:", sum(EXPECTED.values()))
print("Invalid images:", len(invalid_images))

print("\nIMAGE MODES")
print(df["mode"].value_counts())

print("\nIMAGE DIMENSIONS")
print(df[["width", "height"]].describe())

pd.DataFrame(
    invalid_images,
    columns=["path", "error"]
).to_csv(
    OUTPUT / "invalid_images.csv",
    index=False
)

# Vẽ biểu đồ phân bố lớp
class_counts = (
    df["class"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(12, 6))

bars = plt.bar(
    class_counts.index,
    class_counts.values
)

plt.bar_label(bars)
plt.title("Garbage Dataset - Class Distribution")
plt.xlabel("Waste Category")
plt.ylabel("Number of Images")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    OUTPUT / "class_distribution.png",
    dpi=200
)

plt.close()

print("\nAnalysis completed.")
print("Results saved to:", OUTPUT)
