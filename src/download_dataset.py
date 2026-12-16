import kagglehub
from pathlib import Path

# Match the fixed split counts checked by train_resnet50_baseline.py.
DATASET_ID = "sumn2u/garbage-classification-v2/versions/12"

print("Downloading Garbage Dataset...")

path = kagglehub.dataset_download(DATASET_ID)

dataset_path = Path(path).resolve()

print("Download completed!")
print("Dataset path:", dataset_path)

print("\nDataset structure:")

for item in sorted(dataset_path.iterdir()):
    print(item.name)

# Lưu đường dẫn dataset
output = Path("datasets/dataset_path.txt")
output.parent.mkdir(parents=True, exist_ok=True)

output.write_text(
    str(dataset_path),
    encoding="utf-8"
)

print("\nDataset path saved to:", output)
