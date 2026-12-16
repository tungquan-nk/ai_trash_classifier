# Ngày 2 – Huấn luyện và đánh giá ResNet50

**Bắt đầu với V2a.** [Cấu hình ngày 2](day2.json) dùng chiến lược V1a đã chọn ở STEP 6. Mỗi lần chạy khởi tạo lại từ ImageNet, dùng 9.802 ảnh train, Cross Entropy không trọng số, Adam, seed 42 và ảnh 400 × 400. Giữ nguyên 1.221 ảnh validation. Để dành tập test cho đánh giá cuối.

## Khởi chạy

Trong WSL, từ thư mục gốc dự án, kiểm tra môi trường và bảo đảm không có tác vụ huấn luyện khác dùng RTX 3050.

```bash
source .venv/bin/activate
python scripts/run_day2.py --check
nvidia-smi
```

`--check` đối chiếu môi trường, cách chia tập và các tệp V0 với [cấu hình đã khóa](day1.lock.json), sau đó in các giai đoạn dự kiến. Để bắt đầu lần huấn luyện đầy đủ đầu tiên, chạy lệnh sau.

```bash
python scripts/run_day2.py --train v2a
```

[Script điều phối](../scripts/run_day2.py) đọc JSON, chạy một mô hình, ghi log và ước tính điện năng bằng CodeCarbon. Khi huấn luyện thành công, script nạp `best.pth` và tự đánh giá trên validation. Chờ lệnh kết thúc trước khi chạy cấu hình tiếp theo.

| Lần chạy | Cách huấn luyện | Batch × tích lũy | Lệnh |
| --- | --- | --- | --- |
| V2a | Mở layer4 sau giai đoạn học đầu phân loại | 4 × 8 | `python scripts/run_day2.py --train v2a` |
| V2b, nếu đủ thời gian | Mở layer3 và layer4 sau giai đoạn đầu | 4 × 8 | `python scripts/run_day2.py --train v2b` |
| V3 | Cố định bộ trích xuất đặc trưng, thử tăng cường ánh sáng | 8 × 4 | `python scripts/run_day2.py --train v3` |
| V4 | Tinh chỉnh layer3 và layer4 như V2b, thêm ColorJitter của V3 | 4 × 8 | `python scripts/run_day2.py --train v4` |

## Điều kiện so sánh

- [V2a và V2b](../src/train_resnet50_v2.py) học đầu phân loại tối đa 5 epoch với tốc độ học 0,001. Trong tối đa 15 epoch tiếp theo, tốc độ ban đầu là 0,0001 cho đầu phân loại và 0,00001 cho các tầng được mở. Thống kê BatchNorm giữ nguyên.
- [V3](../src/train_resnet50_v3.py) giữ thiết lập của V1a trong tối đa 20 epoch. Trên ảnh train, sau biến đổi hình học và trước chuẩn hóa, ColorJitter lấy riêng hệ số độ sáng và tương phản trong khoảng 0,9–1,1. Đây là mức thử ban đầu dựa trên phân tích độ nhạy của ảnh nhựa ở STEP 3. Vì hai yếu tố thay đổi cùng lúc, cần thử tách riêng nếu muốn xác định tác động từng yếu tố.
- Mỗi giai đoạn có thể dừng sớm sau 3 epoch liên tiếp không giảm loss validation. Checkpoint tốt nhất của mỗi lần chạy được giữ theo accuracy validation. Khi so sánh các phiên bản, ưu tiên macro F1 rồi xét accuracy, F1 của trash, precision và recall của metal cùng các lỗi nhầm thủy tinh–nhựa và giấy–bìa.
- Mốc V1a đạt macro F1 94,13%, accuracy 94,51%, F1 của trash 86,67% và precision của metal 91,30%. Chọn thay đổi cho V4 sau khi có kết quả validation đầy đủ của các lần thử ngày 2.

## Tệp đầu ra và khôi phục đánh giá

Với V2a, nhật ký nằm ở `logs/resnet50_v2a.log` và `logs/resnet50_v2a_val.log`. Thư mục `checkpoints/resnet50_v2a/` lưu `best.pth` và `last.pth`. Trong `results/resnet50_v2a/`, xem `config.json`, `history.csv`, `emissions.csv`, `val_metrics.json`, `val_classification_report.json`, `val_confusion_matrix.png` và `val_mistakes.csv`. Thay tên bằng `resnet50_v2b` hoặc `resnet50_v3` cho hai lần chạy khác.

Nếu đã có checkpoint và chỉ cần đánh giá lại, dùng lệnh tương ứng.

```bash
python scripts/evaluate_validation.py --run v2a --batch-size 4 --workers 2 --examples 1221
python scripts/evaluate_validation.py --run v2b --batch-size 4 --workers 2 --examples 1221
python scripts/evaluate_validation.py --run v3 --batch-size 8 --workers 2 --examples 1221
python scripts/evaluate_validation.py --run v4 --batch-size 4 --workers 2 --examples 1221
```

Chế độ `--sanity` dùng 32 ảnh train và 16 ảnh validation, lưu riêng với đuôi `_sanity`. Script từ chối ghi đè nếu có lịch sử hoặc checkpoint trùng tên. Khi chạy lại từ đầu, lưu riêng cả thư mục kết quả, checkpoint và log cũ trước.

## Tổng hợp cuối ngày

Chạy `python scripts/compare_day2.py` trên máy có đủ checkpoint và kết quả validation của V0, V1a, V1, V2a, V2b, V3 và V4. Script kiểm tra các tệp dự đoán sai, ma trận nhầm lẫn và chỉ số checkpoint. Xem `results/day2_selection.json` để lấy đường dẫn checkpoint đã chọn cùng SHA-256. Lần chạy ngày 16/12/2026 chọn V4 tại epoch 17.
