# STEP 5 – Huấn luyện ResNet50 V1 với Cross Entropy có trọng số

**Hoàn thành ngày 16/12/2026.** V1 nhận đúng **1.144/1.221 ảnh xác thực** ở epoch 12. So với V1a, V1 bỏ sót ít ảnh `trash` và `metal` hơn nhưng gán hai nhãn này cho nhiều ảnh thuộc lớp khác hơn. Macro F1 giảm 1,01 điểm phần trăm. Bước này chỉ dùng tập huấn luyện và tập xác thực.

## Thiết kế thực nghiệm

V1 giữ nguyên 9.802 ảnh huấn luyện của V1a, seed 42, ảnh 400 × 400, lật ngang và biến đổi affine. Cả hai dùng ResNet50 khởi tạo từ ImageNet, cố định bộ trích xuất đặc trưng và chỉ huấn luyện đầu phân loại bằng Adam. Mỗi batch gồm 8 ảnh, tích lũy gradient 4 bước, dùng 2 tiến trình đọc ảnh.

Trọng số của một lớp bằng **9.802 / (10 × số ảnh huấn luyện của lớp)**. Đã kiểm tra cả 10 trọng số trong [cấu hình](config.json) với số ảnh thực tế. Khi cập nhật mô hình, script chia tổng loss có trọng số cho tổng trọng số của các ảnh trong nhóm tích lũy. Loss trên tập xác thực vẫn dùng Cross Entropy thông thường.

## Kết quả trên cùng 1.221 ảnh xác thực

| Chỉ số | V1a, epoch 19 | V1, epoch 12 | V1 − V1a (điểm %) |
| --- | ---: | ---: | ---: |
| Accuracy | 94,51% | 93,69% | −0,82 |
| Macro F1 | 94,13% | 93,12% | −1,01 |
| Weighted F1 | 94,52% | 93,73% | −0,78 |
| F1 của trash | 86,67% | 81,63% | −5,03 |
| Precision của metal | 91,30% | 87,76% | −3,55 |

Chênh lệch được tính trước khi làm tròn. V1 sửa được 10 ảnh V1a dự đoán sai và phát sinh 20 lỗi mới. Hai mô hình cùng sai 57 ảnh và cùng đúng 1.134 ảnh. Số lỗi tăng từ **67 lên 77**. Xem [đối chiếu từng ảnh](val_changes_vs_v1a.csv) và [kết quả tổng hợp](val_comparison_vs_v1a.json).

## Các lớp có ít ảnh huấn luyện

| Lớp | Ảnh train | Trọng số | Đúng trên tập xác thực, V1a → V1 | Dương tính giả, V1a → V1 | Thay đổi F1 (điểm %) |
| --- | ---: | ---: | ---: | ---: | ---: |
| trash | 362 | 2,708 | 39 → 40 trên 45 | 6 → 13 | −5,03 |
| biological | 559 | 1,753 | 68 → 68 trên 69 | 0 → 1 | −0,72 |
| battery | 604 | 1,623 | 73 → 74 trên 75 | 2 → 2 | +0,68 |
| metal | 744 | 1,317 | 84 → 86 trên 93 | 8 → 12 | −0,76 |

Trong bốn lớp được tăng trọng số, chỉ `battery` tăng F1. V1 nhận đúng thêm tổng cộng 4 ảnh trong nhóm này nhưng nhận đúng ít hơn 14 ảnh ở sáu lớp còn lại.

- **Trash.** Recall tăng từ 86,67% lên 88,89%. Trong 53 ảnh V1 gán nhãn trash, có 13 ảnh thuộc lớp khác, gồm 6 ảnh giấy, 3 ảnh nhựa, 2 ảnh thủy tinh và 2 ảnh kim loại. Precision giảm từ 86,67% xuống 75,47%.
- **Metal.** Recall tăng từ 90,32% lên 92,47%. Trong 12 ảnh bị gán nhầm là kim loại có 7 ảnh thủy tinh. Precision giảm 3,55 điểm phần trăm.
- **Thủy tinh và nhựa.** Số lỗi hai chiều tăng từ 12 lên 16. Số ảnh nhựa bị nhận nhầm là thủy tinh tăng từ 9 lên 13, còn chiều ngược lại giữ nguyên 3 ảnh.

![Thay đổi precision, recall và F1 trên 10 lớp so với V1a](val_class_changes.png)

Xem [số liệu theo lớp](val_classes_vs_v1a.csv), [báo cáo phân loại V1](val_classification_report.json), [danh sách lỗi](val_mistakes.csv) và [77 ảnh dự đoán sai](val_mistakes_examples/).

![Ma trận nhầm lẫn V1 trên tập xác thực](val_confusion_matrix.png)

## Huấn luyện và kiểm tra checkpoint

- Mức học ban đầu là 0,001, giảm xuống 0,0002 ở epoch 10 và 0,00004 ở epoch 17. Validation loss thấp nhất là 0,18251 ở epoch 14. Ba epoch kế tiếp đều không thấp hơn mốc này, nên script dừng ở **epoch 17/20** theo cấu hình.
- Hai epoch 12 và 13 cùng đạt accuracy cao nhất. Script giữ epoch 12 vì đạt mốc này trước. Epoch 12 cũng có macro F1 cao nhất, với validation loss 0,19126.
- Đã nạp lại [best.pth](../../checkpoints/resnet50_v1/best.pth) và xác nhận [kết quả xác thực](val_metrics.json) khớp với [lịch sử](history.csv) và [ma trận nhầm lẫn](val_confusion_matrix.csv). [last.pth](../../checkpoints/resnet50_v1/last.pth) lưu epoch 17. Bộ trích xuất đặc trưng của cả hai checkpoint giống V1a. Tệp tổng hợp lưu SHA-256 của hai checkpoint.

![Đường học V1 trên 17 epoch](learning_curves.png)

Tổng thời gian 17 epoch trong nhật ký là **18 phút 52 giây**. [CodeCarbon](emissions.csv) ước tính toàn máy dùng 22,53 Wh, phát thải 10,38 g CO₂e với cấu hình Việt Nam. WSL đôi lúc không cung cấp tỷ lệ sử dụng GPU. Công suất GPU vẫn được ghi nhận và điện năng CPU được ước tính theo tải.

## Tái lập

Chạy từ thư mục gốc với môi trường ảo đã kích hoạt. Để huấn luyện lại, dùng thư mục dự án chưa có lịch sử và checkpoint V1 hoặc lưu riêng lần chạy này trước.

```bash
python scripts/measure_training.py --out results/resnet50_v1 -- \
    python -u src/train_resnet50_v1.py --batch-size 8 --accum-steps 4 --epochs 20 --workers 2
```

Để đánh giá lại checkpoint hiện tại trên tập xác thực, chạy riêng lệnh dưới đây.

```bash
python scripts/evaluate_validation.py --run v1 --batch-size 8 --workers 2 --examples 1221
```

Xem [nhật ký huấn luyện](../../logs/resnet50_v1.log) và [nhật ký xác thực](../../logs/resnet50_v1_val.log).

**Giới hạn và bước tiếp theo.** Thực nghiệm sử dụng một seed và chỉ có 45 ảnh xác thực thuộc lớp trash. STEP 6 sẽ đối chiếu V0, V1a và V1, ưu tiên macro F1 trên tập xác thực, sau đó xem accuracy và chỉ số từng lớp để chọn cấu hình cho V2.
