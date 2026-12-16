# Ngày 2 – Chọn ResNet50 V4 cho đánh giá cuối

**16/12/2026. Chọn [V4, epoch 17](../checkpoints/resnet50_v4/best.pth)** theo macro F1 trên 1.221 ảnh xác thực. Mô hình nhận đúng 1.189 ảnh. Tập test vẫn dành cho ngày 3.

## So sánh checkpoint

| Mô hình | Epoch | Macro F1 | Accuracy | F1 trash | Số lỗi |
| --- | ---: | ---: | ---: | ---: | ---: |
| V4 | 17 | 96,81% | 97,38% | 88,42% | 32 |
| V2b | 17 | 96,60% | 97,05% | 88,42% | 36 |
| V2a | 14 | 96,27% | 96,56% | 90,32% | 42 |
| V1a | 19 | 94,13% | 94,51% | 86,67% | 67 |
| V0 | 15 | 93,73% | 94,19% | 85,11% | 71 |
| V3 | 16 | 93,60% | 94,02% | 84,21% | 73 |
| V1 | 12 | 93,12% | 93,69% | 81,63% | 77 |

[Toàn bộ số liệu và mã SHA-256](day2_comparison.csv) · [F1 theo lớp](day2_class_f1.csv) · [Đối chiếu các dự đoán sai](day2_errors.csv) · [Kết quả lựa chọn](day2_selection.json)

Mỗi lần chạy giữ checkpoint có accuracy validation cao nhất. Xếp hạng các checkpoint bằng macro F1, sau đó bằng accuracy. V3 lưu epoch 16 theo accuracy, trong khi macro F1 đạt đỉnh 93,69% ở epoch 17. Khác biệt này không thay đổi lựa chọn.

![Đường học trên validation](day2_curves.png)

## Bốn lần huấn luyện

- [V2a](resnet50_v2a/history.csv) mở layer4, giảm 25 lỗi so với V1a. F1 trash cao nhất trong bảy phiên bản.
- [V2b](resnet50_v2b/history.csv) mở layer3 và layer4, giảm thêm 6 lỗi so với V2a. Precision metal đạt 97,83%.
- [V3](resnet50_v3/history.csv) thay đổi độ sáng và tương phản ±10% trên train với bộ trích xuất đặc trưng cố định. Macro F1 thấp hơn V1a 0,53 điểm phần trăm.
- [V4](resnet50_v4/history.csv) kết hợp cách tinh chỉnh của V2b và tăng cường ảnh của V3. Khởi tạo từ ImageNet, huấn luyện đầu phân loại 5 epoch rồi tinh chỉnh 13 epoch. Loss validation thấp nhất ở epoch 15 và không giảm trong 3 epoch kế tiếp. Tổng thời gian các epoch là 40 phút 21 giây. [CodeCarbon](resnet50_v4/emissions.csv) ước tính toàn máy dùng 43,42 Wh, tương ứng 20,01 g CO₂e.

## Phân tích quyết định

V4 tăng 2,68 điểm phần trăm macro F1 và giảm 35 lỗi so với V1a. So với V2b, V4 sửa 10 lỗi, phát sinh 6 lỗi và cùng sai 26 ảnh. Lỗi hai chiều giấy–bìa giảm từ 11 xuống 6, thủy tinh–nhựa giảm từ 4 xuống 3. Số ảnh kim loại đúng giảm từ 90 còn 88 trên 93 ảnh. Precision metal V4 là 97,78%. Lớp trash có F1 thấp nhất của V4 với 42/45 ảnh đúng và 8 dương tính giả.

Chênh lệch macro F1 giữa V4 và V2b là +0,22 điểm phần trăm trước khi làm tròn từng chỉ số. Khoảng bootstrap 95% từ −0,62 đến +1,02 điểm phần trăm chứa 0. Phép tính dùng 10.000 lượt lấy mẫu có hoàn lại trong từng lớp, cùng chỉ số ảnh cho mọi mô hình. Mỗi cấu hình chỉ chạy một seed. Chưa thể kết luận V4 luôn tốt hơn V2b.

![Ma trận nhầm lẫn của V4](resnet50_v4/val_confusion_matrix.png)

Xem [32 ảnh sai](resnet50_v4/val_mistakes_examples/), [báo cáo từng lớp](resnet50_v4/val_classification_report.json) và [cấu hình](resnet50_v4/config.json). Dùng `python scripts/compare_day2.py` từ thư mục gốc để kiểm tra và tạo lại bảng, biểu đồ và kết quả lựa chọn khi đã có đủ bảy checkpoint và tệp validation.

**Ngày 3.** Dùng checkpoint đã chọn và xác minh SHA-256 theo `day2_selection.json` trước khi đánh giá test. Lệnh `--evaluate` của mã baseline chỉ nạp V0. Chưa thay checkpoint web.
