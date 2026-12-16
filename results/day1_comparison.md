# STEP 6 – Chọn chiến lược dữ liệu cho ResNet50 V2

**Ngày 16/12/2026. Chọn V1a** với toàn bộ 9.802 ảnh huấn luyện và Cross Entropy không trọng số. Dùng `--base v1a` khi chuẩn bị V2. Theo [mã huấn luyện](../src/train_resnet50_v2.py), tham số này chọn dữ liệu và hàm mất mát. [V2 khởi tạo từ ImageNet](../src/train_resnet50_v1.py). Checkpoint V1a dùng làm mốc đối chiếu.

## Xếp hạng trên cùng 1.221 ảnh xác thực

[Tiêu chí đã khóa](../configs/day1.lock.json) ưu tiên macro F1, sau đó đến accuracy. V1a đứng đầu cả bốn chỉ số theo dõi. STEP 6 không dùng tập kiểm thử.

| Chỉ số | V0 | **V1a** | V1 |
| --- | ---: | ---: | ---: |
| Epoch đã chọn | 15 | **19** | 12 |
| Macro F1 | 93,73% | **94,13%** | 93,12% |
| Accuracy | 94,19% | **94,51%** | 93,69% |
| F1 của trash | 85,11% | **86,67%** | 81,63% |
| Precision của metal | 88,66% | **91,30%** | 87,76% |
| Số ảnh đúng | 1.150 | **1.154** | 1.144 |
| Số ảnh sai | 71 | **67** | 77 |

- **So với V0.** V1a dùng thêm 1.533 ảnh huấn luyện. Macro F1 tăng 0,40 điểm phần trăm và accuracy tăng 0,33 điểm phần trăm. V1a sửa được 15 lỗi của V0 và phát sinh 11 lỗi mới, nên đúng thêm 4 ảnh.
- **So với V1.** Hai cấu hình dùng cùng dữ liệu. V1a đạt macro F1 cao hơn 1,01 điểm phần trăm và accuracy cao hơn 0,82 điểm phần trăm. V1a sửa được 20 lỗi của V1 và phát sinh 10 lỗi mới, nên đúng thêm 10 ảnh.

Chênh lệch tính trên số liệu gốc trước khi làm tròn. [Bảng tổng hợp CSV](day1_comparison.csv) sắp xếp theo thứ hạng. [Kết quả lựa chọn JSON](day1_selection.json) lưu cấu hình nền và đối chiếu từng cặp.

## F1 theo lớp

| Lớp | Số ảnh | V0 | V1a | V1 |
| --- | ---: | ---: | ---: | ---: |
| battery | 75 | 96,69% | 97,33% | **98,01%** |
| biological | 69 | **99,27%** | **99,27%** | 98,55% |
| cardboard | 141 | 93,24% | 92,47% | **93,38%** |
| clothes | 189 | **99,74%** | 99,47% | 99,47% |
| glass | 173 | 91,72% | **92,31%** | 90,40% |
| metal | 93 | 90,53% | **90,81%** | 90,05% |
| paper | 133 | 91,73% | **92,54%** | 90,57% |
| plastic | 159 | 89,94% | **91,48%** | 90,55% |
| shoes | 144 | **99,31%** | 98,95% | 98,61% |
| trash | 45 | 85,11% | **86,67%** | 81,63% |

V1a dẫn đầu 5 lớp và đồng hạng với V0 ở biological. V0 đạt F1 cao nhất ở clothes và shoes. V1 đạt F1 cao nhất ở battery và cardboard.

**Điểm cần theo dõi khi tinh chỉnh.** V1a nhận đúng 39/45 ảnh trash và 84/93 ảnh metal. Cả V0 và V1 nhận đúng 40 ảnh trash và 86 ảnh metal. V1a gán nhầm nhãn trash cho 6 ảnh và nhãn metal cho 8 ảnh, thấp hơn hai phiên bản còn lại. Nên theo dõi đồng thời recall và precision của hai lớp này ở V2.

## Độ ổn định của chênh lệch

Để kiểm tra mức dao động do tập xác thực, lấy mẫu lại có hoàn lại 10.000 lần trong từng lớp, giữ số ảnh mỗi lớp và dùng cùng chỉ số ảnh cho cả ba checkpoint. Hai đầu khoảng dưới đây là phân vị 2,5% và 97,5% của chênh lệch macro F1, tính bằng điểm phần trăm.

| So sánh | Chênh lệch quan sát | Khoảng bootstrap 95% |
| --- | ---: | ---: |
| V1a − V0 | +0,40 | −0,46 đến +1,27 |
| V1a − V1 | +1,01 | −0,04 đến +2,04 |

Cả hai khoảng đều chứa 0. Mỗi cấu hình chỉ được huấn luyện một lần với seed 42. Phép lấy mẫu lại trên các checkpoint cố định chưa phản ánh dao động giữa những lần huấn luyện hoặc ảnh hưởng của việc chọn checkpoint trên chính tập xác thực. Dùng V1a làm cấu hình nền cho lần thử tiếp theo. Chưa đủ bằng chứng kết luận V1a luôn tốt hơn.

## Kiểm tra và tái lập

Đã đối chiếu SHA-256 của ba checkpoint, epoch, chỉ số trong nhật ký và dữ liệu xác thực. Ở cả ba lần chạy, checkpoint được giữ theo accuracy cũng đạt macro F1 cao nhất. Từ thư mục gốc, chạy lại với các tệp xác thực đã xuất ở STEP 3–5.

```bash
source .venv/bin/activate
python src/day1.py
python scripts/compare_experiments.py
python scripts/analyze_day1_validation.py
```

[Script phân tích](../scripts/analyze_day1_validation.py) dựng lại dự đoán từ danh sách ảnh sai và kiểm tra ma trận nhầm lẫn trước khi tạo [bảng F1 theo lớp](day1_class_f1.csv) và tệp lựa chọn. Có thể đối chiếu từng báo cáo [V0](resnet50_baseline/val_analysis.md), [V1a](resnet50_full_unweighted/val_analysis.md) và [V1](resnet50_v1/val_analysis.md).

**Bước tiếp theo.** STEP 7 sẽ kiểm tra mã và chạy thử hai giai đoạn của V2a với `--base v1a --unfreeze layer4 --sanity`. Chưa huấn luyện V2 ở STEP 6.
