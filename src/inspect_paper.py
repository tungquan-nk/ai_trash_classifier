import json
from pathlib import Path

root = Path(
    "references/garbage-dataset-experiments"
)

output = Path("references/resnet50_source")
output.mkdir(parents=True, exist_ok=True)

for notebook in sorted(root.rglob("*.ipynb")):

    if "resnet50" not in notebook.name.lower():
        continue

    print("Processing:", notebook.name)

    with notebook.open(
        encoding="utf-8"
    ) as file:
        data = json.load(file)

    blocks = []

    for index, cell in enumerate(data["cells"]):

        if cell.get("cell_type") != "code":
            continue

        source = "".join(
            cell.get("source", [])
        )

        blocks.append(
            f"# ===== CELL {index} =====\n"
            f"{source}"
        )

    target = output / (
        notebook.stem + ".py"
    )

    target.write_text(
        "\n\n".join(blocks),
        encoding="utf-8"
    )

    print("Saved:", target)
