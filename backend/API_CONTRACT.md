# Hợp đồng API của Backend

## 1. Phạm vi

Tài liệu này mô tả hợp đồng mà backend hiện đang cung cấp; mã nguồn là nguồn sự thật (`backend/app/api/routes/predictions.py:60-88`, `backend/app/schemas/prediction.py:6-25`). OpenAPI JSON và Swagger UI của FastAPI có tại `/openapi.json` và `/docs`; cả hai đều trả HTTP 200 trong một lần kiểm tra HTTP cục bộ.

## 2. Origin

Backend không cấu hình CORS (tìm `cors|allow_origins` trong `backend/app` không ra kết quả nào). Client trên trình duyệt phải gọi API cùng origin với trang. Reverse proxy phải chuyển tiếp `/api/predict` và, nếu cần, `/health` mà không thay đổi; phải giữ nguyên `Content-Type` multipart cùng `boundary` của nó, và cho phép body request tối thiểu `MAX_UPLOAD_BYTES + 1 MiB` (`backend/app/core/config.py:7-8,85-86`; xem `backend/README.md` về cấu hình). Tài liệu này không quy định cấu hình proxy cụ thể.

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
| `predictions[].label` | Nhãn class. File class hiện tại liệt kê `cardboard`, `glass`, `metal`, `paper`, `plastic`, `trash` (`artifacts/resnet18_v2_classes.json:1-8`). |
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

Pipeline suy luận chuyển ảnh sang RGB, resize về `256`, cắt giữa về `224`, chuyển thành tensor, rồi chuẩn hóa với mean `[0.485, 0.456, 0.406]` và độ lệch chuẩn `[0.229, 0.224, 0.225]` (`backend/app/services/classifier.py:119-128,140-148`). Backend không áp dụng `exif_transpose`; metadata xoay EXIF không làm đổi hướng pixel mà model nhìn thấy (`backend/app/services/classifier.py:140-142`; `backend/README.md`). Việc client resize hoặc nén ảnh trước khi gửi có thể làm đổi kết quả dự đoán; mức độ ảnh hưởng chưa được đo.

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
