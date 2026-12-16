"""Generate Grad-CAM visualizations for ResNet50 checkpoints (T11).

Reusable across V0 (baseline) and V1-V4 checkpoints. Supports either:
- a folder of images (class subfolders or flat), or
- a CSV manifest (such as ``datasets/ood_vn_test/manifest.csv`` or
  ``results/resnet50_baseline/val_mistakes.csv``).
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch
from PIL import Image, ImageOps
from torch import nn
from torchvision import transforms
from torchvision.models import resnet50
from torchvision.transforms import InterpolationMode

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
SIZE = 400
MEAN = [0.485, 0.456, 0.406]
STD = [0.229, 0.224, 0.225]
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic", ".heif"}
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
    """Build ResNet50 classifier head matching V0..V4 without downloading weights."""
    model = resnet50(weights=None)
    model.fc = nn.Sequential(
        nn.Linear(model.fc.in_features, 128),
        nn.ReLU(),
        nn.Dropout(0.2),
        nn.Linear(128, len(CLASSES)),
    )
    return model.to(device)


class GradCAM:
    """Minimal Grad-CAM extractor for a target convolutional layer."""

    def __init__(self, model: nn.Module, target_layer: nn.Module) -> None:
        self.model = model
        self.activations: torch.Tensor | None = None
        self.gradients: torch.Tensor | None = None
        self._fwd_handle = target_layer.register_forward_hook(self._save_activation)
        self._bwd_handle = target_layer.register_full_backward_hook(self._save_gradient)

    def _save_activation(self, _module: nn.Module, _inp: tuple, out: torch.Tensor) -> None:
        self.activations = out.detach()

    def _save_gradient(
        self, _module: nn.Module, _grad_in: tuple, grad_out: tuple[torch.Tensor, ...]
    ) -> None:
        self.gradients = grad_out[0].detach()

    def remove(self) -> None:
        self._fwd_handle.remove()
        self._bwd_handle.remove()

    def generate(self, input_tensor: torch.Tensor, class_idx: int | None = None) -> tuple[np.ndarray, int, float]:
        """Compute normalized [0, 1] Grad-CAM heatmap, predicted class index, and confidence."""
        self.model.zero_grad(set_to_none=True)
        logits = self.model(input_tensor)
        probs = logits.softmax(dim=1).squeeze(0)
        pred_idx = int(probs.argmax().item())
        conf = float(probs[pred_idx].item())
        target_idx = pred_idx if class_idx is None else class_idx

        score = logits[0, target_idx]
        score.backward()

        assert self.activations is not None and self.gradients is not None
        weights = self.gradients.mean(dim=(2, 3), keepdim=True)
        cam = (weights * self.activations).sum(dim=1, keepdim=True)
        cam = torch.relu(cam).squeeze().cpu().numpy()
        cam_min, cam_max = float(cam.min()), float(cam.max())
        if cam_max > cam_min:
            cam = (cam - cam_min) / (cam_max - cam_min)
        else:
            cam = np.zeros_like(cam)
        return cam, pred_idx, conf


def collect_images(
    image_dir: Path | None,
    manifest: Path | None,
    root_dir: Path | None,
) -> list[tuple[Path, str]]:
    """Collect (image_path, true_label_or_unknown) pairs."""
    items: list[tuple[Path, str]] = []
    if manifest is not None:
        if not manifest.is_file():
            raise FileNotFoundError(f"Manifest not found: {manifest}")
        base = root_dir or manifest.parent
        with manifest.open("r", newline="", encoding="utf-8") as stream:
            for row in csv.DictReader(stream):
                rel = (row.get("relative_path") or row.get("path") or "").strip()
                label = (row.get("true_label") or row.get("true") or "unknown").strip()
                if not rel:
                    continue
                img_path = base / rel
                if img_path.is_file():
                    items.append((img_path, label))
        return items

    if image_dir is None or not image_dir.is_dir():
        raise FileNotFoundError(f"Image directory not found: {image_dir}")
    for path in sorted(image_dir.rglob("*")):
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS:
            parent_name = path.parent.name
            label = parent_name if parent_name in CLASSES else "unknown"
            items.append((path, label))
    return items


def save_gradcam_figure(
    rgb: Image.Image,
    cam: np.ndarray,
    true_label: str,
    pred_label: str,
    conf: float,
    out_path: Path,
) -> None:
    """Save 3-panel Original / Heatmap / Overlay figure."""
    resized = rgb.resize((SIZE, SIZE), Image.Resampling.BILINEAR)
    img_np = np.asarray(resized, dtype=np.float32) / 255.0

    cam_img = Image.fromarray((cam * 255).astype(np.uint8)).resize(
        (SIZE, SIZE), Image.Resampling.BILINEAR
    )
    cam_norm = np.asarray(cam_img, dtype=np.float32) / 255.0
    heatmap_rgba = plt.get_cmap("jet")(cam_norm)
    heatmap_rgb = heatmap_rgba[:, :, :3]
    overlay = np.clip(0.55 * img_np + 0.45 * heatmap_rgb, 0.0, 1.0)

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    axes[0].imshow(img_np)
    axes[0].set_title(f"Original (true: {true_label})")
    axes[1].imshow(cam_norm, cmap="jet")
    axes[1].set_title("Grad-CAM (layer4)")
    axes[2].imshow(overlay)
    axes[2].set_title(f"Pred: {pred_label} ({conf * 100:.1f}%)")
    for ax in axes:
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(out_path, dpi=140)
    plt.close(fig)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--run", choices=sorted(RUNS), help="Predefined run name (e.g. v0, v4).")
    src_group.add_argument("--checkpoint", type=Path, help="Explicit .pth checkpoint path.")
    data_group = parser.add_mutually_exclusive_group(required=True)
    data_group.add_argument("--manifest", type=Path, help="CSV manifest (OOD or val_mistakes.csv).")
    data_group.add_argument("--image-dir", type=Path, help="Directory of images.")
    parser.add_argument("--root-dir", type=Path, default=None, help="Base dir for relative paths in --manifest.")
    parser.add_argument("--limit", type=int, default=15, help="Max number of images to render.")
    parser.add_argument("--only-mistakes", action="store_true", help="Keep only misclassified samples.")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--out-dir", type=Path, default=None)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.checkpoint is not None:
        run_name, ckpt_path = args.checkpoint.parent.name, args.checkpoint
    else:
        run_name = RUNS[args.run]
        ckpt_path = Path("checkpoints") / run_name / "best.pth"

    if not ckpt_path.is_file():
        raise FileNotFoundError(f"Missing checkpoint: {ckpt_path}")

    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device == "auto" else args.device
    state = torch.load(ckpt_path, map_location="cpu", weights_only=True)
    if state.get("classes") != CLASSES:
        raise ValueError("Checkpoint class order differs from V0.")

    model = build_model(device)
    model.load_state_dict(state["model"])
    model.eval()

    out_dir = args.out_dir or (Path("results/gradcam") / run_name)
    out_dir.mkdir(parents=True, exist_ok=True)

    items = collect_images(args.image_dir, args.manifest, args.root_dir)
    if not items:
        raise RuntimeError("No images found to visualize.")

    preprocess = build_eval_transform()
    cam_extractor = GradCAM(model, model.layer4[-1])
    rows: list[dict[str, str]] = []
    rendered = 0

    try:
        for img_path, true_label in items:
            if rendered >= args.limit:
                break
            with Image.open(img_path) as img:
                rgb = ImageOps.exif_transpose(img).convert("RGB")
            tensor = preprocess(rgb).unsqueeze(0).to(device)
            cam, pred_idx, conf = cam_extractor.generate(tensor)
            pred_label = CLASSES[pred_idx]
            is_mistake = true_label != "unknown" and pred_label != true_label
            if args.only_mistakes and not is_mistake:
                continue

            rendered += 1
            fig_name = f"{rendered:02d}_{true_label}_as_{pred_label}_{img_path.stem}.png"
            save_gradcam_figure(rgb, cam, true_label, pred_label, conf, out_dir / fig_name)
            rows.append(
                {
                    "index": str(rendered),
                    "file": img_path.name,
                    "true_label": true_label,
                    "pred_label": pred_label,
                    "confidence": f"{conf:.4f}",
                    "is_mistake": str(is_mistake).lower(),
                    "figure": fig_name,
                }
            )
    finally:
        cam_extractor.remove()

    with (out_dir / "gradcam_summary.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=["index", "file", "true_label", "pred_label", "confidence", "is_mistake", "figure"],
        )
        writer.writeheader()
        writer.writerows(rows)

    notes = [
        f"# Grad-CAM Summary: `{run_name}`",
        "",
        f"- **Checkpoint:** `{ckpt_path.as_posix()}` (epoch {state.get('epoch')})",
        f"- **Rendered samples:** {rendered}",
        "- **Lưu ý diễn giải:** Grad-CAM chỉ phản ánh vùng không gian có gradient lớn đối với lớp dự đoán ở `layer4`, không phải bằng chứng tuyệt đối rằng mô hình hiểu đúng bản chất vật thể.",
        "",
        "## Lệnh tái sử dụng cho model mới (ví dụ V4)",
        "```powershell",
        ".venv\\Scripts\\python.exe scripts\\visualize_gradcam.py --run v4 --manifest datasets\\ood_vn_test\\manifest.csv --limit 15 --only-mistakes",
        "```",
    ]
    (out_dir / "gradcam_notes.md").write_text("\n".join(notes) + "\n", encoding="utf-8")
    print(f"Rendered {rendered} Grad-CAM figures to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
