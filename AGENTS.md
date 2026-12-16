# Hướng dẫn cho agent làm việc với ResNet50

## Khi bắt đầu phiên hoặc sau khi cập nhật mã

1. Đọc [log.md](log.md) từ mục **Bàn giao hiện tại** trước khi sửa mã hoặc chạy lệnh huấn luyện. Nếu người dùng nói “tiếp tục”, đối chiếu yêu cầu với bước tiếp theo trong nhật ký.
2. Kiểm tra `git status --short --branch` và các tệp thực tế trên máy. Giữ nguyên thay đổi của người khác. Nếu nhật ký và trạng thái thực tế khác nhau, xác minh bằng lịch sử chạy và checkpoint trước khi tiếp tục.
3. Với thực nghiệm, đọc [cấu hình ngày 1](configs/day1.md) và [hướng dẫn ngày 2](configs/day2.md). Các thư mục bị Git bỏ qua có thể thiếu trên máy mới. Việc pull mã không tự khởi động huấn luyện.

## Khi làm thực nghiệm

- Dùng cấu hình và cách chia dữ liệu đã khóa. Chỉ chạy một tác vụ huấn luyện trên GPU tại một thời điểm. Kiểm tra thư mục đích trước khi chạy để giữ các checkpoint cũ.
- Phân biệt chạy thử `--sanity`, huấn luyện đầy đủ, đánh giá validation và đánh giá test. Chọn chiến lược bằng macro F1 trên validation, sau đó xét accuracy và từng lớp. Giữ test cho đánh giá cuối.

## Khi bàn giao

- Sau mỗi STEP hoặc thay đổi ảnh hưởng đến lần chạy tiếp theo, cập nhật **Bàn giao hiện tại** trong `log.md`. Ghi ngày, việc đã kiểm chứng, kết quả, đường dẫn, giới hạn và bước tiếp theo. Giữ các mốc trước trong lịch sử. Ghi rõ nếu công việc còn dở hoặc kết quả chỉ có trên máy chạy.
- Sau mỗi STEP thực nghiệm hoàn thành, cập nhật **cùng một Google Docs bằng tiếng Việt**. Đọc địa chỉ trong `configs/report.local.md` trên máy đã cấu hình. Giữ tệp này và liên kết riêng ngoài Git.
- Đọc báo cáo trước khi sửa. Cập nhật ngày, tiến độ và mục STEP tương ứng. Nếu đã có mục đó, bổ sung tại chỗ và giữ các lần chạy trước để so sánh. Ghi kết quả đã kiểm chứng, tệp đầu ra, hạn chế, bước tiếp theo và tập dữ liệu dùng để đánh giá. Đọc lại để xác nhận.
- Nếu thiếu địa chỉ hoặc quyền ghi, vẫn cập nhật `log.md`, ghi rõ phần chưa đồng bộ và báo cho người dùng. Không tự tạo tài liệu thay thế.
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
