"""Benchmark ResNet50 checkpoints (size, latency, energy) and evaluate OOD dataset (T18).

Reusable for V0 (baseline) and V1-V4 checkpoints using the locked V0 preprocessing
and class order.
"""
from __future__ import annotations

import argparse
import csv
import json
import platform
import statistics
import sys
import time
from pathlib import Path

import numpy as np
import torch
from PIL import Image, ImageOps

try:
    import pillow_heif

    pillow_heif.register_heif_opener()
except ImportError:
    pass
from sklearn.metrics import classification_report, confusion_matrix
from torch import nn
from torchvision import transforms
from torchvision.models import resnet50
from torchvision.transforms import InterpolationMode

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
SIZE = 400
MEAN = [0.485, 0.456, 0.406]
STD = [0.229, 0.224, 0.225]
RUNS = {
    "v0": "resnet50_baseline",
    "v1a": "resnet50_full_unweighted",
    "v1": "resnet50_v1",
    "v2a": "resnet50_v2a",
    "v2b": "resnet50_v2b",
    "v3": "resnet50_v3",
    "v4": "resnet50_v4",
}


def build_eval_transform() -> transforms.Compose:
    """Return the locked V0 evaluation transform (400x400 bilinear + ImageNet norm)."""
    return transforms.Compose(
        [
            transforms.Resize((SIZE, SIZE), interpolation=InterpolationMode.BILINEAR),
            transforms.ToTensor(),
            transforms.Normalize(MEAN, STD),
        ]
    )


def build_model(device: str) -> nn.Module:
    """Build ResNet50 classifier head matching V0..V4 without downloading ImageNet weights."""
    model = resnet50(weights=None)
    model.fc = nn.Sequential(
        nn.Linear(model.fc.in_features, 128),
        nn.ReLU(),
        nn.Dropout(0.2),
        nn.Linear(128, len(CLASSES)),
    )
    return model.to(device)


def resolve_checkpoint(run: str | None, checkpoint: Path | None) -> tuple[str, Path]:
    """Resolve run name and checkpoint path."""
    if checkpoint is not None:
        return checkpoint.parent.name, checkpoint
    if run is not None:
        run_dir = RUNS[run]
        return run_dir, Path("checkpoints") / run_dir / "best.pth"
    raise ValueError("Either --run or --checkpoint must be provided.")


def load_model_for_eval(ckpt_path: Path, device: str) -> tuple[torch.nn.Module, dict]:
    """Load checkpoint and verify class order matches V0."""
    if not ckpt_path.is_file():
        raise FileNotFoundError(f"Missing checkpoint: {ckpt_path}")
    state = torch.load(ckpt_path, map_location="cpu", weights_only=True)
    if state.get("classes") != CLASSES:
        raise ValueError(f"Checkpoint classes {state.get('classes')} differ from V0.")
    model = build_model(device)
    model.load_state_dict(state["model"])
    model.eval()
    return model, state


def summarize_timings(samples_ms: list[float]) -> dict[str, float]:
    """Compute latency summary statistics in milliseconds."""
    ordered = sorted(samples_ms)
    p95_idx = min(len(ordered) - 1, int(0.95 * (len(ordered) - 1)))
    mean_ms = statistics.mean(ordered)
    return {
        "mean_ms": round(mean_ms, 3),
        "median_ms": round(statistics.median(ordered), 3),
        "p95_ms": round(ordered[p95_idx], 3),
        "min_ms": round(ordered[0], 3),
        "max_ms": round(ordered[-1], 3),
        "fps": round(1000.0 / mean_ms, 2) if mean_ms > 0 else 0.0,
    }


@torch.inference_mode()
def benchmark_latency(
    model: torch.nn.Module,
    device: str,
    warmup: int,
    runs: int,
) -> dict[str, dict[str, float]]:
    """Measure batch-1 inference latency for forward-only and end-to-end PIL->logits."""
    preprocess = build_eval_transform()
    synthetic_rgb = Image.fromarray(
        np.full((SIZE, SIZE, 3), 127, dtype=np.uint8), mode="RGB"
    )
    dummy_tensor = torch.randn(1, 3, SIZE, SIZE, device=device)

    def sync() -> None:
        if device == "cuda":
            torch.cuda.synchronize()

    for _ in range(warmup):
        _ = model(dummy_tensor)
    sync()

    forward_ms: list[float] = []
    for _ in range(runs):
        sync()
        t0 = time.perf_counter()
        _ = model(dummy_tensor)
        sync()
        forward_ms.append((time.perf_counter() - t0) * 1000.0)

    e2e_ms: list[float] = []
    for _ in range(runs):
        sync()
        t0 = time.perf_counter()
        tensor = preprocess(synthetic_rgb).unsqueeze(0).to(device)
        _ = model(tensor)
        sync()
        e2e_ms.append((time.perf_counter() - t0) * 1000.0)

    return {
        "forward_only": summarize_timings(forward_ms),
        "preprocess_plus_forward": summarize_timings(e2e_ms),
    }


def read_emissions_kwh(run_dir: str) -> float | None:
    """Read total energy_consumed (kWh) from CodeCarbon emissions.csv if present."""
    csv_path = Path("results") / run_dir / "emissions.csv"
    if not csv_path.is_file():
        return None
    total_kwh = 0.0
    found = False
    with csv_path.open("r", newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            raw = row.get("energy_consumed")
            if raw not in (None, ""):
                total_kwh += float(raw)
                found = True
    return round(total_kwh, 6) if found else None


def collect_ood_samples(ood_dir: Path, manifest_path: Path) -> list[tuple[Path, str]]:
    """Load (image_path, true_label) pairs from manifest.csv or class subfolders."""
    if manifest_path.is_file():
        samples: list[tuple[Path, str]] = []
        with manifest_path.open("r", newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                rel = (row.get("relative_path") or "").strip()
                label = (row.get("true_label") or "").strip()
                if rel and label in CLASSES:
                    img_path = ood_dir / rel
                    if img_path.is_file():
                        samples.append((img_path, label))
        return samples

    samples = []
    exts = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic", ".heif"}
    for cls_name in CLASSES:
        cls_dir = ood_dir / cls_name
        if not cls_dir.is_dir():
            continue
        for img_path in sorted(cls_dir.rglob("*")):
            if img_path.is_file() and img_path.suffix.lower() in exts:
                samples.append((img_path, cls_name))
    return samples


@torch.inference_mode()
def evaluate_ood(
    model: torch.nn.Module,
    device: str,
    ood_dir: Path,
    manifest_path: Path,
    out_dir: Path,
) -> dict:
    """Evaluate model on the OOD dataset and write ood_predictions.csv."""
    if not ood_dir.is_dir():
        return {"status": "skipped_missing_dir", "ood_dir": str(ood_dir), "samples": 0}

    samples = collect_ood_samples(ood_dir, manifest_path)
    if not samples:
        return {"status": "pending_dataset", "ood_dir": str(ood_dir), "samples": 0}

    preprocess = build_eval_transform()
    cls_to_idx = {name: i for i, name in enumerate(CLASSES)}
    y_true: list[int] = []
    y_pred: list[int] = []
    pred_rows: list[dict[str, str]] = []

    for img_path, true_label in samples:
        with Image.open(img_path) as img:
            rgb = ImageOps.exif_transpose(img).convert("RGB")
        tensor = preprocess(rgb).unsqueeze(0).to(device)
        logits = model(tensor)
        probs = logits.float().softmax(dim=1).squeeze(0)
        conf, pred_idx = probs.max(dim=0)
        pred_label = CLASSES[int(pred_idx)]
        y_true.append(cls_to_idx[true_label])
        y_pred.append(int(pred_idx))
        pred_rows.append(
            {
                "relative_path": img_path.relative_to(ood_dir).as_posix(),
                "true_label": true_label,
                "pred_label": pred_label,
                "confidence": f"{float(conf):.4f}",
                "correct": str(true_label == pred_label).lower(),
            }
        )

    ids = list(range(len(CLASSES)))
    report = classification_report(
        y_true, y_pred, labels=ids, target_names=CLASSES, output_dict=True, zero_division=0
    )
    cm = confusion_matrix(y_true, y_pred, labels=ids)
    np.savetxt(
        out_dir / "ood_confusion_matrix.csv",
        cm,
        fmt="%d",
        delimiter=",",
        header=",".join(CLASSES),
        comments="",
    )
    with (out_dir / "ood_predictions.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=["relative_path", "true_label", "pred_label", "confidence", "correct"],
        )
        writer.writeheader()
        writer.writerows(pred_rows)

    return {
        "status": "evaluated",
        "ood_dir": str(ood_dir),
        "samples": len(samples),
        "accuracy": round(float(report["accuracy"]), 4),
        "macro_f1": round(float(report["macro avg"]["f1-score"]), 4),
        "weighted_f1": round(float(report["weighted avg"]["f1-score"]), 4),
        "per_class": {
            cls_name: {
                "support": int(report[cls_name]["support"]),
                "precision": round(float(report[cls_name]["precision"]), 4),
                "recall": round(float(report[cls_name]["recall"]), 4),
                "f1": round(float(report[cls_name]["f1-score"]), 4),
            }
            for cls_name in CLASSES
        },
    }


def write_markdown_report(summary: dict, out_path: Path) -> None:
    """Write a concise Markdown summary table for handover."""
    lat_fwd = summary["latency"]["forward_only"]
    lat_e2e = summary["latency"]["preprocess_plus_forward"]
    ood = summary["ood"]
    lines = [
        f"# Benchmark & OOD Report: `{summary['run_name']}`",
        "",
        f"- **Checkpoint:** `{summary['checkpoint_path']}` (epoch {summary['checkpoint_epoch']})",
        f"- **Device:** `{summary['device']}` ({summary['hardware']})",
        f"- **Model size:** {summary['model_size_mib']:.2f} MiB ({summary['total_params']:,} params)",
        f"- **Training energy (CodeCarbon):** {summary['emissions_kwh'] if summary['emissions_kwh'] is not None else 'N/A'} kWh",
        "",
        "## Latency (Batch = 1)",
        "",
        "| Mode | Mean (ms) | Median (ms) | P95 (ms) | FPS |",
        "| --- | ---: | ---: | ---: | ---: |",
        f"| Forward only | {lat_fwd['mean_ms']} | {lat_fwd['median_ms']} | {lat_fwd['p95_ms']} | {lat_fwd['fps']} |",
        f"| Preprocess + Forward | {lat_e2e['mean_ms']} | {lat_e2e['median_ms']} | {lat_e2e['p95_ms']} | {lat_e2e['fps']} |",
        "",
        "## OOD Evaluation",
        "",
        f"- **Status:** `{ood['status']}` (`{ood.get('samples', 0)}` samples)",
    ]
    if ood["status"] == "evaluated":
        lines += [
            f"- **Accuracy:** {ood['accuracy'] * 100:.2f}%",
            f"- **Macro F1:** {ood['macro_f1'] * 100:.2f}%",
        ]
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--run", choices=sorted(RUNS), help="Predefined run name (e.g. v0, v4).")
    group.add_argument("--checkpoint", type=Path, help="Explicit path to a .pth checkpoint.")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--warmup", type=int, default=5)
    parser.add_argument("--runs", type=int, default=30)
    parser.add_argument("--ood-dir", type=Path, default=Path("datasets/ood_vn_test"))
    parser.add_argument("--ood-manifest", type=Path, default=None)
    parser.add_argument("--out-dir", type=Path, default=None)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.warmup < 0 or args.runs < 1:
        raise ValueError("--warmup must be >= 0 and --runs must be >= 1")

    run_name, ckpt_path = resolve_checkpoint(args.run, args.checkpoint)
    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device == "auto" else args.device
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA requested but torch.cuda.is_available() is False.")

    out_dir = args.out_dir or (Path("results/benchmark") / run_name)
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = args.ood_manifest or (args.ood_dir / "manifest.csv")

    model, state = load_model_for_eval(ckpt_path, device)
    total_params = sum(p.numel() for p in model.parameters())
    size_mib = ckpt_path.stat().st_size / (1024 * 1024)
    latency = benchmark_latency(model, device, args.warmup, args.runs)
    emissions_kwh = read_emissions_kwh(run_name)
    ood_result = evaluate_ood(model, device, args.ood_dir, manifest_path, out_dir)

    hw = torch.cuda.get_device_name(0) if device == "cuda" else (platform.processor() or platform.machine())
    summary = {
        "run_name": run_name,
        "checkpoint_path": ckpt_path.as_posix(),
        "checkpoint_epoch": state.get("epoch"),
        "device": device,
        "hardware": hw,
        "model_size_mib": round(size_mib, 3),
        "total_params": total_params,
        "emissions_kwh": emissions_kwh,
        "warmup_runs": args.warmup,
        "timed_runs": args.runs,
        "latency": latency,
        "ood": ood_result,
    }
    (out_dir / "benchmark_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    write_markdown_report(summary, out_dir / "benchmark_summary.md")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
