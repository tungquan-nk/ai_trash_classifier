# Nhật ký bàn giao dự án phân loại rác

## Bàn giao hiện tại

**16/12/2026 · feature/resnet50-day3 · Ngày 1 và 2 đã hoàn thành.**

Đã khóa V4 epoch 17 theo validation và kiểm tra 7 mô hình trên 1.236 ảnh test. V4 đúng 1.183, accuracy 95,71%, macro F1 95,12%. Không chọn lại theo test. Xem `configs/day3.lock.json` và `results/day3/test/comparison.csv`. Đã hoàn thành Grad-CAM, benchmark, tích hợp V4 và báo cáo. [Tổng kết ngày 3](results/day3_summary.md) có hướng dẫn tái lập. Google Docs và checklist đã đồng bộ. **Còn chờ ảnh OOD độc lập cho T10/T18**. Chưa có điểm OOD. TTA và multi-seed là tùy chọn đã bỏ qua.

V2a dùng chiến lược **V1a** với 9.802 ảnh train và Cross Entropy không trọng số. Khởi tạo ResNet50 từ ImageNet, học đầu phân loại tối đa 5 epoch rồi mở `layer4` tối đa 15 epoch. Tham số `--base v1a` chọn dữ liệu và hàm mất mát. Không cần checkpoint V1a để khởi chạy V2a.

### Sau khi pull

1. Đọc [AGENTS.md](AGENTS.md), kiểm tra nhánh và thay đổi cục bộ bằng `git status --short --branch`. Nhánh ngày 3 được tạo từ main tại b4a8099, đã bao gồm mã ngày 1–2.
2. Trên máy mới, xem [cài đặt và chuẩn bị dữ liệu](README.md) và [cấu hình đã khóa](configs/day1.lock.json). Cài Git LFS và chạy `git lfs pull` để lấy đầy đủ checkpoint. Môi trường `.venv/`, tập ảnh `datasets/` và nhật ký gốc `logs/` nằm trên máy thực nghiệm. Giữ nguyên các tệp V0 tại vị trí hiện tại để kiểm tra cấu hình.
3. Từ thư mục gốc, sau khi đã có môi trường và dữ liệu, chạy các lệnh kiểm tra sau.

```bash
source .venv/bin/activate
python scripts/verify_day3.py
nvidia-smi
```

Xem [tổng kết ngày 2](results/day2_summary.md) và [nhật ký đã ẩn đường dẫn máy](results/run_logs/). Đối chiếu [cấu hình](configs/day2.json) và [cách chạy, đánh giá lại](configs/day2.md) trước khi mở một lần chạy mới.

## Mốc đối chiếu trên 1.221 ảnh validation

| Phiên bản | Epoch chọn | Macro F1 | Accuracy | F1 trash | Precision metal |
| --- | ---: | ---: | ---: | ---: | ---: |
| V0 | 15 | 93,73% | 94,19% | 85,11% | 88,66% |
| **V1a** | **19** | **94,13%** | **94,51%** | **86,67%** | **91,30%** |
| V1 | 12 | 93,12% | 93,69% | 81,63% | 87,76% |
| V2a | 14 | 96,27% | 96,56% | 90,32% | 97,78% |
| V2b | 17 | 96,60% | 97,05% | 88,42% | 97,83% |
| V3 | 16 | 93,60% | 94,02% | 84,21% | 87,88% |
| **V4** | **17** | **96,81%** | **97,38%** | **88,42%** | **97,78%** |

V1a nhận đúng 1.154 ảnh, hơn V0 bốn ảnh. Mỗi cấu hình mới chạy với seed 42. Chênh lệch nhỏ nên dùng V1a làm mốc đối chiếu. Kết quả test V0 trong README thuộc lần đánh giá riêng.

## Lịch sử

| Ngày | Bước | Kết quả và bằng chứng trên máy thực nghiệm |
| --- | --- | --- |
| 15/12/2026 | 1–2 | Khóa môi trường và cách chia tập. Cả 3 cặp pHash nghi ngờ đều là cảnh báo nhầm. Xem `results/data_audit/review.md`. |
| 15/12/2026 | 3 | Phân tích 71 lỗi V0 và độ nhạy ánh sáng của 159 ảnh nhựa. Xem `results/resnet50_baseline/val_analysis.md`. |
| 16/12/2026 | 4–6 | Huấn luyện V1a và V1, chọn V1a theo macro F1. Xem `results/day1_comparison.csv` và `results/day1_selection.json`. |
| 16/12/2026 | 7–8 | Chạy thử V2a, V2b và V3 trên RTX 3050 4 GB với 32 ảnh train và 16 ảnh validation. Xác minh checkpoint trong `results/day2_readiness.json`. Đã cập nhật Google Docs đến STEP 8. |
| 16/12/2026 | Ngày 2, bước 1–3 | Đã kiểm tra ba lần huấn luyện đầy đủ do người dùng chạy. Macro F1 validation của V2a, V2b, V3 lần lượt là 96,27%, 96,60%, 93,60%. Xem `results/resnet50_<phiên bản>/val_metrics.json`. |
| 16/12/2026 | Ngày 2, bước 4–5 | V4 giảm 4 lỗi so với V2b. Khoảng bootstrap 95% của chênh lệch macro F1 chứa 0. Xem `results/day2_summary.md` trên máy chạy. Đã đồng bộ Google Docs. |
| 16/12/2026 | Bàn giao Git | Đóng gói mã, kết quả ngày 1–2 và checkpoint kể cả chạy thử. V0 và V4 best dùng Git thường, các checkpoint khác dùng Git LFS. |
| 16/12/2026 | Ngày 3, bước 1–2 | Khóa 7 SHA-256, bỏ qua TTA và multi-seed. Đánh giá test riêng tại results/day3/test/. |
| 16/12/2026 | Ngày 3, bước 3–4 | 12 ca Grad-CAM trên validation, 5 lỗi được sửa. Độ trễ trung vị V4 11,39 ms GPU, 133,97 ms CPU. Xem results/day3/benchmark.csv. |
| 16/12/2026 | Ngày 3, bước 5 | FastAPI và Streamlit nạp V4. 157 kiểm thử backend đạt. Xác minh 8.652 dự đoán, đồng bộ báo cáo Google Docs và bảng tiến độ. Chương 5 LaTeX đã kiểm tra cấu trúc, chưa biên dịch PDF. |

## Kế hoạch còn lại

- Khi có bộ 30–50 ảnh tự chụp đã gán nhãn, làm theo phần OOD trong báo cáo ngày 3. Không sử dụng ảnh test thay thế. Chỉ cập nhật T18 sau khi có kết quả độc lập.

Khi bàn giao, cập nhật phần đầu và thêm một dòng lịch sử. Ghi rõ kết quả nào đã có trên Git, kết quả nào chỉ có trên máy chạy và tình trạng đồng bộ báo cáo theo [AGENTS.md](AGENTS.md).
