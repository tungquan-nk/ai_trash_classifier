# Kịch Bản Slide Thuyết Trình Chi Tiết — Dự Án EcoSort AI (Trọng Tâm Phân Tích, Tái Lập & Cải Tiến SOTA)

**Đề tài:** Nghiên cứu phân tích, tái lập chuẩn State-of-the-Art (V0) và cải tiến có kiểm soát mô hình ResNet50 cho bài toán phân loại rác thải đa lớp (*kèm ứng dụng Demo EcoSort AI*)  
**Môn học:** Nhập môn Trí tuệ nhân tạo — Trường CNTT\&TT (SOICT), ĐHBK Hà Nội  
**Hình thức trình bày:** 1 người thuyết trình xuyên suốt + Live Demo mô hình trên EcoSort AI + Q&A phản biện  
**Phạm vi & Liêm chính khoa học:** Báo cáo trung thực từ phân tích SOTA *Kunwar (2026)* → tái lập SOTA (`V0`, cả Validation & Test) → chẩn đoán 71 lỗi & độ nhạy sáng → chuỗi cải tiến có kiểm soát đến **Final Winner `V4`** trên Validation (1.221 ảnh); tách bạch rõ Test `V4` (bước `T17` Ngày 3) chưa mở; Web App chỉ giữ vai trò minh họa triển khai mô hình.

---

## Bảng Tổng Hợp Ánh Xạ 7 Yêu Cầu Giảng Viên & Tỷ Trọng Nội Dung (Đồng Bộ 1–1 Với Báo Cáo LaTeX)

| Khối nội dung trên Slide / Chương báo cáo | Yêu cầu của thầy | Số Slide | Tỷ trọng dự kiến |
| :--- | :--- | :--- | :---: |
| Mở đầu & Lộ trình trình bày | — | Slide 1 – Slide 2 | ~5% (~1 phút) |
| **Chương 1:** Bài toán, Lý thuyết môn học & **Phân tích SOTA** | **1. Bài toán** · **7. Phân tích SOTA** | Slide 3 – Slide 6 | **~15%** (~3 phút) |
| **Chương 2:** Dữ liệu đầu vào & Kiểm toán 0 rò rỉ | **4. Dữ liệu đầu vào** | Slide 7 – Slide 9 | **~10%** (~2 phút) |
| **Chương 3:** **Tái lập SOTA (V0)**, Chẩn đoán lỗi, Mô hình & Thiết kế cải tiến | **2. Phương pháp** · **3. Mô hình** | Slide 10 – Slide 16 | **~30%** (~6 phút) |
| **Chương 4:** Kết quả đánh giá & **So sánh đối chứng với SOTA** | **6. Kết quả đánh giá** · **7. So sánh SOTA** | Slide 17 – Slide 21 | **~25%** (~5 phút) |
| **Chương 5:** Kiến trúc suy luận AI & **Live Demo EcoSort AI** *(gọn)* | **5. Kiến trúc hệ thống** | Slide 22 – Slide 23 | **~10%** (~2 phút) |
| **Chương 6:** Kết luận, Hạn chế & Lộ trình Ngày 3 + Cảm ơn | Tổng kết | Slide 24 – Slide 25 | ~5% (~1 phút) |
| **Phụ lục Q&A phản biện SOTA & AI** *(dự phòng khi thầy hỏi)* | Phản biện | Slide Q1 – Slide Q5 | Linh hoạt |

> **Tổng tỷ trọng khối AI / SOTA (Mục 1–4, 6–7): ~85% nội dung** · **Khối Hệ thống & Demo Web: 2 slide gọn (~10%)** đặt sau phần So sánh SOTA.

### Danh sách ảnh/biểu đồ có sẵn ngay trong repo (`results/`)
1. `results/dataset_analysis/class_distribution.png` — Phân bố 10 lớp dữ liệu (**Slide 7**).
2. `results/resnet50_baseline/confusion_matrix.png` — Ma trận nhầm lẫn V0 trên Test `1.236` ảnh (**Slide 11**).
3. `results/resnet50_baseline/val_confusion_matrix.png` — Ma trận nhầm lẫn V0 trên Validation `1.221` ảnh (**Slide 12 & Slide 19**).
4. `results/day2_curves.png` — Đường học & so sánh V0–V4 trên Validation (**Slide 17**).
5. `results/resnet50_v4/val_confusion_matrix.png` — Ma trận nhầm lẫn V4 trên Validation `1.221` ảnh (**Slide 19**).

---

## PHẦN MỞ ĐẦU (SLIDE 1–2)

### Slide 1: Trang Bìa
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Giới thiệu đề tài theo đúng trọng tâm nghiên cứu AI & SOTA của môn *Nhập môn Trí tuệ nhân tạo*.
- **Nội dung hiển thị trên slide:**
  - **TRƯỜNG CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG (SOICT) — ĐHBK HÀ NỘI**
  - **BÁO CÁO DỰ ÁN MÔN HỌC: NHẬP MÔN TRÍ TUỆ NHÂN TẠO** `[TODO: Mã lớp / Mã học phần]`
  - **Chủ đề:** *Phân tích, Tái lập chuẩn State-of-the-Art (ResNet50) và Cải tiến có kiểm soát cho bài toán phân loại rác thải đa lớp (kèm Demo EcoSort AI)*
  - **Nhóm thực hiện:** `[TODO: Họ tên Quân, Phú và các thành viên — MSSV]`
  - **Giảng viên hướng dẫn:** `[TODO: Họ tên GVHD]` — Hà Nội, 12/2026
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Dùng mẫu slide sẵn của bạn; góc dưới đặt lộ trình tóm tắt 4 bước: *Phân tích SOTA (Kunwar, 2026) → Tái lập Baseline V0 → Chẩn đoán lỗi & Cải tiến V1–V4 → Demo mô hình*.
- **Lời thuyết trình (Speaker Notes):**
  > "Em xin chào thầy và các bạn. Hôm nay em xin trình bày dự án môn Nhập môn Trí tuệ nhân tạo của nhóm. Trọng tâm báo cáo của nhóm xoay quanh chuỗi nghiên cứu khoa học: phân tích bài toán và các mô hình State-of-the-Art gần nhất năm 2026 cho bài toán phân loại rác thải, thực hiện tái lập trung thực mốc chuẩn SOTA bằng ResNet50, chẩn đoán các điểm yếu của mô hình gốc để đề xuất chuỗi cải tiến có kiểm soát từ V1 đến V4, và cuối cùng trình diễn mô hình trên ứng dụng web EcoSort AI."

---

### Slide 2: Mục Lục & Cấu Trúc Trình Bày (Khớp 7 Yêu Cầu Môn Học)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Giúp giảng viên đối chiếu ngay đầy đủ 7 đầu mục bắt buộc và nhận thấy trọng tâm AI/SOTA xuyên suốt.
- **Nội dung hiển thị trên slide:**
  1. **Bài toán, Lý thuyết AI & Phân tích SOTA** *(Slides 3–6)* — PEAS, Mitchell $(T,P,E)$, toàn cảnh & 4 khoảng trống SOTA *Kunwar (2026)*
  2. **Dữ liệu đầu vào & Kiểm toán 0-Leakage** *(Slides 7–9)* — *Garbage Dataset* 12.259 ảnh, 10 lớp, kiểm toán pHash
  3. **Tái lập chuẩn SOTA (`V0`) & Chẩn đoán lỗi** *(Slides 10–13)* — Chuyển thể PyTorch `src/train_resnet50_baseline.py`, xác thực Test `92,72%`, mổ xẻ 71 lỗi & độ nhạy sáng
  4. **Mô hình & Thiết kế cải tiến (`V1a → V4`)** *(Slides 14–16)* — ResNet50 + MLP, 2-stage fine-tuning, frozen BN stats, ma trận đối chứng
  5. **Kết quả đánh giá & So sánh với SOTA** *(Slides 17–21)* — Bảng Validation V0–V4, 10 lớp, CM, Bootstrap 95% CI, đối chiếu Table 2 *Kunwar (2026)*
  6. **Kiến trúc đường ống suy luận & Live Demo EcoSort AI** *(Slides 22–23)* — Hạ tầng tích hợp phục vụ chạy thử mô hình
  7. **Kết luận, Hạn chế & Lộ trình Ngày 3 + Q&A** *(Slides 24–25 & Q1–Q5)*
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ lộ trình 7 khối, đánh dấu đậm phần trọng tâm (Mục 1, 3, 4, 5 chiếm ~85% thời lượng) và đánh dấu nhẹ phần Demo (Mục 6).
- **Lời thuyết trình (Speaker Notes):**
  > "Bài trình bày đi qua đúng 7 mục giảng viên yêu cầu theo cấu trúc nghiên cứu đi thẳng vào lõi AI: mở đầu bằng bài toán, lý thuyết môn học và phân tích SOTA hiện tại; tiếp theo là dữ liệu chuẩn không rò rỉ; rồi phần cốt lõi nhất là quá trình tái lập SOTA V0, chẩn đoán lỗi, cải tiến lên V4 và đối chứng lại với bảng SOTA. Phần ứng dụng web EcoSort AI được trình bày gọn ở cuối như công cụ minh họa mô hình chạy thực tế."

---

## CHƯƠNG 1 — BÀI TOÁN, LÝ THUYẾT MÔN HỌC & PHÂN TÍCH SOTA (SLIDE 3–6)

### Slide 3: Bối Cảnh Thực Tiễn & Phát Biểu Bài Toán Phân Loại Rác
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 1: Bài toán**.
- **Nội dung hiển thị trên slide:**
  - **Bối cảnh thực tiễn:** Phân loại rác thủ công tại nguồn tốn nhân lực, dễ lẫn rác nguy hại (`battery`) hoặc hữu cơ (`biological`) vào dòng tái chế, trong khi ảnh rác thực tế chịu nhiễu nền và thay đổi ánh sáng mạnh.
  - **Phát biểu bài toán phân loại đa lớp:**
    - **Đầu vào ($X$):** Ảnh màu RGB của vật thể rác thải (chuẩn hóa kích thước $400 \times 400$).
    - **Tập nhãn ($Y$):** $K = 10$ lớp gồm:
      - *Tái chế / thu gom (7):* `cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`
      - *Hữu cơ (1):* `biological` · *Nguy hại (1):* `battery` · *Hỗn hợp không tái chế (1):* `trash`
    - **Hàm phân loại cần học:** $f: X \to \Delta^{9}$ xuất nhãn $\hat{y} = \arg\max_c P(y=c \mid x)$ kèm phân phối xác suất **Top-3** để hỗ trợ cảnh báo khi không chắc chắn.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ đơn giản `[Ảnh 400×400×3] → [Mô hình học sâu] → [10 nhãn + Top-3 độ tin cậy]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Về mặt bài toán, nhóm giải quyết bài toán phân loại ảnh rác thải sinh hoạt vào 10 lớp, phân tách rõ 7 nhóm có giá trị tái chế hoặc thu gom với rác hữu cơ, rác hỗn hợp và pin nguy hại. Đầu vào là ảnh RGB chuẩn hóa 400×400 và đầu ra là phân phối xác suất trên 10 lớp."

---

### Slide 4: Mô Hình Hóa Theo Lý Thuyết Môn Nhập Môn Trí Tuệ Nhân Tạo
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Liên hệ trực tiếp kiến thức chuẩn trong Giáo trình *Nhập môn TTNT* (SOICT, 2023).
- **Nội dung hiển thị trên slide:**
  - **Mô hình hóa tác tử theo khung PEAS:**
    - **P (Performance):** Macro $F_1$ (chính), Accuracy, Precision/Recall từng lớp, điện năng (Wh).
    - **E (Environment):** Ảnh chụp vật thể rác với nền phức tạp, phơi sáng lệch, nhiều góc chụp.
    - **A (Actuators):** Dự đoán nhãn, gợi ý Top-3, cảnh báo rác nguy hại/tái chế.
    - **S (Sensors):** Tệp ảnh tải lên hoặc luồng camera thiết bị.
  - **6 tính chất môi trường:** Quan sát **bán phần** · **Ngẫu nhiên** *(Stochastic)* · **Từng hồi** *(Episodic)* · **Tĩnh** *(Static)* · **Liên tục** *(không gian pixel)* · **Đơn tác tử**.
  - **Tác tử học (Learning Agent) & Khung Tom Mitchell $(T, P, E)$:**
    - $T$: Phân loại 10 lớp rác · $P$: Macro $F_1$ & Accuracy · $E$: Tập ảnh gán nhãn *Garbage Dataset*.
    - **Bài học Tổng quát hóa & Overfitting:** Khóa chặt 3 tập Train / Val / Test (0 leakage); kiểm soát quá khớp khi tinh chỉnh mạng 50 tầng bằng Dropout, Weight Decay, giữ nguyên BatchNorm stats và Augmentation.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Bảng 4 dòng PEAS + 6 tính chất môi trường; Phải: Sơ đồ 4 khối *Learning Agent* (Thực hiện – Phê bình – Học – Sinh vấn đề) + công thức Mitchell $(T,P,E)$.
- **Lời thuyết trình (Speaker Notes):**
  > "Áp dụng lý thuyết môn Nhập môn Trí tuệ nhân tạo, bài toán được mô hình hóa như một Tác tử có khả năng học. Môi trường mang tính quan sát bán phần, ngẫu nhiên và từng hồi vì các lần dự đoán độc lập nhau trên nền ảnh phức tạp. Theo định nghĩa Tom Mitchell, kinh nghiệm E giúp tối ưu độ đo Macro F1 cho nhiệm vụ T, đồng thời bắt buộc tách độc lập ba tập Train–Val–Test để phát hiện và kiểm soát quá khớp."

---

### Slide 5: Phân Tích Toàn Cảnh State-of-the-Art Nền Tảng (Kunwar, 2026)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Thể hiện khả năng đọc hiểu, phân tích có hệ thống công trình SOTA trước khi bắt tay làm lại.
- **Nội dung hiển thị trên slide:**
  - **Công trình SOTA tham chiếu:** Suman Kunwar (2026), *"The Garbage Dataset (GD): A Multi-Class Image Benchmark for Automated Waste Segregation"*, *Journal of the Brazilian Computer Society*, 32:1 (`doi:10.5753/jbcs.2026.7774`).
  - **Tổng hợp kết quả SOTA trong bài báo (Table 2, đánh giá trên Test):**

| Nhóm kiến trúc SOTA | Phiên bản tiêu biểu | Accuracy (%) | F1 (bài báo) | Thời gian | Điện năng (kWh) | Đánh giá đặc điểm |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Nhẹ / Di động | `MobileNet-384` | 70,39 | 0,68 | 2.411 s | ~0,110 | Nhanh, ít điện nhưng mất nhiều chi tiết → Accuracy quá thấp |
| **Mạng phần dư (Baseline)** | **`ResNet50-Original`** | **92,61** | **0,92** | 5.229 s | 0,231 | Cân bằng tốt; bản `256`/`384` đạt `91,91%` / `92,39%` |
| Mạng phần dư sâu hơn | `ResNet101-Original` | 92,77 | 0,93 | 7.332 s | 0,324 | Tăng +40% thời gian & điện năng nhưng Acc chỉ nhích `+0,16 pp` |
| **SOTA cao nhất bài báo** | **`EfficientNetV2S-Original`** | **95,13** | **0,95** | 6.058 s | 0,266 | Cao nhất bài báo; `V2S-384` đạt `94,50%`, `V2M-384` đạt `94,58%` |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Biểu đồ scatter / bảng nhấn 2 mốc quan trọng: **`ResNet50-Original (92,61%)`** là mốc nhóm tái lập, và **`EfficientNetV2S-Original (95,13%)`** là trần SOTA của bài báo gốc.
- **Lời thuyết trình (Speaker Notes):**
  > "Để không làm mô hình một cách cảm tính, nhóm phân tích kỹ toàn bộ bảng SOTA trong công trình năm 2026 của Kunwar trên Journal of the Brazilian Computer Society. Kết quả bài báo cho thấy MobileNet tuy nhẹ nhưng tụt xuống chỉ còn 70,39%. Trong khi đó, tăng kích thước từ ResNet50 lên ResNet101 tốn thêm 40% thời gian và điện năng nhưng chỉ tăng vỏn vẹn 0,16 điểm Accuracy. Mốc ResNet50-Original đạt 92,61%, còn EfficientNetV2S-Original là mô hình SOTA cao nhất bài báo với 95,13%."

---

### Slide 6: Phân Tích 4 Khoảng Trống Của SOTA & Định Vị Bài Toán Cải Tiến
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời câu hỏi lớn: *Vì sao SOTA trong bài báo còn dư địa cải tiến và nhóm tiếp cận từ góc độ nào?*
- **Nội dung hiển thị trên slide:**
  - **4 khoảng trống kỹ thuật trong quy trình Transfer Learning của Kunwar (2026):**
    1. **Cắt giảm dữ liệu Train (`CAP = 1.000/lớp`):** Bài báo dùng undersampling từ `9.802` xuống `8.269` ảnh → bỏ phí ~1.533 ảnh hợp lệ ở các lớp khó như `plastic`, `glass`, `cardboard`.
    2. **Đóng băng toàn bộ backbone:** Chỉ huấn luyện đầu phân loại MLP từ đặc trưng cố định của ImageNet → khó tách ranh giới tinh tế giữa vật liệu trong suốt, phản quang và giấy–bìa.
    3. **Chưa xử lý độ lệch sáng (`brightness skew`):** Dữ liệu có nền phức tạp và lệch phơi sáng mạnh nhưng chưa thử tăng cường ánh sáng có kiểm soát kết hợp tinh chỉnh tầng sâu.
    4. **Chưa chẩn đoán lỗi theo cặp & độ nhạy nhiễu:** Chưa lượng hóa nguyên nhân sai sót của ResNet50 để cải tiến có mục tiêu.
  - **Định vị 2 giai đoạn nghiên cứu của nhóm:**
    - **Bước A — Tái lập SOTA (`V0`):** Dựng lại đúng chuẩn ResNet50 bài báo để kiểm chứng độ tương đồng.
    - **Bước B — Cải tiến có kiểm soát (`V1a → V4`):** Giữ nguyên kiến trúc ResNet50 để đo thuần túy giá trị của dữ liệu và phương pháp huấn luyện khi lấp 4 khoảng trống trên.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: 4 thẻ *"Khoảng trống SOTA bài báo"* → Mũi tên hướng sang Phải: 4 thẻ *"Giải pháp tương ứng trong V1a–V4"*.
- **Lời thuyết trình (Speaker Notes):**
  > "Từ bảng kết quả SOTA đó, nhóm đặt câu hỏi: liệu ResNet50 bị giới hạn ở 92,61% là do bản thân kiến trúc, hay do quy trình huấn luyện trong bài báo vẫn còn khoảng trống? Phân tích kỹ cho thấy bài báo đã cắt trần mỗi lớp xuống 1.000 ảnh, giữ đóng băng toàn bộ backbone ImageNet và chưa xử lý độ nhạy sáng. Do đó, nhóm chọn giữ nguyên backbone ResNet50, tái lập lại đúng V0 làm mốc chuẩn SOTA, rồi lấp từng khoảng trống một để chứng minh hiệu quả cải tiến."

---

## CHƯƠNG 2 — DỮ LIỆU ĐẦU VÀO & KIỂM TOÁN 0-LEAKAGE (SLIDE 7–9)

### Slide 7: Bộ Dữ Liệu Garbage Dataset (12.259 Ảnh, 10 Lớp)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 4: Dữ liệu đầu vào** — nguồn, quy mô và độ lệch lớp.
- **Nội dung hiển thị trên slide:**
  - Làm sạch từ **20.212 ảnh thô** xuống còn **12.259 ảnh JPEG** hợp lệ thuộc **10 lớp**.
  - **Tập chia khóa (80 / 10 / 10, `seed = 42`):** Train `9.802` · Validation `1.221` · Test `1.236`.
  - **Thách thức mất cân bằng lớp (~4,2×):**

| Lớp | Tổng | Train | Val | Test | Lớp | Tổng | Train | Val | Test |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `clothes` | 1.892 | 1.513 | 189 | 190 | `paper` | 1.336 | 1.068 | 133 | 135 |
| `glass` | 1.736 | 1.388 | 173 | 175 | `metal` | 930 | 744 | 93 | 93 |
| `plastic` | 1.597 | 1.277 | 159 | 161 | `battery` | 756 | 604 | 75 | 77 |
| `shoes` | 1.449 | 1.159 | 144 | 146 | `biological` | 699 | 559 | 69 | 71 |
| `cardboard` | 1.411 | 1.128 | 141 | 142 | **`trash`** | **453** | **362** | **45** | **46** |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Nửa trái: Bảng số liệu 10 lớp (nhấn đỏ dòng `trash` chỉ có 45 ảnh Validation).
  - Nửa phải: Chèn hình thật **`results/dataset_analysis/class_distribution.png`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Về Dữ liệu đầu vào, bộ Garbage Dataset gồm 12.259 ảnh sạch trên 10 lớp và được chia khóa theo tỷ lệ 80/10/10 với 9.802 ảnh Train, 1.221 ảnh Validation và 1.236 ảnh Test. Nhìn vào biểu đồ phân bố, độ lệch giữa lớp lớn nhất là clothes và lớp nhỏ nhất là trash lên tới hơn 4 lần, khiến tập Validation chỉ có 45 ảnh trash."

---

### Slide 8: Quy Trình Kiểm Toán Chống Rò Rỉ Dữ Liệu (`T01–T02`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh tính chặt chẽ của dữ liệu trước khi tái lập và cải tiến SOTA.
- **Nội dung hiển thị trên slide:**
  - **Làm sạch từ nguồn bài báo:** Loại trùng tuyệt đối (**MD5**), gần trùng (**pHash**), xóa ảnh chứa watermark (TrustMark) và ảnh thiếu kênh RGB / chứa kênh alpha.
  - **Kiểm toán độc lập của nhóm trước khi huấn luyện (`scripts/audit_near_duplicates.py`):**
    - Kiểm tra băm ảnh **pHash 64-bit** (trên ảnh trung gian $32 \times 32$, ngưỡng khoảng cách Hamming $< 5$) xuyên suốt ranh giới `Train / Val / Test`.
    - Phát hiện **3 cặp ứng viên nghi ngờ** → kiểm tra thủ công ảnh gốc (`results/data_audit/review.md`).
    - **Kết luận:** Cả 3/3 cặp đều là **cảnh báo nhầm** *(khác vật thể, chỉ trùng bố cục nền tối giản)* → Xác nhận **0 rò rỉ dữ liệu**, khóa toàn vẹn split bằng kiểm tra SHA-256 (`day1.lock.json`).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Lưu đồ 4 bước: `[Khóa manifest Seed 42] → [Quét pHash 64-bit, Hamming < 5] → [Thẩm định thủ công 3 cặp] → [Xác nhận 0-Leakage (SHA-256 Lock)]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Một điểm thường bị bỏ qua khi làm bài toán ảnh là trùng lặp ngầm xuyên giữa tập Train và tập Test làm điểm số bị ảo. Vì vậy ở bước kiểm toán dữ liệu T02, nhóm chạy pHash 64-bit với ngưỡng Hamming dưới 5 để quét toàn bộ ranh giới Train–Val–Test. Hệ thống ghi nhận 3 cặp nghi ngờ, nhưng sau khi đối chiếu thủ công ảnh gốc thì cả 3 đều là cảnh báo nhầm. Nhóm khóa chặt bộ chia này bằng mã băm SHA-256 cho toàn bộ thực nghiệm."

---

### Slide 9: Thách Thức Thị Giác, Tiền Xử Lý & Khác Biệt Tập Train (`V0` vs `V1–V4`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chỉ ra đặc trưng khó của ảnh đầu vào và sự khác biệt kiểm soát giữa SOTA tái lập với chuỗi cải tiến.
- **Nội dung hiển thị trên slide:**
  - **4 chỉ số đặc trưng khó (Kunwar, 2026):**
    - Entropy nền rất cao (**`6,3 ± 1,5 bits/pixel`**) · Độ nổi bật vật thể thấp (**`saliency = 0,06 ± 0,06`**).
    - Độ sáng lệch về vùng phơi sáng mạnh (**`mean = 1,35`**).
    - Tỷ lệ mẫu ngoại lệ **`4,3%`**, tập trung ở `plastic` (`10,8%`), `cardboard` (`6,8%`), `paper` (`5,8%`).
  - **Chuẩn hóa đầu vào đồng nhất:** `RGB → Resize(400×400, BILINEAR) → Chuẩn hóa ImageNet` (Mean/Std).
  - **Biến kiểm soát tập Train:**
    - **`V0` (Tái lập SOTA):** Giới hạn **`CAP = 1.000 ảnh/lớp` → `8.269 ảnh`** (chỉ cắt bớt 6 lớp có $>1.000$ ảnh).
    - **`V1a–V4` (Cải tiến):** Dùng toàn bộ **`9.802 ảnh`**, kiểm chứng tác động trên lớp ít mẫu `trash`.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: 4 chỉ số đặc trưng dữ liệu; Phải: Sơ đồ so sánh luồng Train `V0 (8.269 ảnh)` vs `V1–V4 (9.802 ảnh)` đi vào cùng chuẩn tiền xử lý `400×400`.
- **Lời thuyết trình (Speaker Notes):**
  > "Dữ liệu này khó ở bốn điểm đã được định lượng trong bài báo: nền nhiễu cao với entropy 6,3, độ nổi bật vật thể chỉ 0,06, ánh sáng lệch phơi sáng mạnh và tới 10,8% ảnh nhựa là mẫu ngoại lệ. Để so sánh công bằng, tất cả phiên bản đều chuẩn hóa về ảnh 400×400 chuẩn ImageNet; điểm khác biệt đầu tiên ở dữ liệu là V0 tái lập theo bài báo chỉ dùng 8.269 ảnh do cắt trần 1.000 ảnh mỗi lớp, còn V1 đến V4 giữ lại toàn bộ 9.802 ảnh."

---

## CHƯƠNG 3 — TÁI LẬP SOTA (V0), CHẨN ĐOÁN LỖI & THIẾT KẾ CẢI TIẾN (SLIDE 10–16)

### Slide 10: Quy Trình Tái Lập Chuẩn SOTA ResNet50 (`V0`) Sang PyTorch
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 2: Phương pháp** — làm rõ công sức kỹ thuật khi tái lập trung thực Baseline SOTA từ bài báo gốc (`src/train_resnet50_baseline.py`).
- **Nội dung hiển thị trên slide:**

| Thành phần tái lập | Thiết kế bài báo Kunwar (2026) | Cài đặt tái lập `V0` của nhóm (`src/train_resnet50_baseline.py`) |
| :--- | :--- | :--- |
| **Framework & Trọng số** | Keras / TensorFlow + ImageNet | PyTorch + `ResNet50_Weights.IMAGENET1K_V1` |
| **Phân bố Train** | Undersampling trần 1.000 ảnh/lớp | `capped_subset(CAP=1000)` → khóa `8.269` ảnh trong `train_subset.json` |
| **Augmentation** | Biến đổi hình học Keras | Mô phỏng tương đương: `RandomHorizontalFlip()` + `RandomAffine(72°, scale 0.8–1.2)` |
| **Head & BatchNorm** | Đóng băng backbone + MLP head | Khóa toàn bộ backbone, giữ toàn bộ BN ở `eval()`; Head `2048→128→ReLU→Dropout(0.2)→10` |
| **Tối ưu & GPU 4 GB** | 20 epoch, batch chuẩn | 20 epoch, `batch 8 × accum 4 = 32`, AMP `float16`, lưu `best.pth` theo Val Acc |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng đối chiếu 5 hàng rõ ràng giữa bài báo gốc và mã nguồn PyTorch tái lập của nhóm.
- **Lời thuyết trình (Speaker Notes):**
  > "Đây là quá trình nhóm tái lập trung thực chuẩn SOTA ResNet50 của Kunwar sang PyTorch trên GPU laptop 4 GB. Nhóm sử dụng trọng số tiền huấn luyện ImageNet, tái tạo tập con cắt trần 1.000 ảnh mỗi lớp với danh sách khóa trong train_subset.json, mô phỏng lại bộ tăng cường lật ngang và biến đổi affine góc 72 độ, giữ cố định toàn bộ lớp BatchNorm ở chế độ eval, và dùng tích lũy gradient 8×4 với mixed precision float16 để giữ đúng effective batch size 32."

---

### Slide 11: Xác Thực Tái Lập Thành Công SOTA (`V0`) Trên Tập Test Độc Lập
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh bản `V0` tái lập đạt đúng phong độ của bài báo gốc trước khi dùng làm mốc đối chứng cho các bản cải tiến.
- **Nội dung hiển thị trên slide:**

| Phiên bản ResNet50 | Nguồn / Tập đánh giá | Accuracy (%) | Macro F1 (%) | Weighted F1 (%) | F1 `trash` (%) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `ResNet50-256` | Kunwar (2026) — Test | 91,91 | — | *(0,91)* | — |
| `ResNet50-384` | Kunwar (2026) — Test | 92,39 | — | *(0,92)* | — |
| **`ResNet50-Original`** | **Kunwar (2026) — Test** | **92,61** | — | ***(0,92)*** | — |
| **`ResNet50 V0` *(Tái lập)*** | **Nhóm — Test (`1.236` ảnh)** | **92,72** | **92,06** | **92,74** | **83,15** |

- **Kết luận xác thực (`results/resnet50_baseline/test_metrics.json`):**
  - Test Accuracy đạt **`92,72%`** (chỉ chênh `+0,11 pp` so với `92,61%` của bài báo), Weighted F1 đạt **`92,74%`** (khớp mức `0,92` công bố).
  - **→ Đủ cơ sở khoa học công nhận `V0` là mốc Baseline SOTA tái lập công bằng trên cùng bộ chia 80/10/10.**
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Bảng 4 dòng đối chiếu kết quả Test `V0` với 3 mốc ResNet50 trong bài báo.
  - Phải: Chèn trực tiếp hình thật **`results/resnet50_baseline/confusion_matrix.png`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Để kiểm chứng bản tái lập V0 có thật sự chuẩn xác hay không, nhóm đánh giá V0 trên tập Test 1.236 ảnh độc lập. Kết quả thu được là 92,72% Accuracy và 92,74% Weighted F1 — gần như trùng khít với mốc 92,61% và 0,92 mà Kunwar công bố. Điều này khẳng định nhóm đã tái lập thành công SOTA ResNet50 và có một điểm mốc đối chứng hoàn toàn đáng tin cậy."

---

### Slide 12: Chẩn Đoán 71 Lỗi Của SOTA Tái Lập (`V0`) Trên Validation (`T03`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Thể hiện tư duy phân tích sâu (*Error Analysis*) để tìm đúng nguyên nhân trước khi thiết kế cải tiến.
- **Nội dung hiển thị trên slide:**
  - **Tổng quan V0 trên Validation (`1.221` ảnh):** `94,19% Acc` (`1.150/1.221`), `93,73% Macro F1`, **71 lỗi**.
  - **3 cặp nhầm vật liệu chiếm 35/71 lỗi (49,30% tổng số lỗi):**
    - **`glass ↔ plastic`: 15 lỗi** (8 glass → plastic, 7 plastic → glass) — chai hộp trong suốt, mất góc cạnh.
    - **`cardboard ↔ paper`: 11 lỗi** (7 cardboard → paper, 4 paper → cardboard) — giấy in màu/bìa mỏng chụp cận cảnh.
    - **`glass ↔ metal`: 9 lỗi** (8 glass → metal, 1 metal → glass) — nắp kim loại, bề mặt bóng phản sáng.
  - **Điểm nghẽn theo lớp:** `trash` có F1 thấp nhất (**`85,11%`**, 5 bỏ sót + 9 dương tính giả); `metal` nhận **11 dương tính giả** (Precision chỉ **`88,66%`**).
  - **8 lỗi "tự tin sai" (`softmax ≥ 90%`)** — ví dụ hộp sữa chua `plastic→cardboard (98,7%)`, đáy chai `plastic→glass (97,9%)`.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Thống kê 3 cặp lỗi (49,3%) + điểm nghẽn `trash` & `metal`.
  - Phải: Chèn trực tiếp **`results/resnet50_baseline/val_confusion_matrix.png`** và khoanh highlight 3 cặp nhầm lớn nhất.
- **Lời thuyết trình (Speaker Notes):**
  > "Sau khi có mốc V0 chuẩn xác, nhóm không đoán mò cách sửa mà đi phân tích toàn bộ 71 ảnh đoán sai của V0 trên tập Validation. Kết quả cực kỳ rõ nét: gần một nửa số lỗi đến từ đúng ba cặp vật liệu dễ nhầm là thủy tinh–nhựa, bìa–giấy và thủy tinh–kim loại. Bên cạnh đó, lớp trash có F1 thấp nhất 85,11% và kim loại bị 11 ca dương tính giả phần lớn do bề mặt chai lọ thủy tinh phản sáng."

---

### Slide 13: Thí Nghiệm Độ Nhạy Ánh Sáng Trên 159 Ảnh `plastic` (`probe_plastic_validation.py`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Đưa ra bằng chứng thực nghiệm độc đáo giải thích vì sao SOTA đóng băng rất dễ tổn thương trước thay đổi ánh sáng và viền ảnh.
- **Nội dung hiển thị trên slide:**
  - **Thiết kế phép thử bổ sung trên 159 ảnh lớp `plastic` (Validation):** Nhân toàn ảnh hoặc riêng vùng viền `40 px` (giữ nguyên vùng lõi `320×320`) với hệ số `0,8` (tối đi) và `1,2` (sáng lên).

| Điều kiện thử nghiệm | Số ảnh đúng (`/159`) | Recall `plastic` (%) | Ảnh đổi nhãn | Đúng → Sai | Sai → Đúng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Ảnh gốc ($400 \times 400$)** | **143** | **89,94** | 0 | 0 | 0 |
| Toàn ảnh $\times 0{,}8$ *(tối hơn)* | 144 | 90,57 | 5 | 1 | 2 |
| **Toàn ảnh $\times 1{,}2$ *(sáng hơn)*** | **138** | **86,79** | **12** | **8** | **3** |
| Viền 40 px $\times 0{,}8$ | 137 | 86,16 | 6 | 6 | 0 |
| Viền 40 px $\times 1{,}2$ | 137 | 86,16 | 8 | 7 | 1 |

- **→ Kết luận dẫn dắt cải tiến:** Tăng sáng `×1,2` làm mất **5 dự đoán đúng** (đổi 12 nhãn); nhiễu vùng viền làm mất **6 dự đoán đúng** → **Cần vừa mở khóa tầng sâu để học đặc trưng bề mặt (`V2a/V2b`), vừa tăng cường độ sáng/tương phản nhẹ (`V3/V4`).**
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng 5 dòng nổi bật hàng `Toàn ảnh × 1,2` (`-5 đúng`, 12 ảnh đổi nhãn) và biểu đồ cột nhỏ minh họa sự tụt Recall của `plastic`.
- **Lời thuyết trình (Speaker Notes):**
  > "Chưa dừng lại ở ma trận nhầm lẫn, nhóm viết thêm thí nghiệm thăm dò độ nhạy ánh sáng trên đúng 159 ảnh lớp nhựa. Khi tăng độ sáng toàn ảnh thêm 20%, số ảnh đoán đúng giảm ngay 5 ảnh và có tới 12 ảnh bị đổi nhãn. Thậm chí chỉ làm tối hoặc làm sáng vùng viền ngoài 40 pixel cũng làm tụt 6 ảnh đúng. Bằng chứng này cho thấy bộ trích xuất đặc trưng đóng băng của SOTA gốc vừa yếu về chất liệu vừa mong manh trước ánh sáng — đó chính là căn cứ trực tiếp cho thiết kế cải tiến tiếp theo."

---

### Slide 14: Mô Hình ResNet50 & Đầu Phân Loại MLP Tùy Biến
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 3: Mô hình** — làm rõ cấu trúc mạng và cách tùy biến đầu phân loại.
- **Nội dung hiển thị trên slide:**
  - **Trục xương sống (Backbone):** `ResNet50` tiền huấn luyện ImageNet (`23,5M+` tham số ở backbone):
    - `conv1` → `layer1` (3 khối) → `layer2` (4 khối) → `layer3` (6 khối) → `layer4` (3 khối) → `AdaptiveAvgPool2d` (`2048` chiều).
    - Cơ chế **Residual Skip Connection** ($y = \mathcal{F}(x) + x$) chống suy biến gradient khi mở khóa tầng sâu.
  - **Đầu phân loại MLP của nhóm:**
    - `Linear(2048 → 128)` → `ReLU` → `Dropout(p = 0,2)` → `Linear(128 → 10)` *(chống quá khớp trên đầu phân loại mới)*.
  - **Vì sao giữ nguyên ResNet50 qua toàn bộ V0–V4?** Để **cô lập hoàn toàn hiệu quả của dữ liệu & phương pháp huấn luyện** so với bản SOTA gốc, không lẫn với lợi thế đổi sang kiến trúc nặng hơn.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ kiến trúc ngang: `[400×400×3] → [conv1, layer1, layer2 (Khóa)] → [layer3, layer4 (Mở khóa ở V2b/V4)] → [GAP 2048] → [MLP 128 → Dropout 0.2 → 10]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Về Mô hình, nhóm giữ cố định kiến trúc ResNet50 tiền huấn luyện kết hợp đầu phân loại MLP gồm 128 nút ẩn, ReLU, Dropout 0,2 và tầng ra 10 lớp. Việc giữ nguyên kiến trúc qua toàn bộ chuỗi V0 đến V4 có chủ đích rất rõ: mọi mức tăng điểm về sau đều được quy kết minh bạch cho dữ liệu và kỹ thuật huấn luyện chứ không phải do đổi sang một mạng lớn hơn."

---

### Slide 15: Kỹ Thuật Tinh Chỉnh Hai Giai Đoạn & Giữ Nguyên BatchNorm Stats
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Giải thích cơ chế kỹ thuật giúp việc tinh chỉnh mô hình vượt trội SOTA gốc mà không sụp đổ trên GPU 4 GB.
- **Nội dung hiển thị trên slide:**
  - **Chiến lược Tinh chỉnh 2 giai đoạn (*Two-Stage Fine-Tuning*):**
    - **Giai đoạn 1 — Warmup Head (tối đa 5 epoch):** Đóng băng toàn bộ backbone, chỉ học MLP head với $lr = 10^{-3}$ để ổn định hướng gradient trước.
    - **Giai đoạn 2 — Fine-tuning có chọn lọc (tối đa 15 epoch):** Mở khóa `layer4` (V2a) hoặc `layer3 + layer4` (V2b, V4) với tốc độ học phân biệt: Backbone $lr = 10^{-5}$, Head $lr = 10^{-4}$ *(nhỏ hơn 10× ở backbone để không phá đặc trưng ImageNet)*.
  - **Cơ chế *Frozen BatchNorm Stats* (`BN eval()`):**
    - Khi mở khóa tầng sâu trên GPU `4 GB`, batch vật lý phải giảm từ `8` xuống **`4`** (tích lũy 8 bước = 32).
    - Batch `4` làm ước lượng `mean/var` của BatchNorm dao động mạnh → nhóm giữ toàn bộ lớp BN ở chế độ **`eval()`** xuyên suốt giai đoạn 2, giúp huấn luyện ổn định và hội tụ sạch.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ 2 giai đoạn song song kèm thông số LR (`1e-3` → `1e-5 / 1e-4`), `batch 4 × accum 8 = 32`, và biểu tượng ổ khóa trên các lớp `BatchNorm`.
- **Lời thuyết trình (Speaker Notes):**
  > "Để mở khóa các tầng sâu an toàn trên GPU 4 GB, nhóm áp dụng tinh chỉnh hai giai đoạn kèm khóa thống kê BatchNorm. Giai đoạn đầu chỉ huấn luyện đầu phân loại trong tối đa 5 epoch để tránh gradient nhiễu làm hỏng trọng số ImageNet. Sang giai đoạn hai mới mở khóa layer4 hoặc layer3+layer4 với tốc độ học ở backbone nhỏ hơn 10 lần. Đồng thời do batch vật lý chỉ còn 4 khi fine-tuning, việc giữ cố định running mean và variance của BatchNorm giúp quá trình tối ưu không bị mất ổn định."

---

### Slide 16: Ma Trận Thiết Kế Chuỗi Cải Tiến Có Kiểm Soát (`V0 → V4`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Tổng kết **Mục 2: Phương pháp** — chuỗi ablation 7 phiên bản thay đổi 1 yếu tố tại một thời điểm, xếp hạng theo Validation **Macro $F_1$**.
- **Nội dung hiển thị trên slide:**

| Phiên bản | Vai trò | Tập Train | Loss | Backbone | Tăng cường thêm | Giả thuyết kiểm chứng |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| **V0** | **Baseline SOTA tái lập** | 8.269 | CE chuẩn | Đóng băng | Hình học cơ bản | Mốc chuẩn SOTA từ Kunwar (2026) |
| **V1a** | Cải tiến dữ liệu | **9.802** | CE chuẩn | Đóng băng | Như V0 | Giữ đủ dữ liệu Train thay vì undersampling |
| **V1** | Cải tiến hàm mất mát | 9.802 | **Weighted CE** | Đóng băng | Như V0 | Phạt mạnh lớp hiếm (`trash`) xử lý lệch lớp |
| **V2a** | Tinh chỉnh nông hơn | 9.802 | Như V1a | **Mở `layer4`** | Như V0 | Thích nghi biểu diễn mức cao cho vật liệu rác |
| **V2b** | Mở rộng tinh chỉnh | 9.802 | Như V1a | **Mở `layer3+4`** | Như V0 | Học thêm kết cấu mịn & phản chiếu |
| **V3** | Tăng cường ánh sáng | 9.802 | Như V1a | Đóng băng | **ColorJitter ±10%** | Khắc phục độ nhạy phơi sáng từ phép thử `plastic` |
| **V4** | **Kết hợp cải tiến** | 9.802 | Như V1a | **Mở `layer3+4`** | **ColorJitter ±10%** | Đặc trưng sâu (`V2b`) + bền sáng (`V3`) |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng 7 dòng kèm mũi tên nhánh bên cạnh cho thấy luồng lựa chọn: `V0 → {chọn V1a over V1} → {thử V2a, V2b, V3} → {kết hợp V2b + V3 thành V4}`.
- **Lời thuyết trình (Speaker Notes):**
  > "Đây là ma trận toàn bộ 7 phiên bản đối chứng của nhóm, mỗi bước chỉ thay đổi một yếu tố và đều giữ nguyên seed 42, kích thước 400×400 và chọn mô hình theo Validation Macro F1. Ngày 1 so V1a và V1 để chốt dữ liệu và hàm loss; Ngày 2 thử mở layer4 ở V2a, layer3+4 ở V2b, thử riêng ColorJitter ở V3, rồi hợp nhất những thay đổi tốt nhất thành V4."

---

## CHƯƠNG 4 — KẾT QUẢ ĐÁNH GIÁ & SO SÁNH VỚI STATE-OF-THE-ART (SLIDE 17–21)

### Slide 17: Kết Quả Đối Chứng V0 → V4 Trên Tập Validation (`1.221` Ảnh)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời **Mục 6: Kết quả đánh giá** — bảng đối chứng đầy đủ nhất chứng minh giá trị chuỗi cải tiến vượt trội mốc SOTA tái lập V0.
- **Nội dung hiển thị trên slide:**

| Phiên bản | Epoch | Macro F1 (%) | Acc (%) | F1 `trash` (%) | Prec. `metal` (%) | Số lỗi (`/1.221`) | Năng lượng (Wh) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| V0 *(Baseline SOTA tái lập)* | 15 | 93,73 | 94,19 | 85,11 | 88,66 | 71 | — |
| V1a *(Full 9.802 train, CE)* | 19 | 94,13 | 94,51 | 86,67 | 91,30 | 67 | — |
| V1 *(Full train + Weighted CE)* | 12 | 93,12 | 93,69 | 81,63 | 87,76 | 77 | — |
| V2a *(V1a + mở `layer4`)* | 14 | 96,27 | 96,56 | **90,32** | 97,78 | 42 | — |
| V2b *(V1a + mở `layer3+4`)* | 17 | 96,60 | 97,05 | 88,42 | **97,83** | 36 | — |
| V3 *(V1a + ColorJitter ±10%)* | 16 | 93,60 | 94,02 | 84,21 | 87,88 | 73 | — |
| **V4 *(V2b + ColorJitter ±10%)*** | **17** | **96,81** | **97,38** | **88,42** | **97,78** | **32** | **43,42** |

- **3 phát hiện khoa học quan trọng:**
  1. `V1` (weighted CE khi đóng băng backbone) bị phản tác dụng (`81,63%` F1 `trash`, 77 lỗi) → chọn **V1a** làm nền.
  2. `V3` đứng riêng khi khóa backbone giảm `-0,53 pp` so với `V1a`, nhưng khi ghép với `layer3+4` mở khóa ở **V4** lại đạt đỉnh **96,81% Macro F1 / 97,38% Acc** (`+3,08 pp` so với V0, **giảm 55% số lỗi: `71 → 32`**).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái (62%): Bảng 7 dòng tô nổi **V0** và **V4**. Phải (38%): Chèn hình thật **`results/day2_curves.png`**.
- **Lời thuyết trình (Speaker Notes):**
  > "Bước sang Kết quả đánh giá trên 1.221 ảnh Validation, bảng đối chứng cho thấy rõ tác động của từng yếu tố. Thứ nhất, dùng trọng số lớp V1 trên backbone đóng băng làm nhiễu lớp trash khiến F1 tụt xuống 81,63%, nên V1a giữ loss chuẩn được chọn. Thứ hai, mở khóa layer4 ở V2a và layer3+4 ở V2b tạo bước nhảy vọt từ 94,13% lên 96,60%. Thứ ba, thú vị nhất là ColorJitter ở V3 khi đi với backbone đóng băng làm giảm nhẹ điểm, nhưng khi kết hợp với tầng sâu được mở khóa ở V4 thì chính các tầng tích chập học được sự bất biến sáng tối, đưa V4 lên đỉnh 96,81% Macro F1, 97,38% Accuracy và cắt giảm 55% tổng số lỗi từ 71 xuống còn 32."

---

### Slide 18: Hiệu Năng Chi Tiết Trên 10 Lớp — V0 vs V4 (`results/day2_class_f1.csv`)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Chứng minh cải tiến giải quyết đúng 4 lớp yếu nhất của bản SOTA tái lập V0.
- **Nội dung hiển thị trên slide:**

| Lớp (`support` Val) | V0 F1 (%) | V4 F1 (%) | Chênh lệch ($\Delta$) | Ý nghĩa cải thiện |
| :--- | :---: | :---: | :---: | :--- |
| `plastic` (159) | 89,94 | **96,25** | **+6,31 pp** | Khắc phục lớp nhiều ngoại lệ nhất |
| `glass` (173) | 91,72 | **97,41** | **+5,69 pp** | Tách rõ chai lọ trong suốt |
| `metal` (93) | 90,53 | **96,17** | **+5,64 pp** | Precision tăng mạnh `88,66% → 97,78%` |
| `paper` (133) | 91,73 | **95,88** | **+4,15 pp** | Giảm nhầm với bìa các-tông |
| `trash` (45) | 85,11 | **88,42** | **+3,31 pp** | 42/45 đúng; riêng V2a đạt `90,32%` |
| `cardboard` (141) | 93,24 | **96,38** | **+3,14 pp** | — |
| `battery` (75) | 96,69 | **99,33** | **+2,64 pp** | An toàn rất cao cho rác pin nguy hại |
| `shoes` (144) | 99,31 | **100,00** | **+0,69 pp** | Đạt tuyệt đối trên toàn Validation |
| `clothes` (189) | 99,74 | **99,74** | `0,00 pp` | Giữ trần cao nhất |
| `biological` (69) | 99,27 | 98,55 | `-0,72 pp` | Chênh 1 ảnh trên mẫu nhỏ |

- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Bảng sắp giảm dần theo mức tăng $\Delta$, tô xanh các lớp nhảy vọt trên `+4 pp`.
- **Lời thuyết trình (Speaker Notes):**
  > "Đi sâu vào từng lớp, mức cải thiện lớn nhất của V4 rơi đúng vào 4 lớp từng là điểm yếu của V0: nhựa tăng +6,31 điểm, thủy tinh tăng +5,69 điểm, kim loại tăng +5,64 điểm với Precision lên tới 97,78%, và giấy tăng +4,15 điểm. Lớp pin nguy hại đạt 99,33%, giày đạt 100%, và lớp khó nhất là trash tăng lên 88,42%."

---

### Slide 19: Bằng Chứng Giảm Lỗi Trực Quan — Ma Trận Nhầm Lẫn V0 vs V4
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Đối chiếu trực quan 3 "điểm mù" của V0 đã được V4 khắc phục ra sao.
- **Nội dung hiển thị trên slide:**
  - **Mức giảm trên 3 cặp nhầm lớn nhất của Baseline SOTA (`V0 → V4`):**
    - **`glass ↔ plastic`: `15 → 3` lỗi (`-80%`)**
    - **`cardboard ↔ paper`: `11 → 6` lỗi (`-45%`)** *(ColorJitter ở V4 giúp sửa từ `11` ở V2b xuống `6`)*
    - **`glass ↔ metal`: `9 → 4` lỗi (`-56%`)**
    - **Tổng số lỗi toàn Validation: `71 → 32` lỗi (`-55%`)**
  - **Phân tích đối chiếu V4 vs V2b (`day2_summary.md`):** So với V2b (36 lỗi), V4 **sửa được 10 lỗi** (chủ yếu `cardboard–paper`), phát sinh thêm 6 lỗi (`metal` đúng `90 → 88/93`), cùng sai 26 ảnh khó.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Đặt song song 2 ảnh thật từ repo:
    - Trái: **`results/resnet50_baseline/val_confusion_matrix.png`** *(Baseline SOTA V0 — 71 lỗi)*
    - Phải: **`results/resnet50_v4/val_confusion_matrix.png`** *(Cải tiến V4 — 32 lỗi)*
- **Lời thuyết trình (Speaker Notes):**
  > "So sánh trực tiếp hai ma trận nhầm lẫn cho thấy hiệu quả sửa lỗi rất thuyết phục: cặp thủy tinh–nhựa giảm tới 80% từ 15 xuống chỉ còn 3 lỗi; cặp bìa–giấy giảm từ 11 xuống 6; và thủy tinh–kim loại giảm từ 9 xuống 4 lỗi. So với V2b, V4 sửa thêm được 10 lỗi chủ yếu ở bìa và giấy."

---

### Slide 20: Kiểm Định Thống Kê Bootstrap 95% CI & Chi Phí Năng Lượng
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Khẳng định chuẩn mực thống kê khoa học khi xếp hạng các mô hình top đầu và ghi nhận chi phí Green AI.
- **Nội dung hiển thị trên slide:**
  - **Kiểm định Bootstrap 95% CI giữa V4 và V2b (`results/day2_summary.md`):**
    - Phương pháp: **10.000 lượt lấy mẫu có hoàn lại phân tầng theo lớp** trên cùng 1.221 ảnh Validation.
    - Chênh lệch Macro $F_1$ (`V4 − V2b`): **`+0,22 điểm phần trăm`** *(trước làm tròn)*.
    - **Khoảng Bootstrap 95%:** **`[-0,62; +1,02]` điểm phần trăm** *(chứa số 0)*.
    - **Kết luận trung thực:** Cả V2b (`96,60%`) và V4 (`96,81%`) đều vượt xa V0 (`93,73%`); V4 được chọn làm **Final Winner (`T14`)** vì đạt đỉnh Macro F1 và ít lỗi nhất (32 lỗi), nhưng với **1 seed (`42`)** chưa khẳng định V4 luôn thắng V2b trên mọi phân bố khởi tạo.
  - **Chi phí huấn luyện & Điện năng V4 (`results/resnet50_v4/emissions.csv`):**
    - Thời gian chạy 18 epoch (5 warmup + 13 fine-tune): **`40 phút 21 giây`** (`2.421 s`).
    - Điện năng tiêu thụ CodeCarbon: **`43,42 Wh` (`0,0434 kWh`)** · Phát thải: **`20,01 g CO₂e`**.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Trái: Biểu đồ khoảng tin cậy `[-0,62; +1,02]` quanh mức `0` và điểm trung bình `+0,22 pp`. Phải: 3 thẻ metric (`40m 21s` · `43,42 Wh` · `20,01 g CO₂e`).
- **Lời thuyết trình (Speaker Notes):**
  > "Để tránh kết luận vội vàng từ chênh lệch nhỏ giữa V4 và V2b, nhóm chạy kiểm định 10.000 lượt Bootstrap 95%. Hiệu số +0,22 điểm phần trăm có khoảng tin cậy từ -0,62 đến +1,02 — có chứa giá trị 0. Do vậy nhóm báo cáo minh bạch rằng V4 được chọn làm mô hình thắng cuộc trên Validation với ít lỗi nhất (32 lỗi) trong 40 phút huấn luyện và chỉ tiêu thụ 43,42 Wh, nhưng cần chạy thêm multi-seed nếu muốn khẳng định sự hơn hẳn tuyệt đối trước V2b."

---

### Slide 21: So Sánh Toàn Diện Với Bảng Chuẩn State-of-the-Art (Kunwar, 2026)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời trực diện **Mục 7: So sánh với SOTA** — đối chiếu cả 2 tầng (Test V0 xác thực SOTA + bảng Benchmark Kunwar 2026 + vị thế V4).
- **Nội dung hiển thị trên slide:**

| Mô hình | Nguồn & Tập đánh giá | Accuracy (%) | F1 (bài báo / Macro) | Thời gian | Điện năng (kWh) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `MobileNet-384` | Kunwar (2026) — **Test** | 70,39 | 0,68 | 2.411 s | ~0,110 |
| `ResNet50-256` | Kunwar (2026) — **Test** | 91,91 | 0,91 | — | — |
| `ResNet50-384` | Kunwar (2026) — **Test** | 92,39 | 0,92 | — | — |
| **`ResNet50-Original`** | Kunwar (2026) — **Test** | **92,61** | **0,92** | 5.229 s | 0,231 |
| `ResNet101-Original` | Kunwar (2026) — **Test** | 92,77 | 0,93 | 7.332 s | 0,324 |
| `EfficientNetV2S-384` | Kunwar (2026) — **Test** | 94,50 | 0,94 | 4.045 s | 0,178 |
| `EfficientNetV2M-384` | Kunwar (2026) — **Test** | 94,58 | 0,94 | — | — |
| **`EfficientNetV2S-Original`** *(Đỉnh SOTA bài báo)* | Kunwar (2026) — **Test** | **95,13** | **0,95** | 6.058 s | 0,266 |
| **`ResNet50 V0` *(Baseline SOTA tái lập)*** | **Nhóm — Test (`1.236` ảnh)** | **92,72** | **0,9206** *(Macro)* | — | — |
| **`ResNet50 V4` *(Cải tiến tốt nhất)*** | **Nhóm — Validation (`1.221` ảnh)\*** | **97,38** *(Val)* | **0,9681** *(Val Macro)* | 2.421 s *(18 ep)* | 0,043 *(RTX 3050)* |

- **\*3 Nguyên tắc liêm chính khoa học khi đọc bảng SOTA:**
  1. `V0` Test (`92,72%`) xác thực tái lập thành công `ResNet50-Original` (`92,61%`) của Kunwar (2026).
  2. Trên cùng Validation, **`V4` vượt `V0` `+3,08 pp` Macro F1 & `+3,19 pp` Accuracy** (`94,19% → 97,38%`).
  3. **Tập Test chính thức của `V4` (`T17`) đang khóa chờ Ngày 3** — nhóm không lấy số Validation để tuyên bố vượt Test `EfficientNetV2S` (`95,13%`), và không so trực tiếp `kWh` do khác GPU/phần cứng.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Đặt bảng SOTA ở trung tâm, gắn thẻ màu rõ ràng `[Test]` vs `[Val — chờ Test T17]` ở cột Nguồn.
- **Lời thuyết trình (Speaker Notes):**
  > "Đây là bảng tổng hợp so sánh cuối cùng với toàn bộ hệ mô hình State-of-the-Art trong bài báo Kunwar (2026). Bản V0 của nhóm đạt 92,72% trên tập Test, khớp sát mốc ResNet50 gốc. Bản cải tiến V4 hiện đạt 97,38% Accuracy và 96,81% Macro F1 trên Validation, mở ra kỳ vọng rất lớn khi so với mốc 95,13% của EfficientNetV2S. Tuy nhiên theo đúng kỷ luật khoa học, nhóm tách bạch rõ số V4 hiện là Validation và giữ tập Test cho bước T17 ở Ngày 3 thay vì kết luận sớm hay so sánh kWh khác phần cứng."

---

## CHƯƠNG 5 — KIẾN TRÚC HỆ THỐNG TÍCH HỢP & DEMO MÔ HÌNH (2 SLIDE GỌN — SLIDE 22–23)

### Slide 22: Kiến Trúc Đường Ống Suy Luận AI & Hệ Thống Demo EcoSort AI
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trả lời gọn **Mục 5: Kiến trúc hệ thống** theo đúng vai trò công cụ triển khai và kiểm thử mô hình AI.
- **Nội dung hiển thị trên slide:**
  - **Đường ống suy luận AI đầu–cuối (`POST /api/predict`, `backend/API_CONTRACT.md`):**
    - Ảnh `multipart/form-data` → Kiểm tra hợp lệ → **Tiền xử lý đồng bộ 100% với lúc train** (`RGB → Resize 400×400 BILINEAR → ImageNet norm`) → `ClassifierService` (PyTorch `best.pth`) → Trả về Top-1 + **Top-3 độ tin cậy**.
  - **Ngăn xếp triển khai 3 tầng gọn nhẹ (`run_server.py` single-origin):**
    - **Frontend Demo:** React 19 + TypeScript + Vite 8 + Tailwind (`/` Quét AI, `/management` Thống kê, `/account` Tài khoản).
    - **Backend/AI:** FastAPI + PyTorch ResNet50 (`confidence < 0,70` bật chọn Top-3; lỗi `400/413/422/5xx` báo tường minh, không bịa kết quả).
    - **Lưu trữ & Kiểm thử:** SQLite WAL + JWT; **`154 passed, 1 skipped`** (`pytest backend/tests`).
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Sơ đồ 1 dòng ngang trọng tâm đường ống AI: `[Ảnh Camera / Upload] → [Resize 400×400 + ImageNet Norm] → [PyTorch ClassifierService] → [Top-3 & Xử lý ngưỡng < 0,70] → [Giao diện & SQLite]`.
- **Lời thuyết trình (Speaker Notes):**
  > "Để kiểm chứng mô hình AI hoạt động trong kịch bản thực tế, nhóm đóng gói đường ống suy luận thành ứng dụng web demo gọn nhẹ EcoSort AI. Điểm quan trọng nhất về mặt AI là endpoint POST /api/predict đồng bộ chính xác chuỗi tiền xử lý 400×400 Bilinear và chuẩn hóa ImageNet với quá trình huấn luyện, đồng thời kích hoạt danh sách gợi ý Top-3 khi độ tin cậy dưới 0,70 và báo lỗi tường minh thay vì giả lập dự đoán. Toàn bộ phần backend đã vượt qua 154 bài test tự động."

---

### Slide 23: Kịch Bản Live Demo Trực Tiếp Mô Hình (EcoSort AI)
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Trình diễn thực tế mô hình hoạt động end-to-end trong ~2 phút.
- **Nội dung hiển thị trên slide:**
  - **Kịch bản thao tác Demo 3 bước (`http://127.0.0.1:8000`):**
    1. **Quét & Phân loại (`/`)**: Tải lên / chụp Live ảnh mẫu (ví dụ `plastic`, `battery`, hoặc ca khó `glass`) → quan sát nhãn dự đoán, thanh độ tin cậy và gợi ý **Top-3**.
    2. **Phân tách nghiệp vụ an toàn**: Cho thấy hệ thống phân biệt nhóm tái chế với pin nguy hại (`battery`) / hữu cơ (`biological`) / rác thường (`trash`).
    3. **Lưu & Thống kê minh họa (`/account` → `/management`)**: Lưu phiên sau đăng nhập JWT để kiểm tra lịch sử và Giỏ ve chai hoạt động thông suốt.
  - **Ghi chú minh bạch trạng thái tích hợp (`log.md`, `T19–T21`):**
    - Hệ thống web hiện chạy checkpoint **`V0` 10 lớp** (`checkpoints/resnet50_baseline/best.pth`); việc tráo sang **`V4`** thuộc bước `T21` sau khi đánh giá Test `T17`.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Đặt khung **"LIVE DEMO"** ở trung tâm kèm 3 ảnh chụp màn hình dự phòng (`/`, `/management`, `/account`) phòng trường hợp không dùng mạng/máy chiếu.
- **Lời thuyết trình (Speaker Notes):**
  > "Sau đây em xin phép chạy demo nhanh ứng dụng EcoSort AI trên localhost để minh họa mô hình hoạt động thực tế. Xin lưu ý đúng theo nhật ký bàn giao của nhóm, bản demo hiện tại đang nạp checkpoint nền V0 10 lớp, và sẽ được thay thế bằng checkpoint V4 ở bước cuối cùng sau khi đánh giá Test. Em sẽ thử quét trực tiếp một ảnh mẫu, kiểm tra độ tin cậy Top-3 và lưu nhanh một phiên thử nghiệm."

---

## CHƯƠNG 6 — KẾT LUẬN, HẠN CHẾ & LỘ TRÌNH NGÀY 3 (SLIDE 24–25)

### Slide 24: Tổng Kết Đóng Góp & Hạn Chế Thẳng Thắn
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Tổng kết dự án đúng tinh thần nghiên cứu AI và nhìn nhận rõ giới hạn thực tế.
- **Nội dung hiển thị trên slide:**
  - **3 đóng góp cốt lõi đã kiểm chứng:**
    1. **Phân tích & Tái lập SOTA nghiêm túc:** Rút ra 4 khoảng trống của Kunwar (2026), kiểm toán dữ liệu `0` rò rỉ (`T02`) và tái lập chuẩn xác `V0` (`92,72%` Test Acc khớp `92,61%`).
    2. **Cải tiến có căn cứ khoa học (`V0 → V4`):** Chẩn đoán 71 lỗi & thử độ nhạy sáng → nâng Validation Macro F1 lên **`96,81%`** (`+3,08 pp`), giảm **55% tổng lỗi** (`71 → 32`), giảm **80%** lỗi `glass↔plastic` (`15 → 3`).
    3. **Kiểm định khách quan & Demo chạy thật:** Báo cáo trung thực Bootstrap 95% CI, năng lượng `43,42 Wh` và web Demo EcoSort AI đạt `154` backend tests.
  - **Hạn chế còn tồn tại:**
    - Chưa mở tập Test cho `V4`; toàn bộ ablation mới chạy **1 seed (`42`)** nên chênh lệch V4 vs V2b chưa có ý nghĩa thống kê tuyệt đối.
    - Bài toán giới hạn ở **phân loại đơn nhãn** (1 vật thể/ảnh); lớp `trash` mẫu ít nên vẫn còn 8 dương tính giả.
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Chia đôi rõ ràng: Trái là 3 cột mốc đạt được (tô nhấn xanh `#00C471`); Phải là 3 hạn chế cần khắc phục.
- **Lời thuyết trình (Speaker Notes):**
  > "Tổng kết lại, dự án đã hoàn thành trọn vẹn chu trình nghiên cứu trên nhánh ResNet50: phân tích khoảng trống bài báo SOTA năm 2026, kiểm toán sạch dữ liệu và tái lập chuẩn V0 với 92,72% Test Accuracy, sau đó chẩn đoán lỗi để nâng cấp lên V4 đạt 96,81% Macro F1 và giảm 55% số lỗi trên Validation, kèm hệ thống demo EcoSort AI ổn định. Nhóm cũng nhìn nhận thẳng thắn các giới hạn về 1 seed, bài toán đơn vật thể và lớp trash ít mẫu."

---

### Slide 25: Lộ Trình Hoàn Thiện Ngày 3 (Theo Checklist Nhóm) & Cảm Ơn
- **Mục tiêu & Ánh xạ yêu cầu thầy:** Thể hiện kế hoạch cụ thể khớp hoàn toàn với phần chưa triển khai trên Google Sheet *Checklist 2 người – 3 ngày*, và kết thúc bài thuyết trình.
- **Nội dung hiển thị trên slide:**
  - **4 bước hoàn thiện tiếp theo trong Ngày 3 (Checklist nhóm):**
    - **`T17` *(Ưu tiên rất cao)*:** Đánh giá **tập Test chính thức (`1.236` ảnh)** cho `V4` và hoàn tất bảng đối chứng trực tiếp trên Test với `V0` & `EfficientNetV2S` (`Kunwar, 2026`).
    - **`T10` & `T18`:** Thu thập `30–50` ảnh rác thực tế Việt Nam (`ood_vn_test`) + benchmark độ trễ `100` lượt (CPU/GPU) & kích thước mô hình.
    - **`T11`:** Trực quan hóa bản đồ chú ý **Grad-CAM** lý giải vùng đặc trưng của `V0` vs `V4`.
    - **`T21`:** Tráo checkpoint `checkpoints/resnet50_v4/best.pth` lên web Demo EcoSort AI & hoàn tất báo cáo cuối.
  - **Hướng phát triển dài hạn:** Multi-seed (`T16`), áp dụng công thức cải tiến sang kiến trúc nhẹ hơn, mở rộng sang **Object Detection** đa vật thể.
  - **TRÂN TRỌNG CẢM ƠN THẦY VÀ CÁC BẠN ĐÃ LẮNG NGHE!**
- **Gợi ý Bố cục & Hình ảnh / Biểu đồ:**
  - Nửa trên: 4 thẻ lộ trình `T17 → T10/T18 → T11 → T21`; nửa dưới: lời cảm ơn + QR/link repo & lời mời đặt câu hỏi.
- **Lời thuyết trình (Speaker Notes):**
  > "Theo đúng checklist 3 ngày của nhóm, các hạng mục tiếp theo cần hoàn tất là đánh giá tập Test chính thức cho V4 ở bước T17, thử nghiệm thêm trên bộ ảnh rác Việt Nam ngoài phân phối cùng đo độ trễ suy luận, vẽ bản đồ nhiệt Grad-CAM để kiểm tra vùng chú ý của mô hình, và cuối cùng cập nhật checkpoint V4 vào web demo. Em xin cảm ơn thầy và các bạn đã theo dõi, em rất mong nhận được câu hỏi và nhận xét từ thầy ạ."

---

## PHỤ LỤC Q&A PHẢN BIỆN SOTA & KỸ THUẬT AI (SLIDE Q1–Q5)

### Slide Q1: Tại Sao Tập Trung Cải Tiến ResNet50 Thay Vì Dùng Luôn EfficientNetV2S?
- **Mục tiêu:** Bảo vệ lựa chọn mô hình trước câu hỏi kinh điển từ kết quả Table 2 của bài báo gốc (`EfficientNetV2S = 95,13%`).
- **Nội dung hiển thị trên slide:**
  - **Cô lập biến nghiên cứu:** Nếu chuyển sang kiến trúc khác, không thể tách bạch hiệu quả đến từ *kiến trúc mạng mới* hay *chiến lược huấn luyện* → giữ cố định `ResNet50` giúp chứng minh thuần túy giá trị của dữ liệu đầy đủ, tinh chỉnh 2 giai đoạn, frozen BN và ColorJitter.
  - **Khả thi với phần cứng hạn chế:** `ResNet50` chạy ổn định trên GPU `4 GB` ở cỡ ảnh `400×400` (`40 phút/run`), cho phép thực hiện nghiêm túc chuỗi 7 ablation (`V0–V4`).
  - **Tính chuyển giao:** Bộ kỹ thuật của `V4` hoàn toàn áp dụng được lên `EfficientNetV2` ở pha mở rộng.
- **Lời thuyết trình:** *"Thưa thầy, nhóm giữ cố định ResNet50 để cô lập biến số nghiên cứu: bài báo gốc vốn dùng một công thức transfer learning chung cho nhiều mạng. Nếu đổi thẳng sang EfficientNetV2S, ta không biết mức tăng là do kiến trúc mới hay cách huấn luyện. Bằng cách giữ ResNet50 và lấp 4 khoảng trống huấn luyện, nhóm chứng minh chính chiến lược mở tầng kết hợp frozen BN và ColorJitter tạo ra bước nhảy vượt trội trên phần cứng phổ thông 4 GB VRAM."*

---

### Slide Q2: Tái Lập `V0` Từ Keras (Bài Báo) Sang PyTorch Có Khác Biệt Gì Và Làm Sao Đảm Bảo Công Bằng?
- **Mục tiêu:** Chứng minh hiểu sâu về chi tiết tái lập SOTA (`src/train_resnet50_baseline.py`).
- **Nội dung hiển thị trên slide:**
  - **Khác biệt framework đã kiểm soát:** Chuyển đổi Keras sang PyTorch (`IMAGENET1K_V1`), mô phỏng tương đương bộ tăng cường hình học Keras bằng `RandomHorizontalFlip` + `RandomAffine(72°, scale 0.8–1.2)`, giữ thống kê BN cố định (`eval()`) và tích lũy gradient `8×4 = 32` với AMP `fp16`.
  - **Bằng chứng công bằng:** Tái tạo đúng tập train cắt trần `CAP=1.000` (`8.269` ảnh) và **đạt `92,72%` Test Accuracy — khớp sát `92,61%` công bố trong Kunwar (2026)**.
- **Lời thuyết trình:** *"Thưa thầy, khi chuyển thể từ Keras trong bài báo sang PyTorch, nhóm đối chiếu cẩn thận từng thành phần: từ trọng số ImageNet, tập con cắt trần 1.000 ảnh mỗi lớp đến mô phỏng phép biến đổi affine 72 độ và giữ effective batch 32. Kết quả Test V0 đạt 92,72% so với 92,61% của bài báo chứng minh bản tái lập rất trung thực."*

---

### Slide Q3: Tại Sao `V1` (Weighted CE) Và `V3` (ColorJitter) Giảm Điểm Khi Đứng Riêng, Nhưng `V4` Lại Cao Nhất?
- **Mục tiêu:** Lý giải hiện tượng kỹ thuật sâu sắc trong chuỗi ablation.
- **Nội dung hiển thị trên slide:**
  - **`V1` (`93,12%` < `V1a` `94,13%`):** Trên backbone đóng băng, không gian đặc trưng tuyến tính phía sau không đủ phân tách `trash`; nhân trọng số nghịch đảo làm khuếch đại nhiễu mẫu ngoại lệ → tăng mạnh dương tính giả cho `trash` (`F1` tụt `86,67% → 81,63%`).
  - **`V3` (`93,60%` < `V1a` `94,13%`):** Các bộ lọc tích chập bị đóng băng không thể tự chỉnh để học bất biến ánh sáng, nên nhiễu ColorJitter làm đầu MLP khó hội tụ hơn (`73` lỗi).
  - **`V4` (`96,81%` > `V2b` `96,60%`):** Khi **mở khóa `layer3 + layer4`**, mạng tích chập sâu mới có khả năng học biểu diễn bất biến với biến thiên sáng/tương phản `±10%`, giúp giảm tiếp lỗi `cardboard↔paper` (`11 → 6`).
- **Lời thuyết trình:** *"Thưa thầy, đây là điểm rất hay của chuỗi ablation: khi backbone bị đóng băng ở V1 và V3, các lớp trích xuất đặc trưng không đổi được nên trọng số lớp hay biến đổi màu sắc lại gây nhiễu cho đầu phân loại tuyến tính. Ngược lại ở V4, khi layer3 và layer4 được mở khóa, chính các tầng tích chập sâu học được đặc trưng bền vững trước ánh sáng để tận dụng trọn vẹn ColorJitter, sửa thêm được cặp nhầm bìa–giấy."*

---

### Slide Q4: Tại Sao Chưa Tuyên Bố Thắng `EfficientNetV2S` Và Không So Trực Tiếp Điện Năng Với Bài Báo?
- **Mục tiêu:** Bảo vệ sự chặt chẽ phương pháp luận (`T01, T17, T18`).
- **Nội dung hiển thị trên slide:**
  - **Không trộn Validation với Test:** Số liệu `V4` (`97,38% Acc` / `96,81% Macro F1`) hiện thuộc tập **Validation (`1.221` ảnh)**; cần kết quả chính thức từ bước **`T17` trên Test (`1.236` ảnh)** mới so sánh trực diện với `95,13%` Test của `EfficientNetV2S`.
  - **Không so kWh chéo phần cứng:** Bài báo chạy 20 epoch ảnh nguyên gốc trên GPU máy chủ (`0,231–0,266 kWh`), nhóm chạy 18 epoch ảnh `400×400` trên GPU laptop RTX 3050 (`0,0434 kWh`) — CodeCarbon chỉ dùng để theo dõi chi phí nội bộ trên cùng máy.
- **Lời thuyết trình:** *"Thưa thầy, theo đúng kỷ luật thực nghiệm, nhóm tuyệt đối không dùng kết quả Validation của V4 để tuyên bố thắng số Test 95,13% của EfficientNetV2S cho tới khi chạy xong bước T17, và chỉ dùng CodeCarbon để theo dõi điện năng giữa các bản chạy trên cùng một máy RTX 3050 chứ không so sánh ngang giữa hai cấu hình phần cứng khác nhau."*

---

### Slide Q5: Hệ Thống Demo EcoSort AI Xử Lý Thế Nào Với Ảnh Độ Tin Cậy Thấp Hoặc Nhiều Vật Thể?
- **Mục tiêu:** Giải đáp nhanh về cầu nối ứng dụng thực tế mà vẫn giữ gọn đúng trọng tâm môn AI.
- **Nội dung hiển thị trên slide:**
  - **Độ tin cậy `< 0,70`:** Tự động mở danh sách chọn **Top-3 lớp** có xác suất cao nhất để người dùng xác nhận nhãn đúng thay vì ép tin nhãn Top-1.
  - **Đầu vào không hợp lệ:** Backend trả HTTP `400/413/422` tường minh, tuyệt đối không trả kết quả giả.
  - **Giới hạn đa vật thể:** Đã xác định rõ đây là bài toán phân loại đơn ảnh; hướng mở rộng tiếp theo là nâng cấp sang bài toán **Object Detection** để phát hiện đồng thời nhiều rác thải trong một khung hình.
- **Lời thuyết trình:** *"Thưa thầy, ở ứng dụng demo EcoSort AI, khi mô hình trả độ tin cậy dưới 0,70, giao diện tự động gợi ý Top-3 nhãn để người dùng kiểm chứng lại. Với tình huống ảnh chứa nhiều vật thể rác khác nhau cùng lúc, đó là giới hạn cố hữu của bài toán phân loại đơn nhãn và nhóm đã đưa vào định hướng nâng cấp sang Object Detection ở giai đoạn phát triển tiếp theo."*
