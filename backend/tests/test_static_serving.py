"""Tests for single-origin frontend static serving and security headers."""

from pathlib import Path
import sys

from fastapi import FastAPI
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import app as main_app, mount_frontend_static


def _build_temp_dist(tmp_path: Path) -> Path:
    dist_dir = tmp_path / "dist"
    assets_dir = dist_dir / "assets"
    assets_dir.mkdir(parents=True)
    (dist_dir / "index.html").write_text("<!doctype html><html><body>EcoSort SPA</body></html>", encoding="utf-8")
    (dist_dir / "favicon.svg").write_text("<svg>icon</svg>", encoding="utf-8")
    (assets_dir / "app.js").write_text("console.log('ok');", encoding="utf-8")
    (tmp_path / "secret.txt").write_text("TOP_SECRET", encoding="utf-8")
    return dist_dir


def test_mount_frontend_static_returns_false_when_dist_missing(tmp_path: Path) -> None:
    test_app = FastAPI()
    assert mount_frontend_static(test_app, tmp_path / "missing-dist") is False


def test_mount_frontend_static_serves_spa_assets_and_protects_api_404(tmp_path: Path) -> None:
    dist_dir = _build_temp_dist(tmp_path)
    test_app = FastAPI()

    @test_app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    assert mount_frontend_static(test_app, dist_dir) is True
    client = TestClient(test_app)

    for spa_route in ("/", "/management", "/account", "/unknown-client-route"):
        res = client.get(spa_route)
        assert res.status_code == 200
        assert "EcoSort SPA" in res.text

    asset_res = client.get("/assets/app.js")
    assert asset_res.status_code == 200
    assert "console.log('ok');" in asset_res.text

    favicon_res = client.get("/favicon.svg")
    assert favicon_res.status_code == 200
    assert "<svg>icon</svg>" in favicon_res.text

    api_404 = client.get("/api/does-not-exist")
    assert api_404.status_code == 404
    assert api_404.json() == {"detail": "Not Found"}

    # Path traversal must never expose files outside dist_dir
    for traversal in ("/../secret.txt", "/%2e%2e/secret.txt", "/assets/../secret.txt"):
        trav_res = client.get(traversal)
        assert "TOP_SECRET" not in trav_res.text


def test_main_app_sets_security_headers_and_preserves_health() -> None:
    client = TestClient(main_app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}
    assert res.headers.get("x-content-type-options") == "nosniff"
    assert res.headers.get("x-frame-options") == "DENY"
    assert res.headers.get("referrer-policy") == "strict-origin-when-cross-origin"
    assert res.headers.get("permissions-policy") == "camera=(self), microphone=(), geolocation=()"

    api_404 = client.get("/api/nonexistent-route")
    assert api_404.status_code == 404
    assert api_404.json() == {"detail": "Not Found"}
