# STEP 3 – Phân tích lỗi ResNet50 V0 trên tập validation

**Ngày 15/12/2026. V0 nhận đúng 1.150/1.221 ảnh (94,19%) và sai 71 ảnh.** Macro F1 đạt 93,73%. Ba cặp thủy tinh–nhựa, giấy–bìa và thủy tinh–kim loại chiếm 35/71 lỗi (49,30%) khi tính cả hai chiều.

Đã dùng `best.pth` ở epoch 15, batch 8, hai tiến trình đọc dữ liệu và GPU RTX 3050 Laptop 4 GB. Accuracy và macro F1 trùng với [lịch sử ở epoch 15](history.csv). Tập validation đã được dùng để chọn checkpoint. Kết quả phục vụ so sánh các phiên bản, không phải ước lượng độc lập trên tập test.

## Kết quả từng lớp

| Nhãn thật | Đúng / Tổng | Sai | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| battery | 73 / 75 | 2 | 96,05% | 97,33% | 96,69% |
| biological | 68 / 69 | 1 | 100,00% | 98,55% | 99,27% |
| cardboard | 131 / 141 | 10 | 93,57% | 92,91% | 93,24% |
| clothes | 189 / 189 | 0 | 99,47% | 100,00% | 99,74% |
| glass | 155 / 173 | 18 | 93,94% | 89,60% | 91,72% |
| metal | 86 / 93 | 7 | 88,66% | 92,47% | 90,53% |
| paper | 122 / 133 | 11 | 91,73% | 91,73% | 91,73% |
| plastic | 143 / 159 | 16 | 89,94% | 89,94% | 89,94% |
| shoes | 143 / 144 | 1 | 99,31% | 99,31% | 99,31% |
| trash | 40 / 45 | 5 | 81,63% | 88,89% | 85,11% |

Trong ma trận, hàng biểu thị nhãn thật và cột biểu thị dự đoán. Các ô ngoài đường chéo là lỗi.

![Ma trận nhầm lẫn V0 trên 1.221 ảnh validation](val_confusion_matrix.png)

## Các lỗi cần theo dõi

- **Trash có F1 thấp nhất.** Trong 5 ảnh bỏ sót, 3 ảnh thành plastic, 1 thành battery và 1 thành paper. Có 9 ảnh khác bị gán thành trash, gồm 3 paper, 2 glass, 2 metal và 2 plastic. Hai ảnh bàn chải và một ảnh nhiều bao bì mang nhãn trash nhưng được dự đoán là plastic. Cần kiểm tra quy ước phân biệt vật liệu với rác còn lại trước khi cân nhắc chỉnh nhãn.
- **Metal nhận 11 dự đoán dương tính giả.** Trong 97 dự đoán metal, 86 đúng. Có 8 ảnh glass và mỗi lớp battery, cardboard, paper có 1 ảnh bị nhầm thành metal. Một số ảnh thủy tinh chụp cận cảnh đáy chai, nắp, bề mặt bóng hoặc nhãn phản sáng.
- **Glass thường nhầm với plastic và metal.** Trong 18 ảnh glass sai, 8 thành plastic, 8 thành metal và 2 thành trash. Chiều ngược lại có 7 plastic thành glass và 1 metal thành glass. Một số ảnh chỉ cho thấy một phần chai hoặc hộp trong suốt.
- **Paper thường nhầm với cardboard hơn plastic.** Trong 11 ảnh paper sai, 4 thành cardboard, 3 trash, 2 battery, 1 clothes, 1 metal và 0 plastic. Chiều ngược có 7 cardboard và 2 plastic thành paper. Vùng giấy in màu và bìa mỏng dễ thiếu dấu hiệu về độ dày khi chụp gần.
- **Plastic có 16 lỗi.** Có 7 ảnh thành glass, 4 cardboard, 2 paper, 2 trash và 1 shoes. Hộp sữa chua, vỏ tuýp in chữ và chai trong suốt xuất hiện trong các lỗi. Các ảnh có cả nền trắng lẫn nền nhiều chi tiết.

Đã xem cả [71 ảnh dự đoán sai](val_mistakes_examples/). Có 8 lỗi với điểm softmax từ 90% trở lên. Đây là điểm của dự đoán sai, không phải xác suất đúng đã hiệu chỉnh. Bảng dưới ghi nhãn thật trước mũi tên.

| Ví dụ 1 | Ví dụ 2 | Ví dụ 3 |
| --- | --- | --- |
| ![Hộp sữa chua](val_mistakes_examples/plastic_as_cardboard_plastic_804.jpg) | ![Đáy chai](val_mistakes_examples/plastic_as_glass_plastic_1003.jpg) | ![Giấy vụn](val_mistakes_examples/paper_as_trash_paper_1001.jpg) |
| plastic → cardboard (98,70%) | plastic → glass (97,85%) | paper → trash (97,38%) |
| ![Chai thủy tinh](val_mistakes_examples/glass_as_metal_glass_1484.jpg) | ![Bàn chải](val_mistakes_examples/trash_as_plastic_trash_80.jpg) | ![Bìa](val_mistakes_examples/cardboard_as_paper_cardboard_623.jpg) |
| glass → metal (85,55%) | trash → plastic (83,86%) | cardboard → paper (91,00%) |

## Kiểm tra riêng độ nhạy với độ sáng trên 159 ảnh plastic

Các biến thể chỉ tồn tại trong bộ nhớ. Sau khi đưa ảnh về 400 × 400 pixel, nhân RGB với 0,8 hoặc 1,2 rồi giới hạn giá trị vào [0, 1] trước khi chuẩn hóa. Vùng viền rộng 40 pixel ở mỗi cạnh, giữ nguyên phần giữa 320 × 320 pixel. Mỗi dòng so với chính 159 ảnh gốc. Cột đổi nhãn bao gồm cả trường hợp đổi từ nhãn sai này sang nhãn sai khác.

| Điều kiện | Đúng | Recall plastic | Đổi nhãn | Đúng → Sai | Sai → Đúng |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ảnh gốc | 143 | 89,94% | 0 | 0 | 0 |
| Toàn ảnh × 0,8 | 144 | 90,57% | 5 | 1 | 2 |
| Toàn ảnh × 1,2 | 138 | 86,79% | 12 | 8 | 3 |
| Viền × 0,8 | 137 | 86,16% | 6 | 6 | 0 |
| Viền × 1,2 | 137 | 86,16% | 8 | 7 | 1 |

**Diễn giải.** Tăng độ sáng toàn ảnh làm giảm 5 dự đoán đúng. Thay đổi riêng viền làm giảm 6 dự đoán đúng ở mỗi mức. Viền có thể chứa chính vật thể và thao tác có thể tạo đường biên nhân tạo. Chưa thể kết luận mô hình phụ thuộc riêng vào nền. Chỉ số ở đây là recall của plastic trong phép thử bổ sung, tách khỏi chỉ số V0 trên ảnh gốc.

## Đề xuất cho các bước sau

1. **V1a và V1.** Giữ nguyên tiền xử lý và augmentation để đo riêng tác động của số lượng ảnh và trọng số lớp. So sánh macro F1 trên validation, đồng thời theo dõi F1 trash, precision metal, số lỗi glass ↔ plastic và paper ↔ cardboard.
2. **V3.** Thử riêng biến đổi nhẹ độ sáng và tương phản trên train, giữ nguyên validation. So sánh với cấu hình nền đã chọn trước khi phối hợp nhiều thay đổi. Thử một cấu hình riêng hạn chế cắt mất cổ chai, mép hộp và nắp. Với giả thuyết về nền, cần tách vùng vật thể hoặc dùng ảnh cùng vật thể trên các nền khác nhau.
3. **Kiểm tra nhãn.** Ưu tiên xem lại ảnh bao bì và đồ dùng bằng nhựa dễ lẫn giữa trash và plastic. Chưa sửa nhãn, thay đổi split hoặc huấn luyện lại.

## Tái lập và đối chiếu

Chạy từ thư mục dự án trong môi trường đã khóa. Lệnh đầu lưu tất cả ảnh sai. Lệnh thứ hai kiểm tra dự đoán trên ảnh nhựa gốc khớp với lần đánh giá chính trước khi ghi kết quả bổ sung.

```bash
source .venv/bin/activate
python scripts/evaluate_validation.py --run v0 --batch-size 8 --workers 2 --examples 1221
python scripts/probe_plastic_validation.py
```

[Chỉ số chính](val_metrics.json) · [Báo cáo từng lớp](val_classification_report.json) · [Ma trận dạng CSV](val_confusion_matrix.csv) · [Chi tiết 71 lỗi](val_mistakes.csv) · [Thử nghiệm độ sáng](val_plastic_probe.json) · [Dự đoán cho từng biến thể](val_plastic_probe.csv)
