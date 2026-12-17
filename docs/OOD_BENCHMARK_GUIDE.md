# Hướng dẫn chuẩn bị bộ ảnh OOD (T10) & Benchmark ResNet50 (T18)

## 1. Lưu bộ ảnh OOD Việt Nam vào đâu? (T10)

Đặt ảnh vào thư mục `datasets/ood_vn_test/` theo **10 thư mục con chuẩn** của ResNet50:

```text
datasets/ood_vn_test/
├── battery/       # Pin
├── biological/    # Rác hữu cơ
├── cardboard/     # Bìa các tông
├── clothes/       # Quần áo
├── glass/         # Thủy tinh
├── metal/         # Kim loại
├── paper/         # Giấy
├── plastic/       # Nhựa
├── shoes/         # Giày dép
├── trash/         # Rác khác
└── manifest.csv   # Tự sinh bởi script bên dưới
```

> **Lưu ý:** Nếu bộ dataset bạn tìm được là **dataset gốc để train/val/test** (Garbage Classification V2 từ Kaggle, 10 lớp), hãy lưu vào `datasets/processed/gd_original/{train,val,test}/<10_classes>/` (hoặc ghi đường dẫn thư mục `original/` vào `datasets/original_path.txt` rồi chạy `src/split_dataset.py`).

### Sinh & kiểm tra manifest OOD

```powershell
.venv\Scripts\python.exe scripts\prepare_ood_manifest.py --init-dirs
```

Script sẽ kiểm tra định dạng ảnh, tính SHA-256, đếm số ảnh từng lớp và xuất `datasets/ood_vn_test/manifest.csv` (giữ nguyên các cột ghi chú thủ công `is_ambiguous`, `multi_object`, `context`, `notes` nếu bạn đã điền trước).

## 2. Chạy Benchmark & Đánh giá OOD (T18)

Chạy cho V0 (baseline) hoặc bất kỳ phiên bản nào (`v0`, `v1a`, `v1`, `v2a`, `v2b`, `v3`, `v4`) hoặc chỉ định `--checkpoint`:

```powershell
.venv\Scripts\python.exe scripts\benchmark_model.py --run v0 --warmup 5 --runs 30
.venv\Scripts\python.exe scripts\benchmark_model.py --run v4 --warmup 5 --runs 30
```

Kết quả được lưu tại `results/benchmark/<run_name>/`:
- `benchmark_summary.json` (kích thước model, số tham số, latency forward/end-to-end, kWh từ `emissions.csv` nếu có, metrics OOD)
- `benchmark_summary.md` (bảng tổng hợp Markdown)
- `ood_predictions.csv` & `ood_confusion_matrix.csv` (khi `datasets/ood_vn_test/` đã có ảnh)
