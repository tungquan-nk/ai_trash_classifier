# Phân loại rác với ResNet50
https://docs.google.com/document/d/1uSDeGTBcPFo8-GwNiNQdqh1TmLyqU2lMItQFQF8_gG8/edit?usp=sharing

**Tiếp tục dự án sau khi pull.** Đọc [quy tắc cho agent](AGENTS.md) và [nhật ký bàn giao](log.md) để biết bước đã hoàn thành, cấu hình đã chọn và việc tiếp theo. EcoSort và Streamlit mặc định dùng **V4 epoch 17** trên nhánh `feature/resnet50-day3`. Xem [báo cáo ngày 3](results/day3_summary.md) và [checkpoint V4](checkpoints/resnet50_v4/best.pth). V4 đạt accuracy 95,71% và macro F1 95,12% trên 1.236 ảnh test. Chưa có điểm OOD.

## Chạy V4

Từ thư mục gốc, sau khi cài môi trường, chọn một lệnh phù hợp bên dưới. Lệnh đầu dùng ảnh do bạn cung cấp. Xem [cài đặt FastAPI](backend/README.md) và [giao diện EcoSort](frontend/README.md) nếu dùng ứng dụng web.

```bash
python scripts/predict_day3.py anh.jpg
python -m streamlit run app.py
python -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000
```

## Tải mô hình và tái lập thí nghiệm

Xem [so sánh validation](results/day2_summary.md) và [hướng dẫn huấn luyện](configs/day2.md).

Để lấy toàn bộ checkpoint, cài Git LFS rồi chạy các lệnh sau. Nếu đã clone đúng nhánh, chỉ cần chạy `git lfs pull` trong repo.

```bash
git lfs install
git clone --branch feature/resnet50-day3 --single-branch https://github.com/tungquan-nk/ai_trash_classifier.git
cd ai_trash_classifier
git lfs pull
```

V0 và `checkpoints/resnet50_v4/best.pth` nằm trong Git thường. Các checkpoint còn lại dùng Git LFS. Các thư mục có hậu tố `_sanity` chỉ chứa lần chạy thử. Xem [nhật ký đã ẩn đường dẫn máy](results/run_logs/) nếu cần đối chiếu quá trình chạy.

## Hướng dẫn baseline V0

Nhánh `feat/resnet50-baseline` dùng PyTorch để phân loại một ảnh vào một trong 10 nhóm rác. Mô hình dùng ResNet50 đã học trên ImageNet, giữ cố định phần trích xuất đặc trưng và chỉ huấn luyện phần phân loại.

| Nhãn | Loại rác | Nhãn | Loại rác |
| --- | --- | --- | --- |
| `battery` | Pin | `metal` | Kim loại |
| `biological` | Rác hữu cơ | `paper` | Giấy |
| `cardboard` | Bìa các tông | `plastic` | Nhựa |
| `clothes` | Quần áo | `shoes` | Giày dép |
| `glass` | Thủy tinh | `trash` | Rác khác |

**Chạy riêng V0.** Nhánh này có sẵn [best.pth](checkpoints/resnet50_baseline/best.pth) ở epoch 15 và [báo cáo đánh giá](results/resnet50_baseline/test_metrics.json). Để phân loại ảnh, làm bước 1 rồi chuyển thẳng đến bước 4. Bạn có thể bỏ qua việc tải dữ liệu và huấn luyện.

[last.pth](checkpoints/resnet50_baseline/last.pth) lưu cả trạng thái huấn luyện ở epoch 20. Giữ nguyên tệp V0 để kiểm tra cấu hình ngày 1.

## 1. Cài đặt

Các lệnh dưới đây dùng Bash trên Linux hoặc WSL2 và Python 3.10. Chạy các lệnh từ thư mục gốc của dự án. Huấn luyện và đánh giá cả tập test cần GPU NVIDIA hỗ trợ CUDA. Dự đoán từng ảnh cũng chạy được trên CPU.

```bash
git clone --branch feat/resnet50-baseline --single-branch https://github.com/tungquan-nk/ai_trash_classifier.git
cd ai_trash_classifier
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### Chạy web hoặc dự đoán trên CPU

Trong môi trường ảo, cài các gói sau rồi chuyển tới bước 4.

```bash
python -m pip install torch==2.6.0 torchvision==0.21.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install numpy==2.2.6 pillow==12.3.0 scikit-learn==1.7.2 tensorboard==2.22.0 tqdm==4.70.1
```

### Huấn luyện hoặc đánh giá trên GPU

Nếu dùng GPU, chọn cấu hình này ở bước cài đặt. Cài PyTorch 2.6.0 và TorchVision 0.21.0 cho CUDA 12.6, sau đó cài các gói còn lại của môi trường đã dùng để huấn luyện.

```bash
python -m pip install torch==2.6.0 torchvision==0.21.0 --index-url https://download.pytorch.org/whl/cu126
python -m pip install -r requirements.txt
python src/check_gpu.py
```

Kiểm tra kết quả có `CUDA available: True` và `GPU computation: SUCCESS` trước khi huấn luyện.

## 2. Tải, kiểm tra và chia dữ liệu

Dự án dùng thư mục `original` của [Garbage Classification V2 trên Kaggle](https://www.kaggle.com/datasets/sumn2u/garbage-classification-v2/versions/12), phiên bản 12.

```bash
python src/download_dataset.py
python src/inspect_dataset.py
python src/split_dataset.py
```

1. `download_dataset.py` tải dữ liệu qua KaggleHub hoặc dùng bản đã lưu trong bộ nhớ đệm. Script ghi đường dẫn vào `datasets/dataset_path.txt`.
2. `inspect_dataset.py` kiểm tra ảnh và ghi thư mục đã chọn vào `datasets/original_path.txt`. Nếu có nhiều lựa chọn, nhập số tương ứng với `original`. Các đường dẫn trong [danh sách ảnh](results/dataset_analysis/dataset_manifest.csv) tính từ thư mục đã chọn. Xem danh sách ảnh lỗi tại `results/dataset_analysis/invalid_images.csv` trước khi chia.
3. `split_dataset.py` chia ảnh theo từng lớp với tỷ lệ 80/10/10 và seed 42. Kiểm tra `datasets/splits/split_statistics.csv` và `datasets/splits/leakage_report.json`. Giá trị `[]` nghĩa là không có ảnh trùng khớp từng byte giữa các tập.

| Thư mục trong `datasets/processed/gd_original/` | Số ảnh | Mục đích |
| --- | ---: | --- |
| `train/` | 9.802 | Lấy tối đa 1.000 ảnh mỗi lớp, còn 8.269 ảnh để học |
| `val/` | 1.221 | Chọn checkpoint và theo dõi quá trình học |
| `test/` | 1.236 | Đánh giá sau khi chọn checkpoint |

Script huấn luyện kiểm tra tên lớp và số ảnh ở bảng trên. Nếu đã có đủ ba thư mục, bỏ qua bước chia. Script sẽ dừng nếu thư mục đích đã tồn tại để tránh ghi đè dữ liệu.

## 3. Huấn luyện

**Chỉ làm bước này nếu muốn huấn luyện lại.** Bản clone đã có checkpoint, nên script sẽ ngăn ghi đè. Trước khi bắt đầu một lần huấn luyện mới, chuyển hai thư mục tham khảo sang vị trí riêng. Các lệnh dưới đây dành cho bản clone mới, khi hai thư mục `reference` chưa tồn tại.

```bash
mv checkpoints/resnet50_baseline checkpoints/reference
mv results/resnet50_baseline results/reference
```

Sau đó bắt đầu huấn luyện.

```bash
python src/train_resnet50_baseline.py --epochs 20 --batch-size 8 --accum-steps 4 --workers 2
```

Lần đầu chạy cần Internet để tải trọng số `IMAGENET1K_V1` nếu máy chưa có sẵn. Mô hình dùng ảnh RGB 400 × 400, chuẩn hóa theo ImageNet và chỉ tăng cường dữ liệu trên tập train. Bộ tối ưu Adam bắt đầu với tốc độ học 0,001. Mỗi lần cập nhật thường dùng 8 × 4 = 32 ảnh.

- Khi thiếu bộ nhớ GPU, thử `--batch-size 4 --accum-steps 8` cho một lần huấn luyện mới. Nếu gặp lỗi khi nạp dữ liệu bằng nhiều tiến trình, thử `--workers 0`.
- `checkpoints/resnet50_baseline/best.pth` lưu mô hình có accuracy cao nhất trên tập validation. `last.pth` lưu trạng thái sau epoch gần nhất. Quá trình học dừng sớm nếu validation loss không giảm trong 3 epoch liên tiếp.
- `results/resnet50_baseline/` chứa `config.json`, danh sách ảnh đã chọn trong `train_subset.json`, lịch sử `history.csv` và nhật ký TensorBoard.

Nếu lần chạy mới bị gián đoạn, tiếp tục từ `last.pth` với cùng cấu hình, kể cả tổng số epoch và phiên bản PyTorch. Checkpoint đi kèm repo đã hoàn thành cả 20 epoch nên `--resume` trên bản đó sẽ báo đã hoàn tất.

```bash
python src/train_resnet50_baseline.py --resume --epochs 20 --batch-size 8 --accum-steps 4 --workers 2
```

Để theo dõi trong lúc chạy, mở terminal thứ hai, kích hoạt môi trường ảo và chạy lệnh sau, rồi mở [TensorBoard](http://localhost:6006).

```bash
tensorboard --logdir results/resnet50_baseline/tensorboard
```

## 4. Phân loại một ảnh

Đặt ảnh cần thử tại `anh.jpg` hoặc thay bằng đường dẫn đến ảnh của bạn. Lệnh này chỉ cần `best.pth` và ảnh đầu vào. Chương trình tự chọn GPU nếu có, nếu không sẽ dùng CPU.

```bash
python src/train_resnet50_baseline.py --predict anh.jpg
```

Ví dụ với ảnh trong tập test sau bước 2, checkpoint tham khảo ở epoch 15 cho kết quả `biological: 97.46%` trên CPU.

```bash
python src/train_resnet50_baseline.py --predict datasets/processed/gd_original/test/biological/biological_172.jpg
```

Phần trăm là điểm softmax của lớp có điểm cao nhất cho ảnh đó. Để đo độ chính xác của mô hình trên nhiều ảnh, chạy bước 5.

### Tích hợp vào backend Python

Khởi chạy backend từ thư mục gốc của repo. Nạp mô hình một lần khi mỗi tiến trình khởi động, rồi gọi `classify(file)` cho từng tệp ảnh đã được backend kiểm tra. Hàm nhận một luồng tệp nhị phân như `request.files["image"].stream` trong Flask hoặc `upload.file` trong FastAPI.

```python
import torch
from PIL import Image
from src.train_resnet50_baseline import CLASSES, load_best, transform

device = "cuda" if torch.cuda.is_available() else "cpu"
model, _ = load_best(device)
preprocess = transform()

@torch.inference_mode()
def classify(file):
    with Image.open(file) as image:
        x = preprocess(image.convert("RGB")).unsqueeze(0).to(device)
    score, index = model(x).softmax(dim=1)[0].max(dim=0)
    return {"label": CLASSES[index.item()], "confidence": score.item()}
```

Backend có thể trả trực tiếp kết quả dạng JSON cho giao diện. Giá trị `confidence` nằm trong khoảng 0–1, ví dụ `{"label": "biological", "confidence": 0.9746}`.

## 5. Đánh giá trên tập test

Sau khi chuẩn bị dữ liệu và có `best.pth`, chạy lệnh sau để đánh giá toàn bộ 1.236 ảnh test.

```bash
python src/train_resnet50_baseline.py --evaluate
```

Chương trình in báo cáo và ghi các tệp sau vào `results/resnet50_baseline/`.

| Tệp | Cách đọc |
| --- | --- |
| `test_metrics.json` | Accuracy là tỷ lệ dự đoán đúng. Macro F1 tính trung bình F1 của 10 lớp với trọng số bằng nhau. Weighted F1 tính theo số ảnh thực tế của từng lớp. |
| `classification_report.json` | Precision, recall, F1 và số ảnh của từng lớp. |
| `confusion_matrix.png`, `confusion_matrix.csv` | Ma trận nhầm lẫn với hàng là nhãn thật, cột là nhãn dự đoán. Các hàng trong CSV theo thứ tự nhãn ở dòng tiêu đề. |

### Kết quả tham khảo

[Lịch sử huấn luyện](results/resnet50_baseline/history.csv) ghi lại 20 epoch. Mô hình ở epoch 15 dự đoán đúng 1.146 trong 1.236 ảnh test. Xem [báo cáo từng lớp](results/resnet50_baseline/classification_report.json) và [ma trận nhầm lẫn](results/resnet50_baseline/confusion_matrix.png).

| Accuracy | Macro F1 | Weighted F1 | F1 của lớp `trash` |
| ---: | ---: | ---: | ---: |
| 92,72% | 92,06% | 92,74% | 83,15% |

Kết quả có thể thay đổi giữa các lần huấn luyện. Ví dụ, trong lần đánh giá trên, mô hình nhận nhầm 14 trong 175 ảnh thủy tinh thành nhựa. Có thể kiểm tra ô hàng `glass`, cột `plastic` trong ma trận để đối chiếu sau khi huấn luyện lại.

## 6. Ứng dụng Web Fullstack (EcoSort AI)

Repo tích hợp sẵn Backend (FastAPI + SQLite + JWT + ResNet50 Baseline 10 lớp) tại `backend/` và Frontend (React + TypeScript + Vite + Tailwind) tại `frontend/`.

### Chuẩn bị môi trường
1. Cài đặt Python dependencies (từ thư mục gốc):
   ```bash
   pip install -r backend/requirements.txt
   ```
2. Build Frontend (yêu cầu Node.js >= 20):
   ```bash
   cd frontend
   npm install
   npm run build
   cd ..
   ```

### Chạy 1 lệnh (Single-origin server)
```bash
python run_server.py
```
Truy cập `http://127.0.0.1:8000` (API Docs: `/docs`, Health: `/health`, Predict: `POST /api/predict`).

### Chế độ phát triển (Dev 2 terminal)
- Backend: `uvicorn app.main:app --app-dir backend --reload --port 8000`
- Frontend: `cd frontend && npm run dev`

## Tài liệu tham khảo

Các [thí nghiệm gốc trên Garbage Dataset](https://github.com/sumn2u/garbage-dataset-experiments/tree/eddeaaaa595bf080ef3e3bf64d8ac7e4794237e5) là cơ sở tham khảo cho bản PyTorch này. Nếu muốn xem mã từ các notebook ResNet50, đặt bản clone của repo đó tại `references/garbage-dataset-experiments/` rồi chạy `python src/inspect_paper.py`. Bước này là tùy chọn.
