# Spec: EcoSort AI — Web App Phân Loại & Quản Lý Rác (V1)

## 1. Objective
Xây dựng web app **EcoSort AI** hoàn chỉnh (Frontend + Backend + AI Model) giúp **cá nhân / hộ gia đình** phân loại rác bằng camera trực tiếp hoặc tải ảnh lên, biết ngay loại rác có thể tái chế/bán ve chai hay không, ước tính số tiền tiết kiệm theo **số lượng hoặc khối lượng thực tế**, và quản lý lịch sử phân loại trên cả **Desktop** lẫn **Mobile**.

### User Stories & Acceptance Criteria (V1)
- **Khách (Guest):** Có thể chụp live hoặc tải ảnh để AI phân loại ngay; hiển thị kết quả kèm câu gợi ý mức tiết kiệm ví dụ cố định (không cần nhập số lượng/kg) và nút đăng nhập; lưu tạm kết quả vừa quét trong `sessionStorage` (chỉ tồn tại trong phiên tab hiện tại, mất khi đóng tab). Khi đăng nhập vào Tài khoản, phiên Khách **không** tự đồng bộ lên Tài khoản.
- **Tài khoản (Authenticated User):** Có thể đăng ký, đăng nhập, đăng xuất; lưu phiên phân loại kèm **số lượng/khối lượng** vào Database; xem lịch sử phân loại và tổng tiền tiết kiệm theo **Tuần / Tháng / Năm / Tất cả**.
- **Hệ thống AI (`POST /api/predict`):** Phân loại 6 lớp (`cardboard`, `glass`, `metal`, `paper`, `plastic`, `trash`). Khi `confidence < 0.70`, UI hiển thị Top 2–3 gợi ý để người dùng xác nhận lại nhãn đúng trước khi lưu. Không bao giờ giả lập kết quả khi API lỗi.

---

## 2. Tech Stack
- **Frontend:** React 18+ + TypeScript + Vite + Tailwind CSS + **shadcn/ui** + Lucide Icons + Font mặc định **Montserrat**.
- **Backend:** FastAPI (Python 3.13, từ branch `backend`) + PyTorch ResNet-50 (`checkpoints/resnet50_v2_best.pth`, `artifacts/resnet50_v2_classes.json`) + SQLite + SQLAlchemy (hoặc SQLModel) + JWT Auth (`PyJWT` / `bcrypt`).
- **Integration:** Vite dev proxy (`/api` → `http://127.0.0.1:8000`) khi dev; FastAPI serve static `frontend/dist` (hoặc reverse proxy cùng origin) khi chạy production/demo.

---

## 3. Commands
*(Chi tiết sẽ được cập nhật chính xác sau khi khởi tạo `frontend/` ở Mục 2)*
- **Backend Dev:** `.venv\Scripts\python.exe -m uvicorn backend.app.main:app --reload --port 8000`
- **Backend Test:** `.venv\Scripts\python.exe -m pytest backend/tests`
- **Frontend Dev:** `cd frontend && npm run dev`
- **Frontend Build:** `cd frontend && npm run build`
- **Frontend Lint:** `cd frontend && npm run lint`

---

## 4. Project Structure
```text
ai-trash-classifier/
├── backend/
│   ├── API_CONTRACT.md          # Hợp đồng API gốc (/health, /api/predict) + mở rộng Auth & History
│   ├── app/
│   │   ├── api/routes/          # predictions.py, auth.py, history.py
│   │   ├── core/                # config.py, middleware.py, security.py, database.py
│   │   ├── models/              # User, ClassificationHistory (ORM)
│   │   ├── schemas/             # prediction.py, auth.py, history.py
│   │   └── services/            # classifier.py, auth_service.py, history_service.py
│   └── tests/                   # pytest unit & integration tests
├── frontend/                    # React + Vite + Tailwind + shadcn/ui (thay thế prototype HTML cũ)
│   ├── src/
│   │   ├── components/ui/       # shadcn/ui components
│   │   ├── components/layout/   # Navbar (Desktop) + BottomDock (Mobile)
│   │   ├── features/scanner/    # Upload, Live Camera, Result Sheet, Quantity/Weight Form
│   │   ├── features/management/ # Filters, Savings Chart, Scrap Basket, History Table
│   │   ├── features/account/    # Login, Register, Profile
│   │   └── lib/                 # api.ts, wasteCatalog.ts, guestCache.ts
└── docs/
    ├── Ch10-ThietKeGiaoDien.pptx
    ├── SPEC.md
    ├── UI_DESIGN_IFML.md
    ├── PLAN.md
    └── CONVERSATION_PROMPTS.md
```

---

## 5. Code Style & Conventions
- **Backend:** Tuân thủ FastAPI + Pydantic v2; mọi lỗi trả JSON `{"detail": "..."}` nhất quán với `backend/API_CONTRACT.md`. Không tự ý thay đổi contract của `POST /api/predict`.
- **Frontend:** TypeScript strict, functional components, tách logic gọi API vào `src/lib/api.ts`, dùng CSS variables / Tailwind tokens của `shadcn/ui` với primary `#00C471` và font `Montserrat`.

---

## 6. Testing Strategy
- **Backend:** `pytest` cho mọi endpoint (`/health`, `/api/predict`, `/api/auth/*`, `/api/history/*`), test cả happy path và error cases (400, 401, 413, 422, 5xx).
- **Frontend:** Build check (`npm run build` + `tsc --noEmit`) + kiểm thử runtime trên trình duyệt bằng Chrome DevTools MCP (`browser-testing-with-devtools`) cho cả Desktop (1280px) và Mobile (390px).

---

## 7. Boundaries
- **Always do:**
  - Review `backend/API_CONTRACT.md` và mã nguồn `backend/` trước khi nối bất kỳ màn hình Frontend nào.
  - Xử lý lỗi API tường minh (400, 401, 413, 422, 5xx); không dùng dữ liệu giả/fallback khi `/api/predict` thất bại.
  - Chạy test Backend và build Frontend sau mỗi vertical slice.
- **Ask first:**
  - Thay đổi schema database khi đã có dữ liệu.
  - Thay đổi contract hiện có của `POST /api/predict`.
  - Thêm thư viện nặng ngoài `shadcn/ui`, `lucide-react`, `recharts` (nếu dùng chart).
- **Never do:**
  - Tự động đồng bộ cache của Khách lên Tài khoản khi đăng nhập.
  - Đưa lại các tính năng đã loại bỏ (Eco Points, CO₂ saved, Waste Delivery, ví điểm).
  - Commit secrets/JWT secret key thật vào Git.

---

## 8. Success Criteria (V1)
1. Người dùng mới (Khách) quét/tải ảnh rác nhận kết quả từ ResNet-50 thật trong `< 2s` (local), chỉ giữ tạm trong `sessionStorage` của tab hiện tại.
2. Đăng ký / Đăng nhập hoạt động thật với SQLite + JWT; đăng nhập xong chuyển sang dữ liệu Tài khoản (không dính cache Khách).
3. Lưu phiên phân loại có nhập **số lượng** (chai/lon) hoặc **khối lượng** (kg) và tính tiền tiết kiệm chính xác theo đơn giá.
4. Trang Quản lý hiển thị đúng lịch sử từ DB, lọc được theo `Tuần / Tháng / Năm / Tất cả`, có góc nhìn **Giỏ ve chai hiện tại**.
5. Giao diện chuẩn theme `#00C471`, font `Montserrat`, `shadcn/ui`, responsive mượt trên Desktop & Mobile, tuân thủ các nguyên tắc Chương 10.

---

## 9. Out of Scope (Not Doing in V1)
- **Eco Points (điểm thưởng) & Ví điểm** — Loại bỏ để giữ mật độ thông tin `< 50%` và bám sát Usecase cốt lõi.
- **CO₂ saved** — Loại bỏ khỏi V1 theo yêu cầu tinh gọn.
- **Waste Delivery (đặt lịch xe thu gom)** — Ngoài phạm vi Usecase hiện tại.
- **Đồng bộ lịch sử Khách → Tài khoản** — Chủ đích tách biệt phiên Khách và Tài khoản.
