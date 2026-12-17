# Ngày 3 · Kết quả kiểm thử và bàn giao EcoSort

Ngày 16/12/2026, nhóm tích hợp **V4 epoch 17** sau khi khóa [cấu hình suy luận](../configs/day3.lock.json) từ [quyết định trên validation](day2_selection.json). Mỗi mô hình có một lần huấn luyện với seed 42. Mỗi ảnh được phân loại bằng một lượt, không TTA và không từ chối dự đoán. Đợt này không chạy lại nhiều seed.

## So sánh cùng 1.236 ảnh test

| Mẫu | Epoch | Số đúng | Lỗi | Accuracy | Macro F1 | F1 trash |
|---|---:|---:|---:|---:|---:|---:|
| V0 | 15 | 1.146 | 90 | 92,72% | 92,06% | 83,15% |
| V1a | 19 | 1.158 | 78 | 93,69% | 92,95% | 83,72% |
| V1 | 12 | 1.153 | 83 | 93,28% | 92,73% | 84,78% |
| V2a | 14 | 1.179 | 57 | 95,39% | 94,96% | 86,67% |
| V2b | 17 | 1.184 | 52 | 95,79% | 95,46% | 89,36% |
| V3 | 16 | 1.157 | 79 | 93,61% | 92,93% | 83,15% |
| **V4** | **17** | **1.183** | **53** | **95,71%** | **95,12%** | **85,71%** |

V4 giảm 37 lỗi và tăng 3,06 điểm phần trăm macro F1 so với V0. Kiểm tra lại V0 cho cùng accuracy và macro F1 như lần chạy trước. Xem [CSV gốc](day3/test/comparison.csv), [ma trận V4](day3/test/v4/confusion_matrix.png), [báo cáo từng lớp](day3/test/v4/classification_report.json) và [dự đoán từng ảnh](day3/test/v4/predictions.csv). Kết quả test dùng CUDA AMP, batch 8.

![Đối chiếu validation và test](day3/comparison.png)

**Vì sao vẫn chọn V4 khi V2b đúng thêm một ảnh test?** V4 dẫn trên 1.221 ảnh validation với macro F1 96,81% và accuracy 97,38%. Việc chọn lại theo test sẽ làm mất tính độc lập của phép đánh giá. Khoảng bootstrap 95% cho chênh lệch macro F1 xác thực giữa V4 và V2b chứa 0. Chưa có bằng chứng về lợi thế ổn định khi huấn luyện lại.

**Lỗi nào cần chú ý?** Trong tập test, V4 nhận đúng 39/46 ảnh rác khác và 89/93 ảnh kim loại. Mô hình nhầm 5 ảnh thủy tinh thành nhựa và 5 ảnh nhựa thành thủy tinh. Nhóm chưa điều chỉnh ngưỡng trên test. Bảng 2 của [Kunwar (2026)](https://journals-sol.sbc.org.br/index.php/jbcs/article/download/7774/4076) chỉ dùng tham khảo vì chưa xác nhận các ảnh kiểm thử trùng khớp giữa hai nghiên cứu.

## Grad-CAM trên validation

[12 ca khó](day3/gradcam/cases.csv) gồm lỗi V0 có độ tin cậy cao, ưu tiên đa dạng lớp. V4 sửa được 5 lỗi trong mẫu có chủ đích này. Vùng sáng biểu thị đóng góp dương tương đối cho lớp dự đoán tại layer4. Mỗi ảnh được chuẩn hóa riêng nên không so độ sáng tuyệt đối giữa hai mô hình.

![Hộp nhựa, V4 sửa đúng lỗi của V0](day3/gradcam/case_01.png)

Ở [ca 07](day3/gradcam/case_07.png), cả hai cùng nhầm ắc quy với bìa và làm nổi vùng nhãn phía trái. Bản đồ nhiệt không chứng minh mô hình đã nhận biết chất liệu.

## Chi phí dự đoán

[100 lượt đo FP32](day3/benchmark.csv) sau 10 lượt làm nóng, một ảnh mỗi lượt, 4 luồng CPU, đồng bộ CUDA trước và sau. Chỉ đo lượt truyền xuôi trên tensor đã có sẵn trên thiết bị. Độ trễ web còn phụ thuộc đường truyền, đọc ảnh và tiền xử lý.

| Thiết bị | Mẫu | Trung vị | P95 |
|---|---|---:|---:|
| RTX 3050 Laptop | V0 | 11,29 ms | 13,49 ms |
| RTX 3050 Laptop | V4 | 11,39 ms | 15,42 ms |
| i5-12500H | V0 | 151,05 ms | 257,63 ms |
| i5-12500H | V4 | 133,97 ms | 233,76 ms |

V4 có 23.771.594 tham số như V0. Checkpoint V4 chiếm 95.387.676 byte (90,97 MiB). CodeCarbon ước tính 43,42 Wh cho lần huấn luyện V4. Chưa đo điện năng từng yêu cầu web.

## Triển khai và kiểm tra lại

FastAPI và Streamlit mặc định nạp V4. Cấu hình kiến trúc `resnet50_baseline` giữ nguyên vì V4 dùng cùng mạng, đầu phân loại và 10 nhãn với V0. Để kiểm tra lại V0 trong FastAPI, đặt `MODEL_CHECKPOINT_PATH=checkpoints/resnet50_baseline/best.pth` trước khi khởi động. Xem [kết quả kiểm thử](day3/backend_checks.txt). API dùng FP32, có thể lệch nhẹ với đánh giá CUDA AMP.

Chạy từ thư mục gốc với môi trường đã kích hoạt, dữ liệu và Git LFS đầy đủ. Lệnh xác minh tính lại chỉ số từ 8.652 dự đoán đã lưu. Lệnh tạo kết quả mới từ chối ghi đè, hãy lưu riêng thư mục đích trước khi chạy lại. Giữ nguyên tệp khóa ngày 3.

```bash
python scripts/verify_day3.py
RUN_REAL_MODEL_TESTS=1 python -m pytest backend/tests -q
python scripts/visualize_gradcam.py --runs v0 v4 --out /tmp/gradcam-repeat
python scripts/benchmark_day3.py --out /tmp/benchmark-repeat.csv
# Chỉ khi đã lưu riêng results/day3/test/
python scripts/evaluate_day3.py --test
```

## Kiểm thử OOD đang chờ ảnh độc lập

Chưa có kết quả OOD. Chuẩn bị 30–50 ảnh tự chụp tại Việt Nam, mỗi lớp khoảng 3–5 ảnh, nhiều bối cảnh. Kiểm tra nhãn thủ công, tách riêng ảnh mơ hồ hoặc đa vật thể và bỏ ảnh gần trùng. Đặt ảnh vào `datasets/ood_vn_test/<nhãn>/` theo [10 nhãn](resnet50_baseline/classes.json). Script kiểm tra đủ lớp, tệp trùng nguyên byte, ảnh đã xuất hiện trong tập gốc và SHA-256. Việc kiểm tra này không phát hiện mọi phiên bản cắt hoặc nén lại.

```bash
python scripts/prepare_ood.py
python scripts/evaluate_day3.py --ood datasets/ood_vn_test/manifest.csv
```

Chỉ số OOD sau này lưu riêng tại `results/day3/ood/comparison.csv` trên máy. Khi báo cáo, điền số ảnh, số đúng, accuracy, macro F1 và lỗi nổi bật cho V0 và V4. Không dùng tập OOD để chọn lại mô hình.
