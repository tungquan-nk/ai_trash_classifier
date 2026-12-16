# STEP 4 – ResNet50 V1a trên toàn bộ tập huấn luyện

**Hoàn thành ngày 16/12/2026.** V1a ở epoch 19 nhận đúng **1.154/1.221 ảnh validation**, nhiều hơn V0 bốn ảnh. Macro F1 tăng **0,40 điểm phần trăm**. Chưa thể kết luận bỏ giới hạn số ảnh mỗi lớp luôn tốt hơn qua một lần huấn luyện với seed 42.

## Thay đổi so với V0

V1a dùng toàn bộ 9.802 ảnh, gồm 8.269 ảnh cũ và thêm 1.533 ảnh. Sáu lớp được bổ sung gồm clothes (+513), glass (+388), plastic (+277), shoes (+159), cardboard (+128) và paper (+68). Số ảnh của bốn lớp còn lại giữ nguyên.

V1a giữ nguyên ResNet50 khởi tạo từ ImageNet, cố định bộ trích xuất đặc trưng, huấn luyện đầu phân loại bằng Adam và Cross Entropy không trọng số. Giữ ảnh 400 × 400, cách tăng cường dữ liệu của V0, batch 8, tích lũy gradient 4 bước, 2 tiến trình đọc dữ liệu và 20 epoch. Số lần cập nhật dự kiến mỗi epoch tăng từ 259 lên 307 do tập train lớn hơn.

## Đối chiếu trên cùng 1.221 ảnh validation

| Chỉ số | V0, epoch 15 | V1a, epoch 19 | Thay đổi (điểm %) |
| --- | ---: | ---: | ---: |
| Accuracy | 94,19% | 94,51% | +0,33 |
| Macro F1 | 93,73% | 94,13% | +0,40 |
| Weighted F1 | 94,20% | 94,52% | +0,32 |
| F1 của trash | 85,11% | 86,67% | +1,56 |
| Precision của metal | 88,66% | 91,30% | +2,64 |

Chênh lệch tính trước khi làm tròn. V1a sửa được 15 lỗi của V0 nhưng phát sinh 11 lỗi mới. Hai mô hình cùng sai 56 ảnh và cùng đúng 1.139 ảnh. Tổng số lỗi giảm từ 71 xuống 67. Tập test chưa được dùng ở bước này.

### Những thay đổi đáng chú ý

- **Glass** tăng từ 155 lên 162 ảnh đúng trong 173 ảnh. Số lỗi glass → plastic giảm từ 8 xuống 3, còn plastic → glass tăng từ 7 lên 9. Tổng nhầm lẫn hai chiều giảm từ 15 xuống 12.
- **Cardboard và paper** có 13 lỗi hai chiều, tăng từ 11. Đây là cặp nhầm nhiều nhất của V1a.
- **Trash** tăng F1 nhờ số ảnh thuộc lớp khác bị gán là trash giảm từ 9 xuống 6. Tuy nhiên, V1a bỏ sót thêm một ảnh trash, nên recall giảm từ 88,89% xuống 86,67%.
- **Metal** có 8 dự đoán dương tính giả thay vì 11. Precision tăng nhưng số ảnh metal nhận đúng giảm từ 86 xuống 84 trên 93 ảnh. Recall giảm từ 92,47% xuống 90,32%.

![Đường học trên 20 epoch](learning_curves.png)

Tốc độ học giảm từ 0,001 xuống 0,0002 ở epoch 10 và 0,00004 ở epoch 18. Epoch 19 có accuracy và macro F1 cao nhất, đồng thời validation loss thấp nhất (0,17297). Đã nạp lại [best.pth](../../checkpoints/resnet50_full_unweighted/best.pth) và xác nhận accuracy và macro F1 khớp với [lịch sử huấn luyện](history.csv). [last.pth](../../checkpoints/resnet50_full_unweighted/last.pth) lưu epoch 20. Kiểm tra cả hai checkpoint cho thấy chỉ trọng số và độ lệch của hai lớp tuyến tính trong phần phân loại thay đổi so với V0.

![Ma trận nhầm lẫn V1a trên tập validation](val_confusion_matrix.png)

## Tài nguyên và khả năng tái lập

Tổng thời gian 20 epoch ghi trong lịch sử là 1.323 giây (22 phút 03 giây). [CodeCarbon](emissions.csv) ước tính toàn máy dùng 0,02652 kWh và phát thải 12,22 g CO₂e trong lần chạy này với cấu hình Việt Nam. WSL có lúc không trả về tỷ lệ sử dụng GPU. CodeCarbon vẫn ghi công suất GPU và ước tính điện năng CPU theo tải. Đây là ước tính, không phải số đo tại ổ điện.

- [Cấu hình](config.json), [nhật ký train](../../logs/resnet50_full_unweighted.log) và [nhật ký đánh giá](../../logs/resnet50_full_unweighted_val.log).
- [Chỉ số chính](val_metrics.json), [báo cáo theo lớp](val_classification_report.json) và [ma trận CSV](val_confusion_matrix.csv).
- [Danh sách 67 lỗi](val_mistakes.csv), [ảnh dự đoán sai](val_mistakes_examples/), [đối chiếu từng ảnh sai ở ít nhất một mô hình](val_changes_vs_v0.csv) và [tổng hợp kèm SHA-256 của checkpoint](val_comparison_vs_v0.json).

Có thể đánh giá lại checkpoint V1a từ thư mục gốc sau khi kích hoạt môi trường ảo.

```bash
python scripts/evaluate_validation.py --run v1a --batch-size 8 --workers 2 --examples 1221
```

**Bước tiếp theo.** Huấn luyện V1 trên cùng 9.802 ảnh với Cross Entropy có trọng số. So sánh macro F1, accuracy và các chỉ số từng lớp trên validation trước khi chọn cấu hình cho V2.
