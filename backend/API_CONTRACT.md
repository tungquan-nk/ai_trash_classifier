# Hợp đồng API của Backend

## 1. Phạm vi

Tài liệu này mô tả hợp đồng mà backend hiện đang cung cấp; mã nguồn là nguồn sự thật (`backend/app/api/routes/predictions.py:60-88`, `backend/app/schemas/prediction.py:6-25`). OpenAPI JSON và Swagger UI của FastAPI có tại `/openapi.json` và `/docs`; cả hai đều trả HTTP 200 trong một lần kiểm tra HTTP cục bộ.

## 2. Origin & CORS

Backend hỗ trợ CORS có kiểm soát thông qua biến môi trường `CORS_ALLOW_ORIGINS` (danh sách origin phân tách bằng dấu phẩy; mặc định cho dev cục bộ: `http://localhost:5173,http://127.0.0.1:5173`). Khi triển khai production hoặc dùng Vite dev proxy, client nên gọi API cùng origin qua reverse proxy. Reverse proxy phải chuyển tiếp `/api/*` và, nếu cần, `/health` mà không thay đổi; phải giữ nguyên `Content-Type` multipart cùng `boundary` của nó, và cho phép body request tối thiểu `MAX_UPLOAD_BYTES + 1 MiB` (`backend/app/core/config.py`; xem `backend/README.md` về cấu hình). Tài liệu này không quy định cấu hình proxy cụ thể.

## 3. Health

`GET /health` trả HTTP 200 với `{"status":"ok"}` (`backend/app/api/routes/predictions.py:60-63`; đã kiểm tra bằng HTTP).

## 4. Request dự đoán

`POST /api/predict` yêu cầu `multipart/form-data` với một part file tên là `file` (`backend/app/api/routes/predictions.py:66-80`). Các byte phải giải mã được thành ảnh bằng Pillow và nằm trong giới hạn kích thước và số pixel đã cấu hình (`backend/app/api/routes/predictions.py:22-57`). Body JSON hoặc base64 không được hỗ trợ: request JSON `{"image":"data:image/jpeg;base64,AAAA"}` đã thử trả HTTP 422 với `{"detail":"Request is missing required fields or is malformed."}`.

Khi dùng `FormData` của trình duyệt, không tự đặt header `Content-Type`; hãy để trình duyệt tự thêm boundary của multipart. Một request có `Content-Type: multipart/form-data` mà không có boundary đã trả HTTP 400 với `{"detail":"Missing boundary in multipart."}` trong một lần kiểm tra HTTP cục bộ.

## 5. Response thành công

HTTP 200 có cấu trúc sau (`backend/app/schemas/prediction.py:6-17`):

| Trường | Ý nghĩa |
| --- | --- |
| `filename` | Tên file do client gửi (`backend/app/api/routes/predictions.py:88`). |
| `predictions` | Danh sách các đối tượng dự đoán. |
| `predictions[].label` | Nhãn class. File class hiện tại liệt kê `battery`, `biological`, `cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`, `trash` (`results/resnet50_baseline/classes.json`). |
| `predictions[].confidence` | Xác suất softmax dạng float trong khoảng `[0, 1]`, không phải phần trăm (`backend/app/services/classifier.py:144-153`). Chỉ nhân 100 khi hiển thị phần trăm. |

Các dự đoán được sắp theo confidence giảm dần. Phần tử đầu tiên là dự đoán chính. `MODEL_TOP_K` mặc định là `3`, bị cắt theo số class đã cấu hình, và chỉ các xác suất top-K được trả về nằm trong response, nên tổng của chúng có thể nhỏ hơn `1` (`backend/app/core/config.py:19,37-45,55`; `backend/app/services/classifier.py:146-153`).

Ví dụ response (cũng có trong `backend/README.md`):

```json
{"filename": "Cardboard_115.jpg", "predictions": [{"label": "cardboard", "confidence": 0.9999860525131226}, {"label": "glass", "confidence": 6.912132903380552e-06}, {"label": "plastic", "confidence": 6.756355105608236e-06}]}
```

Response thật cho `Cardboard_115.jpg` trong `datasets/split_v2/test/cardboard/` có cùng các giá trị; server ghi số nhỏ dạng `e-6` còn ví dụ này viết `e-06`, hai cách là JSON tương đương nhau.

## 6. Lỗi

Response lỗi dùng `{"detail":"..."}` (`backend/app/main.py:37-53,56-64`; `backend/app/schemas/prediction.py:20-25`).

| Status | `detail` | Khi nào |
| --- | --- | --- |
| 400 | `Uploaded file is empty.` | Part `file` không chứa byte nào (`backend/app/api/routes/predictions.py:24-25`). |
| 400 | `Uploaded file is not a valid image.` | Pillow không giải mã được các byte đã tải lên (`backend/app/api/routes/predictions.py:28-57`). |
| 400 | `Missing boundary in multipart.` | `Content-Type` multipart không có tham số boundary (quan sát trong một lần kiểm tra HTTP cục bộ). |
| 413 | `Image exceeds the upload size limit.` | File ảnh vượt `MAX_UPLOAD_BYTES` (`backend/app/api/routes/predictions.py:26-27`). |
| 413 | `Image dimensions exceed the supported limits.` | Kích thước ảnh vượt giới hạn chiều rộng, chiều cao hoặc tổng số pixel (`backend/app/api/routes/predictions.py:31-48`). |
| 413 | `Request body exceeds the total upload size limit.` | Toàn bộ body request vượt giới hạn body đã cấu hình (`backend/app/core/middleware.py:22-36,57-70`). |
| 422 | `Request is missing required fields or is malformed.` | Thiếu field `file` bắt buộc hoặc việc phân tích/kiểm tra request thất bại (`backend/app/main.py:49-53`). |
| 404 | `Not Found` | Đường dẫn không tồn tại; quan sát với `GET /nope`. |
| 405 | `Method Not Allowed` | Method không được hỗ trợ; quan sát với `GET /api/predict`. |
| 500 | `Internal server error.` | Ngoại lệ bất ngờ ở server (`backend/app/main.py:56-64`). |
| 503 | `Prediction is unavailable: the model is not loaded.` | Trạng thái phòng vệ nội bộ nếu dự đoán chạy khi model chưa được nạp (`backend/app/services/classifier.py:134-135`; được ánh xạ bởi `backend/app/api/routes/predictions.py:84-88`). |

Client phải xử lý mọi status 5xx, gồm cả 503, qua cùng một đường xử lý lỗi server chung. Xem `backend/tests/test_api.py:81-134,203-215` cho các test về kích thước, 503 và 500.

## 7. Giới hạn

Mặc định, một file ảnh tối đa `10 MiB` (`MAX_UPLOAD_BYTES`); ảnh sau khi giải mã tối đa rộng `10,000` pixel, cao `10,000` pixel và tổng `25,000,000` pixel (`backend/app/core/config.py:7-11,73-86`). Toàn bộ body request tối đa `MAX_UPLOAD_BYTES + 1 MiB` (`backend/app/core/config.py:7-8,85-86`). Các giá trị này cấu hình được như mô tả trong `backend/README.md`.

## 8. Xử lý ảnh

Pipeline suy luận mặc định (`MODEL_ARCH=resnet50_baseline`, checkpoint `checkpoints/resnet50_baseline/best.pth`) chuyển ảnh sang RGB, resize về `(400, 400)` bằng nội suy `BILINEAR`, chuyển thành tensor, rồi chuẩn hóa với mean `[0.485, 0.456, 0.406]` và độ lệch chuẩn `[0.229, 0.224, 0.225]` (`backend/app/services/classifier.py`). Các kiến trúc legacy (`resnet50`, `resnet18`) vẫn được hỗ trợ qua `MODEL_ARCH` với pipeline `Resize(256)` → `CenterCrop(224)`. Backend không áp dụng `exif_transpose`; metadata xoay EXIF không làm đổi hướng pixel mà model nhìn thấy. Việc client resize hoặc nén ảnh trước khi gửi có thể làm đổi kết quả dự đoán; mức độ ảnh hưởng chưa được đo.

## 9. Lưu ý về confidence của model

`confidence` là xác suất softmax của model, không phải bảo đảm nhãn đó đúng (`backend/app/services/classifier.py:144-153`). Trong lúc kiểm thử tích hợp backend, một mẫu cục bộ nhỏ gồm 35 ảnh test (chỉ có 10 ảnh `trash`) cho 33/35 dự đoán top-1 trùng với nhãn thư mục; hai ảnh `trash` bị dự đoán là `metal`, một ảnh với confidence `0.994`. Mẫu này quá nhỏ để kết luận về độ chính xác. Nguồn: quan sát trong lúc kiểm thử tích hợp backend, mẫu cục bộ nhỏ; độ chính xác chính thức do nhóm AI báo cáo.

## 10. Yêu cầu bắt buộc với client (MUST)

- Gửi một field file multipart tên `file`; đọc `predictions[0].label` và `predictions[0].confidence`, không phải `class`.
- Chỉ coi HTTP 200 là thành công. Phải hiện lỗi cho mọi status khác, request bị chặn hoặc timeout. Không bao giờ tự tạo kết quả phân loại khi request thất bại (không dùng kết quả có sẵn, không dùng kết quả ngẫu nhiên).
- Xử lý nhãn lạ một cách tường minh; không âm thầm đổi nó thành `trash`.
- Hiện thông báo phù hợp cho 400 (ảnh không hợp lệ hoặc rỗng), 413 (ảnh quá lớn) và 422 (lỗi request từ phía client). Xử lý mọi response 5xx như một lỗi server chung, không có đường xử lý riêng cho 503.

## 11. Thay đổi hợp đồng

Việc đổi tên trường response, đổi status hoặc chuỗi `detail`, đổi tập nhãn hoặc thứ tự class, hoặc đổi cách gửi file trong request đều là thay đổi phá vỡ. Các nhóm phải thống nhất và cập nhật tài liệu này trước khi phát hành.

## 12. Ví dụ

Request thành công với `curl.exe` (chạy cục bộ; nội dung response ở trên):

```console
curl.exe -sS -i -F "file=@datasets\split_v2\test\cardboard\Cardboard_115.jpg" http://127.0.0.1:8000/api/predict
```

Request lỗi với `curl.exe` (chạy cục bộ; gửi nội dung README như một file không phải ảnh):

```console
curl.exe -sS -i -F "file=@backend\README.md;filename=not-image.jpg;type=image/jpeg" http://127.0.0.1:8000/api/predict
```

Ví dụ trên trình duyệt (chỉ để minh họa, chưa được chạy trong repository này):

```javascript
const formData = new FormData();
formData.append("file", imageFile);
const response = await fetch("/api/predict", { method: "POST", body: formData });
if (!response.ok) throw new Error(`Prediction failed (${response.status})`);
const result = await response.json();
const { label, confidence } = result.predictions[0];
```

---

## 13. Mở rộng V1: Xác thực người dùng (Auth JWT)

Tất cả các endpoint mới đều giữ nguyên định dạng lỗi nhất quán `{"detail": "..."}`. Không bao giờ trả `password` hoặc `password_hash` trong bất kỳ response nào.

### 13.1 `POST /api/auth/register`

Tạo tài khoản mới với mật khẩu băm bằng `bcrypt` và trả ngay JWT access token.

- **Request JSON:**
  ```json
  {
    "email": "user@example.com",
    "password": "secret123",
    "full_name": "Nguyen Van A"
  }
  ```
  - `email`: email hợp lệ (tự động `strip()` và chuyển chữ thường).
  - `password`: chuỗi độ dài từ `6` ký tự trở lên và độ dài UTF-8 tối đa `72` byte (giới hạn an toàn của `bcrypt`).
  - `full_name`: chuỗi tùy chọn (mặc định `""`, tối đa `100` ký tự sau khi `strip()`).
- **Response `201 Created`:**
  ```json
  {
    "access_token": "<jwt>",
    "token_type": "bearer",
    "user": {
      "id": 1,
      "email": "user@example.com",
      "full_name": "Nguyen Van A",
      "created_at": "2026-12-05T05:10:00Z"
    }
  }
  ```
- **Lỗi:**
  - `409 Conflict`: `{"detail": "Email is already registered."}`
  - `422 Unprocessable Entity`: `{"detail": "Request is missing required fields or is malformed."}`

### 13.2 `POST /api/auth/login`

Xác thực bằng email + mật khẩu và cấp JWT (HS256).

- **Request JSON:**
  ```json
  {
    "email": "user@example.com",
    "password": "secret123"
  }
  ```
- **Response `200 OK`:** Cùng cấu trúc `AuthTokenResponse` như `/api/auth/register`.
- **Lỗi:**
  - `401 Unauthorized`: `{"detail": "Invalid email or password."}`
  - `422 Unprocessable Entity`: `{"detail": "Request is missing required fields or is malformed."}`

### 13.3 `GET /api/auth/me`

Lấy thông tin người dùng hiện tại từ header `Authorization: Bearer <access_token>`.

- **Response `200 OK`:**
  ```json
  {
    "id": 1,
    "email": "user@example.com",
    "full_name": "Nguyen Van A",
    "created_at": "2026-12-05T05:10:00Z"
  }
  ```
- **Lỗi:**
  - `401 Unauthorized`: `{"detail": "Not authenticated."}` (thiếu header/Bearer) hoặc `{"detail": "Invalid or expired token."}` (token sai chữ ký, hết hạn hoặc user không tồn tại).

---

## 14. Quy ước Đơn giá & Validation cho Lịch sử phân loại

- Tập nhãn `label` hợp lệ (10 lớp chuẩn của `resnet50_baseline`): `battery`, `biological`, `cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`, `trash`.
- `quantity`: số thực hữu hạn, bắt buộc `0 < quantity <= 1,000,000` (tránh tràn số nguyên 64-bit của SQLite).
- `unit`: bắt buộc thuộc `["item", "kg"]`.
- `confidence`: số thực hữu hạn trong `[0.0, 1.0]`.
- Bảng đơn giá tham chiếu chuẩn (VND — đồng bộ với `frontend/src/lib/wasteCatalog.ts`):

| `label` | `recyclable` | `item` (VND / cái, chai, lon, thùng, xấp, bộ, đôi, viên, phần) | `kg` (VND / kg) |
| --- | --- | ---: | ---: |
| `plastic` | `true` | `500` | `8000` |
| `metal` | `true` | `1200` | `22000` |
| `cardboard` | `true` | `1000` | `3500` |
| `paper` | `true` | `500` | `3000` |
| `glass` | `true` | `1000` | `2000` |
| `clothes` | `true` | `2000` | `5000` |
| `shoes` | `true` | `3000` | `4000` |
| `battery` | `false` | `0` | `0` |
| `biological` | `false` | `0` | `0` |
| `trash` | `false` | `0` | `0` |

- **Tính `estimated_value`:** Backend là nguồn sự thật (source of truth), tính `estimated_value` bằng làm tròn số học nửa-lên (`ROUND_HALF_UP`, nhất quán với `Math.round` của JavaScript) từ `quantity * unit_price` (số nguyên VND, `>= 0`). Trường `estimated_value` trong request `POST /api/history` là **tùy chọn** (nếu client gửi kèm thì phải `>= 0` và hữu hạn; server luôn lưu giá trị chuẩn theo bảng đơn giá để đảm bảo nhất quán FE/BE và chống sửa giá).

---

## 15. Lịch sử Phân loại & Tổng hợp Giỏ ve chai (`/api/history`)

Mọi endpoint `/api/history*` đều yêu cầu header `Authorization: Bearer <access_token>` (`401 Unauthorized` nếu không hợp lệ) và chỉ thao tác trên dữ liệu thuộc về người dùng hiện tại. Mọi mốc thời gian `created_at` được lưu và so sánh theo UTC, trả về định dạng ISO 8601 UTC (`...Z`).

### 15.1 `POST /api/history`

Lưu một phiên phân loại vào cơ sở dữ liệu của người dùng hiện tại.

- **Request JSON:**
  ```json
  {
    "label": "plastic",
    "confidence": 0.94,
    "quantity": 5,
    "unit": "item",
    "estimated_value": 2500,
    "filename": "bottle.jpg",
    "note": "Chai nước suối"
  }
  ```
  - Bắt buộc: `label`, `confidence`, `quantity`, `unit`.
  - Tùy chọn: `estimated_value` (`>= 0`), `filename` (tối đa 255 ký tự), `note` (tối đa 500 ký tự).
- **Response `201 Created`:**
  ```json
  {
    "id": 1,
    "user_id": 1,
    "label": "plastic",
    "confidence": 0.94,
    "quantity": 5.0,
    "unit": "item",
    "estimated_value": 2500,
    "recyclable": true,
    "filename": "bottle.jpg",
    "note": "Chai nước suối",
    "created_at": "2026-12-05T05:10:00Z"
  }
  ```
- **Lỗi:** `401` (chưa đăng nhập), `422` (dữ liệu không hợp lệ: `quantity <= 0`, `unit` sai, `label` sai, `confidence` ngoài `[0, 1]`, `estimated_value < 0`).

### 15.2 `GET /api/history`

Lấy danh sách lịch sử phân loại của người dùng hiện tại (mới nhất trước: `created_at DESC, id DESC`), hỗ trợ lọc và phân trang.

- **Query Parameters:**
  - `period`: `week | month | year | all` (mặc định `all`). Cửa sổ trượt theo UTC: `week` = 7 ngày gần nhất, `month` = 30 ngày gần nhất, `year` = 365 ngày gần nhất, `all` = toàn bộ.
  - `waste_type`: tùy chọn, thuộc 10 nhãn chuẩn (`battery`, `biological`, `cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`, `trash`).
  - `search`: tùy chọn, tìm kiếm không phân biệt hoa thường trên `label`, `filename`, `note`.
  - `page`: số nguyên `>= 1` (mặc định `1`).
  - `page_size`: số nguyên trong `[1, 100]` (mặc định `20`).
- **Response `200 OK`:**
  ```json
  {
    "items": [
      {
        "id": 1,
        "user_id": 1,
        "label": "plastic",
        "confidence": 0.94,
        "quantity": 5.0,
        "unit": "item",
        "estimated_value": 2500,
        "recyclable": true,
        "filename": "bottle.jpg",
        "note": "Chai nước suối",
        "created_at": "2026-12-05T05:10:00Z"
      }
    ],
    "total": 1,
    "page": 1,
    "page_size": 20,
    "total_pages": 1
  }
  ```

### 15.3 `GET /api/history/summary`

Tổng hợp tổng tiền tiết kiệm, thống kê tái chế, **Giỏ ve chai theo loại** (chỉ gom các loại có thể tái chế/thu gom, loại trừ `battery`, `biological`, `trash`) và chuỗi theo ngày (`daily_series`) cho biểu đồ.

- **Query Parameters:**
  - `period`: `week | month | year | all` (mặc định `all`).
  - `waste_type`: tùy chọn, thuộc 10 nhãn chuẩn.
  - `search`: tùy chọn, tìm kiếm không phân biệt hoa thường (hỗ trợ Unicode tiếng Việt) trên `label`, `filename`, `note` để giữ KPI/biểu đồ đồng bộ với bảng lịch sử.
  - `tz_offset_minutes`: tùy chọn, số nguyên trong `[-720, 840]` (mặc định `0` = UTC; ví dụ `420` cho `UTC+7` Việt Nam) dùng để gom nhóm cột ngày `daily_series` theo ngày lịch địa phương của client mà không ảnh hưởng cửa sổ trượt UTC của `period`.
- **Response `200 OK`:**
  ```json
  {
    "period": "month",
    "total_estimated_value": 16900,
    "total_sessions": 4,
    "recyclable_sessions": 3,
    "recyclable_rate": 0.75,
    "total_items": 8.0,
    "total_kg": 1.5,
    "scrap_basket": [
      {
        "label": "plastic",
        "session_count": 2,
        "total_items": 5.0,
        "total_kg": 1.5,
        "total_estimated_value": 14500
      },
      {
        "label": "metal",
        "session_count": 1,
        "total_items": 2.0,
        "total_kg": 0.0,
        "total_estimated_value": 2400
      }
    ],
    "daily_series": [
      {
        "date": "2026-12-05",
        "estimated_value": 16900,
        "sessions": 4
      }
    ]
  }
  ```
  - `recyclable_rate`: số thực trong `[0.0, 1.0]` (trả `0.0` khi `total_sessions == 0`).
  - `scrap_basket`: sắp xếp theo `total_estimated_value DESC, label ASC`; không chứa `battery`, `biological`, `trash`.
  - `daily_series`: sắp xếp tăng dần theo ngày `YYYY-MM-DD` (mặc định UTC hoặc đã dịch theo `tz_offset_minutes`).

### 15.4 `DELETE /api/history/{id}`

Xóa một bản ghi lịch sử. **Chỉ chủ sở hữu bản ghi mới được phép xóa.**

- **Response thành công:** `204 No Content` (body rỗng).
- **Lỗi:**
  - `401 Unauthorized`: chưa đăng nhập hoặc token không hợp lệ.
  - `403 Forbidden`: `{"detail": "Not authorized to delete this history record."}` (bản ghi tồn tại nhưng thuộc người dùng khác).
  - `404 Not Found`: `{"detail": "History record not found."}` (không tồn tại bản ghi).
  - `422 Unprocessable Entity`: `id` không phải số nguyên hợp lệ.

---

## 16. Biến môi trường bổ sung (Database, JWT, CORS)

| Biến môi trường | Mặc định | Ý nghĩa |
| --- | --- | --- |
| `DATABASE_URL` | `sqlite:///<PROJECT_ROOT>/backend/ecosort.db` | Chuỗi kết nối SQLAlchemy (hỗ trợ đường dẫn file SQLite hoặc `sqlite:///:memory:`). |
| `JWT_SECRET_KEY` | Giá trị dev-only cục bộ (bắt buộc đặt env thật khi deploy) | Khóa bí mật ký HS256 JWT (khuyến nghị >= 32 ký tự). Không commit khóa thật vào Git. |
| `JWT_EXPIRE_MINUTES` | `1440` (24 giờ) | Số nguyên dương: thời hạn sống của access token (phút). |
| `CORS_ALLOW_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Danh sách origin được phép gọi cross-origin, phân tách bởi dấu phẩy. |
| `FRONTEND_DIST_DIR` | `<PROJECT_ROOT>/frontend/dist` | Thư mục build tĩnh của Frontend (`index.html` + `assets/`). Khi tồn tại, FastAPI tự phục vụ SPA cùng origin (`python run_server.py` hoặc `uvicorn`) và gắn các HTTP security header cơ bản (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`), trong khi `/api/*` không khớp vẫn luôn trả JSON `404`. |
