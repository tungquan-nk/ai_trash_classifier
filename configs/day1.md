# Môi trường thực nghiệm ngày 1

Ngày 1 đã hoàn tất 10/10 công việc. Xem [cấu hình và lệnh huấn luyện ngày 2](day2.md) để bắt đầu với V2a.

Nhánh `feature/resnet50-improvements` bắt đầu từ V0 ở commit `500a259`. Sáu script bổ sung được viết theo giao diện lệnh trong kế hoạch ngày 1 do chưa có bản ZIP gốc `resnet50_day1_toolkit.zip`. Nếu có ZIP sau này, hãy giải nén vào thư mục riêng để đối chiếu. Lệnh `unzip -n` sẽ bỏ qua các tệp đã có cùng tên.

## Kiểm tra lại môi trường

Từ thư mục gốc dự án trong WSL, chạy các lệnh sau.

```bash
source .venv/bin/activate
python -m pip check
python src/check_gpu.py
nvidia-smi
python src/day1.py
```

`day1.lock.json` ghi nhận máy RTX 3050 Laptop 4 GB, Python 3.10.12, PyTorch 2.6.0 CUDA 12.6 và cấu hình V0. Lệnh cuối đối chiếu phiên bản Python và các gói trong `requirements.txt`, mã nguồn V0, cấu hình, danh sách ảnh V0, checkpoint tốt nhất và cách chia tập. Danh sách đường dẫn tương đối được sắp xếp và nối bằng LF, có LF cuối, rồi băm SHA-256. Phép kiểm tra này phát hiện ảnh bị thêm, bớt hoặc chuyển tập. Nội dung từng ảnh chưa được kiểm tra bằng pHash ở bước 1.

| Phiên bản | Ảnh train | Hàm mất mát | Tên thư mục trong `checkpoints/` và `results/` |
| --- | ---: | --- | --- |
| V0 | 8.269 | Cross entropy | `resnet50_baseline` |
| V1a | 9.802 | Cross entropy | `resnet50_full_unweighted` |
| V1 | 9.802 | Cross entropy có trọng số | `resnet50_v1` |

Giữ nguyên 1.221 ảnh validation và 1.236 ảnh test. V1a và V1 dùng cùng seed 42, ảnh 400 × 400, batch 8 × 4 và tối đa 20 epoch. Giống V0, mỗi lần chạy lưu checkpoint tốt nhất theo accuracy trên validation. Khi so sánh các phiên bản, ưu tiên macro F1 trên validation, sau đó xét accuracy và chỉ số từng lớp. Giữ tập test cho đánh giá cuối.

## Mặc định của bộ script thay thế

- Kiểm tra ảnh gần trùng dùng pHash 64 bit giữa các tập, ngưỡng mặc định `--distance 5`. Các cặp nghi ngờ chỉ được ghi ra CSV để xem thủ công.
- V1 dùng trọng số lớp bằng số ảnh train chia cho tích của số lớp và số ảnh trong lớp. Loss trên validation dùng cross entropy thông thường.
- V2 khởi tạo từ ImageNet. `--base` chọn dữ liệu và hàm mất mát. Mặc định học phần phân loại 5 epoch, sau đó mở các tầng được chọn với tốc độ học 0,00001 và phần phân loại 0,0001. Thống kê BatchNorm giữ cố định. Chế độ `--sanity` dùng 32 ảnh train và 16 ảnh validation trong hai epoch, mỗi giai đoạn một epoch.
- CodeCarbon ghi CSV cục bộ, mặc định `--country VNM`. Đổi mã quốc gia nếu máy tính đặt ở nơi khác.
