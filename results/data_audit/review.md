# STEP 2 – Đối chiếu ảnh gần trùng

**15/12/2026 — Giữ nguyên cách chia dữ liệu.** Đã xem 3/3 cặp mà pHash đánh dấu. Cả ba đều là cảnh báo nhầm.

Đã đọc đủ 12.259 ảnh với 12.259 mã SHA-256 khác nhau. Trong 25.592.670 cặp giữa các tập, có 3 cặp cách nhau tối đa 5 bit trên pHash 64 bit. Cả ba đều cách nhau 4 bit. Không có cặp nào giữa tập huấn luyện và tập kiểm thử đạt ngưỡng này.

## 1. Pin laptop

| Huấn luyện | Xác thực |
| --- | --- |
| [![battery_405](../../datasets/processed/gd_original/train/battery/battery_405.jpg)](../../datasets/processed/gd_original/train/battery/battery_405.jpg) | [![battery_345](../../datasets/processed/gd_original/val/battery/battery_345.jpg)](../../datasets/processed/gd_original/val/battery/battery_345.jpg) |
| battery_405.jpg | battery_345.jpg |

Hai viên pin laptop đều nằm chéo trên nền trắng. Ảnh 405 có tem mã vạch trắng ở đầu dưới trái. Ảnh 345 có ký hiệu CE ở vị trí này, cách bố trí chữ và góc chụp cũng khác.

## 2. Hộp giấy và chai thủy tinh

| Huấn luyện | Xác thực |
| --- | --- |
| [![cardboard_1333](../../datasets/processed/gd_original/train/cardboard/cardboard_1333.jpg)](../../datasets/processed/gd_original/train/cardboard/cardboard_1333.jpg) | [![glass_499](../../datasets/processed/gd_original/val/glass/glass_499.jpg)](../../datasets/processed/gd_original/val/glass/glass_499.jpg) |
| cardboard_1333.jpg | glass_499.jpg |

Hộp giấy đựng nước dừa có chữ BIO và hình quả dừa. Ảnh còn lại là chai thủy tinh xanh cổ dài. Hai vật thể khác nhau, cùng đứng giữa nền trắng.

## 3. Lon kim loại

| Xác thực | Kiểm thử |
| --- | --- |
| [![metal_158](../../datasets/processed/gd_original/val/metal/metal_158.jpg)](../../datasets/processed/gd_original/val/metal/metal_158.jpg) | [![metal_435](../../datasets/processed/gd_original/test/metal/metal_435.jpg)](../../datasets/processed/gd_original/test/metal/metal_435.jpg) |
| metal_158.jpg | metal_435.jpg |

Lon Bardahl có nhãn nhiều màu được chụp gần ngang tầm. Lon bạc trơn được chụp từ trên xuống, thấy rõ khoen mở nắp.

## Phạm vi kết luận

Đã xem cả hai ảnh gốc của từng cặp do pHash đánh dấu giữa các tập. Kết quả chỉ áp dụng cho ngưỡng đã chọn. Ảnh bị cắt, xoay hoặc chỉnh sửa mạnh vẫn có thể bị bỏ sót.

Cờ `manual_review_required` trong [báo cáo tự động](leakage_phash_report.json) ghi nhận yêu cầu xem ảnh tại thời điểm quét. [Kết luận đối chiếu](manual_review.json) xác nhận đã xem hết [các cặp nghi ngờ](suspected_pairs.csv). Không xóa, di chuyển hay thay nhãn ảnh.
