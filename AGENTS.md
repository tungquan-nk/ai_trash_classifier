# Project Rules: AI Trash Classifier (EcoSort AI)

## Environment & Python (.venv)
- Use `.venv\Scripts\python.exe` on Windows.
- **Never** run `pip install -r requirements.txt` from the repo root on Windows (it contains Linux-only system packages).
- **Never** overwrite the existing CUDA PyTorch installation (`torch+cu126` / `torchvision+cu126`) in `.venv` with CPU-only wheels when installing backend packages.
- Run the FastAPI backend from the repo root with:
  `.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000` (do not use `backend.app.main:app`).
- Run backend tests with: `.venv\Scripts\python.exe -m pytest backend/tests`.

## Windows PowerShell & Git
- `rg` (ripgrep) is not installed in this environment; use PowerShell `Select-String` for text search.
- When a folder name matches a Git branch name (`frontend`, `backend`), always use `--` before the path (`git log -- frontend/`, `git diff backend -- <path>`).
- If a Git write/network command (`checkout`, `add`, `commit`, `fetch`, `push`) fails with `Permission denied` on `.git/*.lock` or `.git/FETCH_HEAD` in the sandbox, retry that single Git command with `BypassSandbox: true`.

## API & Workflow Discipline
- Never fabricate or fall back to mock/preset AI predictions when `POST /api/predict` fails; surface HTTP `400`, `413`, `422`, and `5xx` errors explicitly per `backend/API_CONTRACT.md`.
- Always send images to `POST /api/predict` as `multipart/form-data` (`FormData` field `file`) without manually setting the `Content-Type` header.
- At the start of any work session, read `docs/WORKLOG.md`; at the end, append a concise progress entry (max 10–15 lines).
