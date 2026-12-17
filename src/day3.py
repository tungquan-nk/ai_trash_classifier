"""Shared, locked inference for evaluation, explanations and the local demo."""
import csv
import hashlib
import json
from pathlib import Path

import torch
from PIL import Image

import train_resnet50_baseline as base
from day1 import PROJECT, RUNS

OUT = PROJECT / 'results/day3'
CLASSES = base.CLASSES
WINNER = json.loads((PROJECT / 'results/day2_selection.json').read_text())['winner']
with (PROJECT / 'results/day2_comparison.csv').open() as f:
    CANDIDATES = {r['run']: r for r in csv.DictReader(f)}
if (WINNER['run'] != 'v4' or WINNER['epoch'] != 17 or
        WINNER['sha256'] != CANDIDATES['v4']['sha256'] or
        WINNER['checkpoint'] != CANDIDATES['v4']['checkpoint']):
    raise ValueError('Day 2 winner mismatch')

TRANSFORM = base.transform(False)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checkpoint(run):
    path = PROJECT / 'checkpoints' / RUNS[run] / 'best.pth'
    if (path != PROJECT / CANDIDATES[run]['checkpoint'] or
            digest(path) != CANDIDATES[run]['sha256']):
        raise ValueError(f'{run}: invalid checkpoint or Git LFS pointer. Check git lfs pull.')
    return path


def load_model(run, device):
    state = torch.load(checkpoint(run), map_location='cpu', weights_only=True)
    if state['classes'] != CLASSES or state['epoch'] != int(CANDIDATES[run]['epoch']):
        raise ValueError(f'{run}: invalid classes or epoch')
    model = base.build_model(False, 'cpu')
    model.load_state_dict(state['model'])
    return model.eval().to(device)


def logits(model, x):
    with torch.autocast('cuda', enabled=x.is_cuda):
        scores = model(x)
    return scores.float()


def read_image(source):
    with Image.open(source) as im:
        if im.format not in ('JPEG', 'PNG', 'WEBP') or im.width * im.height > 24000000:
            raise ValueError('Cần ảnh JPG, PNG hoặc WebP tối đa 24 megapixel.')
        return im.convert('RGB')


@torch.inference_mode()
def predict(model, image):
    x = TRANSFORM(image).unsqueeze(0).to(next(model.parameters()).device)
    probs = logits(model, x).softmax(1)[0].tolist()
    return sorted(zip(CLASSES, probs), key=lambda item: -item[1])


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n')


def save_rows(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
