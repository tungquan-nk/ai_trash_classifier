# Kịch Bản Slide Thuyết Trình Chi Tiết — Dự Án EcoSort AI (Cập Nhật Đầy Đủ Tiến Độ Ngày 3)

**Đề tài:** Nghiên cứu phân tích, tái lập chuẩn State-of-the-Art (V0) và cải tiến có kiểm soát mô hình ResNet50 cho bài toán phân loại rác thải đa lớp (*kèm ứng dụng Demo EcoSort AI*)  
**Môn học:** Nhập môn Trí tuệ nhân tạo — Trường CNTT\&TT (SOICT), ĐHBK Hà Nội  
**Hình thức trình bày:** 1 người thuyết trình xuyên suốt + Live Demo mô hình **V4** trên EcoSort AI + Q&A phản biện  
**Phạm vi & Tiến độ thực tế (đồng bộ `log.md`, `results/day3_summary.md`, `Checklist 2 người – 3 ngày`):**
- **Đã hoàn tất:** Phân tích SOTA *Kunwar (2026)* → kiểm toán dữ liệu `0` rò rỉ → tái lập V0 & chẩn đoán 71 lỗi + độ nhạy sáng → huấn luyện & chốt **V4** trên Validation (`96,81% Macro F1`) → **đánh giá Test chính thức cả 7 mô hình trên `1.236` ảnh** (`V4` đạt **`95,71% Acc / 95,12% Macro F1`**, giảm `90 → 53` lỗi so với V0) → **Grad-CAM 12 ca khó** (sửa `5/12`) → **Benchmark độ trễ FP32** (`11,39 ms` GPU / `133,97 ms` CPU) → **tích hợp V4 lên FastAPI & Streamlit** (`157` backend tests đạt) → prototype SE-ResNet50 CPU sanity.
- **Hạng mục còn lại:** Chưa có bộ **30–50 ảnh OOD Việt Nam** tự chụp (`T10/T18` — mới có sẵn script `prepare_ood.py` & hướng dẫn `OOD_BENCHMARK_GUIDE.md`); TTA (`T15`) và multi-seed (`T16`) đã chốt bỏ qua.

---

## Bảng Tổng Hợp Ánh Xạ 7 Yêu Cầu Giảng Viên & Tỷ Trọng Nội Dung (Đồng Bộ 1–1 Với Báo Cáo LaTeX)

| Khối nội dung trên Slide / Chương báo cáo | Yêu cầu của thầy | Số Slide | Tỷ trọng dự kiến |
| :--- | :--- | :--- | :---: |
| Mở đầu & Lộ trình trình bày | — | Slide 1 – Slide 2 | ~5% (~1 phút) |
| **Chương 1:** Bài toán, Lý thuyết môn học & **Phân tích SOTA** | **1. Bài toán** · **7. Phân tích SOTA** | Slide 3 – Slide 6 | **~15%** (~3 phút) |
| **Chương 2:** Dữ liệu đầu vào & Kiểm toán 0 rò rỉ | **4. Dữ liệu đầu vào** | Slide 7 – Slide 9 | **~10%** (~2 phút) |
| **Chương 3:** **Tái lập SOTA (V0)**, Chẩn đoán lỗi, Mô hình & Thiết kế cải tiến | **2. Phương pháp** · **3. Mô hình** | Slide 10 – Slide 16 | **~25%** (~5 phút) |
| **Chương 4:** **Kết quả Validation, Test 7 mô hình, Grad-CAM, Benchmark & So sánh SOTA** | **6. Kết quả đánh giá** · **7. So sánh SOTA** | Slide 17 – Slide 22 | **~30%** (~6 phút) |
| **Chương 5:** Kiến trúc suy luận AI (đã nạp V4) & **Live Demo EcoSort AI** *(gọn)* | **5. Kiến trúc hệ thống** | Slide 23 – Slide 24 | **~10%** (~2 phút) |
| **Chương 6:** Kết luận, Hạn chế & Hướng phát triển (OOD / SE) + Cảm ơn | Tổng kết | Slide 25 – Slide 26 | ~5% (~1 phút) |
| **Phụ lục Q&A phản biện Ngày 3** *(dự phòng khi thầy hỏi)* | Phản biện | Slide Q1 – Slide Q5 | Linh hoạt |

### Danh sách ảnh/biểu đồ thật có sẵn ngay trong repo (`results/` & `report/Hinhve/`)
1. `results/dataset_analysis/class_distribution.png` — Phân bố 10 lớp dữ liệu (**Slide 7**).
2. `results/resnet50_baseline/confusion_matrix.png` — Ma trận nhầm lẫn V0 trên Test `1.236` ảnh (**Slide 11**).
3. `results/resnet50_baseline/val_confusion_matrix.png` — Ma trận nhầm lẫn V0 trên Validation `1.221` ảnh (**Slide 12**).
4. `results/day2_curves.png` — Đường học Validation `V0–V4` (**Slide 17**).
5. `report/Hinhve/day3_comparison.png` *(hoặc `results/day3/comparison.png`)* — Biểu đồ song song Validation vs Test cả 7 mô hình (**Slide 18**).
6. `report/Hinhve/day3_test_v4.png` *(hoặc `results/day3/test/v4/confusion_matrix.png`)* — Ma trận nhầm lẫn V4 trên `1.236` ảnh Test (**Slide 19**).
7. `report/Hinhve/day3_gradcam.png` *(hoặc `results/day3/gradcam/case_01.png`)* & `results/day3/gradcam/case_07.png` — Grad-CAM `V0 vs V4` (**Slide 20**).

---

## PHẦN MỞ ĐẦU (SLIDE 1–2)

### Slide 1: Trang Bìa
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Giới thiệu đề tài theo đúng trọng tâm nghiên cứu AI & SOTA của môn *Nhập môn Trí tuệ nhân tạo*.
- **Nội dung hiển thị trên slide:**
  - **TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG (SOICT) — ĐHBK HÀ NỘI**
  - **BÁO CÁO DỰ ÁN MÔN HỌC: NHẬP MÔN TRÍ TUỆ NHÂN TẠO** `[TODO: Mã lớp / Mã học phần]`
  - **Chủ đề:** *Phân tích, Tái lập chuẩn State-of-the-Art (ResNet50) và Cải tiến có kiểm soát cho bài toán phân loại rác thải đa lớp (kèm Demo EcoSort AI)*
  - **Nhóm thực hiện:** `[TODO: Họ tên Phú, Quân và MSSV]`
  - **Giảng viên hướng dẫn:** `[TODO: Họ tên GVHD]` — Hà Nội, 12/2026
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Dùng mẫu slide sẵn có; góc dưới tóm tắt chuỗi kết quả chính: *Kunwar (2026) SOTA `92,61%` → V0 Tái lập `92,72%` → V4 Test `95,71%` (`-37` lỗi) → Demo EcoSort AI*.
- **Lời thuyết trình (Speaker Notes):**
  > "Em xin chào thầy và các bạn. Hôm nay em xin đại diện nhóm trình bày dự án môn Nhập môn Trí tuệ nhân tạo: nghiên cứu phân tích công trình State-of-the-Art năm 2026 cho bài toán phân loại rác thải, tái lập trung thực Baseline ResNet50, chẩn đoán lỗi để xây dựng chuỗi cải tiến V1 đến V4 trên cả tập Validation lẫn tập Test 1.236 ảnh, phân tích Grad-CAM, đo tốc độ suy luận và tích hợp vào ứng dụng demo EcoSort AI."

---

### Slide 2: Mục Lục & Cấu Trúc Trình Bày (Khớp Đủ 7 Yêu Cầu Môn Học)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Cho giảng viên thấy ngay bố cục báo cáo phủ đủ 7 đầu mục bắt buộc và tiến độ hoàn thiện đầy đủ.
- **Nội dung hiển thị trên slide:**
  1. **Bài toán, Lý thuyết AI & Phân tích SOTA** *(Slides 3–6)* — PEAS, Mitchell $(T,P,E)$, 15 cấu hình & 4 khoảng trống SOTA *Kunwar (2026)*
  2. **Dữ liệu đầu vào & Kiểm toán 0-Leakage** *(Slides 7–9)* — *Garbage Dataset* 12.259 ảnh, 10 lớp, kiểm toán pHash
  3. **Tái lập chuẩn SOTA (`V0`) & Chẩn đoán lỗi** *(Slides 10–13)* — Chuyển thể PyTorch, xác thực Test `92,72%`, mổ xẻ 71 lỗi & độ nhạy sáng
  4. **Mô hình & Thiết kế cải tiến (`V1a → V4`)** *(Slides 14–16)* — ResNet50 + MLP, 2-stage fine-tuning, frozen BN stats, khóa suy luận Ngày 3
  5. **Kết quả đánh giá & So sánh với SOTA** *(Slides 17–22)* — Validation & Test cả 7 mô hình (`V4 95,71%`), 10 lớp, Grad-CAM, Kunwar Table 2, Benchmark độ trễ
  6. **Kiến trúc đường ống suy luận & Live Demo EcoSort AI (`V4`)** *(Slides 23–24)* — Triển khai thực tế & kiểm thử `157` backend tests
  7. **Kết luận, Hạn chế & Hướng phát triển (OOD / SE)** *(Slides 25–26 & Q1–Q5)*
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ lộ trình 7 khối, nhấn nổi ~85% khối lõi AI/SOTA và 2 slide gọn cuối phần Kiến trúc & Live Demo.
- **Lời thuyết trình (Speaker Notes):**
  > "Bài trình bày bám sát đủ 7 mục giảng viên yêu cầu, trong đó khoảng 85% nội dung tập trung vào bài toán AI cốt lõi: từ phân tích SOTA, tái lập chuẩn V0, phân tích lỗi đến chứng minh cải tiến V4 trên cả Validation và Test, giải thích bằng Grad-CAM và đo chi phí triển khai. Hai slide tiếp sau đó là phần đóng gói hệ thống và chạy demo trực tiếp mô hình V4."

---

## CHƯƠNG 1 — BÀI TOÁN, LÝ THUYẾT MÔN HỌC & PHÂN TÍCH SOTA (SLIDE 3–6)

### Slide 3: Bối Cảnh Thực Tiễn & Phát Biểu Bài Toán Phân Loại Rác
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 1: Bài toán**.
- **Nội dung hiển thị trên slide:**
  - **Bối cảnh thực tiễn:** Phân loại rác thủ công tại nguồn tốn nhân lực, dễ lẫn pin nguy hại (`battery`) hoặc hữu cơ (`biological`) vào rác tái chế; ảnh thực tế chịu nhiễu nền và thay đổi ánh sáng mạnh.
  - **Phát biểu bài toán phân loại đa lớp:**
    - **Đầu vào ($X$):** Ảnh màu RGB của vật thể rác thải (chuẩn hóa kích thước $400 \times 400$).
    - **Tập nhãn ($Y$):** $K = 10$ lớp gồm:
      - *Tái chế / thu gom (7):* `cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`
      - *Hữu cơ (1):* `biological` · *Nguy hại (1):* `battery` · *Rác khác / hỗn hợp (1):* `trash`
    - **Hàm phân loại cần học:** $f: X \to \Delta^{9}$ xuất nhãn $\hat{y} = \arg\max_c P(y=c \mid x)$ kèm phân phối xác suất **Top-3**.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ `[Ảnh 400×400×3] → [Mô hình ResNet50] → [10 nhãn + Top-3 xác suất]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Mở đầu với phần Bài toán: nhóm giải quyết bài toán phân loại ảnh rác thải sinh hoạt thành 10 lớp, trong đó tách rõ 7 nhóm tái chế hoặc thu gom với rác hữu cơ, rác hỗn hợp và pin nguy hại. Mỗi ảnh đầu vào chuẩn hóa về 400×400 RGB và mô hình xuất xác suất Top-3 cho 10 lớp."

---

### Slide 4: Mô Hình Hóa Theo Lý Thuyết Môn Nhập Môn Trí Tuệ Nhân Tạo
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Liên hệ trực tiếp kiến thức chuẩn trong Giáo trình *Nhập môn TTNT* (SOICT, 2023).
- **Nội dung hiển thị trên slide:**
  - **Mô hình hóa tác tử theo khung PEAS:**
    - **P (Performance):** Macro $F_1$ (chính), Accuracy, Precision/Recall từng lớp, độ trễ (ms), điện năng (Wh).
    - **E (Environment):** Ảnh rác chụp thực tế với nền phức tạp, phơi sáng lệch, đa dạng góc chụp.
    - **A (Actuators):** Nhãn phân loại, gợi ý Top-3, phân nhóm tái chế/nguy hại trên ứng dụng minh họa.
    - **S (Sensors):** Tệp ảnh tải lên hoặc luồng camera WebRTC.
  - **6 tính chất môi trường:** Quan sát **bán phần** · **Ngẫu nhiên** *(Stochastic)* · **Từng hồi** *(Episodic)* · **Tĩnh** *(Static)* · **Liên tục** *(pixel RGB)* · **Đơn tác tử**.
  - **Tác tử học (Learning Agent) & Khung Tom Mitchell $(T, P, E)$:**
    - $T$: Phân loại 10 lớp rác · $P$: Macro $F_1$ & Accuracy · $E$: Tập ảnh gán nhãn *Garbage Dataset*.
    - **Kiểm soát Overfitting:** Khóa độc lập Train / Val / Test (chỉ chọn mô hình theo Val, **tuyệt đối không chọn lại theo Test**), kết hợp Dropout, Weight Decay, frozen BatchNorm stats và Augmentation.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Bảng PEAS + 6 tính chất môi trường; Phải: Sơ đồ *Learning Agent* + công thức $(T,P,E)$.
- **Lời thuyết trình (Speaker Notes):**
  > "Áp dụng khung lý thuyết môn Nhập môn Trí tuệ nhân tạo, hệ thống là một Tác tử có khả năng học hoạt động trong môi trường quan sát bán phần, ngẫu nhiên và từng hồi. Theo định nghĩa Tom Mitchell, kinh nghiệm E tối ưu độ đo P là Macro F1 cho nhiệm vụ T, kèm nguyên tắc khóa chặt tập Test suốt quá trình thiết kế để đánh giá trung thực khả năng tổng quát hóa."

---

### Slide 5: Phân Tích Toàn Cảnh State-of-the-Art Nền Tảng (Kunwar, 2026)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Thể hiện đọc hiểu và phân tích toàn bộ 15 cấu hình trong Table 2 của công trình SOTA gốc.
- **Nội dung hiển thị trên slide:**
  - **Bài báo tham chiếu:** Suman Kunwar (2026), *"The Garbage Dataset (GD): A Multi-Class Image Benchmark for Automated Waste Segregation"*, *Journal of the Brazilian Computer Society*, 32:1 (`doi:10.5753/jbcs.2026.7774`).
  - **Tổng quan 4 họ kiến trúc SOTA trong Table 2 (cột Develop energy):**

| Nhóm kiến trúc SOTA | Phiên bản tiêu biểu | Accuracy (%) | Recall | F1 | Giây | kWh | Nhận xét chuyên môn |
| :--- | :--- | :---: | :---: | :---: | ---: | ---: | :--- |
| Nhẹ / Di động (`MN`) | `MN-384` *(tốt nhất họ MN)* | 70,39 | 0,68 | 0,68 | 2.536,73 | 0,109 | Rất nhẹ nhưng mất chi tiết → Acc quá thấp (`66,94–70,39%`) |
| **Phần dư (`RN50`)** | **`RN50` *(Original)*** | **92,61** | **0,92** | **0,92** | 5.228,93 | 0,225 | Mốc chuẩn được chọn tái lập (`256/384`: `91,91%` / `92,39%`) |
| Phần dư sâu (`RN101`) | `RN101` *(Original)* | 92,77 | 0,93 | 0,93 | 7.331,92 | 0,318 | Tăng +40% thời gian & điện năng nhưng Acc chỉ nhích `+0,16 pp` |
| **SOTA cao nhất (`EN-V2`)** | **`EN-V2S` *(Original)*** | **95,13** | **0,95** | **0,95** | 6.057,87 | 0,261 | Cao nhất bài báo (`V2S-384`: `94,50%`; `V2M-384`: `94,58%`) |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng 4 dòng tóm tắt 4 họ kiến trúc, highlight mốc tái lập **`RN50 (92,61%)`** và trần SOTA bài báo **`EN-V2S (95,13%)`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Nhóm phân tích bảng kết quả SOTA đầy đủ 15 biến thể trong bài báo năm 2026 của Kunwar. MobileNet đạt cao nhất chỉ 70,39%, còn việc tăng độ sâu từ ResNet50 lên ResNet101 tốn thêm 40% thời gian và điện năng mà Accuracy gần như đứng yên ở 92,77%. ResNet50 bản gốc đạt 92,61%, và EfficientNetV2S bản gốc đứng đầu bài báo với 95,13%."

---

### Slide 6: Phân Tích 4 Khoảng Trống Của SOTA & Định Vị Bài Toán Cải Tiến
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời câu hỏi lớn: *Vì sao ResNet50 ở Kunwar (2026) chỉ dừng ở 92,61% và nhóm cải tiến theo hướng nào?*
- **Nội dung hiển thị trên slide:**
  - **4 khoảng trống kỹ thuật trong quy trình Transfer Learning của Kunwar (2026):**
    1. **Cắt giảm dữ liệu Train (`CAP = 1.000/lớp`):** Undersampling từ `9.802` xuống `8.269` ảnh → bỏ phí `1.533` ảnh hợp lệ ở 6 lớp đông mẫu (`plastic`, `glass`, `cardboard`, ...).
    2. **Đóng băng toàn bộ backbone:** Chỉ học đầu phân loại tuyến tính trên đặc trưng ImageNet cố định → chưa tách được ranh giới mịn giữa vật liệu trong suốt, phản quang và giấy–bìa.
    3. **Chưa xử lý biến thiên ánh sáng (`brightness skew`):** Dữ liệu phơi sáng lệch mạnh (`mean 1,35`), nhưng chưa kết hợp tăng cường ánh sáng có kiểm soát với tinh chỉnh tầng sâu.
    4. **Thiếu phân tích lỗi theo cặp & khả năng giải thích:** Chưa lượng hóa nguyên nhân sai sót hay kiểm tra vùng chú ý Grad-CAM.
  - **Định vị 2 bước của nhóm:** (A) **Tái lập chuẩn SOTA (`V0`)** giữ đúng quy trình bài báo → (B) **Cải tiến có kiểm soát (`V1a → V4`)** trên cùng ResNet50 để đo thuần túy hiệu quả dữ liệu & phương pháp.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: 4 thẻ *"Khoảng trống bài báo gốc"* → Mũi tên sang Phải: 4 thẻ *"Giải pháp tương ứng trong V1a–V4"*.
- **Lời thuyết trình (Speaker Notes):**
  > "Phân tích sâu cho thấy ResNet50 trong bài báo dừng ở 92,61% phần lớn do quy trình huấn luyện còn bốn khoảng trống: cắt bớt 1.533 ảnh train, đóng băng toàn bộ backbone ImageNet, chưa xử lý độ nhạy sáng và thiếu chẩn đoán lỗi theo cặp. Nhóm quyết định tái lập đúng V0 làm mốc chuẩn, rồi lấp từng khoảng trống trên cùng backbone ResNet50."

---

## CHƯƠNG 2 — DỮ LIỆU ĐẦU VÀO & KIỂM TOÁN 0-LEAKAGE (SLIDE 7–9)

### Slide 7: Bộ Dữ Liệu Garbage Dataset (12.259 Ảnh, 10 Lớp)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 4: Dữ liệu đầu vào**.
- **Nội dung hiển thị trên slide:**
  - Làm sạch từ **20.212 ảnh thô** xuống **12.259 ảnh JPEG** trên **10 lớp**.
  - **Tập chia khóa (80 / 10 / 10, `seed = 42`):** Train `9.802` · Validation `1.221` · Test `1.236`.
  - **Mất cân bằng lớp (~4,2× giữa `clothes` và `trash`):**

| Lớp | Tổng | Train | Val | Test | Lớp | Tổng | Train | Val | Test |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `clothes` | 1.892 | 1.513 | 189 | 190 | `paper` | 1.336 | 1.068 | 133 | 135 |
| `glass` | 1.736 | 1.388 | 173 | 175 | `metal` | 930 | 744 | 93 | 93 |
| `plastic` | 1.597 | 1.277 | 159 | 161 | `battery` | 756 | 604 | 75 | 77 |
| `shoes` | 1.449 | 1.159 | 144 | 146 | `biological` | 699 | 559 | 69 | 71 |
| `cardboard` | 1.411 | 1.128 | 141 | 142 | **`trash`** | **453** | **362** | **45** | **46** |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Bảng 10 lớp; Phải: Chèn hình thật **`results/dataset_analysis/class_distribution.png`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Bộ Garbage Dataset gồm 12.259 ảnh sạch chia 80/10/10 thành 9.802 ảnh Train, 1.221 ảnh Validation và 1.236 ảnh Test. Độ lệch lớp lớn nhất là clothes gấp hơn 4 lần lớp nhỏ nhất trash, nên mỗi tập Val và Test chỉ có 45–46 ảnh trash."

---

### Slide 8: Kiểm Toán Chống Rò Rỉ Dữ Liệu (`T01–T02`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh không có *data leakage* giữa Train / Validation / Test.
- **Nội dung hiển thị trên slide:**
  - **Làm sạch từ bài báo:** Loại trùng tuyệt đối (**MD5**), gần trùng (**pHash**), xóa ảnh chứa watermark (TrustMark) và ảnh lỗi/alpha.
  - **Kiểm toán độc lập của nhóm (`scripts/audit_near_duplicates.py`):**
    - Tính băm **pHash 64-bit** trên ảnh $32 \times 32$, quét ngưỡng Hamming $< 5$ xuyên ranh giới `Train / Val / Test`.
    - Phát hiện **3 cặp ứng viên nghi ngờ** → kiểm tra thủ công ảnh gốc (`results/data_audit/review.md`).
    - **Kết luận:** Cả 3/3 cặp đều là **cảnh báo nhầm** *(khác vật thể, tương đồng nền tối giản)* → Xác nhận **0 rò rỉ dữ liệu**, khóa toàn vẹn split & môi trường bằng **SHA-256** (`configs/day1.lock.json`).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Lưu đồ 4 bước: `[Khóa manifest Seed 42] → [pHash 64-bit, Hamming < 5] → [Kiểm tra thủ công 3 cặp] → [0-Leakage & Khóa SHA-256]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Trước khi huấn luyện bất kỳ bản cải tiến nào, nhóm chạy kiểm toán pHash 64-bit với ngưỡng Hamming dưới 5 xuyên giữa Train, Validation và Test. Toàn bộ 3 cặp nghi ngờ đều đã được kiểm tra thủ công và xác nhận là cảnh báo nhầm, qua đó khẳng định 0 rò rỉ dữ liệu và khóa bằng băm SHA-256."

---

### Slide 9: Thách Thức Thị Giác, Tiền Xử Lý & Khác Biệt Tập Train (`V0` vs `V1–V4`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Giải thích đặc trưng khó của ảnh đầu vào và biến kiểm soát tập Train.
- **Nội dung hiển thị trên slide:**
  - **4 chỉ số đặc trưng khó (Kunwar, 2026):** Entropy nền **`6,3 ± 1,5 bits/pixel`** · Saliency thấp **`0,06 ± 0,06`** · Phơi sáng lệch (**`mean = 1,35`**) · Ngoại lệ **`4,3%`** (`plastic 10,8%`, `cardboard 6,8%`, `paper 5,8%`).
  - **Tiền xử lý chuẩn hóa chung:** `RGB → Resize(400×400, BILINEAR) → ImageNet Mean/Std`.
  - **Biến kiểm soát dữ liệu Train:**
    - **`V0` (Tái lập SOTA):** Cắt trần **`CAP = 1.000/lớp` → `8.269` ảnh**.
    - **`V1a–V4` (Cải tiến):** Giữ trọn **`9.802` ảnh** (kiểm chứng có làm suy giảm lớp thiểu số `trash` hay không).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: 4 thẻ đặc trưng dữ liệu; Phải: Sơ đồ so sánh luồng Train `V0 (8.269)` vs `V1–V4 (9.802)`.
- **Lời thuyết trình (Speaker Notes):**
  > "Ảnh trong bộ dữ liệu có nền phức tạp với entropy 6,3, độ nổi bật vật thể rất thấp và lệch sáng mạnh. Toàn bộ thực nghiệm dùng chung chuẩn resize 400×400 Bilinear và chuẩn hóa ImageNet; khác biệt đầu tiên là V1a trở đi giữ đủ 9.802 ảnh thay vì cắt trần xuống 8.269 ảnh như V0."

---

## CHƯƠNG 3 — TÁI LẬP SOTA (V0), CHẨN ĐOÁN LỖI & THIẾT KẾ CẢI TIẾN (SLIDE 10–16)

### Slide 10: Quy Trình Tái Lập Chuẩn SOTA ResNet50 (`V0`) Sang PyTorch
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 2: Phương pháp** — minh bạch chi tiết chuyển thể Baseline bài báo gốc (`src/train_resnet50_baseline.py`).
- **Nội dung hiển thị trên slide:**

| Thành phần tái lập | Thiết kế bài báo Kunwar (2026) | Bản tái lập `V0` (`src/train_resnet50_baseline.py`) |
| :--- | :--- | :--- |
| **Framework & Trọng số** | Keras / TensorFlow + ImageNet | PyTorch + `ResNet50_Weights.IMAGENET1K_V1` |
| **Tập con Train** | Random undersampling (1.000/lớp) | `capped_subset(CAP=1000)` → khóa `8.269` ảnh (`train_subset.json`) |
| **Augmentation** | Biến đổi hình học Keras | Mô phỏng tương đương: `RandomHorizontalFlip()` + `RandomAffine(72°, 0.8–1.2)` |
| **Backbone & Head** | Đóng băng backbone + MLP head | Khóa toàn bộ backbone, giữ BN `eval()`; Head `2048→128→ReLU→Dropout(0.2)→10` |
| **Tối ưu & GPU 4 GB** | 20 epoch, batch chuẩn | 20 epoch, `batch 8 × accum 4 = 32`, AMP `float16`, lưu theo Val Acc |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng 5 dòng đối chiếu giữa bài báo gốc và cài đặt PyTorch của nhóm.
- **Lời thuyết trình (Speaker Notes):**
  > "Nhóm chuyển thể trung thực Baseline ResNet50 từ Keras trong bài báo sang PyTorch trên GPU 4 GB: tái tạo tập con 8.269 ảnh khóa cố định trong train_subset.json, mô phỏng tăng cường lật ngang và affine 72 độ, giữ toàn bộ lớp BatchNorm ở chế độ eval, và tích lũy gradient 8×4 kết hợp AMP float16."

---

### Slide 11: Xác Thực Tái Lập Thành Công SOTA (`V0`) Trên Tập Test Độc Lập
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh `V0` tái lập khớp phong độ SOTA công bố trong bài báo gốc.
- **Nội dung hiển thị trên slide:**

| Phiên bản ResNet50 | Tập đánh giá | Accuracy (%) | Macro F1 (%) | Weighted F1 (%) | F1 `trash` (%) | Số lỗi (`/1.236`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `RN50-256` | Kunwar (2026) — Test | 91,91 | — | *(0,91)* | — | — |
| `RN50-384` | Kunwar (2026) — Test | 92,39 | — | *(0,92)* | — | — |
| **`RN50` *(Original)*** | **Kunwar (2026) — Test** | **92,61** | — | ***(0,92)*** | — | — |
| **`ResNet50 V0` *(Tái lập)*** | **Nhóm — Test (`1.236` ảnh)** | **92,72** | **92,06** | **92,74** | **83,15** | **90** |

- **Kết luận:** `V0` đạt **`92,72%`** (`+0,11 pp` so với `92,61%`) và `Weighted F1 92,74%` (`0,92`) → xác lập thành công **mốc Baseline SOTA tái lập** trên cùng bộ chia khóa `1.236` ảnh Test.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Bảng 4 dòng đối chiếu kết quả Test `V0` với bài báo. Phải: Chèn **`results/resnet50_baseline/confusion_matrix.png`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Đánh giá trên 1.236 ảnh Test, bản V0 tái lập của nhóm đạt 92,72% Accuracy với 90 ảnh sai và Weighted F1 92,74%, gần như trùng khít với mốc 92,61% và 0,92 trong bài báo của Kunwar. Điều này xác nhận bản tái lập đạt chuẩn để làm nền đối chứng cho mọi cải tiến."

---

### Slide 12: Chẩn Đoán 71 Lỗi Của SOTA Tái Lập (`V0`) Trên Validation (`T03`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chỉ ra gốc rễ các lỗi mà bản tái lập SOTA gặp phải.
- **Nội dung hiển thị trên slide:**
  - **Tổng quan V0 trên Validation (`1.221` ảnh):** `94,19% Acc` (`1.150/1.221`), `93,73% Macro F1`, **71 lỗi**.
  - **3 cặp nhầm vật liệu chiếm 35/71 lỗi (`49,30%` tổng lỗi):**
    - **`glass ↔ plastic`: 15 lỗi** (`8` glass→plastic, `7` plastic→glass) — vật liệu trong suốt, thiếu biên rõ.
    - **`cardboard ↔ paper`: 11 lỗi** (`7` cardboard→paper, `4` paper→cardboard) — giấy in màu/bìa mỏng chụp gần.
    - **`glass ↔ metal`: 9 lỗi** (`8` glass→metal, `1` metal→glass) — đáy chai bóng, nắp phản sáng.
  - **Điểm yếu từng lớp:** `trash` có F1 thấp nhất (**`85,11%`**); `metal` bị **11 dương tính giả** (`Precision = 88,66%`); có **8 lỗi `softmax ≥ 90%`** (VD: hộp sữa chua `plastic→cardboard 98,7%`).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Thống kê 3 cặp lỗi (49,3%) + điểm yếu `trash` & `metal`. Phải: **`results/resnet50_baseline/val_confusion_matrix.png`** khoanh vùng 3 cặp nhầm lớn nhất.
- **Lời thuyết trình (Speaker Notes):**
  > "Phân tích chi tiết 71 lỗi của V0 trên tập Validation cho thấy gần một nửa số lỗi rơi vào đúng ba cặp vật liệu dễ nhầm là thủy tinh–nhựa, bìa–giấy và thủy tinh–kim loại; trong khi trash có F1 thấp nhất 85,11% và kim loại bị 11 ca dương tính giả từ bề mặt phản sáng."

---

### Slide 13: Thí Nghiệm Độ Nhạy Ánh Sáng Trên 159 Ảnh `plastic` (`probe_plastic_validation.py`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Cung cấp bằng chứng thí nghiệm bổ trợ trực tiếp cho phương án thiết kế cải tiến.
- **Nội dung hiển thị trên slide:**
  - Nhân toàn ảnh hoặc riêng vùng viền `40 px` (giữ lõi `320×320`) của `159` ảnh `plastic` với hệ số `0,8` và `1,2`:

| Điều kiện biến đổi | Số ảnh đúng (`/159`) | Recall `plastic` (%) | Ảnh đổi nhãn | Đúng → Sai | Sai → Đúng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Ảnh gốc ($400 \times 400$)** | **143** | **89,94** | 0 | 0 | 0 |
| Toàn ảnh $\times 0{,}8$ | 144 | 90,57 | 5 | 1 | 2 |
| **Toàn ảnh $\times 1{,}2$** | **138** | **86,79** | **12** | **8** | **3** |
| Viền 40 px $\times 0{,}8$ | 137 | 86,16 | 6 | 6 | 0 |
| Viền 40 px $\times 1{,}2$ | 137 | 86,16 | 8 | 7 | 1 |

- **→ Hàm ý thiết kế:** Tăng sáng `×1,2` làm mất **5 dự đoán đúng** (`12` ảnh đổi nhãn); đổi riêng viền làm mất **6 ảnh đúng** → Cần **mở khóa tầng sâu (`V2a/V2b`)** để học đặc trưng vật liệu + **ColorJitter nhẹ (`V3/V4`)** để tăng độ bền sáng.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng 5 dòng nổi bật hàng `Toàn ảnh × 1,2` (`-5 đúng`) và `Viền ×0,8 / ×1,2` (`-6 đúng`).
- **Lời thuyết trình (Speaker Notes):**
  > "Thử nghiệm bổ sung trên 159 ảnh nhựa cho thấy chỉ cần tăng sáng toàn ảnh 20%, mô hình mất 5 dự đoán đúng và đổi tới 12 nhãn; đổi riêng viền ngoài 40 pixel cũng làm tụt 6 ảnh. Điều đó chứng tỏ đặc trưng đóng băng của SOTA gốc vừa yếu phân biệt chất liệu, vừa nhạy sáng — mở đường trực tiếp cho tinh chỉnh tầng sâu kết hợp ColorJitter."

---

### Slide 14: Mô Hình ResNet50 & Đầu Phân Loại MLP Tùy Biến
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 3: Mô hình**.
- **Nội dung hiển thị trên slide:**
  - **Cấu trúc mạng cố định qua cả 7 phiên bản (`23.771.594` tham số, `90,97 MiB`):**
    - **Backbone `ResNet50` (ImageNet):** `conv1` → `layer1` (3) → `layer2` (4) → `layer3` (6) → `layer4` (3 khối) → `AdaptiveAvgPool2d` (`2048` chiều), dùng **skip connection** $y = \mathcal{F}(x) + x$ chống vanishing gradient.
    - **Đầu phân loại MLP:** `Linear(2048 → 128)` → `ReLU` → `Dropout(p = 0,2)` → `Linear(128 → 10)`.
  - **Tại sao cố định kiến trúc qua `V0–V4`?** Để **cô lập hoàn toàn mức đóng góp của dữ liệu và chiến lược huấn luyện** so với Baseline SOTA tái lập.
  - **Nhánh mở rộng prototype (`T13`, `src/train_resnet50_v0_se.py`):** Khảo sát thêm khối chú ý kênh `SE-ResNet50` (`24.295.882` tham số, đạt sanity CPU; tách riêng ngoài vòng chọn Winner).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ khối ngang: `[400×400×3] → [conv1, layer1–2 (Khóa)] → [layer3, layer4 (Mở ở V2b/V4)] → [GAP 2048] → [MLP 128→ReLU→Dropout→10]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Về Mô hình, toàn bộ 7 phiên bản V0 đến V4 dùng chung kiến trúc ResNet50 kèm đầu phân loại MLP tổng cộng hơn 23,77 triệu tham số và dung lượng 90,97 MiB. Nhóm giữ nguyên kiến trúc nhằm quy kết minh bạch mọi cải thiện điểm số cho phương pháp huấn luyện; đồng thời cũng thử nghiệm sẵn một prototype SE-ResNet50 đạt sanity CPU làm hướng mở rộng."

---

### Slide 15: Kỹ Thuật Tinh Chỉnh 2 Giai Đoạn, Frozen BN & Khóa Suy Luận Ngày 3
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Giải thích chiều sâu kỹ thuật giúp tinh chỉnh ổn định trên GPU 4 GB và quy trình khóa thí nghiệm Ngày 3.
- **Nội dung hiển thị trên slide:**
  - **Tinh chỉnh 2 giai đoạn (*Two-Stage Fine-Tuning*):**
    - *Giai đoạn 1 (tối đa 5 epoch):* Đóng băng backbone, warmup đầu phân loại MLP với $lr = 10^{-3}$.
    - *Giai đoạn 2 (tối đa 15 epoch):* Mở khóa `layer4` (V2a) hoặc `layer3 + layer4` (V2b, V4) với tốc độ học phân biệt: Backbone $lr = 10^{-5}$, Head $lr = 10^{-4}$ *(dừng sớm nếu Val loss không giảm sau 3 epoch)*.
  - **Giữ nguyên thống kê BatchNorm (`frozen BN stats`):** Batch vật lý = `4` (`accum = 8` → effective `32`) gây nhiễu thống kê lô nhỏ → khóa toàn bộ BN ở `eval()` trong giai đoạn 2.
  - **Khóa quy trình đánh giá Ngày 3 (`configs/day3.lock.json`):** Khóa mã băm `7` checkpoint + cấu hình suy luận đơn lượt (không dùng TTA `T15`, không chỉnh ngưỡng từ chối trên Test, chạy 1 seed `42`).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ 2 pha (`Warmup 5 ep` → `Fine-tune 15 ep, BN eval()`) + huy hiệu khóa `day3.lock.json (7 SHA-256)`.
- **Lời thuyết trình (Speaker Notes):**
  > "Trong tinh chỉnh hai giai đoạn, nhóm khởi động riêng phần đầu 5 epoch trước rồi mới mở layer3 và layer4 với tốc độ học ở backbone nhỏ hơn 10 lần và giữ cố định thống kê BatchNorm do batch vật lý bằng 4. Trước khi bước vào Ngày 3, bảy checkpoint cùng cấu hình suy luận đơn lượt đã được khóa SHA-256 trong day3.lock.json."

---

### Slide 16: Ma Trận Thiết Kế Chuỗi Cải Tiến Có Kiểm Soát (`V0 → V4`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Tổng kết **Mục 2: Phương pháp** — chuỗi ablation thay đổi 1 biến mỗi bước, chọn mô hình duy nhất theo Validation Macro $F_1$.
- **Nội dung hiển thị trên slide:**

| Phiên bản | Vai trò | Tập Train | Loss | Backbone | Tăng cường thêm | Giả thuyết kiểm chứng |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| **V0** | **Baseline SOTA tái lập** | 8.269 | CE chuẩn | Đóng băng | Hình học cơ bản | Mốc chuẩn SOTA từ Kunwar (2026) |
| **V1a** | Cải tiến dữ liệu | **9.802** | CE chuẩn | Đóng băng | Như V0 | Bỏ undersampling giúp tăng độ phủ dữ liệu |
| **V1** | Cải tiến hàm mất mát | 9.802 | **Weighted CE** | Đóng băng | Như V0 | Trọng số nghịch đảo ưu tiên lớp hiếm `trash` |
| **V2a** | Tinh chỉnh khối cuối | 9.802 | Như V1a | **Mở `layer4`** | Như V0 | Thích nghi đặc trưng cấp cao cho vật liệu |
| **V2b** | Mở rộng tinh chỉnh | 9.802 | Như V1a | **Mở `layer3+4`** | Như V0 | Tách thêm kết cấu mịn & phản chiếu |
| **V3** | Tăng cường ánh sáng | 9.802 | Như V1a | Đóng băng | **ColorJitter ±10%** | Khắc phục độ nhạy phơi sáng |
| **V4** | **Kết hợp cải tiến** | 9.802 | Như V1a | **Mở `layer3+4`** | **ColorJitter ±10%** | Đặc trưng sâu (`V2b`) + bền sáng (`V3`) |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng 7 dòng phân rõ luồng Ngày 1 (`V1a/V1`) và Ngày 2 (`V2a/V2b/V3/V4`).
- **Lời thuyết trình (Speaker Notes):**
  > "Bảng này tổng hợp toàn bộ ma trận 7 phiên bản cải tiến có kiểm soát: mỗi biến thể chỉ thay đổi một yếu tố so với nền V1a để tách bạch rõ nguyên nhân cải thiện."

---

## CHƯƠNG 4 — KẾT QUẢ ĐÁNH GIÁ & SO SÁNH VỚI SOTA (SLIDE 17–22)

### Slide 17: Chọn Checkpoint Final Winner Trên Validation (`1.221` Ảnh)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 6: Kết quả đánh giá (Giai đoạn chọn mô hình)** — đầy đủ thời gian và điện năng CodeCarbon của cả 7 mô hình.
- **Nội dung hiển thị trên slide:**

| Mẫu | Epoch | Macro F1 (%) | Acc (%) | F1 `trash` (%) | Lỗi (`/1.221`) | Phút:giây | Wh (CodeCarbon) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| V0 *(Baseline SOTA)* | 15 | 93,73 | 94,19 | 85,11 | 71 | 19:56 | -- |
| V1a *(Full train)* | 19 | 94,13 | 94,51 | 86,67 | 67 | 22:03 | 26,52 |
| V1 *(Class weight)* | 12 | 93,12 | 93,69 | 81,63 | 77 | 18:51 | 22,53 |
| V2a *(Mở `layer4`)* | 14 | 96,27 | 96,56 | **90,32** | 42 | 28:47 | 31,96 |
| V2b *(Mở `layer3+4`)* | 17 | 96,60 | 97,05 | 88,42 | 36 | 39:39 | 43,69 |
| V3 *(V1a + Jitter)* | 16 | 93,60 | 94,02 | 84,21 | 73 | 24:58 | 26,55 |
| **V4 *(V2b + Jitter)*** | **17** | **96,81** | **97,38** | **88,42** | **32** | **40:21** | **43,42** |

- **Kiểm định Bootstrap 95% (`V4 − V2b`):** Chênh lệch `+0,22 pp` (chưa làm tròn), khoảng 95% **`[-0,62; +1,02]` pp** *(chứa 0)* → chọn **`V4 epoch 17`** làm mô hình tích hợp vì dẫn đầu Validation và ít lỗi nhất (**`32`** vs `71` ở V0).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái (64%): Bảng 7 dòng kèm cột `Phút:giây` và `Wh`. Phải (36%): Chèn hình thật **`results/day2_curves.png`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Trên 1.221 ảnh Validation, weighted loss V1 và tăng sáng trên backbone đóng băng V3 đều giảm điểm nhẹ so với V1a. Khi mở khóa layer4 ở V2a và layer3+layer4 ở V2b, Macro F1 vọt lên 96,60%. Cuối cùng V4 kết hợp V2b và ColorJitter đạt đỉnh 96,81% Macro F1 và 97,38% Accuracy trong 40 phút với 43,42 Wh — giảm số lỗi từ 71 xuống còn 32. Vì khoảng Bootstrap 95% so với V2b từ -0,62 đến +1,02 có chứa 0, nhóm chốt V4 làm ứng viên tích hợp nhưng giữ thái độ thận trọng về biến thiên seed."

---

### Slide 18: Kết Quả Chính Thức Cả 7 Mô Hình Trên Tập Test (`1.236` Ảnh — `T17`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Showcase thành quả lớn nhất của Ngày 3 — kiểm thử độc lập toàn bộ 7 phiên bản trên `1.236` ảnh Test (`results/day3/test/comparison.csv`).
- **Nội dung hiển thị trên slide:**

| Mẫu | Epoch | Đúng (`/1.236`) | Lỗi | Test Acc (%) | Macro F1 (%) | Weighted F1 (%) | F1 `trash` (%) | Prec. `metal` (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| V0 *(Baseline SOTA)* | 15 | 1.146 | 90 | 92,72 | 92,06 | 92,74 | 83,15 | 79,28 |
| V1a | 19 | 1.158 | 78 | 93,69 | 92,95 | 93,68 | 83,72 | 81,13 |
| V1 | 12 | 1.153 | 83 | 93,28 | 92,73 | 93,29 | 84,78 | 79,65 |
| V2a | 14 | 1.179 | 57 | 95,39 | 94,96 | 95,37 | 86,67 | 91,92 |
| V2b | 17 | **1.184** | **52** | **95,79** | **95,46** | **95,79** | **89,36** | 91,00 |
| V3 | 16 | 1.157 | 79 | 93,61 | 92,93 | 93,64 | 83,15 | 78,57 |
| **V4 *(Final Winner)*** | **17** | **1.183** | **53** | **95,71** | **95,12** | **95,71** | **85,71** | **91,75** |

- **Điểm nhấn khoa học cực đắt giá:**
  - So với V0, **V4 giảm 37 lỗi (`90 → 53`)**, tăng **`+2,99 pp` Test Accuracy** và **`+3,06 pp` Macro F1**.
  - **Kỷ luật phương pháp luận:** `V2b` đúng hơn `V4` đúng `1` ảnh trên Test (`1.184` vs `1.183`), nhưng **nhóm tuyệt đối không chọn lại theo Test** để bảo vệ tính độc lập khoa học.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Nửa trên: Bảng Test 7 mô hình. Nửa dưới: Chèn biểu đồ song song Validation vs Test **`report/Hinhve/day3_comparison.png`** *(hoặc `results/day3/comparison.png`)*.
- **Lời thuyết trình (Speaker Notes):**
  > "Và đây là kết quả đánh giá chính thức trên 1.236 ảnh Test ở Ngày 3 cho toàn bộ 7 phiên bản. Tất cả các cải tiến V1a đến V4 đều vượt V0 trên tập Test; riêng mô hình chốt V4 đúng 1.183 ảnh, giảm 37 lỗi so với 90 lỗi của V0 và tăng 3,06 điểm phần trăm Macro F1 lên 95,12%. Một chi tiết rất đáng lưu ý về đạo đức khoa học: trên tập Test, V2b đúng nhiều hơn V4 đúng 1 ảnh, nhưng nhóm kiên quyết giữ nguyên V4 đã chọn từ Validation chứ không chọn lại theo tập Test."

---

### Slide 19: Hiệu Năng Chi Tiết 10 Lớp & Ma Trận Nhầm Lẫn Trên Tập Test (`V0` vs `V4`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh sự cải thiện đồng đều trên từng lớp ở tập Test (`results/day3/test/{v0,v4}/classification_report.json`).
- **Nội dung hiển thị trên slide:**

| Lớp (`support` Test) | V0 F1 (%) | V4 Prec. (%) | V4 Rec. (%) | V4 F1 (%) | Tăng F1 ($\Delta$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `metal` (93) | 86,27 *(Prec 79,28)* | **91,75** | 95,70 | **93,68** | **+7,41 pp** |
| `glass` (175) | 89,94 | 94,35 | 95,43 | **94,89** | **+4,95 pp** |
| `battery` (77) | 94,12 | **100,00** | 97,40 | **98,68** | **+4,56 pp** |
| `plastic` (161) | 88,41 | 92,07 | 93,79 | **92,92** | **+4,51 pp** |
| `cardboard` (142) | 93,33 | 97,14 | 95,77 | **96,45** | **+3,12 pp** |
| `paper` (135) | 89,66 | 95,31 | 90,37 | **92,78** | **+3,12 pp** |
| `trash` (46) | 83,15 | 86,67 | 84,78 | **85,71** | **+2,56 pp** |
| `clothes` (190) | 99,21 | 99,47 | 99,47 | **99,47** | `+0,26 pp` |
| `biological` (71) | 97,87 | 95,95 | **100,00** | **97,93** | `+0,06 pp` |
| `shoes` (146) | 98,63 | 98,63 | 98,63 | **98,63** | `0,00 pp` |

- **Lỗi Test cần lưu ý:** V4 đúng `39/46` ảnh `trash`, `89/93` ảnh `metal`; vẫn còn `5` `glass→plastic` và `5` `plastic→glass`.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Bảng 10 lớp Test V0 vs V4. Phải: Chèn trực tiếp **`report/Hinhve/day3_test_v4.png`** *(ma trận nhầm lẫn Test V4)*.
- **Lời thuyết trình (Speaker Notes):**
  > "Trên tập Test, những lớp yếu nhất của Baseline V0 đều bứt phá mạnh mẽ: F1 kim loại tăng 7,41 điểm phần trăm với Precision nhảy từ 79,28% lên 91,75%; thủy tinh tăng 4,95 điểm; pin nguy hại đạt Precision tuyệt đối 100%; rác hữu cơ đạt Recall 100%; và trash tăng lên 85,71% với 39 trên 46 ảnh đúng."

---

### Slide 20: Giải Thích Mô Hình Bằng Grad-CAM Trên 12 Ca Khó (`T11`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Showcase khả năng giải thích (*Explainable AI*) tại khối cuối `layer4` — phân tích khách quan cả ca sửa đúng lẫn ca cùng sai.
- **Nội dung hiển thị trên slide:**
  - **Thiết kế (`results/day3/gradcam/cases.csv`):** Chọn **12 ảnh Validation** từ các lỗi tự tin cao của V0 (đa dạng lớp) → **`V4` sửa đúng `5/12` ca** (`case_01`, `case_04`, `case_06`, `case_08`, `case_11`).
  - **Phân tích 2 trường hợp điển hình:**
    - **Thành công (`case_01.png`):** Hộp nhựa (`plastic_804`) — V0 đoán nhầm `cardboard`, **V4 sửa đúng `plastic`** với bản đồ nhiệt tập trung đúng vùng thân hộp nhựa.
    - **Hạn chế (`case_07.png`):** Pin/ắc quy (`battery_56`) — cả V0 và V4 cùng nhầm `cardboard` khi đều làm nổi vùng nhãn giấy phía trái.
  - **Diễn giải chuẩn khoa học:** Mỗi ảnh chuẩn hóa riêng nên không so độ sáng tuyệt đối giữa hai mô hình; bản đồ nhiệt chỉ biểu thị đóng góp dương tương đối chứ không chứng minh mô hình đã hiểu hoàn toàn chất liệu.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Đặt 2 ảnh thật cạnh nhau:
    - Trái: **`report/Hinhve/day3_gradcam.png`** *(hoặc `results/day3/gradcam/case_01.png` — ca sửa đúng)*
    - Phải: **`results/day3/gradcam/case_07.png`** *(ca cùng nhầm — minh chứng thái độ phân tích khách quan)*
- **Lời thuyết trình (Speaker Notes):**
  > "Để kiểm tra xem mô hình cải tiến nhìn vào đâu khi ra quyết định, nhóm áp dụng Grad-CAM tại lớp layer4 trên 12 ca lỗi tự tin cao của V0, và V4 sửa được 5 trên 12 ca. Ở hình bên trái, với hộp nhựa plastic_804, V0 nhìn lệch và đoán thành bìa, còn V4 tập trung đúng thân hộp và sửa thành nhựa. Tuy nhiên nhóm cũng trình bày thẳng thắn ca battery_56 bên phải: cả hai mô hình cùng bị phần nhãn giấy bên trái đánh lạc hướng thành bìa — cho thấy Grad-CAM giúp phát hiện điểm yếu của mô hình chứ không phải bằng chứng tuyệt đối."

---

### Slide 21: So Sánh Toàn Diện Trên Tập Test Với Bảng 2 SOTA (Kunwar, 2026)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời trực diện **Mục 7: So sánh với SOTA** bằng số liệu Test đầy đủ của cả nhóm và bài báo.
- **Nội dung hiển thị trên slide:**

| Mô hình / Họ kiến trúc | Nguồn *(Tập Test)* | Accuracy (%) | Recall | F1 *(bài báo / Macro)* | Thời gian | Điện năng (kWh) |
| :--- | :--- | :---: | :---: | :---: | ---: | ---: |
| `MN` / `MN-256` / `MN-384` | Kunwar (2026) | 66,94 – 70,39 | 0,65 – 0,68 | 0,65 – 0,68 | 2.420 – 2.537 s | 0,105 – 0,109 |
| **`RN50`** *(256 / 384 / Original)* | Kunwar (2026) | 91,91 – **92,61** | 0,91 – 0,92 | 0,91 – **0,92** | 5.229 – 5.830 s | 0,225 – 0,251 |
| `RN101` *(256 / 384 / Original)* | Kunwar (2026) | 92,31 – **92,77** | 0,92 – 0,93 | 0,92 – **0,93** | 5.147 – 7.446 s | 0,223 – 0,328 |
| `EN-V2M` *(256 / Original / 384)* | Kunwar (2026) | 93,61 – **94,58** | 0,93 – 0,94 | 0,93 – **0,94** | 6.169 – 8.084 s | 0,268 – 0,350 |
| **`EN-V2S`** *(256 / 384 / Original)* | **Kunwar (2026)** | 93,77 – **95,13** | **0,94 – 0,95** | **0,93 – 0,95** | 4.045 – 6.058 s | 0,173 – 0,261 |
| **`ResNet50 V0` *(SOTA tái lập)*** | **Nhóm (`1.236` ảnh)** | **92,72** | **0,9211** | **0,9206** *(0,9274 W.)* | 1.196 s *(Val)* | — |
| **`ResNet50 V4` *(Cải tiến)*** | **Nhóm (`1.236` ảnh)** | **95,71** | **0,9514** | **0,9512** *(0,9571 W.)* | 2.421 s *(Val)* | **0,043** *(RTX 3050)* |

- **3 lưu ý phương pháp luận trung thực (đúng như Báo cáo Chương 4):**
  1. `V4` đạt **`95,71%` Test Acc**, vượt **`+2,99 pp`** so với `V0` (`92,72%`) và cao hơn con số tham khảo `95,13%` của `EfficientNetV2S` trên cùng họ dữ liệu.
  2. Chưa xác minh hai nghiên cứu dùng chung tuyệt đối từng ảnh chia Test; Table 2 bài báo cũng không tách rõ Macro vs Weighted F1.
  3. Khác biệt phần cứng & cỡ ảnh giới hạn việc so sánh trực tiếp thời gian/kWh — bảng bài báo chỉ dùng làm mốc tham chiếu.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Đặt bảng so sánh SOTA đầy đủ 7 hàng gom gọn 15 cấu hình Kunwar + 2 hàng của nhóm, nhấn màu `#00C471` cho dòng **`ResNet50 V4 (95,71%)`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Đặt toàn bộ kết quả Test của nhóm cạnh 15 cấu hình trong Bảng 2 của Kunwar: bản tái lập V0 đạt 92,72% khớp sát mốc ResNet50 gốc 92,61%. Trong khi đó, bản cải tiến V4 giữ nguyên xương sống ResNet50 đã đạt tới 95,71% Accuracy và 95,12% Macro F1 trên tập Test — cao hơn cả mốc 95,13% của EfficientNetV2S trong bài báo. Tuy nhiên nhóm giữ đúng thái độ khoa học khi ghi rõ hai lưu ý: chưa xác nhận hai nghiên cứu dùng chung từng ảnh Test cụ thể và không so trực tiếp kWh do khác phần cứng."

---

### Slide 22: Chi Phí Triển Khai Thực Tế — Benchmark Độ Trễ FP32 & Kích Thước (`T18`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh mô hình cải tiến không làm tăng độ trễ hay dung lượng khi đưa vào sản phẩm thực tế (`results/day3/benchmark.csv`).
- **Nội dung hiển thị trên slide:**
  - **Quy mô mô hình:** `V4` giữ nguyên **`23.771.594` tham số** như `V0` · Kích thước checkpoint: **`90,97 MiB`** (`95.387.676` byte).
  - **Benchmark FP32 (`100` lượt đo sau `10` lượt làm nóng, batch 1, 4 luồng CPU):**

| Thiết bị | Mô hình | Trung vị (`p50`) | Phân vị 95 (`p95`) | Trung bình | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :--- |
| NVIDIA RTX 3050 Laptop (GPU) | `V0` | 11,29 ms | 13,49 ms | 11,58 ms | Đồng bộ CUDA trước & sau |
| **NVIDIA RTX 3050 Laptop (GPU)** | **`V4`** | **11,39 ms** | **15,42 ms** | 11,95 ms | Gần như không tăng trễ (~88 ảnh/s) |
| Intel Core i5-12500H (CPU) | `V0` | 151,05 ms | 257,63 ms | 167,44 ms | 4 luồng CPU |
| **Intel Core i5-12500H (CPU)** | **`V4`** | **133,97 ms** | **233,76 ms** | 151,23 ms | Đáp ứng ~7 ảnh/s không cần GPU |

- **Lưu ý đo lường:** Chỉ đo lượt truyền xuôi (`forward pass`) trên tensor sẵn trên thiết bị; thời gian thực tế qua web còn cộng thêm đọc ảnh, tiền xử lý và truyền mạng.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Chia 2 khối: Trái là 2 thẻ metric (`23,77M tham số` · `90,97 MiB`); Phải là bảng benchmark 4 dòng GPU/CPU.
- **Lời thuyết trình (Speaker Notes):**
  > "Vì V4 giữ nguyên hoàn toàn cấu trúc mạng so với V0, số tham số vẫn là 23,77 triệu và dung lượng tệp trọng số khoảng 91 MiB. Qua 100 lượt đo truyền xuôi FP32, thời gian suy luận trung vị của V4 chỉ mất 11,39 mili-giây trên GPU laptop và 133,97 mili-giây trên CPU — hoàn toàn đủ nhanh để phục vụ nhận diện tương tác theo thời gian thực."

---

## CHƯƠNG 5 — KIẾN TRÚC HỆ THỐNG TÍCH HỢP V4 & LIVE DEMO (2 SLIDE GỌN — SLIDE 23–24)

### Slide 23: Kiến Trúc Đường Ống Suy Luận AI & Kiểm Thử Tích Hợp V4 (`T19, T21`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời gọn **Mục 5: Kiến trúc hệ thống** — chứng minh mô hình `V4` đã tích hợp thành công vào cả FastAPI và Streamlit.
- **Nội dung hiển thị trên slide:**
  - **Đường ống suy luận AI (`POST /api/predict`, `backend/API_CONTRACT.md`):**
    - Ảnh `multipart/form-data` → kiểm tra hợp lệ → **tiền xử lý đồng bộ 100%** (`RGB → Resize 400×400 BILINEAR → ImageNet norm`) → `ClassifierService` mặc định nạp **`checkpoints/resnet50_v4/best.pth`** *(giữ biến `MODEL_CHECKPOINT_PATH` chuyển về V0 khi cần)* → trả Top-1 + **Top-3 độ tin cậy**.
    - Độ tin cậy `< 0,70`: bật chọn **Top-3**; lỗi đầu vào trả HTTP `400/413/422` tường minh (không giả lập kết quả); lưu ý API chạy `FP32` nên có thể lệch rất nhẹ với `CUDA AMP`.
  - **Kết quả kiểm thử tích hợp Ngày 3 (`results/day3/backend_checks.txt` & `verify_day3.py`):**
    - **`157 passed`** (`RUN_REAL_MODEL_TESTS=1 pytest`): kiểm tra tải ảnh thật qua FastAPI cho cả V0 & V4 (đủ 10 lớp, khớp Top-3 & xác suất PyTorch FP32).
    - **Streamlit AppTest (CPU)** khởi động nạp V4 không ngoại lệ · `verify_day3.py` xác minh toàn bộ **`8.652`** dự đoán đã lưu.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ đường ống ngang gọn: `[Camera/Upload] → [Resize 400×400] → [FastAPI / Streamlit (ResNet50 V4)] → [Top-3 & SQLite]` + 2 huy hiệu xanh `157 Backend Tests Passed` và `8.652 Predictions Verified`.
- **Lời thuyết trình (Speaker Notes):**
  > "Sang phần Kiến trúc hệ thống phục vụ Demo mô hình: đến Ngày 3, cả ứng dụng web FastAPI lẫn Streamlit đã mặc định nạp Final Winner V4 trên cùng chuẩn tiền xử lý 400×400 và cơ chế gợi ý Top-3 khi độ tin cậy dưới 0,70. Bộ kiểm thử tự động thực tế với ảnh thật của cả 10 lớp cho thấy 157/157 test backend đạt chuẩn, đồng thời script verify_day3.py đã đối chiếu lại toàn bộ 8.652 dự đoán đã lưu."

---

### Slide 24: Kịch Bản Live Demo Trực Tiếp Mô Hình V4 (EcoSort AI)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trình diễn trực tiếp mô hình **V4** hoạt động đầu–cuối trên web trong ~2 phút.
- **Nội dung hiển thị trên slide:**
  - **Kịch bản Demo 3 bước tại `http://127.0.0.1:8000` (đang phục vụ `ResNet50 V4`, 10 lớp):**
    1. **Quét & Dự đoán AI (`/`)**: Tải lên hoặc chụp Live ảnh rác thải (VD: chai nhựa / kim loại / pin) → quan sát nhãn V4 dự đoán, xác suất **Top-3** và phân loại tái chế / pin nguy hại / hữu cơ.
    2. **Xử lý đầu vào lỗi / độ tin cậy thấp**: Minh họa cảnh báo khi độ tin cậy `< 0,70` hoặc từ chối tệp lỗi (HTTP 400).
    3. **Lưu lịch sử & Quản lý (`/account` → `/management`)**: Lưu nhanh 1 phiên để thấy bảng *Giỏ ve chai* tự động loại trừ `trash`, `battery`, `biological`.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Khung nổi **"LIVE DEMO — ResNet50 V4"** kèm 3 ảnh chụp màn hình dự phòng (`/`, `/management`, `/account`).
- **Lời thuyết trình (Speaker Notes):**
  > "Sau đây em xin chạy demo trực tiếp ứng dụng EcoSort AI đang sử dụng checkpoint Final Winner V4 trên máy. Em sẽ thực hiện quét một ảnh mẫu trên trang chủ để xem xác suất Top-3, kiểm tra cách hệ thống tách biệt pin nguy hại hay rác tái chế, và lưu thử một phiên vào trang Quản lý."

---

## CHƯƠNG 6 — KẾT LUẬN, HẠN CHẾ & HƯỚNG PHÁT TRIỂN (SLIDE 25–26)

### Slide 25: Tổng Kết Đóng Góp & Hạn Chế Nhìn Nhận Thẳng Thắn
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Tổng kết trọn vẹn thành quả 3 ngày và các giới hạn khoa học đã ghi nhận.
- **Nội dung hiển thị trên slide:**
  - **4 đóng góp chính đã hoàn thành & kiểm chứng:**
    1. Phân tích 4 khoảng trống từ *Kunwar (2026)*, kiểm toán `0` rò rỉ trên `12.259` ảnh (`T02`) và tái lập chuẩn xác **`V0` (`92,72%` Test Acc)**.
    2. Thực hiện chuỗi ablation có kiểm soát `V0 → V4` trên Validation (`96,81%` Macro F1) và đánh giá độc lập toàn bộ 7 mô hình trên `1.236` ảnh Test (**`V4`: `95,71%` Acc / `95,12%` Macro F1**, giảm **`90 → 53`** lỗi).
    3. Phân tích **Grad-CAM** (sửa `5/12` ca khó) + benchmark tốc độ FP32 (`11,39 ms` GPU / `133,97 ms` CPU) + prototype `SE-ResNet50` CPU sanity (`T13`).
    4. Tích hợp thành công **`V4`** vào FastAPI & Streamlit với **`157` tests đạt** (`verify_day3.py` kiểm tra `8.652` dự đoán).
  - **Hạn chế nhìn nhận thẳng thắn:**
    - Mới chạy **1 seed (`42`)**; bỏ qua TTA (`T15`) và multi-seed (`T16`) nên chưa đo phương sai giữa các lần khởi tạo.
    - Chưa xác minh trùng từng ảnh Test với bài báo gốc; **chưa có bộ ảnh OOD thực tế Việt Nam (`T10/T18`)**; bài toán hiện ở mức phân loại **đơn vật thể** và lớp `trash` còn nhầm nhẹ (`39/46` trên Test).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Chia đôi rõ ràng: Trái là *4 Thành tựu đã kiểm chứng*, Phải là *4 Hạn chế tồn đọng*.
- **Lời thuyết trình (Speaker Notes):**
  > "Tổng kết lại sau 3 ngày thực hiện, nhóm đã hoàn thành trọn vẹn chu trình nghiên cứu: kiểm toán dữ liệu sạch, tái lập chuẩn V0 đạt 92,72% Test Accuracy, cải tiến có kiểm soát lên V4 đạt 95,71% Accuracy và giảm 37 lỗi trên tập Test, giải thích bằng Grad-CAM, đo tốc độ dưới 12 mili-giây trên GPU và tích hợp V4 chạy ổn định với 157 test đạt chuẩn. Bên cạnh đó, nhóm thẳng thắn ghi nhận hạn chế về việc mới chạy một seed, bài toán đơn vật thể và còn thiếu bộ ảnh OOD tự chụp tại Việt Nam."

---

### Slide 26: Hướng Phát Triển Còn Lại (OOD Việt Nam & Mở Rộng) & Cảm Ơn
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trình bày chính xác phần còn mở trên Google Sheet (`T10/T18` OOD) và khép lại bài thuyết trình.
- **Nội dung hiển thị trên slide:**
  - **Hạng mục tiếp nối ngay (đã chuẩn bị sẵn công cụ):**
    - **Kiểm thử OOD Việt Nam (`T10/T18`):** Đã hoàn thiện tài liệu & script (`docs/OOD_BENCHMARK_GUIDE.md`, `scripts/prepare_ood.py`, `scripts/benchmark_model.py`); chỉ cần bổ sung **30–50 ảnh tự chụp độc lập** (3–5 ảnh/lớp) vào `datasets/ood_vn_test/` để đo độ sụt giảm thực tế giữa V0 và V4 *(không dùng ảnh Test thay thế)*.
  - **Hướng phát triển dài hạn:**
    - Huấn luyện đầy đủ nhánh **`SE-ResNet50`** (`src/train_resnet50_v0_se.py`) + chạy **multi-seed** kiểm định thống kê.
    - Nâng cấp lên **Object Detection** cho ảnh có nhiều rác thải trộn lẫn và thu thập thêm dữ liệu lớp `trash`.
  - **TRÂN TRỌNG CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE — XIN MỜI ĐẶT CÂU HỎI!**
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Nửa trên là khối *OOD Việt Nam (`prepare_ood.py` ready)* + *Hướng mở rộng*; nửa dưới là thông điệp *Cảm ơn & Mời Q&A*.
- **Lời thuyết trình (Speaker Notes):**
  > "Hướng phát triển gần nhất mà nhóm đã chuẩn bị sẵn mã nguồn là thu thập 30 đến 50 ảnh rác thực tế tại Việt Nam để kiểm thử OOD qua các script prepare_ood.py và evaluate_day3.py, sau đó mới hoàn thiện nốt nhánh SE-ResNet50, chạy đa seed và tiến tới Object Detection cho ảnh chứa nhiều vật thể. Em xin chân thành cảm ơn thầy và các bạn đã lắng nghe, rất mong nhận được câu hỏi góp ý từ thầy ạ."

---

## PHỤ LỤC Q&A PHẢN BIỆN NGÀY 3 (SLIDE Q1–Q5)

### Slide Q1: Trên Tập Test, `V2b` Đúng Nhiều Hơn `V4` Một Ảnh (`1.184` vs `1.183`), Vì Sao Không Đổi Sang `V2b`?
- **Mục tiêu:** Bảo vệ sự liêm chính của quy trình Train–Val–Test khi bị hỏi vì sao không chọn con số Test cao nhất (`V2b 95,79%` vs `V4 95,71%`).
- **Nội dung hiển thị trên slide:**
  - **Nguyên tắc vàng của Học máy (`day3_summary.md`):** Tập Test (`1.236` ảnh) chỉ dùng để **đánh giá độc lập 1 lần cuối**, tuyệt đối không dùng để *chọn lại mô hình* (nếu chọn theo Test thì biến Test thành một tập Validation thứ hai gây lạc quan giả).
  - **Cơ sở chọn `V4`:** Dẫn đầu trên Validation (`96,81%` vs `96,60%`, ít lỗi nhất `32` vs `36`); trên Test hai mô hình gần như tương đương (chênh 1 ảnh trong `1.236`), hoàn toàn nằm trong dao động ngẫu nhiên của 1 seed (`Bootstrap 95% CI` trên Val chứa `0`).
- **Lời thuyết trình:** *"Thưa thầy, đây chính là nguyên tắc kỷ luật thí nghiệm nhóm giữ chặt từ đầu. Vì V4 dẫn đầu trên Validation nên đã được khóa bằng SHA-256 trước khi chạy Test. Nếu thấy V2b hơn đúng 1 ảnh trên 1.236 ảnh Test mà quay lại chọn V2b, tập Test sẽ bị rò rỉ làm tập chọn mô hình và đánh mất tính khách quan của đánh giá độc lập ạ."*

---

### Slide Q2: `V4` Đạt `95,71%` Test Cao Hơn `EfficientNetV2S` (`95,13%`) Trong Bài Báo — Đã Thắng Tuyệt Đối Chưa?
- **Mục tiêu:** Trả lời thận trọng, đúng chuẩn học thuật như đã ghi trong `4_Ket_qua_va_so_sanh_SOTA.tex`.
- **Nội dung hiển thị trên slide:**
  - **Điểm mạnh đã chứng minh rõ:** So sánh nội bộ công bằng trên **cùng bộ chia khóa `1.236` ảnh** và **cùng backbone ResNet50**, `V4` (`95,71%`) vượt `V0` tái lập (`92,72%`) tới **`+2,99 pp` Accuracy** và **`+3,06 pp` Macro F1**.
  - **Lý do chỉ dùng Table 2 Kunwar (2026) để tham khảo:** (1) Chưa xác nhận từng ảnh chia Test ở hai nghiên cứu trùng khớp 100%; (2) Bài báo không tách Macro vs Weighted F1; (3) Mới chạy 1 seed (`42`) và khác phần cứng đo điện năng.
- **Lời thuyết trình:** *"Thưa thầy, nhóm khẳng định chắc chắn V4 vượt trội bản tái lập V0 gần 3 điểm Accuracy trên cùng tập Test và cùng xương sống ResNet50. Còn đối với con số 95,13% của EfficientNetV2S trong bài báo, vì hai nghiên cứu có thể khác nhau ở danh sách ảnh chia Test chi tiết và môi trường chạy, nhóm chỉ đặt số liệu của Kunwar làm mốc tham khảo chéo chứ không tuyên bố thắng tuyệt đối trên mặt bằng công bố."*

---

### Slide Q3: Vì Sao `V1` & `V3` Giảm Điểm Khi Đứng Riêng Nhưng `V4` Đạt Đỉnh, Và Grad-CAM Cho Thấy Điều Gì?
- **Mục tiêu:** Liên kết cơ chế học sâu ở Ch. 3 với bằng chứng trực quan Grad-CAM ở Ch. 4.
- **Nội dung hiển thị trên slide:**
  - **Cơ chế tương tác:** Trên backbone đóng băng (`V1`, `V3`), bộ lọc cố định không thích nghi được nên weighted CE hay ColorJitter làm đầu MLP nhiễu thêm. Khi **mở `layer3+layer4` (`V4`)**, các tầng sâu tự học biểu diễn bền sáng để khai thác được ColorJitter.
  - **Vai trò & Giới hạn Grad-CAM (`case_01` vs `case_07`):** Sửa được `5/12` ca khó bằng cách dời vùng chú ý vào đúng thân vật thể (`plastic_804`), nhưng vẫn có ca cùng sai do chú ý vào nhãn giấy (`battery_56`) — Grad-CAM là công cụ chẩn đoán, không phải bằng chứng tuyệt đối mô hình hiểu chất liệu.
- **Lời thuyết trình:** *"Thưa thầy, khi layer3 và layer4 được mở khóa ở V4, mạng tích chập sâu mới có khả năng học tính bất biến với ColorJitter, khắc phục nhược điểm của V3. Qua Grad-CAM trên 12 ca khó, ta thấy ở những ca sửa đúng như hộp nhựa, vùng chú ý gom gọn vào thân vật thể; nhưng ở ca pin nhầm thành bìa, cả hai đều bị vùng chữ in bên trái kéo lệch sự chú ý."*

---

### Slide Q4: Vì Sao Bỏ Qua TTA (`T15`), Multi-seed (`T16`) Và Chỉ Dừng SE-ResNet50 (`T13`) Ở Sanity CPU?
- **Mục tiêu:** Giải thích minh bạch các quyết định phạm vi theo *Checklist 2 người – 3 ngày* và tài nguyên GPU.
- **Nội dung hiển thị trên slide:**
  - **TTA & Ngưỡng từ chối (`T15`):** Đã chọn quy trình suy luận đơn lượt để đảm bảo phép đo tốc độ thực (`11,39 ms` GPU) và tránh tinh chỉnh ngưỡng làm phức tạp đối chứng trực tiếp V0–V4.
  - **Multi-seed (`T16`) & SE-ResNet50 (`T13`):** 7 mô hình V0–V4 đầy đủ trên GPU 4 GB đã mất hơn 3 giờ thực nghiệm thuần; vì thế nhóm chỉ kiểm chứng prototype SE chạy thông suốt trên CPU (`24,30M` tham số, `0,94 s` sanity) và ghi nhận multi-seed + train đầy đủ SE vào hướng phát triển tiếp theo.
- **Lời thuyết trình:** *"Thưa thầy, trên checklist của nhóm, T13, T15 và T16 đều được phân loại là nhánh mở rộng tùy chọn. Nhóm ưu tiên nguồn lực GPU 4 GB để hoàn tất trọn vẹn ma trận 7 mô hình trên cả Validation và Test, benchmark độ trễ và Grad-CAM; còn nhánh SE-ResNet50 đã kiểm chứng prototype chạy sạch trên CPU sẵn sàng huấn luyện đầy đủ ở pha sau."*

---

### Slide Q5: Hiện Trạng Đánh Giá OOD Việt Nam (`T10/T18`) & Độ Lệch Tiềm Ẩn Khi Chạy Web FP32?
- **Mục tiêu:** Giải đáp trọn vẹn phần còn lại duy nhất trên checklist và chi tiết kỹ thuật triển khai.
- **Nội dung hiển thị trên slide:**
  - **Vì sao chưa có số OOD (`results/day3/ood/comparison.csv`):** Nhóm đã chuẩn bị xong kịch bản chuẩn bị manifest kiểm SHA-256 (`scripts/prepare_ood.py`, `docs/OOD_BENCHMARK_GUIDE.md`), nhưng **tuyệt đối không dùng ảnh Test cũ thay thế** và đang chờ thu thập bộ `30–50` ảnh rác Việt Nam tự chụp độc lập.
  - **Web FP32 vs Eval CUDA AMP:** FastAPI & Streamlit chạy chính xác `FP32` (khớp `157` tests kiểm chứng Top-3 so với PyTorch FP32) nên độ lệch xác suất so với eval `fp16` là không đáng kể và không ảnh hưởng quyết định nhãn.
- **Lời thuyết trình:** *"Thưa thầy, nhóm đã xây dựng sẵn quy trình chuẩn hóa manifest OOD và benchmark tự động, nhưng kiên quyết không lấy ảnh từ tập Test để giả làm tập OOD nên phần số liệu này hiện vẫn để mở chờ bộ 30–50 ảnh tự chụp tại Việt Nam. Về phía web demo, hệ thống nạp V4 chạy FP32 và đã được test tự động khớp xác suất từng lớp với mô hình PyTorch gốc."*
