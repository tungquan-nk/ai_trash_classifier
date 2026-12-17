"""Optional V0 extension prototype: ResNet50 + Squeeze-and-Excitation (SE) + AdamW/Cosine (T13).

Designed for independent ablation on the locked V0 split (``datasets/processed/gd_original``).
On CPU-only machines, run ``--sanity`` to verify forward/backward pass and gradient flow;
full training requires a dedicated CUDA GPU.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset
from torchvision import datasets, transforms
from torchvision.models import ResNet50_Weights, resnet50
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
ROOT = Path("datasets/processed/gd_original")
SIZE = 400
MEAN = [0.485, 0.456, 0.406]
STD = [0.229, 0.224, 0.225]


class SEBlock(nn.Module):
    """Channel Squeeze-and-Excitation block applied to layer4 feature maps."""

    def __init__(self, channels: int = 2048, reduction: int = 16) -> None:
        super().__init__()
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.fc = nn.Sequential(
            nn.Linear(channels, channels // reduction, bias=False),
            nn.ReLU(inplace=True),
            nn.Linear(channels // reduction, channels, bias=False),
            nn.Sigmoid(),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        b, c, _, _ = x.shape
        scale = self.fc(self.pool(x).view(b, c)).view(b, c, 1, 1)
        return x * scale


class ResNet50SE(nn.Module):
    """V0 ResNet50 backbone (frozen) + trainable SEBlock on layer4 + V0 classifier head."""

    def __init__(self, pretrained: bool = True) -> None:
        super().__init__()
        weights = ResNet50_Weights.IMAGENET1K_V1 if pretrained else None
        backbone = resnet50(weights=weights)
        for param in backbone.parameters():
            param.requires_grad = False
        self.stem = nn.Sequential(
            backbone.conv1,
            backbone.bn1,
            backbone.relu,
            backbone.maxpool,
            backbone.layer1,
            backbone.layer2,
            backbone.layer3,
            backbone.layer4,
        )
        self.se = SEBlock(channels=2048, reduction=16)
        self.avgpool = backbone.avgpool
        self.fc = nn.Sequential(
            nn.Linear(2048, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, len(CLASSES)),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        feat = self.stem(x)
        feat = self.se(feat)
        pooled = torch.flatten(self.avgpool(feat), 1)
        return self.fc(pooled)


def seed_everything(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def build_transform(train: bool) -> transforms.Compose:
    ops: list = [transforms.Resize((SIZE, SIZE), interpolation=InterpolationMode.BILINEAR)]
    if train:
        ops += [
            transforms.RandomHorizontalFlip(),
            transforms.RandomAffine(
                degrees=72, scale=(0.8, 1.2), interpolation=InterpolationMode.BILINEAR
            ),
        ]
    return transforms.Compose(ops + [transforms.ToTensor(), transforms.Normalize(MEAN, STD)])


def run_sanity(device: str, out_dir: Path) -> dict:
    """Run a 1-epoch synthetic smoke test on CPU/GPU without requiring the full GD split."""
    t0 = time.perf_counter()
    model = ResNet50SE(pretrained=False).to(device)
    model.eval()
    model.se.train()
    model.fc.train()

    x = torch.randn(4, 3, SIZE, SIZE, device=device)
    y = torch.tensor([0, 2, 5, 7], dtype=torch.long, device=device)
    dl = DataLoader(TensorDataset(x, y), batch_size=2, shuffle=False)

    trainable_params = [p for p in model.parameters() if p.requires_grad]
    optimizer = torch.optim.AdamW(trainable_params, lr=1e-3, weight_decay=1e-2)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=20)
    criterion = nn.CrossEntropyLoss()

    losses: list[float] = []
    for bx, by in dl:
        optimizer.zero_grad(set_to_none=True)
        logits = model(bx)
        loss = criterion(logits, by)
        loss.backward()
        optimizer.step()
        losses.append(float(loss.item()))
    scheduler.step()

    result = {
        "mode": "sanity",
        "device": device,
        "trainable_params": sum(p.numel() for p in trainable_params),
        "total_params": sum(p.numel() for p in model.parameters()),
        "mean_loss": round(float(np.mean(losses)), 4),
        "elapsed_sec": round(time.perf_counter() - t0, 2),
        "status": "passed_sanity_cpu_prototype",
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "sanity_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sanity", action="store_true", help="Run 1-epoch synthetic smoke test.")
    parser.add_argument("--epochs", type=int, default=20)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--weight-decay", type=float, default=1e-2)
    parser.add_argument("--out-dir", type=Path, default=Path("results/resnet50_v0_se_prototype"))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    seed_everything(42)
    device = "cuda" if torch.cuda.is_available() else "cpu"

    if args.sanity:
        res = run_sanity(device, args.out_dir)
        print(json.dumps(res, indent=2))
        return 0

    if device != "cuda":
        print(
            "Full training requires a CUDA GPU. Run with --sanity on CPU to verify prototype.",
            file=sys.stderr,
        )
        return 1
    if not (ROOT / "train").is_dir() or not (ROOT / "val").is_dir():
        print(f"Missing dataset split under {ROOT}.", file=sys.stderr)
        return 1

    # Standard full training path for GPU environments
    train_ds = datasets.ImageFolder(ROOT / "train", transform=build_transform(True))
    val_ds = datasets.ImageFolder(ROOT / "val", transform=build_transform(False))
    train_dl = DataLoader(train_ds, batch_size=args.batch_size, shuffle=True, num_workers=2)
    val_dl = DataLoader(val_ds, batch_size=args.batch_size, shuffle=False, num_workers=2)

    model = ResNet50SE(pretrained=True).to(device)
    trainable = [p for p in model.parameters() if p.requires_grad]
    optimizer = torch.optim.AdamW(trainable, lr=args.lr, weight_decay=args.weight_decay)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=args.epochs)
    criterion = nn.CrossEntropyLoss()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    best_acc = 0.0
    for epoch in range(1, args.epochs + 1):
        model.eval()
        model.se.train()
        model.fc.train()
        for bx, by in train_dl:
            optimizer.zero_grad(set_to_none=True)
            loss = criterion(model(bx.to(device)), by.to(device))
            loss.backward()
            optimizer.step()
        scheduler.step()

        model.eval()
        correct, total = 0, 0
        with torch.inference_mode():
            for bx, by in val_dl:
                preds = model(bx.to(device)).argmax(dim=1).cpu()
                correct += int((preds == by).sum().item())
                total += len(by)
        acc = correct / max(total, 1)
        if acc > best_acc:
            best_acc = acc
            torch.save({"model": model.state_dict(), "classes": CLASSES, "epoch": epoch}, args.out_dir / "best.pth")
        print(f"Epoch {epoch}/{args.epochs} - val_acc={acc:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
