# EcoSort AI — Hướng dẫn phát triển Backend (FastAPI)

Tài liệu này hướng dẫn cấu trúc, cách chạy, kiểm thử và mở rộng phần Backend của **EcoSort AI** trên nhánh `feat/fullstack-v1`.

---

## 1. Cấu trúc thư mục `backend/`

```text
backend/
├── API_CONTRACT.md          # Đặc tả contract HTTP (status, schema, error format)
├── DEVELOPMENT.md           # Tài liệu hướng dẫn phát triển (file này)
├── requirements.txt         # Thư viện Python cho backend
├── app/
│   ├── main.py              # Khởi tạo FastAPI, lifespan (load model + init_db), CORS, static SPA
│   ├── core/
│   │   ├── config.py        # Đọc biến môi trường (MODEL_ARCH, DB, JWT, CORS, upload limit)
│   │   ├── database.py      # SQLAlchemy engine, SessionLocal, init_db(), PRAGMA SQLite
│   │   ├── middleware.py    # SecurityHeadersMiddleware, giới hạn kích thước request
│   │   ├── pricing.py       # Bảng đơn giá chuẩn & hàm tính estimated_value phía server
│   │   ├── security.py      # Hash/verify mật khẩu (bcrypt) & tạo/giải mã JWT (PyJWT HS256)
│   │   └── time_utils.py    # Xử lý mốc thời gian & múi giờ (tz_offset_minutes)
│   ├── models/              # SQLAlchemy ORM models (User, History)
│   ├── schemas/             # Pydantic v2 request/response schemas
│   ├── services/            # Business logic (classifier.py, auth_service.py, history_service.py)
│   └── api/
│       ├── deps.py          # Dependency injection (get_db, get_current_user)
│       └── routes/          # FastAPI routers (predictions.py, auth.py, history.py)
└── tests/                   # Bộ test pytest (unit + integration + real model opt-in)
```

---

## 2. Môi trường & Chạy server cục bộ (Windows)

- Luôn dùng Python trong `.venv`: `.venv\Scripts\python.exe`.
- **Không** chạy `pip install -r requirements.txt` ở thư mục gốc repo trên Windows (chứa package Linux-only) và **không** ghi đè `torch+cu126` / `torchvision+cu126` bằng bản CPU.
- Chạy Backend từ thư mục gốc repo:

```powershell
.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000 --reload
```

- Hoặc chạy chế độ 1-lệnh (kèm serve `frontend/dist` nếu đã build):

```powershell
.venv\Scripts\python.exe run_server.py
```

- Tài liệu Swagger UI: `http://127.0.0.1:8000/docs` | Health check: `GET /health`.

---

## 3. Biến môi trường cấu hình (`app/core/config.py`)

| Biến môi trường | Mặc định | Ghi chú |
| :--- | :--- | :--- |
| `MODEL_ARCH` | `resnet50_baseline` | Hỗ trợ `resnet50_baseline`, `resnet50`, `resnet18` |
| `MODEL_CHECKPOINT_PATH` | `checkpoints/resnet50_baseline/best.pth` | Đường dẫn tương đối từ root hoặc tuyệt đối |
| `MODEL_CLASSES_PATH` | `results/resnet50_baseline/classes.json` | Danh sách nhãn JSON khớp thứ tự output model |
| `MODEL_DEVICE` | `auto` | `auto`, `cpu`, `cuda` |
| `MODEL_TOP_K` | `3` | Số lượng nhãn Top-K trả về |
| `DATABASE_URL` | `sqlite:///.../backend/ecosort.db` | Có thể trỏ sang SQLite khác hoặc DB URL khác |
| `JWT_SECRET_KEY` | dev secret | **Bắt buộc** đặt chuỗi mạnh `>= 32` ký tự khi deploy |
| `JWT_EXPIRE_MINUTES` | `1440` | Thời hạn token (phút) |
| `CORS_ALLOW_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Danh sách origin phân tách bằng dấu phẩy |

---

## 4. Quy trình mở rộng tính năng mới

1. **Cập nhật Contract trước (`backend/API_CONTRACT.md`):** Chốt endpoint, HTTP status (`200/201/204/400/401/403/404/422`), và payload JSON.
2. **Model & Schema:**
   - Thêm/sửa bảng ORM trong `app/models/` và import trong `app/models/__init__.py` để `init_db()` tự tạo bảng.
   - Định nghĩa Pydantic schema trong `app/schemas/`.
3. **Service & Route:**
   - Tách logic nghiệp vụ vào `app/services/` (route chỉ validate input, gọi service, map lỗi sang `HTTPException`).
   - Với endpoint cần đăng nhập, inject `current_user: User = Depends(get_current_user)` từ `app/api/deps.py`.
   - Đăng ký router mới trong `app/main.py` (`api.include_router(...)`).
4. **Viết test & Kiểm thử:**
   - Thêm test tương ứng trong `backend/tests/` (dùng `conftest.py` để cô lập DB tạm, không làm bẩn `backend/ecosort.db`).
   - Chạy toàn bộ test:

```powershell
.venv\Scripts\python.exe -m pytest backend/tests -v
```

- Nếu muốn chạy cả test kiểm tra checkpoint thật (cần có `datasets/split_v2/test`):

```powershell
$env:RUN_REAL_MODEL_TESTS="1"; .venv\Scripts\python.exe -m pytest backend/tests/test_real_model.py -v
```
