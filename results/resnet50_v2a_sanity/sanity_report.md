# STEP 7 – Chạy thử hai giai đoạn của ResNet50 V2a

**Đạt ngày 16/12/2026.** V2a thực hiện đủ hai giai đoạn trên RTX 3050 Laptop 4 GB. Mỗi giai đoạn có một lần cập nhật Adam. Loss và trọng số đều hữu hạn. Không có lỗi hết bộ nhớ GPU. Chưa huấn luyện V2 đầy đủ và chưa dùng tập kiểm thử ở bước này.

## Thiết lập và kết quả

Theo [lựa chọn ở STEP 6](../day1_selection.json), `--base v1a` dùng toàn bộ tập huấn luyện làm nguồn lấy mẫu và Cross Entropy không trọng số. Mô hình khởi tạo từ ResNet50 ImageNet. Chế độ `--sanity` dùng 32 ảnh huấn luyện và 16 ảnh xác thực cố định với seed 42, ảnh 400 × 400, batch 4, tích lũy gradient 8 bước và 2 tiến trình đọc dữ liệu. Trường `stages` trong [cấu hình](config.json) cho biết số epoch thực chạy ở chế độ này.

| Giai đoạn | Phần được cập nhật | Số tham số được học | LR đầu phân loại | LR layer4 | Loss train | Loss xác thực |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Đầu phân loại | 263.562 | 0,001 | Đóng băng | 2,32352 | 2,32727 |
| 2 | Đầu phân loại và layer4 | 15.228.298 | 0,0001 | 0,00001 | 2,11795 | 2,31964 |

Hai epoch mất tổng cộng 2,84 giây theo [lịch sử chạy](history.csv), chưa tính khởi tạo và ghi checkpoint.

## Kiểm chứng

- Mã qua kiểm tra cú pháp và `--help`. Trên CPU, đã đối chiếu các nhóm tham số của Adam cho cả V2a (mở layer4) và V2b (mở layer3 và layer4). Chỉ V2a chạy thử trên GPU.
- So với trọng số khởi tạo cùng seed, chỉ 4 tensor của đầu phân loại thay đổi ở giai đoạn 1. So với cuối giai đoạn 1, giai đoạn 2 thay đổi 4 tensor của đầu phân loại và 30 tensor của layer4. Các tầng đóng băng và thống kê chạy của BatchNorm giữ nguyên.
- Đã kiểm tra trạng thái Adam, trọng số, loss, chỉ số xác thực và SHA-256 của cả ba checkpoint. Đã nạp lại checkpoint tốt nhất trên CPU với FP32. Mô hình trả về 16 × 10 giá trị hữu hạn, dự đoán đúng 2/16 ảnh như kết quả trên GPU.
- Mẫu xác thực chỉ bao phủ 8/10 lớp, thiếu battery và trash. Accuracy 12,5% sau hai lần cập nhật chỉ dùng để kiểm tra luồng xử lý. Không so sánh con số này với V0, V1a hoặc V1 trên 1.221 ảnh. Chưa xác minh độ ổn định của lần huấn luyện dài.

## Tệp lưu

- [Nhật ký chạy GPU](../../logs/resnet50_v2_sanity.log) và [kết quả kiểm tra kèm đường dẫn ảnh và SHA-256](sanity_checks.json).
- [head.pth](../../checkpoints/resnet50_v2a_sanity/head.pth) là bản lưu bổ sung của `last.pth` sau epoch 1 để đối chiếu hai giai đoạn.
- [best.pth](../../checkpoints/resnet50_v2a_sanity/best.pth) và [last.pth](../../checkpoints/resnet50_v2a_sanity/last.pth) cùng chứa trọng số sau epoch 2. Các tệp này chỉ phục vụ kiểm tra kỹ thuật.

## Lệnh đã chạy

Từ thư mục gốc dự án, chạy các lệnh dưới đây với thư mục kết quả và checkpoint V2a sanity trống. Script sẽ từ chối ghi đè lịch sử hoặc checkpoint đã có. Nếu chạy lại, lưu riêng lần chạy này trước.

```bash
source .venv/bin/activate
python src/day1.py
python -m py_compile src/train_resnet50_v2.py src/train_resnet50_v1.py
python src/train_resnet50_v2.py --help
set -o pipefail
python -u src/train_resnet50_v2.py --base v1a --unfreeze layer4 \
    --optimizer adam --batch-size 4 --accum-steps 8 --workers 2 --sanity \
    2>&1 | tee logs/resnet50_v2_sanity.log
```

Lệnh huấn luyện mặc định lưu `best.pth` và `last.pth`. Đợt kiểm tra này giữ thêm bản epoch 1 và xuất báo cáo kiểm chứng riêng.

**Bước tiếp theo.** STEP 8 sẽ chuẩn bị cấu hình cho ngày 2. Lần huấn luyện đầy đủ sẽ khởi tạo từ ImageNet và dùng chiến lược dữ liệu V1a.
