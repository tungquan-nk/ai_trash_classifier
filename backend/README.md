# AI Trash Classifier Backend

Dịch vụ FastAPI này nhận một ảnh và trả về các nhãn rác có điểm cao nhất từ
bộ phân loại ResNet50 V2 đã được cấu hình (hoặc ResNet18 qua `MODEL_ARCH`). Model được nạp một lần khi ứng dụng
khởi động và được dùng lại cho các request dự đoán.

## Cài đặt

Đã phát triển và kiểm tra với Python 3.11.5 trên Windows 10.

Từ thư mục gốc của project, tạo và kích hoạt môi trường ảo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Trên macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

Cài các dependency của backend, chạy từ thư mục gốc của project:

```bash
python -m pip install -r backend/requirements.txt
```

File requirements ghim `torch==2.15.0` và `torchvision==0.29.2`. Mặc định của
nhóm là bản CPU. Không tự chuyển sang bản CUDA và không trộn bản CPU với bản
CUDA.

## Cấu hình

Đường dẫn model tương đối được tính từ thư mục gốc của project; đường dẫn tuyệt
đối được giữ nguyên.

| Biến môi trường | Mặc định | Ý nghĩa |
| --- | --- | --- |
| `MODEL_ARCH` | `resnet50_baseline` | Kiến trúc model (`resnet50_baseline`, `resnet50` hoặc `resnet18`). |
| `MODEL_CHECKPOINT_PATH` | `checkpoints/resnet50_baseline/best.pth` | File checkpoint ResNet50 Baseline (10 lớp). |
| `MODEL_CLASSES_PATH` | `results/resnet50_baseline/classes.json` | Danh sách JSON các nhãn của model, theo thứ tự chỉ số đầu ra. |
| `MODEL_DEVICE` | `auto` | Chọn thiết bị: `auto`, `cpu` hoặc `cuda`. |
| `MODEL_TOP_K` | `3` | Số nguyên dương: số dự đoán được yêu cầu. |
| `MAX_UPLOAD_BYTES` | `10 MiB` | Số nguyên dương: giới hạn kích thước file ảnh tải lên. |

Giới hạn ảnh sau khi giải mã là 10,000 pixel chiều rộng, 10,000 pixel chiều
cao và tổng cộng 25,000,000 pixel. Toàn bộ body của request `/api/predict` bị
giới hạn ở `MAX_UPLOAD_BYTES + 1 MiB` để chừa chỗ cho phần khung multipart và
header của từng part. Middleware đếm số byte body thực tế nhận được, kể cả khi
thiếu `Content-Length`; `Content-Length` chỉ dùng để từ chối sớm. Body của
request được ghi ra file tạm sau khi vượt 1 MiB trong bộ nhớ.

### Đổi file model

Phải đổi `MODEL_CHECKPOINT_PATH` và `MODEL_CLASSES_PATH` cùng lúc để chúng trỏ
tới một checkpoint và một danh sách class khớp nhau. Backend chỉ nạp đúng các
đường dẫn đã cấu hình: không tự chuyển sang file khác và không tự chọn
checkpoint mới nhất. Danh sách class JSON là ánh xạ duy nhất từ chỉ số đầu ra
của model sang nhãn: `classes[index]`. Giữ nguyên thứ tự như lúc tạo ra cho
model; backend không sắp xếp lại. Kích thước lớp đầu ra của bộ phân loại được
lấy từ độ dài danh sách JSON, và nếu checkpoint không nạp được với kích thước
đó thì khởi động thất bại.

### Chọn thiết bị

`MODEL_DEVICE=auto` chọn CUDA khi PyTorch báo CUDA khả dụng, ngược lại chọn
CPU. `MODEL_DEVICE=cuda` làm khởi động thất bại nếu CUDA không khả dụng. Đường
chạy CUDA chưa được kiểm chứng trên máy nào của nhóm; hãy xác nhận có GPU và
driver tương thích trước khi chọn.

## Chạy server

Từ thư mục gốc của project, khi môi trường ảo đang được kích hoạt:

```bash
python -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
```

Tài liệu API tương tác ở `http://127.0.0.1:8000/docs`.

### Hành vi khi khởi động

Ứng dụng nạp model một lần trong lifespan khởi động, trước khi phục vụ
request. Nó không nạp model bên trong request dự đoán. Nếu nạp thất bại thì
khởi động thất bại và tiến trình không phục vụ request nào.

Với lệnh Uvicorn ở trên, khởi động thất bại thoát với mã `3` khi có ngoại lệ
ném ra trong lifespan, gồm `ModelFileError`, `ModelLoadError` hoặc
`ModelConfigurationError`. Lỗi cấu hình ném ra lúc import `config.py` thoát với
mã `1`; gồm cả các giá trị sai của `MODEL_DEVICE`, `MODEL_TOP_K` hoặc
`MAX_UPLOAD_BYTES`.

## Endpoint

### `GET /health`

Trả `200` với:

```json
{"status": "ok"}
```

### `POST /api/predict`

Gửi `multipart/form-data` với ảnh nằm trong field `file`. Response thành công
chứa tên file gốc và tối đa `MODEL_TOP_K` dự đoán:

```json
{"filename": "Cardboard_115.jpg", "predictions": [{"label": "cardboard", "confidence": 0.9999860525131226}, {"label": "glass", "confidence": 6.912132903380552e-06}, {"label": "plastic", "confidence": 6.756355105608236e-06}]}
```

`MODEL_TOP_K` mặc định là `3`. Số phần tử trả về bị cắt theo số nhãn trong
class JSON; ví dụ `MODEL_TOP_K=10` với sáu class trả về sáu dự đoán. Các dự
đoán được sắp theo confidence giảm dần.

### Response lỗi

Lỗi dùng một đối tượng JSON có chuỗi `detail`.

| Status | `detail` | Khi nào xảy ra |
| --- | --- | --- |
| `400` | `Uploaded file is empty.` | File tải lên không có byte nào. |
| `400` | `Uploaded file is not a valid image.` | Các byte tải lên không giải mã được thành ảnh. |
| `413` | `Image exceeds the upload size limit.` | File ảnh lớn hơn `MAX_UPLOAD_BYTES`. |
| `413` | `Image dimensions exceed the supported limits.` | Ảnh sau khi giải mã vượt giới hạn chiều rộng, chiều cao hoặc tổng số pixel. |
| `413` | `Request body exceeds the total upload size limit.` | Toàn bộ body của request `/api/predict` vượt `MAX_UPLOAD_BYTES + 1 MiB`. |
| `422` | `Request is missing required fields or is malformed.` | Thiếu field `file` bắt buộc hoặc request sai định dạng. |
| `500` | `Internal server error.` | Có lỗi bất ngờ ở server; chi tiết được ghi log phía server. |
| `503` | `Prediction is unavailable: the model is not loaded.` | Trạng thái phòng vệ nội bộ khi gọi dự đoán mà model chưa được nạp. |

Response `503` là trạng thái phòng vệ nội bộ. Vì khởi động theo kiểu fail-fast
nên không kỳ vọng nó xảy ra khi server đang chạy. Client nên xử lý nó bằng
cách xử lý lỗi `5xx` chung, không cần logic riêng cho `503`.

Các ngoại lệ HTTP khác, gồm đường dẫn không tồn tại hoặc method không được hỗ
trợ, đi qua handler ngoại lệ HTTP: handler giữ nguyên status và trả chuỗi
detail của ngoại lệ trong cùng định dạng JSON.

## Tiền xử lý ảnh

Khi suy luận, backend áp dụng pipeline sau:

`convert("RGB")` -> `Resize(256)` -> `CenterCrop(224)` -> `ToTensor()` ->
`Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])`.

Pipeline này khớp với tiền xử lý đánh giá có tính xác định trong code huấn
luyện và với tiền xử lý trong app của project. Backend không áp dụng
`exif_transpose`; với ảnh có hướng xoay lưu trong metadata EXIF, model nhìn
thấy ảnh theo hướng pixel đã lưu. Việc thay đổi hành vi này do nhóm AI quyết
định.

## Ví dụ reverse proxy Nginx

Với `MAX_UPLOAD_BYTES` mặc định là 10 MiB, `client_max_body_size 11m` cho phép
file 10 MiB cộng với phần dư 1 MiB của body request mà ứng dụng chừa ra. Ứng
dụng vẫn tự áp giới hạn tổng body của nó. Nếu `MAX_UPLOAD_BYTES` thay đổi, hãy
đặt giới hạn ở proxy ít nhất bằng `MAX_UPLOAD_BYTES + 1 MiB`.

Các thiết lập timeout của proxy giúp hạn chế việc client chậm chiếm tài
nguyên.

```nginx
location / {
    client_max_body_size 11m;
    client_body_timeout 15s;
    proxy_read_timeout 60s;
    proxy_pass http://127.0.0.1:8000;
}
```

## Test

Khi môi trường ảo ở thư mục gốc của project đang được kích hoạt, chạy từ thư
mục gốc của project:

```bash
python -m pytest backend/tests
```

Từ `backend/` trên Windows, dùng:

```powershell
..\.venv\Scripts\python.exe -m pytest tests
```

Test dùng checkpoint thật mặc định bị bỏ qua. Để bật, đặt
`RUN_REAL_MODEL_TESTS=1`:

PowerShell, từ thư mục gốc của project:

```powershell
$env:RUN_REAL_MODEL_TESTS = "1"
python -m pytest backend/tests/test_real_model.py -v
Remove-Item Env:RUN_REAL_MODEL_TESTS
```

Hãy gỡ biến này sau lần chạy đó để lệnh `pytest` về sau không vô tình chạy
test model thật.

bash, từ thư mục gốc của project:

```bash
RUN_REAL_MODEL_TESTS=1 python -m pytest backend/tests/test_real_model.py -v
```

Test này cần các file ảnh trong `datasets/split_v2/test/<class>/`. Các file ảnh
dataset bị Git bỏ qua, nên chúng phải có sẵn trong bản checkout trên máy.

## Giới hạn đã biết

- Backend này không cấu hình CORS.
- Đường chạy CUDA chưa được kiểm chứng trên máy nào của nhóm; hãy xác nhận có
  GPU và driver trước khi dùng.
- Việc dùng đồng thời mới được kiểm tra nhẹ với bốn request song song. Không có
  lock quanh bước suy luận, và đây không phải bảo đảm về khả năng chịu tải.
