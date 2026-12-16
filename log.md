# Nhật ký bàn giao dự án phân loại rác

## Bàn giao hiện tại

**16/12/2026 · Nhánh `feature/resnet50-improvements` · Ngày 1 đã hoàn thành 10/10 công việc.**

**Việc tiếp theo là huấn luyện đầy đủ V2a trong ngày 2.** V2a, V2b và V3 mới qua kiểm tra kỹ thuật. Chưa có kết quả huấn luyện đầy đủ của ba phiên bản này. Mô hình đang dùng cho ví dụ web là [V0](checkpoints/resnet50_baseline/best.pth).

V2a dùng chiến lược **V1a** với 9.802 ảnh train và Cross Entropy không trọng số. Khởi tạo ResNet50 từ ImageNet, học đầu phân loại tối đa 5 epoch rồi mở `layer4` tối đa 15 epoch. Tham số `--base v1a` chọn dữ liệu và hàm mất mát. Không cần checkpoint V1a để khởi chạy V2a.

### Sau khi pull

1. Đọc [AGENTS.md](AGENTS.md), kiểm tra nhánh và thay đổi cục bộ bằng `git status --short --branch`. Hướng dẫn clone trong README dành cho V0. Để tiếp tục thực nghiệm, làm việc trên `feature/resnet50-improvements`.
2. Trên máy mới, xem [cài đặt và chuẩn bị dữ liệu](README.md) và [cấu hình đã khóa](configs/day1.lock.json). Git có checkpoint V0 và danh sách ảnh V0. Môi trường `.venv/`, ảnh trong `datasets/`, nhật ký `logs/`, checkpoint V1a/V1 và các lần chạy thử nằm trên máy thực nghiệm. Giữ nguyên các tệp V0 tại vị trí hiện tại để kiểm tra cấu hình.
3. Từ thư mục gốc, sau khi đã có môi trường và dữ liệu, chạy các lệnh kiểm tra sau.

```bash
source .venv/bin/activate
python scripts/run_day2.py --check
nvidia-smi
```

Khi người dùng yêu cầu bắt đầu ngày 2, kiểm tra GPU đang rảnh và xem `results/resnet50_v2a/` cùng `checkpoints/resnet50_v2a/` để tránh chạy lại. Lệnh huấn luyện là `python scripts/run_day2.py --train v2a`. Script tự đánh giá checkpoint tốt nhất trên validation khi train thành công. Xem [cấu hình](configs/day2.json) và [cách chạy, đánh giá lại](configs/day2.md).

## Mốc đối chiếu trên 1.221 ảnh validation

| Phiên bản | Epoch chọn | Macro F1 | Accuracy | F1 trash | Precision metal |
| --- | ---: | ---: | ---: | ---: | ---: |
| V0 | 15 | 93,73% | 94,19% | 85,11% | 88,66% |
| **V1a** | **19** | **94,13%** | **94,51%** | **86,67%** | **91,30%** |
| V1 | 12 | 93,12% | 93,69% | 81,63% | 87,76% |

V1a nhận đúng 1.154 ảnh, hơn V0 bốn ảnh. Mỗi cấu hình mới chạy với seed 42. Chênh lệch nhỏ nên dùng V1a làm mốc đối chiếu. Kết quả test V0 trong README thuộc lần đánh giá riêng.

## Lịch sử

| Ngày | Bước | Kết quả và bằng chứng trên máy thực nghiệm |
| --- | --- | --- |
| 15/12/2026 | 1–2 | Khóa môi trường và cách chia tập. Cả 3 cặp pHash nghi ngờ đều là cảnh báo nhầm. Xem `results/data_audit/review.md`. |
| 15/12/2026 | 3 | Phân tích 71 lỗi V0 và độ nhạy ánh sáng của 159 ảnh nhựa. Xem `results/resnet50_baseline/val_analysis.md`. |
| 16/12/2026 | 4–6 | Huấn luyện V1a và V1, chọn V1a theo macro F1. Xem `results/day1_comparison.csv` và `results/day1_selection.json`. |
| 16/12/2026 | 7–8 | Chạy thử V2a, V2b và V3 trên RTX 3050 4 GB với 32 ảnh train và 16 ảnh validation. Xác minh checkpoint trong `results/day2_readiness.json`. Đã cập nhật Google Docs đến STEP 8. |

## Kế hoạch còn lại

- **Ngày 2** — V2a, V2b nếu đủ thời gian, V3 với độ sáng và tương phản ±10% trên train. Chọn thay đổi cho V4 dựa trên validation đầy đủ.
- **Ngày 3** — Đánh giá test mô hình đã chọn, kiểm tra ảnh ngoài phân phối, Grad-CAM, độ trễ, kích thước mô hình và tích hợp web.

Khi bàn giao, cập nhật phần đầu và thêm một dòng lịch sử. Ghi rõ kết quả nào đã có trên Git, kết quả nào chỉ có trên máy chạy và tình trạng đồng bộ báo cáo theo [AGENTS.md](AGENTS.md).
