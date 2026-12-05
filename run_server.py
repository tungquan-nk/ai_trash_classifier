"""Single-command production/demo launcher for EcoSort AI (FastAPI + static SPA)."""

import os
from pathlib import Path
import sys

import uvicorn

BASE_DIR = Path(__file__).resolve().parent
BACKEND_DIR = BASE_DIR / "backend"
FRONTEND_INDEX = BASE_DIR / "frontend" / "dist" / "index.html"


def _resolve_port() -> int:
    raw = sys.argv[1] if len(sys.argv) > 1 else os.getenv("PORT", "8000")
    try:
        port = int(raw)
    except ValueError as exc:
        raise SystemExit(f"Invalid port value: {raw!r}") from exc
    if not (1 <= port <= 65535):
        raise SystemExit(f"Port must be between 1 and 65535, got {port}.")
    return port


def main() -> None:
    host = os.getenv("HOST", "127.0.0.1").strip() or "127.0.0.1"
    port = _resolve_port()
    display_host = "127.0.0.1" if host in {"0.0.0.0", "::"} else host

    print("=" * 64)
    print(f"EcoSort AI — Single-Origin Server: http://{display_host}:{port}")
    if FRONTEND_INDEX.is_file():
        print("Frontend SPA: serving frontend/dist on the same origin.")
    else:
        print(
            "Frontend dist not found (frontend/dist/index.html). "
            "Run 'cd frontend && npm run build' to enable single-origin UI serving."
        )
    print("API docs: /docs | Health: /health | Predict: POST /api/predict")
    print("=" * 64)

    uvicorn.run(
        "app.main:app",
        app_dir=str(BACKEND_DIR),
        host=host,
        port=port,
        log_level=os.getenv("LOG_LEVEL", "info"),
    )


if __name__ == "__main__":
    main()
