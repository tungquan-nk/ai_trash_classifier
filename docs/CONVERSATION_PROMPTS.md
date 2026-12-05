# Bộ Prompt Chạy Từng Mục Trong Các Conversation Riêng

> **Hướng dẫn sử dụng:** Mở một conversation mới cho mỗi Mục theo đúng thứ tự từ **Mục 1 → Mục 6**. Copy nguyên văn prompt tương ứng và gửi cho agent. Mỗi prompt đã tích hợp sẵn **slash command / skill** phù hợp, yêu cầu **đọc/ghi `docs/WORKLOG.md`** để giữ context, và **review Backend** trước khi nối Frontend.

---

## Prompt Mục 1: Backend Foundation (Auth + Database + History API)

```text
/api-and-interface-design /test-driven-development

Mục tiêu: Hoàn thiện Backend (Mục 1) cho dự án EcoSort AI dựa trên docs/SPEC.md và docs/PLAN.md.

Bước 0 (Nạp context):
- Đọc `docs/WORKLOG.md`, `docs/SPEC.md`, `docs/PLAN.md` để nắm toàn bộ bối cảnh và quyết định đã chốt.

Bối cảnh & Yêu cầu:
1. Kiểm tra git branch hiện tại. Nếu chưa ở nhánh làm việc mới tách từ branch `backend`, hãy tạo nhánh mới từ `backend` (ví dụ `feat/fullstack-v1`) để giữ nguyên code FastAPI và pytest hiện có (đảm bảo giữ lại thư mục `docs/`).
2. Đọc kỹ `backend/API_CONTRACT.md` và toàn bộ `backend/app/` để nắm rõ kiến trúc hiện tại. Tuyệt đối KHÔNG làm hỏng hay thay đổi contract của `GET /health` và `POST /api/predict`.
3. Thiết kế API Contract mở rộng (cập nhật vào `backend/API_CONTRACT.md`) và cài đặt bằng TDD (`pytest` viết test trước, code sau):
   - Database SQLite + SQLAlchemy (tách file db cấu hình qua env).
   - Auth JWT (`/api/auth/register`, `/api/auth/login`, `/api/auth/me`) với password hash bằng bcrypt.
   - History (`/api/history` GET có filter `period=week|month|year|all`, `waste_type`, `search`; POST lưu phiên kèm `label`, `confidence`, `quantity`, `unit`, `estimated_value`; GET `/api/history/summary` trả về tổng tiền tiết kiệm + tổng hợp Giỏ ve chai theo loại; DELETE `/api/history/{id}` chỉ cho phép chủ sở hữu xóa).
   - Quy ước đơn giá & validate `quantity > 0`, `unit` thuộc `['item', 'kg']`.
4. Chạy toàn bộ `pytest backend/tests` và xác nhận tất cả test (cũ + mới) đều PASS.

Bước cuối (Lưu context):
- Ghi nối tiếp kết quả Mục 1 vào cuối `docs/WORKLOG.md` (tối đa 10–15 dòng: Branch/Commit, API & Files đã tạo/sửa, Điểm lệch Spec nếu có, Kết quả pytest, Lưu ý cho Mục 2).
```

---

## Prompt Mục 2: Frontend Foundation (React + Vite + Tailwind + shadcn/ui + Montserrat)

```text
/frontend-ui-engineering /incremental-implementation

Mục tiêu: Khởi tạo kiến trúc Frontend mới (Mục 2) thay thế prototype HTML cũ, dựa trên docs/SPEC.md, docs/UI_DESIGN_IFML.md và docs/PLAN.md.

Bước 0 (Nạp context):
- Đọc `docs/WORKLOG.md`, `docs/SPEC.md`, `docs/UI_DESIGN_IFML.md` để nắm trạng thái Backend từ Mục 1 và quy chuẩn giao diện.

Yêu cầu:
1. Review nhanh `backend/API_CONTRACT.md` và kiểm tra server Backend đang chạy ở port 8000 (hoặc cấu hình proxy).
2. Dọn prototype HTML cũ và khởi tạo project React + TypeScript + Vite + Tailwind CSS + `shadcn/ui` trong `frontend/`.
3. Cấu hình Design System theo `docs/UI_DESIGN_IFML.md`:
   - Font mặc định: `Montserrat` (Google Fonts).
   - Theme màu chủ đạo `#00C471` (`--primary`), bo góc mềm, nền `#F8FAFC`, card `#FFFFFF`.
   - Cài các component `shadcn/ui` cần thiết (`button`, `card`, `badge`, `input`, `select`, `tabs`, `dialog`, `table`, `sonner` hoặc `toast`).
4. Cấu hình `vite.config.ts` proxy `/api` và `/health` sang `http://127.0.0.1:8000` (giữ nguyên multipart boundary cho `/api/predict`).
5. Tạo khung Layout responsive đầy đủ cho cả Desktop (Top Navbar) và Mobile (Bottom Dock 3 nút) cùng 3 route placeholder: `/` (Trang chủ), `/management` (Quản lý), `/account` (Tài khoản).
6. Chạy `npm run build` và kiểm tra không có lỗi TypeScript/build.

Bước cuối (Lưu context):
- Ghi nối tiếp kết quả Mục 2 vào cuối `docs/WORKLOG.md` (tối đa 10–15 dòng: Branch/Commit, Files & cấu trúc `frontend/` đã tạo, Kết quả `npm run build`, Lưu ý cho Mục 3).
```

---

## Prompt Mục 3: Slice 1 — Trang Chủ Scan AI & Lưu Phiên (Khách + Tài khoản)

```text
/incremental-implementation /frontend-ui-engineering

Mục tiêu: Xây dựng hoàn chỉnh Trang chủ `/` (Mục 3) theo sơ đồ IFML và Storyboard trong `docs/UI_DESIGN_IFML.md`.

Bước 0 (Nạp context):
- Đọc `docs/WORKLOG.md`, `docs/UI_DESIGN_IFML.md`, `backend/API_CONTRACT.md`.

Yêu cầu bắt buộc (Review Backend trước khi code):
1. Đọc `backend/API_CONTRACT.md` (đặc biệt mục 4, 5, 6, 10 về `POST /api/predict` và `POST /api/history`) và review code route tương ứng trong `backend/app/api/routes/`. Nếu phát hiện bất kỳ điểm lệch nào giữa UI và Backend, báo cáo hoặc sửa Backend + test trước.
2. Xây dựng các thành phần trên Trang chủ `/` giữ mật độ thông tin < 50% (Scan-first):
   - Banner trạng thái gọn: phân biệt rõ **Chế độ Khách** (chỉ cache 1 phiên gần nhất) vs **Đã đăng nhập**.
   - Khung Quét AI gồm 2 tab: **Tải ảnh lên** (kéo thả + chọn file) và **Chụp Live** (WebRTC camera + nút chụp).
   - Gọi `POST /api/predict` bằng `FormData` (KHÔNG tự set header `Content-Type`). Xử lý tường minh lỗi 400, 413, 422, 5xx; tuyệt đối KHÔNG dùng kết quả giả/fallback khi lỗi.
   - Hiển thị Kết quả AI: nếu `confidence < 0.70`, hiện Top 2–3 nhãn từ `predictions[]` cho phép user chọn lại nhãn đúng.
   - Form nhập **Số lượng / Khối lượng** (tự gợi ý đơn vị `Cái/Chai/Lon` hoặc `kg` theo loại rác) + tính tiền tiết kiệm dự kiến real-time.
   - Nút Lưu: nếu là **Khách** → ghi đè đúng 1 phiên gần nhất vào `localStorage`; nếu đã **Đăng nhập** → gọi `POST /api/history`.
3. Chạy `npm run build` và test thực tế luồng upload ảnh gọi Backend thật.

Bước cuối (Lưu context):
- Ghi nối tiếp kết quả Mục 3 vào cuối `docs/WORKLOG.md` (tối đa 10–15 dòng: Branch/Commit, Files đã sửa, Kết quả test gọi `/api/predict` & `/api/history`, Lưu ý cho Mục 4).
```

---

## Prompt Mục 4: Slice 2 — Trang Tài Khoản (Đăng ký / Đăng nhập / Hồ sơ)

```text
/incremental-implementation /frontend-ui-engineering

Mục tiêu: Xây dựng hoàn chỉnh Trang Tài khoản `/account` (Mục 4) theo `docs/SPEC.md` và `docs/UI_DESIGN_IFML.md`.

Bước 0 (Nạp context):
- Đọc `docs/WORKLOG.md`, `docs/UI_DESIGN_IFML.md`, `backend/API_CONTRACT.md`.

Yêu cầu bắt buộc (Review Backend trước khi code):
1. Review lại `backend/app/api/routes/auth.py` và `backend/app/schemas/auth.py` để đảm bảo khớp contract đăng ký, đăng nhập, lấy thông tin user (`/api/auth/me`) và xử lý lỗi (400/401/409/422).
2. Xây dựng Auth Context/Store ở Frontend:
   - Lưu JWT token và fetch `/api/auth/me` khi khởi động app.
   - Khi đăng nhập thành công: chuyển toàn bộ app sang phiên Tài khoản, **KHÔNG** đồng bộ hay gộp cache của phiên Khách vào Tài khoản.
3. Xây dựng giao diện `/account` theo IFML `<<XOR>>`:
   - Chưa đăng nhập: Card Tabs **Đăng nhập / Đăng ký** với validation rõ ràng và thông báo lỗi từ Backend.
   - Đã đăng nhập: Card **Hồ sơ cá nhân** (tên, email) + nút **Đăng xuất** (xóa token, quay về chế độ Khách).
4. Chạy `npm run build` và kiểm tra flow Đăng ký → Đăng nhập → Refresh trang → Đăng xuất.

Bước cuối (Lưu context):
- Ghi nối tiếp kết quả Mục 4 vào cuối `docs/WORKLOG.md` (tối đa 10–15 dòng: Branch/Commit, Files đã sửa, Kết quả test Auth flow, Lưu ý cho Mục 5).
```

---

## Prompt Mục 5: Slice 3 — Trang Quản Lý (Lịch sử, Biểu đồ & Giỏ Ve Chai)

```text
/incremental-implementation /frontend-ui-engineering

Mục tiêu: Xây dựng hoàn chỉnh Trang Quản lý `/management` (Mục 5) theo `docs/UI_DESIGN_IFML.md`.

Bước 0 (Nạp context):
- Đọc `docs/WORKLOG.md`, `docs/UI_DESIGN_IFML.md`, `backend/API_CONTRACT.md`.

Yêu cầu bắt buộc (Review Backend trước khi code):
1. Review `backend/app/api/routes/history.py` (filter `period=week|month|year|all`, `waste_type`, `search`, và endpoint `/api/history/summary`). Kiểm tra xem logic tính tổng tiền tiết kiệm và nhóm Giỏ ve chai ở Backend có chính xác không; nếu cần bổ sung/sửa thì cập nhật Backend + chạy lại `pytest`.
2. Xây dựng giao diện `/management`:
   - Nếu là **Khách**: hiển thị trạng thái yêu cầu đăng nhập (empty/gate state) kèm nút chuyển sang `/account`.
   - Nếu đã **Đăng nhập**:
     - 3 thẻ KPI: Tổng tiền tiết kiệm, Tổng số lần phân loại, Tỷ lệ tái chế.
     - Thanh lọc: Tabs `Tuần / Tháng / Năm / Tất cả`, chọn loại rác, ô tìm kiếm.
     - **Giỏ ve chai hiện tại**: nhóm tổng số lượng/kg và tiền dự kiến theo từng loại rác tái chế.
     - Biểu đồ tổng quan tiết kiệm theo loại / thời gian.
     - Danh sách lịch sử: **Table** trên Desktop, **Card list** trên Mobile.
     - Modal chi tiết phiên & nút **Xóa phiên** (`DELETE /api/history/{id}`) cập nhật lại ngay KPI và Giỏ ve chai.
3. Chạy `npm run build` và `pytest backend/tests`.

Bước cuối (Lưu context):
- Ghi nối tiếp kết quả Mục 5 vào cuối `docs/WORKLOG.md` (tối đa 10–15 dòng: Branch/Commit, Files đã sửa, Kết quả test filter/summary/delete, Lưu ý cho Mục 6).
```

---

## Prompt Mục 6: Kiểm Thử E2E, Review Bảo Mật/Chất Lượng & Đóng Gói

```text
/browser-testing-with-devtools /code-review-and-quality /security-and-hardening /accessibility-engineering /git-workflow-and-versioning

Mục tiêu: Kiểm thử toàn diện End-to-End, rà soát chất lượng & bảo mật, và hoàn thiện cách chạy 1-lệnh cho EcoSort AI (Mục 6).

Bước 0 (Nạp context):
- Đọc `docs/WORKLOG.md`, `docs/SPEC.md`, `docs/UI_DESIGN_IFML.md`, `backend/API_CONTRACT.md`.

Yêu cầu:
1. Cập nhật `backend/app/main.py` (hoặc `run_server.py`) để khi có `frontend/dist`, FastAPI phục vụ luôn static frontend cùng origin (không cần chạy 2 terminal lúc demo).
2. Khởi động server và dùng Chrome DevTools MCP (`browser-testing-with-devtools`) kiểm thử thực tế trên cả **Desktop (1280x800)** và **Mobile (390x844)**:
   - Luồng Khách: quét ảnh -> xem kết quả -> nhập số lượng/kg -> lưu cache 1 phiên -> kiểm tra `/management` bị chặn bởi màn nhắc đăng nhập.
   - Luồng Tài khoản: đăng ký -> đăng nhập (xác nhận không dính cache Khách) -> quét ảnh -> lưu vào DB -> kiểm tra `/management` hiển thị đúng KPI, Giỏ ve chai, lọc Tuần/Tháng/Năm/Tất cả, xóa phiên.
   - Kiểm tra Console không có lỗi JS, Network không có request lỗi ngoài ý muốn.
3. Review code toàn dự án theo `code-review-and-quality`, `security-and-hardening` (JWT secret, password hash, upload limits, XSS/input validation) và `accessibility-engineering` (contrast, focus, mobile tap targets >= 44px, labels).
4. Chạy lại `pytest backend/tests` và `cd frontend && npm run build`.
5. Cập nhật `docs/WORKLOG.md` lần cuối cho Mục 6 và tổng hợp hướng dẫn commit sạch sẽ theo `git-workflow-and-versioning`.
```
