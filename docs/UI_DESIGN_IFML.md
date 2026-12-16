# Thiết Kế Giao Diện & Mô Hình Hóa IFML (Áp dụng Ch10-ThietKeGiaoDien.pptx)

Tài liệu này áp dụng trực tiếp kiến thức từ [Ch10-ThietKeGiaoDien.pptx](file:///E:/HUST/20261_Project_AI/ai-trash-classifier/docs/Ch10-ThietKeGiaoDien.pptx) cho 3 trang chính của **EcoSort AI**: **Trang chủ (Quét rác)**, **Quản lý**, và **Tài khoản**.

---

## 1. Áp dụng 6 Nguyên tắc Thiết kế Giao diện (Ch10)
1. **Bố cục (Layout):** Chuỗi phân vùng ổn định.
   - *Desktop:* Top Navbar cố định + vùng nội dung tối đa `1200px` chia tối đa 2 cột rõ ràng.
   - *Mobile:* Header gọn + nội dung 1 cột + Bottom Navigation Dock nổi ở dưới (3 nút: Trang chủ, Quét, Quản lý/Tài khoản).
2. **Nhận biết nội dung:** Tiêu đề trang, nhãn vùng, badge trạng thái *Chế độ Khách* vs *Đã đăng nhập*, trạng thái đang quét AI (`Loading...`), và thông báo lỗi HTTP rõ ràng.
3. **Thẩm mỹ & Mật độ thông tin:**
   - Giữ mật độ thông tin **< 50%** ở Trang chủ (Scan-first) để người dùng mới thao tác ngay không bị ngợp.
   - Khoảng trắng thoáng (`card padding 20–24px`, `gap 16–24px`), bo góc mềm (`16px–24px`) theo theme mẫu.
4. **Trải nghiệm người dùng (UX):** Luồng tự nhiên từ trên xuống dưới: *Chọn nguồn ảnh → Xem nhận diện → Nhập số lượng/kg → Lưu*.
5. **Nhất quán:** Dùng thống nhất component `shadcn/ui` (`Button`, `Card`, `Badge`, `Input`, `Select`, `Tabs`, `Dialog`, `Table`, `Toast/Sonner`) và font **Montserrat**.
6. **Tiết kiệm công sức & Hạn chế lỗi:** Tự động gợi ý đơn vị mặc định (cái/lon hoặc kg) theo loại rác; khi `confidence < 0.70`, cho phép chọn lại từ Top 2–3 nhãn AI gợi ý trước khi lưu.

---

## 2. Quy chuẩn Giao diện (UI Standards)

### 2.1 Theme & Typography
- **Font mặc định:** `Montserrat` (Google Fonts: weights `400, 500, 600, 700, 800`).
- **Màu chủ đạo (từ ảnh theme mẫu):**
  - `--primary`: `#00C471` (Xanh eco chủ đạo — nút chính, active tab, scan beam)
  - `--primary-foreground`: `#FFFFFF`
  - `--primary-light`: `#E6F9F0` (Nền badge, vùng nhấn nhẹ)
  - `--background`: `#F8FAFC` (Nền tổng thể)
  - `--card`: `#FFFFFF` (Nền thẻ)
  - `--destructive`: `#EF4444` (Rác không tái chế / lỗi / nút xóa)
  - `--warning`: `#F59E0B` (Cảnh báo độ tin cậy `< 70%` hoặc chế độ Khách)

### 2.2 Quy chuẩn Thành phần
| Thành phần | Quy chuẩn |
| :--- | :--- |
| **Nút bấm chính (`Primary Button`)** | Nền `#00C471`, chữ trắng `600`, bo tròn `rounded-full` hoặc `rounded-xl`, chiều cao tối thiểu `44px` (chuẩn chạm Mobile). |
| **Badge 6 loại rác** | `plastic` (Xanh ngọc), `metal` (Chàm), `cardboard` (Hổ phách), `paper` (Xanh lá), `glass` (Xanh dương), `trash` (Xám/Đỏ nhạt — không tái chế). |
| **Form Nhập Số lượng / Khối lượng** | Gồm ô `number` (`min=0.1` cho kg hoặc `min=1` cho cái/chai/lon) + `Select` đơn vị (`Cái/Chai/Lon` \| `kg`) + dòng hiển thị *Tiền tiết kiệm dự kiến* cập nhật tức thì. |
| **Đơn giá tham chiếu (Editable trong `wasteCatalog.ts`)** | `plastic`: 500đ/chai (8.000đ/kg); `metal`: 1.200đ/lon (22.000đ/kg); `cardboard`: 3.500đ/kg (1.000đ/thùng); `paper`: 3.000đ/kg (500đ/xấp); `glass`: 1.000đ/chai (2.000đ/kg); `trash`: 0đ (Không tái chế). |
| **Hiển thị lỗi API** | 400 (Ảnh không hợp lệ), 413 (Ảnh > 10MB), 401 (Hết phiên đăng nhập → điều hướng `/account`), 5xx (Lỗi hệ thống — không tạo kết quả giả). |

---

## 3. Sơ đồ Mô hình hóa Luồng Tương tác (IFML)

Ký hiệu chuẩn Chương 10: `<<Page>>` (Trang), `<<Modal>>` (Hộp thoại), `<<Form>>` (Biểu mẫu), `<<List>>` (Danh sách), `<<Detail>>` (Chi tiết), `<<Action>>` (Xử lý Backend/Logic).

```mermaid
flowchart LR
    subgraph P1["<<Page>> Trang Chủ (/)"]
        direction TB
        B_Guest["<<Detail>> Banner Trạng thái (Khách / User)"]
        F_Scan["<<Form>> Chọn ảnh (Upload / Live Camera)"]
        A_Predict["<<Action>> POST /api/predict"]
        D_Result["<<Detail>> Kết quả AI & Top-K gợi ý"]
        F_Save["<<Form>> Nhập Số lượng/kg & Lưu"]
        A_Save["<<Action>> Lưu (Local Cache nếu Khách | POST /api/history nếu User)"]
        L_Recent["<<Detail>> Phiên gần nhất (Khách) / Gần đây (User)"]

        F_Scan -->|"<<Event>> Gửi ảnh"| A_Predict
        A_Predict -->|"<<DataBinding>> predictions[]"| D_Result
        D_Result -->|"<<Conditional>> confidence < 0.70: Hiện Top-3"| F_Save
        F_Save -->|"<<Event>> Bấm Lưu"| A_Save
        A_Save --> L_Recent
    end

    subgraph P2["<<Page>> Quản Lý (/management)"]
        direction TB
        F_Filter["<<Form>> Bộ lọc (Tuần/Tháng/Năm/Tất cả, Loại rác, Tìm kiếm)"]
        D_Savings["<<Detail>> Tổng tiền tiết kiệm & Biểu đồ"]
        L_Basket["<<List>> Giỏ ve chai hiện tại (Nhóm theo loại)"]
        L_History["<<List>> Lịch sử phân loại"]
        M_Detail["<<Modal>> Chi tiết phiên & Xóa"]

        F_Filter -->|"<<DataFlow>> query params"| L_History
        F_Filter --> D_Savings
        F_Filter --> L_Basket
        L_History -->|"<<Event>> Chọn 1 dòng"| M_Detail
    end

    subgraph P3["<<Page>> Tài Khoản (/account)"]
        direction TB
        F_Auth["<<Form>> Đăng nhập / Đăng ký (XOR khi chưa login)"]
        D_Profile["<<Detail>> Hồ sơ User & Đăng xuất (XOR khi đã login)"]
        A_Auth["<<Action>> POST /api/auth/login | register"]

        F_Auth -->|"<<Event>> Submit"| A_Auth
        A_Auth -->|"<<Conditional>> Thành công"| D_Profile
    end

    P1 <-->|"Nav: Trang chủ / Quản lý / Tài khoản"| P2
    P1 <-->|"Nav / Nhắc đăng nhập khi Khách muốn lưu lâu dài"| P3
    P2 -->|"401 Unauthorized -> Yêu cầu đăng nhập"| P3
```

---

## 4. Bảng Phân Cảnh (Storyboard) 3 Trang

| Màn hình | Phân vùng (Desktop) | Phân vùng (Mobile) | Luồng thao tác chính |
| :--- | :--- | :--- | :--- |
| **1. Trang chủ (`/`)** | **Trái:** Trạng thái Khách/User + Phiên vừa lưu gần nhất.<br>**Phải:** Khung Quét AI (Tab Upload / Live Camera) + Thẻ Kết quả + Form Lưu (Số lượng/kg). | **Trên:** Banner trạng thái gọn.<br>**Giữa:** Khung Quét AI → Kết quả trượt lên bên dưới.<br>**Dưới:** Bottom Dock 3 nút. | Mở trang → Tải/Chụp ảnh → Xem nhãn AI (chọn lại từ Top-3 nếu `< 70%`) → Nhập số lượng/kg → Lưu. |
| **2. Quản lý (`/management`)** | **Trên:** 3 thẻ KPI (Tổng tiền tiết kiệm, Tổng món/kg đã gom, Tỷ lệ tái chế) + Thanh lọc (Tuần/Tháng/Năm/Tất cả).<br>**Giữa:** Biểu đồ tiết kiệm + **Giỏ ve chai hiện tại**.<br>**Dưới:** Bảng Lịch sử + Modal chi tiết. | Xếp dọc 1 cột: KPI (2x2) → Filter cuộn ngang → Giỏ ve chai → Card list lịch sử (thay cho table ngang). | Nếu là **Khách**: hiện màn hình nhắc đăng nhập + link sang `/account`.<br>Nếu đã **Đăng nhập**: xem tổng tiền, giỏ ve chai, lọc lịch sử, bấm dòng để xem/xóa. |
| **3. Tài khoản (`/account`)** | Căn giữa `max-w-md`: Card Tabs **Đăng nhập / Đăng ký** (khi chưa login) hoặc Card **Hồ sơ cá nhân + Nút Đăng xuất** (khi đã login). | Full-width card dễ nhập liệu trên màn hình nhỏ. | Đăng ký/Đăng nhập → Lưu JWT → Chuyển về Trang chủ hoặc Quản lý (tải dữ liệu thật của User, bỏ qua cache Khách). |
