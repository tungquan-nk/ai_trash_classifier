"""Opt-in real multipart predictions vs independent local FP32 predictions."""
import os
import sys
from pathlib import Path

import pytest
import torch
from fastapi.testclient import TestClient
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'backend'))
sys.path.insert(0, str(ROOT / 'src'))

from app.core import config
from app.main import app


@pytest.mark.skipif(os.getenv('RUN_REAL_MODEL_TESTS') != '1', reason='Needs local images and weights')
@pytest.mark.parametrize('run', ['v0', 'v4'])
def test_upload_all_classes(monkeypatch, run):
    from day3 import CLASSES, TRANSFORM, checkpoint, load_model
    if run == 'v0':
        monkeypatch.setattr(config, 'MODEL_CHECKPOINT_PATH', checkpoint(run))
    assert config.MODEL_CHECKPOINT_PATH == checkpoint(run)
    device = config.resolve_model_device(torch.cuda.is_available())
    reference = load_model(run, device)
    with TestClient(app) as client:
        assert client.get('/health').status_code == 200
        assert client.post('/api/predict', files={'file': ('empty.jpg', b'', 'image/jpeg')}).status_code == 400
        assert client.post('/api/predict', files={'file': ('bad.jpg', b'not-an-image', 'image/jpeg')}).status_code == 400
        for label in CLASSES:
            folder = ROOT / 'datasets/processed/gd_original/val' / label
            path = sorted(folder.glob('*.jpg'))[0]
            with Image.open(path) as im, torch.inference_mode():
                tensor = TRANSFORM(im.convert('RGB')).unsqueeze(0).to(device)
                scores, indices = reference(tensor).softmax(1)[0].topk(3)
            r = client.post('/api/predict', files={'file': (path.name, path.read_bytes(), 'image/jpeg')})
            assert r.status_code == 200
            rows = r.json()['predictions']
            assert [p['label'] for p in rows] == [CLASSES[i] for i in indices.tolist()]
            assert [p['confidence'] for p in rows] == pytest.approx(scores.tolist(), abs=1e-6)
