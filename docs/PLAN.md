# Kế Hoạch Triển Khai Chi Tiết: EcoSort AI (V1)

> **Tài liệu nguồn:** [docs/SPEC.md](file:///E:/HUST/20261_Project_AI/ai-trash-classifier/docs/SPEC.md) · [docs/UI_DESIGN_IFML.md](file:///E:/HUST/20261_Project_AI/ai-trash-classifier/docs/UI_DESIGN_IFML.md) · `backend/API_CONTRACT.md` (trên branch `backend`)

## Nguyên tắc thực hiện
1. **Tích hợp từ branch `backend`:** Tạo nhánh làm việc mới từ `backend` (ví dụ `feat/fullstack-v1`) để giữ nguyên code FastAPI + ResNet-50 đã có tests.
2. **Contract-first & Review Backend liên tục:** Trước khi làm bất kỳ màn hình Frontend nào, phải rà soát/cập nhật `backend/API_CONTRACT.md` và test Backend tương ứng.
3. **Vertical Slicing:** Mỗi mục tạo ra một lát cắt chạy được thật, kiểm thử được ngay.

---

## Tổng quan 6 Mục (Phases / Conversations)

### Mục 1: Backend Foundation — Auth, Database & Mở rộng API Contract
* **Mục tiêu:** Giữ nguyên `GET /health` và `POST /api/predict`; bổ sung Database (SQLite + SQLAlchemy), Auth JWT (`/api/auth/register`, `/api/auth/login`, `/api/auth/me`) và History API (`/api/history` CRUD + tổng hợp tiết kiệm theo `week/month/year/all` + Giỏ ve chai).
* **Review Backend:** Kiểm tra mật khẩu hash (`bcrypt`), JWT expiry, validation Pydantic (số lượng/khối lượng `> 0`, unit hợp lệ), HTTP status nhất quán (`400`, `401`, `404`, `422`), cập nhật `backend/API_CONTRACT.md`.
* **Checkpoint:** `pytest backend/tests` pass 100% (bao gồm tests cũ của `predictions` và tests mới của `auth` + `history`).

### Mục 2: Frontend Foundation — React + Vite + Tailwind + shadcn/ui + Montserrat
* **Mục tiêu:** Thay thế prototype HTML thuần cũ bằng project **React + TypeScript + Vite + Tailwind CSS + shadcn/ui** trong `frontend/`, cấu hình font **Montserrat**, bảng màu `#00C471`, Vite proxy `/api` → `http://127.0.0.1:8000`, và khung Layout responsive (**Desktop Top Navbar** + **Mobile Bottom Dock**).
* **Review Backend:** Kiểm tra Vite proxy chuyển tiếp `multipart/form-data` đúng tới `POST /api/predict` (không làm mất `boundary`) và `/health` trả 200.
* **Checkpoint:** `npm run build` sạch lỗi, giao diện khung 3 route (`/`, `/management`, `/account`) hiển thị chuẩn trên Desktop & Mobile.

### Mục 3: Slice 1 — Trang chủ Scan & Lưu phiên (Khách + Tài khoản)
* **Mục tiêu:** Xây dựng toàn bộ luồng Trang chủ theo sơ đồ IFML:
  * Tab **Tải ảnh** (drag-and-drop) & Tab **Chụp Live** (WebRTC camera + capture).
  * Gọi `POST /api/predict`, xử lý loading & mọi mã lỗi (`400`, `413`, `422`, `5xx`), **không** fake kết quả.
  * Hiển thị kết quả: nếu `confidence < 0.70`, hiện **Top 2–3 gợi ý** để user chọn lại nhãn đúng.
  * Form nhập **Số lượng / Khối lượng** (tự gợi ý đơn vị theo loại rác) + tính tiền tiết kiệm real-time.
  * Lưu: nếu là **Khách** → chỉ cache **1 phiên gần nhất** vào `localStorage`; nếu đã **Đăng nhập** → gọi `POST /api/history`.
* **Review Backend:** Kiểm tra payload `POST /api/history` khớp 100% với schema Backend, giá tiền tính/lưu nhất quán giữa FE và BE.
* **Checkpoint:** Quét ảnh thật với ResNet-50 hoạt động trên cả chế độ Khách và Tài khoản.

### Mục 4: Slice 2 — Trang Tài khoản (Đăng ký / Đăng nhập / Hồ sơ)
* **Mục tiêu:** Xây dựng trang `/account` theo IFML (`<<XOR>>` chưa đăng nhập vs đã đăng nhập):
  * Form Đăng nhập & Đăng ký với validation rõ ràng, lưu JWT token an toàn.
  * Khi đăng nhập thành công: chuyển ngay sang phiên Tài khoản, **tuyệt đối không** đồng bộ cache của Khách lên DB.
  * Trang Hồ sơ cá nhân + nút Đăng xuất (xóa token, quay về chế độ Khách).
* **Review Backend:** Test các case lỗi `401 Unauthorized` (sai mật khẩu, token hết hạn), `409/400` (trùng email), kiểm tra `/api/auth/me`.
* **Checkpoint:** Đăng ký → Đăng nhập → F5 giữ phiên → Đăng xuất hoạt động ổn định.

### Mục 5: Slice 3 — Trang Quản lý (Lịch sử, Biểu đồ, Giỏ ve chai)
* **Mục tiêu:** Xây dựng trang `/management` theo IFML:
  * Nếu là **Khách**: hiển thị màn hình nhắc đăng nhập + nút sang `/account`.
  * Nếu đã **Đăng nhập**: gọi `GET /api/history` & `GET /api/history/summary`, hiển thị 3 KPI, bộ lọc `Tuần / Tháng / Năm / Tất cả` + lọc theo loại rác + tìm kiếm, biểu đồ tiền tiết kiệm, **Giỏ ve chai hiện tại** (nhóm theo loại), bảng/card Lịch sử (Desktop Table / Mobile Card), Modal xem chi tiết & Xóa phiên (`DELETE /api/history/{id}`).
* **Review Backend:** Kiểm tra query lọc theo khoảng thời gian (`week`, `month`, `year`, `all`) và tính tổng tiền trên Backend chính xác, không lệch múi giờ.
* **Checkpoint:** Lưu ở Trang chủ → qua Trang Quản lý thấy cập nhật ngay lập tức; xóa/lọc hoạt động đúng.

### Mục 6: E2E Verification, Security & Quality Review, & Ship
* **Mục tiêu:** Kiểm thử toàn bộ hệ thống trên trình duyệt thật (Chrome DevTools MCP) ở cả Desktop (`1280x800`) và Mobile (`390x844`), rà soát bảo mật, accessibility (WCAG), đơn giản hóa code, cấu hình FastAPI serve `frontend/dist` cho chế độ chạy 1 lệnh, và commit sạch sẽ.
* **Checkpoint:** Toàn bộ `pytest`, `npm run build`, E2E flow pass 100%; sẵn sàng bàn giao/demo.
