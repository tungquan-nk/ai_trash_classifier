# EcoSort AI — Nhật Ký Tiến Độ & Handoff Context (`WORKLOG.md`)

> **Quy tắc bắt buộc cho mọi Agent / Conversation:**
> 1. **Đầu phiên:** Đọc file này cùng `docs/SPEC.md` và `docs/PLAN.md` để nắm trạng thái thực tế của code trước khi làm việc.
> 2. **Cuối phiên:** Ghi nối tiếp (append-only) một mục mới ở cuối file, **tối đa 10–15 dòng** gồm: *Branch/Commit, API & Files đã tạo/sửa, Điểm lệch Spec (nếu có), Kết quả test/build, Lưu ý cho mục tiếp theo*. Không chép dài dòng.

---

## Mục 0: Khởi tạo Spec, Thiết kế IFML & Kế hoạch (2026-12-05)
- **Branch hiện tại:** `model_ai` (tài liệu `docs/` vừa tạo trên workspace; mã nguồn FastAPI gốc nằm trên branch `backend`).
- **Tài liệu đã chốt trong `docs/`:**
  - `docs/SPEC.md`: V1 scope (React + Vite + Tailwind + `shadcn/ui` + `Montserrat` | FastAPI + SQLite + JWT). Bỏ Eco Points, CO₂, Waste Delivery, ví điểm; Khách chỉ cache 1 phiên gần nhất (không sync khi login); cho phép nhập số lượng/kg.
  - `docs/UI_DESIGN_IFML.md`: Sơ đồ IFML, Quy chuẩn giao diện (`#00C471`, mật độ `< 50%` ở Trang chủ, Top-3 fallback khi `confidence < 0.70`), Storyboard Desktop & Mobile.
  - `docs/PLAN.md` & `docs/CONVERSATION_PROMPTS.md`: Lộ trình 6 Mục + prompt chạy từng conversation.
- **Trạng thái Backend trên branch `backend`:** Đã có `GET /health` và `POST /api/predict` (`backend/API_CONTRACT.md`); **chưa có** Auth (`/api/auth/*`), Database/History (`/api/history/*`), và CORS.
- **Next step (Mục 1):** Tách nhánh mới từ branch `backend` (ví dụ `feat/fullstack-v1`), giữ nguyên `/api/predict`, và xây dựng Auth + SQLite + History API bằng TDD.

---

## Mục 1: Backend Foundation — Auth, SQLite & History API (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` tách từ `backend` (`c7fa070`, chưa commit; giữ nguyên `docs/`).
- **API đã thêm (giữ nguyên 100% `GET /health`, `POST /api/predict`):**
  - Auth JWT (`bcrypt` + `PyJWT` HS256): `POST /api/auth/register` (`201`/`409`), `POST /api/auth/login` (`200`/`401`), `GET /api/auth/me` (`200`/`401`).
  - History & Summary (Bearer JWT, phạm vi theo `user_id`): `POST /api/history` (`201`), `GET /api/history` (`period=week|month|year|all`, `waste_type`, `search` Unicode, `page`/`page_size`), `GET /api/history/summary` (`total_estimated_value`, `recyclable_rate`, `scrap_basket` loại trừ `trash`, `daily_series` hỗ trợ `tz_offset_minutes`), `DELETE /api/history/{id}` (`204`/`403`/`404`).
- **Files đã tạo/sửa:** Cập nhật `backend/API_CONTRACT.md`, `backend/requirements.txt`, `.gitignore`, `backend/app/core/config.py`, `backend/app/main.py`, `backend/tests/conftest.py`; tạo `database.py`, `pricing.py`, `security.py`, `time_utils.py`, `models/{user,history}.py`, `schemas/{auth,history}.py`, `services/{auth_service,history_service}.py`, `api/deps.py`, `api/routes/{auth,history}.py`, và 4 bộ test mới (`test_pricing.py`, `test_db_config.py`, `test_auth.py`, `test_history.py`).
- **Điểm lệch Spec / Quyết định kỹ thuật:** Dùng `bcrypt` trực tiếp thay `passlib[bcrypt]` (tương thích Python 3.13); `POST /api/history` luôn tính `estimated_value` phía server từ bảng đơn giá chuẩn (`0 < quantity <= 1,000,000`, `unit in ['item', 'kg']`); SQLite bật `PRAGMA foreign_keys=ON`, `busy_timeout=5000`, `WAL`; trả `403` khi xóa bản ghi của user khác và `404` khi không tồn tại.
- **Kết quả kiểm thử:** `pytest backend/tests -v` → **131 passed, 1 skipped** (`test_real_model.py`, mặc định skip khi không có `RUN_REAL_MODEL_TESTS=1`; `backend/ecosort.db` không bị tạo khi chạy test); đã smoke-test live `uvicorn` với ResNet-18 thật (`/health`, `/api/predict`, `/api/auth/*`, `/api/history/*`).
- **Lưu ý cho Mục 2:** Backend chạy bằng `.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000` (chú ý `--app-dir backend`, không phải `backend.app.main:app`); CORS mặc định mở cho `http://localhost:5173,http://127.0.0.1:5173`; Vite proxy `/api` và `/health` phải giữ nguyên multipart boundary.
