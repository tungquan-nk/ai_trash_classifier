"""Shared test doubles and fixtures for API and inference tests."""

from pathlib import Path
import sys

import pytest
from sqlalchemy.orm import sessionmaker
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture(autouse=True)
def isolate_default_database(monkeypatch, tmp_path: Path):
    """Redirect default SQLAlchemy engine to a temp SQLite file during tests.

    Prevents tests that enter FastAPI lifespan without overriding get_db
    (such as test_model_lifecycle.py) from creating backend/ecosort.db on disk.
    """
    from app.core import database as db_module

    test_db = tmp_path / "default_isolated.db"
    isolated_engine = db_module.create_db_engine(f"sqlite:///{test_db.as_posix()}")
    isolated_session = sessionmaker(autocommit=False, autoflush=False, bind=isolated_engine)
    monkeypatch.setattr(db_module, "engine", isolated_engine)
    monkeypatch.setattr(db_module, "SessionLocal", isolated_session)
    try:
        yield
    finally:
        isolated_engine.dispose()


class FixedLogitsModel(torch.nn.Module):
    """Return deterministic logits and optionally retain inference observations."""

    def __init__(self, logits: list[float] | None = None) -> None:
        super().__init__()
        self.logits = logits if logits is not None else [0.0, 2.0, 1.0]
        self.seen_shape: tuple[int, ...] | None = None
        self.seen_device: torch.device | None = None
        self.inference_mode: bool | None = None
        self.seen_input: torch.Tensor | None = None

    def forward(self, image_tensor: torch.Tensor) -> torch.Tensor:
        self.seen_shape = tuple(image_tensor.shape)
        self.seen_device = image_tensor.device
        self.inference_mode = torch.is_inference_mode_enabled()
        self.seen_input = image_tensor.detach().clone()
        return torch.tensor(
            [self.logits], dtype=torch.float32, device=image_tensor.device
        ).expand(image_tensor.shape[0], -1)
