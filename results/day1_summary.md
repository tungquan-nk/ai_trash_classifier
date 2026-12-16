# STEP 8 – Hoàn thành ngày 1 và chuẩn bị ngày 2

**Ngày 16/12/2026, đã hoàn thành 10/10 công việc.** Chọn V1a làm chiến lược dữ liệu. Bắt đầu ngày 2 bằng V2a theo [hướng dẫn](../configs/day2.md) và [cấu hình đã kiểm tra](../configs/day2.json).

## Kết quả ngày 1

| Bước | Kết quả |
| --- | --- |
| 1 | Khóa [môi trường, dữ liệu và tiêu chí lựa chọn](../configs/day1.lock.json). |
| 2 | [Kiểm tra 3 cặp pHash nghi ngờ](data_audit/review.md). Cả 3 là cảnh báo nhầm. Giữ nguyên cách chia tập. |
| 3 | [V0](resnet50_baseline/val_analysis.md) đạt macro F1 93,73% trên 1.221 ảnh validation. |
| 4 | [V1a](resnet50_full_unweighted/val_analysis.md) đạt macro F1 94,13% trên cùng tập validation. |
| 5 | [V1](resnet50_v1/val_analysis.md) đạt macro F1 93,12% với Cross Entropy có trọng số. |
| 6 | [Tổng hợp và lựa chọn](day1_comparison.md) V1a với 9.802 ảnh và Cross Entropy không trọng số. |
| 7 | [Kiểm tra mã và chạy thử V2a](resnet50_v2a_sanity/sanity_report.md) thành công. |
| 8 | Chuẩn bị [lệnh chạy từng cấu hình](../scripts/run_day2.py), bổ sung V3 và chạy thử V2b cùng V3 lần lượt trên GPU. |

## Kiểm tra kỹ thuật trước ngày 2

Mỗi lần thử dùng 32 ảnh train và 16 ảnh validation, seed 42. Số liệu dưới đây lấy ở epoch cuối. V2a chạy ở STEP 7. V2b và V3 chạy ở STEP 8.

| Cấu hình | Epoch thử | Tensor thay đổi so với khởi tạo | Loss train | Loss validation |
| --- | ---: | --- | ---: | ---: |
| [V2a](resnet50_v2a_sanity/history.csv) | 2 | 4 ở đầu phân loại, 30 ở layer4 | 2,11795 | 2,31964 |
| [V2b](resnet50_v2b_sanity/history.csv) | 2 | 4 ở đầu phân loại, 57 ở layer3, 30 ở layer4 | 2,11795 | 2,31989 |
| [V3](resnet50_v3_sanity/history.csv) | 1 | 4 ở đầu phân loại | 2,32214 | 2,31763 |

Đã kiểm tra [trọng số, trạng thái Adam và SHA-256 của các checkpoint](day2_readiness.json). Cả ba lần thử kết thúc trên RTX 3050 Laptop 4 GB với loss hữu hạn. Nạp lại trên CPU cho đầu ra hữu hạn kích thước 16 × 10. Với cùng seed cho mỗi cặp ảnh, V3 thay đổi 32/32 ảnh train so với phép biến đổi của V1a. Đọc lại 16 ảnh validation cho các tensor giống hệt.

**Giới hạn.** Mỗi giai đoạn chỉ thực hiện một lần cập nhật. Các loss chạy thử chưa dùng để xếp hạng. Chưa chạy huấn luyện đầy đủ ngày 2 và chưa dùng tập kiểm thử ở STEP 8. Việc chọn V4 phụ thuộc kết quả validation đầy đủ của V2 và V3.
