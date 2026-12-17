# Kịch Bản & Cẩm Nang Làm Slide Thuyết Trình Chi Tiết — Dự Án EcoSort AI (9 Chương + 1 Phụ Lục Q&A)

**Đề tài:** Phân loại rác thải đa lớp bằng học sâu: Cơ sở lý thuyết, Giả lập Baseline theo mã nguồn tác giả (`V0`) và Cải tiến có kiểm soát mô hình `ResNet50` (*kèm ứng dụng Demo EcoSort AI*)  
**Môn học:** Nhập môn Trí tuệ nhân tạo — Trường CNTT\&TT (SOICT), ĐHBK Hà Nội  
**Đối tượng sử dụng tài liệu này:** Sinh viên thiết kế slide và trực tiếp thuyết trình (đặc biệt dành cho người **mới làm quen Deep Learning**, cần hiểu bản chất từ gốc trước khi rút ý đưa lên slide).  
**Cấu trúc bộ slide:** **9 Chương + 1 Phụ lục Q&A** (`26` slide nội dung chính + `6` slide Q&A dự phòng = `32` slide, không chèn slide trắng ngăn chương; đồng bộ hoàn toàn với báo cáo LaTeX 6 chương chuẩn SOICT và file trích dẫn [Danh_sach_tai_lieu_tham_khao.bib](Danh_sach_tai_lieu_tham_khao.bib)).

> **Cách sử dụng tài liệu này để làm slide nhanh và hiểu sâu:**
> Mỗi slide được viết theo đúng **5 phần cố định**:
> 1. **Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Cho bạn biết slide này trả lời yêu cầu nào trong 7 mục thầy dặn.
> 2. **Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):** Giải thích từ gốc bằng ví dụ đời thường trước, sau đó mới đưa công thức (nếu có) và *dịch từng ký hiệu công thức sang tiếng Việt* để bạn nắm bản chất 100%, kèm trích dẫn `[1]..[19]` chuẩn IEEE.
> 3. **Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:** Chỉ rõ kiến thức đó nằm ở file code nào, thu ra con số nào trong đồ án, tách rạch ròi **Nguồn học thuật (IEEE)** và **Nguồn thực nghiệm nội bộ (Repo)**.
> 4. **Gợi ý ý chính để đưa lên mặt slide:** 3–5 ý ngắn gọn, súc tích nhất để bạn tự do chọn lọc, rút chữ khi dàn trang lên PowerPoint/Canva.
> 5. **Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):** Chỉ rõ file ảnh PNG thật có sẵn trong repo nên chèn vào slide nào và viết sẵn lời nói tự nhiên cho 1 người trình bày xuyên suốt.

---

## Bảng Tổng Hợp 9 Chương + 1 Phụ Lục & Ánh Xạ Đủ 7 Yêu Cầu Giảng Viên

| Chương trên Slide | Yêu cầu thầy nhắc | Số Slide | Tỷ trọng gợi ý |
| :--- | :--- | :--- | :---: |
| Mở đầu & Mục lục 9 Chương | — | Slide 1 – Slide 2 | ~5% (~1 phút) |
| **Chương 1:** Bài toán & Lý thuyết Nhập môn TTNT | **1. Bài toán** | Slide 3 – Slide 4 | ~7% (~1,5 phút) |
| **Chương 2:** Cơ sở lý thuyết học sâu & Luồng huấn luyện | **2–3. Nền tảng lý thuyết** | Slide 5 – Slide 8 | ~14% (~3 phút) |
| **Chương 3:** Dữ liệu đầu vào & Kiểm toán 0-Leakage | **4. Dữ liệu đầu vào** | Slide 9 – Slide 11 | ~10% (~2 phút) |
| **Chương 4:** Giả lập Baseline V0 (code tác giả) & Chẩn đoán lỗi | **7. Baseline đối chứng** | Slide 12 – Slide 14 | ~12% (~2,5 phút) |
| **Chương 5:** Thiết kế chuỗi cải tiến có kiểm soát (`V1a–V4`) | **2–3. Phương pháp & Mô hình** | Slide 15 – Slide 16 | ~9% (~2 phút) |
| **Chương 6:** Kết quả đánh giá trên Validation & Test khóa sổ | **6. Kết quả đánh giá** | Slide 17 – Slide 19 | ~13% (~3 phút) |
| **Chương 7:** Đối chứng `V4` vs Baseline `V0`, Lỗi & Grad-CAM | **6–7. Đối chứng & Phân tích** | Slide 20 – Slide 22 | ~13% (~3 phút) |
| **Chương 8:** Kiến trúc Demo EcoSort AI & Benchmark | **5. Kiến trúc hệ thống** | Slide 23 – Slide 24 | ~10% (~2 phút) |
| **Chương 9:** Kết luận, Hạn chế & Hướng phát triển | Tổng kết | Slide 25 – Slide 26 | ~7% (~1,5 phút) |
| **Phụ lục:** Q&A Phản biện Hội đồng *(6 tình huống dự phòng)* | Phản biện | Slide Q1 – Slide Q6 | Linh hoạt |

### Danh sách ảnh/biểu đồ thật có sẵn ngay trong repo (`results/` & `report/Hinhve/`)
1. `results/dataset_analysis/class_distribution.png` — Phân bố 10 lớp dữ liệu (**Slide 9**).
2. `results/resnet50_baseline/val_confusion_matrix.png` — Ma trận nhầm lẫn `V0` trên Validation `1.221` ảnh (**Slide 13**).
3. `results/day2_curves.png` — Đường học Validation `V0–V4` (**Slide 17**).
4. `report/Hinhve/day3_comparison.png` *(hoặc `results/day3/comparison.png`)* — Biểu đồ song song Validation vs Test cả 7 mô hình (**Slide 18**).
5. `report/Hinhve/day3_test_v4.png` *(hoặc `results/day3/test/v4/confusion_matrix.png`)* — Ma trận nhầm lẫn `V4` trên `1.236` ảnh Test (**Slide 20 & 22**).
6. `report/Hinhve/day3_gradcam.png` *(hoặc `results/day3/gradcam/case_01.png`)* & `results/day3/gradcam/case_07.png` — Grad-CAM `V0 vs V4` (**Slide 21**).
7. `results/resnet50_baseline/confusion_matrix.png` — Ma trận nhầm lẫn `V0` trên Test `1.236` ảnh (**Slide 22**).

---

## TỪ ĐIỂN THUẬT NGỮ DEEP LEARNING DỄ HIỂU (ĐỌC TRƯỚC KHI LÀM SLIDE)

Trước khi bước vào từng slide, bạn hãy lướt qua bảng dưới đây một lượt để không bị "ngợp" khi gặp bất kỳ từ tiếng Anh chuyên ngành nào.

| Thuật ngữ | Giải thích bằng hình ảnh đời thường (cho người mới bắt đầu) | Vai trò trong dự án EcoSort AI |
| :--- | :--- | :--- |
| **CNN** (*Mạng nơ-ron tích chập*) | Thay vì nhìn toàn bộ bức ảnh một lúc như đọc cả trang sách trong 1 giây, máy dùng các "kính lúp nhỏ" (bộ lọc) trượt qua từng góc ảnh để nhặt nét thẳng ở tầng đầu, nhặt bề mặt kim loại/giấy ở tầng giữa, rồi ghép thành hình dạng chai/pin ở tầng sâu. | Kiến trúc xương sống trích xuất đặc trưng ảnh rác thải. |
| **ResNet50 & Skip Connection** [6] | Tưởng tượng 50 người đứng chuyền tay nhau một mẩu giấy ghi chú; nếu chỉ đọc lại rồi viết lại 50 lần thì thông tin bị méo sạch ở người cuối (*suy biến gradient*). **Đường nối tắt (skip connection)** giống như gửi thẳng bản sao nguyên gốc từ người trước sang người sau để cộng thêm phần chỉnh sửa mới. | Khung mạng 50 tầng (`23,77M` tham số) dùng xuyên suốt từ `V0` đến `V4`. |
| **Bottleneck Block** [6] | Cụm 3 bước xử lý thông minh trong ResNet50: (1) ép gọn thông tin để tính nhanh ($1\times1$), (2) quét không gian xung quanh ($3\times3$), (3) bung lại kích thước đầy đủ ($1\times1$). Nhờ vậy mạng rất sâu nhưng vẫn đủ gọn để chạy trên GPU 4 GB VRAM. | Cấu tạo nên `layer1` đến `layer4` của ResNet50. |
| **Global Average Pooling (GAP)** [7] | Cuối mạng trích xuất ra một chồng bản đồ kích thước $13 \times 13$. GAP lấy trung bình cộng toàn bộ lưới $13 \times 13$ của mỗi bản đồ thành đúng 1 con số đại diện, biến tensor lớn thành vector `2048` số gọn nhẹ, chống học vẹt vị trí. | Lớp `avgpool` nối giữa `layer4` và đầu phân loại MLP. |
| **MLP Head & Dropout** [8] | Nếu backbone ResNet50 là "đôi mắt" phân tích hình ảnh, thì MLP (`2048→128→10`) là "bộ não ra quyết định" chọn 1 trong 10 loại rác. **Dropout(0,2)** giống như thỉnh thoảng cho 20% tế bào nghỉ ngẫu nhiên lúc ôn tập để máy không ỷ lại vào vài dấu hiệu may rủi. | Đầu phân loại cuối của mọi phiên bản `V0–V4`. |
| **Transfer Learning** (*Học chuyển giao*) [9] | Một người đã biết đọc chữ tiếng Việt từ nhỏ sẽ học đọc báo kinh tế nhanh hơn rất nhiều so với trẻ sơ sinh học lại bảng chữ cái. Máy lấy sẵn bộ não đã học phân biệt 1.000 vật thể trên 1,2 triệu ảnh ImageNet (`IMAGENET1K_V1`) rồi dạy tiếp 10 loại rác. | Giúp tránh quá khớp trên bộ dữ liệu 9.802 ảnh Train. |
| **Fine-Tuning** (*Tinh chỉnh hai giai đoạn*) | Nếu vừa gắn đầu MLP "mới tinh chưa biết gì" vào đôi mắt ImageNet rồi cho học chung ngay, sai số lớn ban đầu sẽ làm hỏng đôi mắt. Vì thế chia 2 pha: **Pha 1** khóa mắt dạy đầu MLP 5 epoch; **Pha 2** mới mở nhẹ các tầng sâu (`layer3/layer4`) học với tốc độ cực nhỏ ($10^{-5}$). | Cơ chế tạo ra bước nhảy vọt hiệu năng ở `V2a`, `V2b`, `V4`. |
| **Batch Normalization (BN) & Frozen BN** [10] | Giống như đưa điểm thi các môn về cùng thang đo chuẩn để học tiếp không bị lệch số. Bình thường máy đo trung bình và phương sai theo từng lô (*batch*). Nhưng GPU 4 GB chỉ chứa được batch **4 ảnh**, thống kê trên 4 ảnh quá chao đảo nên nhóm giữ cố định thống kê ổn định của ImageNet (`eval()`). | Bí quyết giúp `V2a`, `V2b`, `V4` mở khóa tầng sâu mà không sập hội tụ. |
| **Epoch, Batch & Gradient Accumulation** | **1 Epoch** = học hết 1 vòng toàn bộ tập ảnh Train. **1 Batch** = số ảnh đưa vào GPU trong 1 lần tính. GPU 4 GB chỉ nuốt nổi 4 hoặc 8 ảnh/lượt, nên máy **tích lũy** điểm sai qua 8 hoặc 4 lượt rồi mới sửa trọng số một lần — kết quả toán học tương đương batch lớn **`32` ảnh**! | Giữ mức cập nhật đồng nhất `32` ảnh ở mọi phiên bản `V0–V4`. |
| **AMP `fp16` & `GradScaler`** [11] | Tính toán bình thường dùng số thực 32-bit chính xác cao nhưng tốn RAM. **AMP** chuyển phần lớn phép tính sang 16-bit cho nhanh và nhẹ gấp đôi; `GradScaler` phóng to tạm các đạo hàm quá nhỏ để máy không làm tròn chúng thành số `0`. | Bắt buộc bật để train `400×400` trên GPU RTX 3050 Laptop 4 GB. |
| **Cross-Entropy (CE) & Weighted CE** | Thước đo "mức phạt" khi máy đoán sai: đoán đúng với độ tự tin cao thì phạt gần `0`, đoán sai với vẻ tự tin cao thì phạt rất nặng. **Weighted CE** (`V1`) nhân thêm hệ số phạt cho lớp ít ảnh như `trash` để máy chú ý hơn. | Hàm mất mát huấn luyện (`V1` dùng WCE; các bản còn lại dùng CE). |
| **Adam, `ReduceLROnPlateau` & Early Stopping** [12], [13] | **Adam** là người thầy điều chỉnh tốc độ sửa lỗi riêng cho từng trọng số dựa trên đà quá khứ. **`ReduceLROnPlateau`** thấy điểm không tiến bộ sau 1 epoch thì giảm bước đi nhỏ lại 5 lần để dò kỹ đáy thung lũng. **Early Stopping** thấy 3 epoch liền không tốt lên thì dừng hẳn khỏi học vẹt. | Bộ ba điều khiển hội tụ trong `src/train_resnet50_v1.py`. |
| **Data Augmentation & `ColorJitter`** | Thay đổi ảnh gốc một chút lúc học (lật gương, xoay nghiêng, phóng to/nhỏ, chỉnh sáng/tối nhẹ ở `V3/V4`) để một chai nhựa biến thành nhiều góc nhìn và ánh sáng khác nhau — giúp máy hiểu bản chất vật thể thay vì nhớ khung nền. | Tăng cường hình học (`V0–V4`) và quang học (`V3`, `V4`). |
| **Overfitting & Data Leakage** | **Overfitting** (quá khớp) = học tủ đáp án tập luyện nhưng ra thi thật thì làm sai. **Data Leakage** (rò rỉ dữ liệu) = vô tình để đề thi thật (Test) lọt vào lúc ôn tập (Train), tạo điểm số ảo. | Đã phòng ngừa bằng kiểm toán MD5 + pHash 64-bit đạt `0` rò rỉ. |
| **Macro $F_1$ vs Accuracy** | Nếu có 95 ảnh lớp lớn và 5 ảnh lớp nhỏ, đoán bừa toàn lớp lớn vẫn được `95%` Accuracy nhưng lớp nhỏ `0%`. **Macro $F_1$** tính điểm $F_1$ riêng cho từng lớp rồi cộng lại chia đều 10 — ép mô hình phải giỏi đều cả lớp hiếm `trash`. | Độ đo xếp hạng **chính** để chọn mô hình tốt nhất trên Validation. |
| **Paired Stratified Bootstrap 95% CI** [14] | Khi 2 mô hình sát nút nhau trên 1.221 ảnh Validation (`V4` hơn `V2b` `0,22` đpt), ta bốc ngẫu nhiên có hoàn lại nhiều lần trên chính tập đó để xem khoảng dao động của hiệu số. Nếu khoảng 95% chứa số `0`, chưa đủ chứng cứ nói `V4` luôn thắng `V2b` ở mọi lần chạy. | Giúp kết luận khoa học khách quan khi chỉ chạy 1 seed (`42`). |
| **Grad-CAM** [15] | Công cụ "chụp X-quang vùng chú ý" của AI: tô màu **đỏ/vàng** lên những vùng ảnh khiến mô hình chốt nhãn dự đoán đó, giúp kiểm chứng `V4` nhìn vào thân vật thể chứ không đoán mò theo nền tường. | Đánh giá trực quan trên 12 ca khó của `V0` (`V4` sửa `5/12`). |
| **OOD (*Out-of-Distribution*)** | Ảnh chụp ngoài đời thật ở Việt Nam có bối cảnh, nhãn hàng, ánh sáng khác với bộ ảnh chuẩn dùng để dạy mô hình. | Bộ công cụ `prepare_ood.py` đã sẵn sàng (chưa thu thập đủ ảnh). |

---

## PHẦN MỞ ĐẦU (SLIDE 1–2)

### Slide 1: Trang Bìa
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Giới thiệu tên đề tài, thông tin học phần, thành viên nhóm và tóm tắt trục kết quả chính của đồ án ngay từ giây đầu tiên theo định hướng chuẩn môn *Nhập môn Trí tuệ nhân tạo*.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Slide bìa cần truyền đạt ngay cho giảng viên hai thông điệp lớn: thứ nhất, trọng tâm cốt lõi của đồ án là nghiên cứu bài toán thị giác máy tính ứng dụng học sâu (Deep Learning) gồm xây dựng nền tảng lý thuyết, giả lập lại mô hình chuẩn tham chiếu (`V0`) từ công trình của Kunwar [1], [2], rồi cải tiến có kiểm soát để đạt phiên bản tốt nhất (`V4`); thứ hai, ứng dụng web **EcoSort AI** là sản phẩm minh họa giúp mô hình `V4` chạy trực tiếp trên ảnh thực tế của người dùng, chứ không phải đồ án thuần lập trình web. Việc ghi ngay thanh tóm tắt tiến hóa số liệu ở chân bìa giúp người nghe hình dung ngay hành trình nghiên cứu của nhóm từ dữ liệu gốc `12.259` ảnh (`400×400`) tới kết quả `95,71%` trên tập kiểm thử độc lập.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bộ dữ liệu gốc và mã nguồn tham chiếu xuất phát từ bài báo và kho lưu trữ của Kunwar [1], [2], được kiểm chứng và khóa chuỗi thực nghiệm trong hệ thống file cấu hình và báo cáo dự án.
  - **Nguồn học thuật (IEEE):** [1], [2].
  - **Nguồn thực nghiệm nội bộ (Repo):** `README.md`, `log.md`, `results/day3_summary.md`, `report/Bia.tex`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Đơn vị:** Trường Công nghệ Thông tin và Truyền thông (SOICT) — ĐHBK Hà Nội.
  - **Tên đồ án:** *Phân loại rác thải đa lớp bằng học sâu: Cơ sở lý thuyết, Giả lập Baseline (`V0`) và Cải tiến có kiểm soát `ResNet50` (kèm Demo EcoSort AI)*.
  - **Thông tin nhóm & GVHD:** `[TODO: Mã học phần, Tên lớp, Họ tên & MSSV Phú, Quân, Tên GVHD]`.
  - **Dòng tóm tắt kết quả chân trang:** `GD Original (12.259 ảnh, 400×400) → Giả lập V0 (92,72% Test) → Cải tiến V4 (95,71% Test, −37 lỗi) → Demo EcoSort AI`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Dùng mẫu slide chuẩn của trường SOICT, đặt tên đề tài lớn ở giữa, khối thông tin nhóm bên dưới, và một thanh ngang nhỏ ở chân slide tóm tắt chuỗi số liệu từ dữ liệu đến demo.
  - **Lời thuyết trình:**
    > "Em xin chào thầy và các bạn. Hôm nay em xin đại diện nhóm trình bày đồ án môn Nhập môn Trí tuệ nhân tạo với đề tài phân loại rác thải sinh hoạt 10 lớp bằng học sâu. Trọng tâm của nhóm là trình bày đầy đủ cơ sở lý thuyết, giả lập nghiêm ngặt mô hình Baseline V0 theo mã nguồn và dữ liệu gốc ở kích thước 400×400, từ đó chẩn đoán lỗi, cải tiến có kiểm soát mô hình ResNet50 lên phiên bản V4 trên 1.236 ảnh kiểm thử, giải thích quyết định bằng Grad-CAM và tích hợp vào ứng dụng demo EcoSort AI."

---

### Slide 2: Mục Lục & Cấu Trúc Trình Bày (9 Chương + 1 Phụ Lục Q&A)
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Cho giảng viên thấy rõ lộ trình logic gồm 9 chương + 1 phụ lục Q&A, phủ đủ 7 yêu cầu bắt buộc (*Bài toán, Phương pháp, Mô hình, Dữ liệu đầu vào, Kiến trúc hệ thống, Kết quả đánh giá, Đối chứng Baseline*).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi trình bày một đồ án AI có nhiều thí nghiệm, người nghe rất dễ bị rối nếu trộn lẫn lý thuyết nền tảng, bước chuẩn bị dữ liệu và kết quả chạy thử vào cùng một chỗ. Vì vậy, kịch bản chia thành **9 chương nối tiếp theo đúng trình tự tư duy khoa học**: Chương 1 đặt bài toán theo góc nhìn tác tử AI [3], [4], [5]; Chương 2 trang bị đầy đủ cơ sở lý thuyết học sâu [6]–[15] để các chương sau không phải giải thích lại thuật ngữ; Chương 3 chứng minh dữ liệu đầu vào sạch không rò rỉ; Chương 4 làm rõ sự sai khác giữa văn bản bài báo [1] với mã nguồn thực nghiệm [2] để giả lập trung thực `V0` rồi mổ xẻ lỗi của `V0`; Chương 5–7 thiết kế chuỗi cải tiến `V1a–V4` và chứng minh định lượng lẫn trực quan hóa; Chương 8 trình bày gọn phần Demo EcoSort AI; Chương 9 khép lại bằng kết luận trung thực; và Phụ lục Q&A chuẩn bị sẵn 6 câu hỏi phản biện khó nhất.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bộ slide 9 chương này ánh xạ đồng nhất nội dung từ 6 chương báo cáo chuẩn SOICT trong `report/BaoCao_AI.tex`, đồng thời tách phần cơ sở lý thuyết và đối chứng thành các chương thuyết trình mạch lạc hơn.
  - **Nguồn học thuật (IEEE):** [1]–[15].
  - **Nguồn thực nghiệm nội bộ (Repo):** `report/BaoCao_AI.tex`, `report/README.md`, `report/SLIDE_SCRIPT.md`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Ch. 1:** Bài toán 10 lớp & Lý thuyết Nhập môn TTNT *(Slides 3–4)*
  - **Ch. 2:** Cơ sở lý thuyết học sâu & Luồng huấn luyện *(Slides 5–8)*
  - **Ch. 3:** Dữ liệu đầu vào & Kiểm toán 0-Leakage *(Slides 9–11)*
  - **Ch. 4:** Giả lập Baseline `V0` & Chẩn đoán 71 lỗi *(Slides 12–14)*
  - **Ch. 5:** Thiết kế chuỗi cải tiến `V1a–V4` *(Slides 15–16)*
  - **Ch. 6:** Kết quả Validation & Test `1.236` ảnh *(Slides 17–19)*
  - **Ch. 7:** Đối chứng `V4 vs V0`, Lỗi & Grad-CAM *(Slides 20–22)*
  - **Ch. 8–9 + Phụ lục:** Kiến trúc Demo EcoSort AI *(23–24)* → Kết luận *(25–26)* → Q&A *(Q1–Q6)*
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Chia 2 cột đều nhau (`Ch. 1 → Ch. 5` bên trái, `Ch. 6 → Ch. 9 + Q&A` bên phải), gắn nhãn màu nổi bật ở các chương tương ứng với 7 mục yêu cầu của giảng viên.
  - **Lời thuyết trình:**
    > "Bài trình bày của em được chia thành 9 chương và 1 phụ lục Q&A, bám sát đủ 7 nội dung yêu cầu của môn học. Sau khi đặt bài toán ở Chương 1, em dành riêng Chương 2 để trình bày cơ sở lý thuyết cốt lõi về ResNet50, học chuyển giao, luồng huấn luyện và Grad-CAM. Từ Chương 3 đến Chương 7 là phần trọng tâm thực nghiệm: kiểm toán sạch dữ liệu, làm rõ lý do giả lập Baseline V0 ở kích thước 400×400 từ mã nguồn tác giả và chứng minh chuỗi cải tiến tới V4. Cuối cùng Chương 8 trình bày gọn phần demo EcoSort AI và Chương 9 là kết luận."

---

## CHƯƠNG 1 — BÀI TOÁN & BỐI CẢNH NGHIÊN CỨU (SLIDE 3–4)

### Slide 3: Bối Cảnh Thực Tiễn & Phát Biểu Bài Toán Phân Loại Rác 10 Lớp
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời trực tiếp **Yêu cầu 1: Bài toán**.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Trong đời sống đô thị, rác thải sinh hoạt thường bị bỏ chung vào một túi khiến các vật liệu có thể tái chế (nhựa, giấy, bìa, kim loại, thủy tinh, vải, giày dép) bị nhiễm bẩn bởi rác hữu cơ, đồng thời làm tăng nguy cơ rò rỉ chất độc nếu lẫn pin và ắc quy (`battery`) [1]. Phân loại bằng mắt thường và nhặt tay tốn nhiều nhân lực, tốc độ chậm và không an toàn. Vì vậy, bài toán đặt ra là dùng **Thị giác máy tính** để tự động nhận diện loại rác từ một bức ảnh chụp.

  Về mặt toán học, đây là bài toán **phân loại ảnh đơn nhãn đa lớp** (*multi-class single-label classification*): nghĩa là mỗi ảnh đầu vào chỉ gắn với **1 nhãn đúng duy nhất** trong số $K = 10$ lớp định trước (khác với *đa nhãn* — một ảnh có nhiều vật thể khác nhau, hoặc *phát hiện vật thể* — vừa tìm hộp tọa độ vừa gọi tên). Tập đầu vào $\mathcal{X}$ gồm các ảnh màu 3 kênh Đỏ–Lục–Lam (RGB) đã chuẩn hóa kích thước về $400 \times 400$ điểm ảnh, tức mỗi ảnh đầu vào là một ma trận số thực kích thước $x \in \mathbb{R}^{400 \times 400 \times 3}$ theo đúng quy ước chuẩn hóa trong mã nguồn tham chiếu [2]. Nhiệm vụ của mô hình tham số $f_{\theta}$ là học cách biến đổi ma trận ảnh đó thành một vector 10 con số xác suất $\hat{\mathbf{p}} = \text{Softmax}(z) \in \Delta^9$ (tổng 10 xác suất bằng $1$). Nhãn dự đoán cuối cùng chính là lớp có xác suất cao nhất:
  $$\hat{y} = \arg\max_{c \in \{1,\dots,10\}} \hat{p}_c$$
  (Dịch sang tiếng Việt: $\arg\max_c$ nghĩa là *chọn chỉ số lớp $c$ sao cho giá trị xác suất $\hat{p}_c$ lớn nhất*). Ngoài nhãn Top-1 đó, hệ thống còn giữ lại danh sách **Top-3** nhãn cao nhất để người dùng tham khảo trong trường hợp mô hình chưa thật sự chắc chắn. Trong đồ án này, công trình của Kunwar (2026) [1] cùng kho mã nguồn thực nghiệm đi kèm [2] đóng vai trò nguồn cung cấp dữ liệu gốc và điểm xuất phát kỹ thuật để nhóm giả lập mô hình nền tảng.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bộ 10 nhãn cố định được khóa đồng nhất từ khâu chia dữ liệu (`CLASSES` trong `src/train_resnet50_baseline.py`) đến API trả về (`POST /api/predict` trong `backend/API_CONTRACT.md`): `battery`, `biological`, `cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`, `trash`.
  - **Nguồn học thuật (IEEE):** [1], [2].
  - **Nguồn thực nghiệm nội bộ (Repo):** `docs/SPEC.md`, `src/train_resnet50_baseline.py` (dòng 24–26), `backend/API_CONTRACT.md`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Bối cảnh:** Phân loại thủ công dễ sai sót và nguy hiểm khi lẫn pin/hữu cơ; ảnh thực tế chịu nhiễu nền và ánh sáng.
  - **Bài toán phân loại đơn nhãn đa lớp ($K = 10$):**
    - *Đầu vào ($\mathcal{X}$):* Ảnh màu RGB chuẩn hóa về $400 \times 400 \times 3$.
    - *Đầu ra ($\mathcal{Y}$):* 7 nhóm tái chế/thu gom (`cardboard`, `clothes`, `glass`, `metal`, `paper`, `plastic`, `shoes`), hữu cơ (`biological`), nguy hại (`battery`), rác khác (`trash`).
    - *Ánh xạ cần học:* $f_{\theta}: \mathcal{X} \to \Delta^9$, xuất Top-1 $\hat{y} = \arg\max_c \hat{p}_c$ và gợi ý Top-3.
  - **Định vị tài liệu tham chiếu:** Kunwar (2026) [1], [2] cung cấp bộ dữ liệu gốc và mã nguồn tham chiếu để giả lập Baseline `V0`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Bên trái trình bày ngắn gọn động lực thực tiễn và 3 nhóm rác chính; bên phải vẽ sơ đồ luồng bài toán đơn giản: `[Ảnh 400×400×3] → [Mô hình f_θ] → [10 xác suất + Top-1 / Top-3]`.
  - **Lời thuyết trình:**
    > "Mở đầu Chương 1, bài toán mà nhóm giải quyết là phân loại tự động ảnh rác thải sinh hoạt thành 10 lớp, phân tách rõ 7 nhóm vật liệu có khả năng tái chế hoặc thu gom với rác hữu cơ, rác hỗn hợp và đặc biệt là pin nguy hại. Về mặt kỹ thuật, mỗi ảnh RGB đầu vào được đưa về kích thước 400×400 và mô hình học một hàm ánh xạ xuất ra phân phối xác suất trên 10 nhãn, chọn nhãn cao nhất kèm 3 gợi ý hàng đầu. Ở đây công trình Kunwar năm 2026 được nhóm dùng làm nguồn dữ liệu gốc và mã nguồn tham chiếu để dựng bản nền tảng V0."

---

### Slide 4: Mô Hình Hóa Theo Lý Thuyết *Nhập Môn Trí Tuệ Nhân Tạo*
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Gắn trực tiếp bài toán thị giác máy tính của nhóm vào bộ khung lý thuyết chuẩn của môn *Nhập môn Trí tuệ nhân tạo* (Giáo trình SOICT [3], Russell & Norvig [4], Tom Mitchell [5]).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Theo giáo trình Nhập môn Trí tuệ nhân tạo [3], [4], bất kỳ hệ thống thông minh nào cũng có thể phân tích thành một **Tác tử (Agent)** tương tác với **Môi trường** qua hai kênh: nhận thông tin qua *Cảm biến* và phản hồi qua *Bộ phận tác động*. Để mô tả chuẩn một tác tử, ta dùng khung **PEAS** viết tắt từ bốn chữ cái:
  - **P (Performance Measure — Thước đo hiệu năng):** Không chỉ xem tỷ lệ đoán đúng chung (*Accuracy*), ta đặt **Macro $F_1$** làm thước đo chính (để các lớp ít ảnh như `trash` không bị bỏ rơi), kết hợp độ chính xác từng lớp, tốc độ phản hồi (mili-giây) và điện năng tiêu thụ khi huấn luyện (Wh).
  - **E (Environment — Môi trường):** Tập hợp các bức ảnh rác thực tế có nền lộn xộn, ánh sáng gắt hoặc quá tối, vật thể bị che một phần hay phản chiếu.
  - **A (Actuators — Bộ phận tác động):** Kết quả trả ra cho người dùng gồm nhãn dự đoán Top-1, độ tự tin, danh sách gợi ý Top-3, phân nhóm hướng dẫn xử lý và bản đồ nhiệt Grad-CAM.
  - **S (Sensors — Cảm biến):** Luồng điểm ảnh từ tệp ảnh người dùng tải lên hoặc khung hình camera trực tiếp (WebRTC).

  Xét theo **6 tính chất môi trường** kinh điển [3], [4], bài toán này có môi trường: **(1) Quan sát bán phần** (*Partially Observable*) vì một bức ảnh 2D chỉ nhìn thấy một mặt vật thể chứ không thấy bên trong hay góc bị khuất; **(2) Ngẫu nhiên** (*Stochastic*) vì nhiễu cảm biến, thay đổi ánh sáng và sự giống nhau giữa nhựa trong với thủy tinh tạo ra bất định; **(3) Từng hồi** (*Episodic*) vì dự đoán ảnh này hoàn toàn độc lập với ảnh trước đó; **(4) Tĩnh** (*Static*) vì trong lúc mô hình đang suy luận, bức ảnh không tự biến hình; **(5) Liên tục** (*Continuous*) xét trên không gian giá trị điểm ảnh RGB đầu vào (dù tập nhãn đầu ra là 10 lớp rời rạc); và **(6) Đơn tác tử** (*Single-agent*) vì chỉ có một mô hình phân loại làm việc.

  Vì mô hình không được lập trình sẵn quy tắc cứng (như "thấy màu trắng trong thì đoán thủy tinh"), hệ thống thuộc loại **Tác tử có khả năng học (Learning Agent)** [3], [4] gồm 4 khối phối hợp: *Thành phần thực hiện* (mạng ResNet50 suy luận nhãn), *Thành phần phê bình* (hàm mất mát và tập Validation chấm điểm đúng/sai), *Thành phần học* (bộ tối ưu Adam sửa lại trọng số mạng để lần sau ít sai hơn) và *Bộ sinh bài toán* (các phép biến đổi xoay/lật/chỉnh sáng dữ liệu giúp tác tử gặp tình huống mới). Theo định nghĩa học máy của Tom Mitchell $(T, P, E)$ [5], tác tử thực hiện nhiệm vụ $T$ (phân loại 10 lớp rác), cải thiện hiệu năng $P$ (Macro $F_1$, Accuracy) thông qua kinh nghiệm $E$ (tập ảnh đã gán nhãn: $8.269$ ảnh ở V0 và $9.802$ ảnh ở các bản cải tiến). Do mọi ảnh luyện đều có sẵn nhãn đúng, đây là bài toán **Học có giám sát**, bắt buộc phải tách độc lập ba tập Train / Validation / Test để ngăn **Quá khớp** (*Overfitting* — học vẹt nền ảnh) và **Rò rỉ dữ liệu** (*Data Leakage* — làm lộ đề thi Test lúc luyện).
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Khung lý thuyết này lý giải vì sao nhóm kiên quyết kiểm toán sạch dữ liệu (`0` rò rỉ) trước khi huấn luyện, giữ cố định bộ chia 80/10/10 và chỉ dùng tập Validation để chọn mô hình tốt nhất (`day3.lock.json`).
  - **Nguồn học thuật (IEEE):** [3] (Chương 1, 2, 5), [4], [5].
  - **Nguồn thực nghiệm nội bộ (Repo):** `docs/Lecture Notes.pdf`, `report/Chuong/1_Bai_toan_va_ly_thuyet.tex` (Bảng `tab:peas_agent` và `tab:env_properties`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Khung PEAS:** `P` (Macro $F_1$, Acc, Latency, Wh) · `E` (Ảnh đa nền, ánh sáng gắt/tối) · `A` (Top-1/Top-3, Grad-CAM) · `S` (Upload ảnh / Camera WebRTC).
  - **6 tính chất môi trường:** Bán phần · Ngẫu nhiên · Từng hồi · Tĩnh · Liên tục (pixel) · Đơn tác tử.
  - **Learning Agent & Mitchell $(T, P, E)$ [5]:** Thực hiện (`ResNet50`) + Phê bình (`Loss/Val`) + Học (`Adam`) + Sinh bài toán (`Augmentation`); $E = 8.269 / 9.802$ ảnh có nhãn.
  - **Học có giám sát & Chống quá khớp:** Tách độc lập `Train (80%) / Val (10%) / Test (10%)`, tuyệt đối không chọn mô hình trên Test.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Chia 2 nửa trái–phải: bên trái đặt bảng gọn PEAS + 6 tính chất môi trường; bên phải đặt sơ đồ 4 hộp của Learning Agent nối với định nghĩa $(T, P, E)$ và phễu chia 3 tập Train/Val/Test.
  - **Lời thuyết trình:**
    > "Liên hệ với giáo trình Nhập môn Trí tuệ nhân tạo, nhóm mô hình hóa bài toán dưới dạng một tác tử đơn trong môi trường quan sát bán phần, ngẫu nhiên, từng hồi và tĩnh. Cụ thể theo định nghĩa Tom Mitchell, tác tử học qua kinh nghiệm là bộ ảnh có nhãn bằng kiến trúc Learning Agent bốn thành phần. Để tránh hiện tượng học vẹt hay quá khớp, toàn bộ dữ liệu được tách tuyệt đối thành ba tập Train, Validation và Test ngay từ đầu."

---

## CHƯƠNG 2 — CƠ SỞ LÝ THUYẾT HỌC SÂU & LUỒNG HUẤN LUYỆN (SLIDE 5–8)

### Slide 5: Cơ Sở Lý Thuyết CNN, Học Phần Dư & Kiến Trúc ResNet50
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Đặt nền móng lý thuyết vững chắc cho **Yêu cầu 3: Mô hình**, giải thích vì sao `ResNet50` lại có hình dạng và các khối như trong đồ án.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Nếu dùng mạng nơ-ron cổ điển nối thẳng mọi điểm ảnh vào nơ-ron đầu tiên, một ảnh $400 \times 400 \times 3$ có tới **$480.000$ con số đầu vào** — chỉ cần một tầng ẩn nhỏ cũng tạo ra hàng trăm triệu trọng số, cực kỳ tốn bộ nhớ và dễ học vẹt bối cảnh. **Mạng nơ-ron tích chập (CNN)** giải quyết bằng cách trượt các bộ lọc nhỏ (ví dụ $3\times3$) đi khắp bức ảnh và dùng chung trọng số ở mọi vị trí: các tầng đầu học nét thẳng, góc cạnh; tầng giữa ghép thành kết cấu bề mặt (vân bìa, ánh kim, độ trong của nhựa); tầng cuối tổng hợp thành khái niệm cả vật thể.

  Tuy nhiên, khi xếp quá nhiều tầng (như 50 tầng), các nhà nghiên cứu gặp hiện tượng **suy biến độ sâu** (*degradation*): mạng sâu hơn lại cho sai số huấn luyện cao hơn mạng nông vì đạo hàm (tín hiệu sửa lỗi) bị nhỏ dần qua hàng chục phép nhân khi truyền ngược về đầu mạng. Năm 2016, He và cộng sự đề xuất **Mạng phần dư (ResNet)** [6] với ý tưởng cực kỳ trực giác: thay vì bắt một cụm tầng phải học biến đổi hoàn toàn đầu vào $\mathbf{x}$ thành $\mathcal{H}(\mathbf{x})$, hãy giữ nguyên một "đường cao tốc nối tắt" đưa thẳng $\mathbf{x}$ đi qua rồi cộng với phần chỉnh sửa nhỏ $\mathcal{F}(\mathbf{x})$:
  $$\mathbf{y} = \mathcal{F}(\mathbf{x}, \{W_i\}) + W_s \mathbf{x}$$
  *Dịch sang tiếng Việt từng ký hiệu:* $\mathbf{x}$ là bản đồ đặc trưng đi vào khối; $\mathcal{F}(\mathbf{x}, \{W_i\})$ là **phần dư** (*residual* — chỉ phần thông tin mới cần học thêm qua các lớp tích chập có trọng số $W_i$); $W_s$ là phép chiếu kích thước (bằng ma trận đơn vị $I$ nếu đầu vào và đầu ra cùng số chiều, hoặc tích chập $1\times1$ nếu thay đổi kích thước); $\mathbf{y}$ là đầu ra của khối. Khi lấy đạo hàm để sửa lỗi, nhờ thành phần cộng trực tiếp $\mathbf{x}$, tín hiệu gradient có đường đi thẳng ($\frac{\partial \mathbf{y}}{\partial \mathbf{x}} = I + \frac{\partial \mathcal{F}}{\partial \mathbf{x}}$) nên không bị triệt tiêu dù mạng sâu 50 tầng!

  Kiến trúc **ResNet50** (50 tầng có trọng số) dùng thiết kế **Bottleneck** 3 tầng trong mỗi khối phần dư để tiết kiệm tính toán: bước 1 dùng bộ lọc $1\times1$ nén số kênh cho gọn, bước 2 dùng bộ lọc $3\times3$ quét đặc trưng không gian trên kênh đã nén, bước 3 dùng $1\times1$ bung số kênh trở lại gấp 4 lần [6]. Khi kết thúc khối `layer4`, thay vì trải phẳng toàn bộ lưới $2048 \times 13 \times 13$ thành gần $350.000$ số, đồ án giữ lớp **Gộp trung bình toàn cục (GAP)** [7] tính trung bình trên mỗi mặt phẳng $13 \times 13$ để nén thành đúng $2.048$ con số — vừa gọn nhẹ, vừa không phụ thuộc vật thể nằm lệch trái hay phải. Cuối cùng, vector $2.048$ chiều đi qua **đầu phân loại MLP** riêng của đồ án:
  $$\mathbf{h} = \text{Dropout}_{p=0{,}2}\!\left(\text{ReLU}\!\left(W_1 \mathbf{v} + \mathbf{b}_1\right)\right) \in \mathbb{R}^{128}, \qquad \mathbf{z} = W_2 \mathbf{h} + \mathbf{b}_2 \in \mathbb{R}^{10}$$
  *Dịch sang tiếng Việt:* $\mathbf{v} \in \mathbb{R}^{2048}$ là vector đặc trưng từ ảnh; $W_1, \mathbf{b}_1$ nén từ $2.048$ xuống $128$ chiều ẩn; hàm $\text{ReLU}(u)=\max(0, u)$ lọc bỏ tín hiệu âm; **Dropout(0,2)** [8] tắt ngẫu nhiên $20\%$ nơ-ron khi luyện để chống học tủ; rồi $W_2, \mathbf{b}_2$ chuyển thành $10$ điểm số thô (*logits*) tương ứng 10 loại rác.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Trong `src/train_resnet50_baseline.py` (`build_model`), với đầu vào `400×400×3`: `conv1+pool` giảm còn `64×100×100` → `layer1` (3 khối, `256×100×100`) → `layer2` (4 khối, `512×50×50`) → `layer3` (6 khối, `1024×25×25`) → `layer4` (3 khối, `2048×13×13`) → `GAP` (`2048`) → `MLP` (`128 → 10`).
  - Tổng số tham số chính xác: **`23.771.594` tham số** (`23.508.032` của backbone + `263.562` của đầu MLP), dung lượng checkpoint **`90,97 MiB`** (`results/day3/benchmark.csv`).
  - **Nguồn học thuật (IEEE):** [6] (ResNet50, Bottleneck), [7] (GAP), [8] (Dropout).
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_baseline.py`, `results/day3/benchmark.csv`, `report/Chuong/1_Bai_toan_va_ly_thuyet.tex` (Bảng `tab:resnet50_stages`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Tại sao dùng CNN thay vì mạng nối thẳng:** Giảm bùng nổ tham số từ ảnh `400×400×3`, học phân cấp từ nét cạnh đến bề mặt vật liệu.
  - **Đột phá Học phần dư (ResNet50 [6]):** $\mathbf{y} = \mathcal{F}(\mathbf{x}) + W_s\mathbf{x}$ giữ luồng đạo hàm đi thẳng qua 50 tầng; thiết kế **Bottleneck (`1×1→3×3→1×1`)** tối ưu phép tính.
  - **Cấu trúc đầu ra với ảnh `400×400`:** `layer4` ($2048 \times 13 \times 13$) $\to$ **GAP** [7] ($2048$) $\to$ **MLP** (`2048→128→ReLU→Dropout 0,2→10`) [8].
  - **Quy mô thực tế:** `23.771.594` tham số (`90,97 MiB`), đủ sâu nhưng chạy ổn định trên GPU 4 GB VRAM.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Bên trái vẽ sơ đồ khối Bottleneck (`1×1 → 3×3 → 1×1`) có mũi tên đường tắt vòng qua dấu `+`; bên phải đặt bảng tóm tắt các tầng từ `Ảnh 400×400` → `layer1..4` → `GAP (2048)` → `MLP (10)`.
  - **Lời thuyết trình:**
    > "Bước sang Chương 2 về cơ sở lý thuyết, kiến trúc trục chính của đồ án là mạng phần dư ResNet50. Khi mạng nơ-ron quá sâu, tín hiệu sửa lỗi khi truyền ngược dễ bị triệt tiêu; ResNet khắc phục bằng đường kết nối tắt cộng thẳng đầu vào vào đầu ra của mỗi khối Bottleneck. Với ảnh 400×400, qua bốn khối trích xuất đặc trưng đến layer4 có kích thước 2048×13×13, phép Global Average Pooling rút gọn thành vector 2048 chiều rồi đưa qua đầu phân loại MLP hai tầng có Dropout 0,2, với tổng quy mô khoảng 23,77 triệu tham số."

---

### Slide 6: Học Chuyển Giao, Tinh Chỉnh Hai Giai Đoạn & Giữ Thống Kê BatchNorm
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Giải thích rõ hai cơ chế lý thuyết làm nên sự khác biệt lớn nhất giữa nhóm Baseline (`V0`) và nhóm cải tiến (`V2a`, `V2b`, `V4`) (**Yêu cầu 2 & 3**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Một mạng 23,77 triệu tham số nếu khởi tạo trọng số ngẫu nhiên từ con số 0 rồi chỉ dạy bằng ~9.800 ảnh rác thải sẽ rất dễ rơi vào quá khớp. **Học chuyển giao (Transfer Learning)** giải bài toán này bằng cách mượn sẵn bộ trọng số đã được huấn luyện trên kho **ImageNet** (hơn 1,2 triệu ảnh tự nhiên thuộc 1.000 lớp đồ vật [9], gói `IMAGENET1K_V1`). Bạn có thể hình dung như một sinh viên đã biết nhìn và phân biệt hàng nghìn đồ vật hằng ngày (chai lọ, hộp giấy, vải vóc), nay chỉ cần học thêm quy tắc chia 10 nhóm rác.

  Có hai cách sử dụng lại bộ trọng số ImageNet này:
  - **Cách 1 — Đóng băng toàn bộ backbone (dùng ở `V0`, `V1a`, `V1`, `V3`):** Khóa cứng toàn bộ `conv1` đến `layer4`, chỉ huấn luyện đầu MLP mới khởi tạo. Cách này nhanh và an toàn, nhưng bộ lọc ở tầng sâu vẫn giữ nguyên cách nhìn của ImageNet nên dễ bối rối trước hai vật liệu rất gần nhau trong rác (chai thủy tinh và chai nhựa trong suốt, bìa mỏng và giấy).
  - **Cách 2 — Tinh chỉnh hai giai đoạn (*Two-Stage Progressive Fine-Tuning* — dùng ở `V2a`, `V2b`, `V4`):** Nếu mở khóa tầng sâu ngay từ epoch 1 khi đầu MLP mới khởi tạo còn đoán mò, sai số khổng lồ của đầu MLP sẽ dội ngược làm phá hỏng các bộ lọc tinh xảo đã học từ ImageNet. Do đó nhóm chia làm **2 pha**:
    - *Pha 1 (Warm-up đầu MLP, 5 epoch):* Đóng băng backbone, chỉ dạy đầu MLP với tốc độ học vừa phải ($10^{-3}$) để đầu MLP biết cách tách đại khái 10 lớp.
    - *Pha 2 (Mở khóa có phân biệt tốc độ học, tối đa 15 epoch):* Mở khóa các tầng ngữ nghĩa cao (`layer4` ở `V2a`, hoặc `layer3+layer4` ở `V2b`, `V4`), đặt tốc độ học rất nhỏ cho backbone ($\eta_{\text{backbone}} = 10^{-5}$) — nhỏ hơn **10 lần** so với đầu MLP ($\eta_{\text{head}} = 10^{-4}$). Nhờ vậy tầng sâu chỉ "chỉnh mịn" vừa đủ để phân biệt chất liệu nhựa/thủy tinh/kim loại mà không đánh mất kiến thức tổng quát ở tầng nông (`conv1–layer2`).

  Cuối cùng là một điểm kỹ thuật rất hay khi dùng phần cứng giới hạn (`4 GB` VRAM): bên trong ResNet50 có hàng chục lớp **Chuẩn hóa theo lô (Batch Normalization — BN)** [10] với công thức:
  $$\mu_B = \frac{1}{m}\sum_{i=1}^{m} x_i, \qquad \sigma_B^2 = \frac{1}{m}\sum_{i=1}^{m}(x_i - \mu_B)^2, \qquad \hat{x}_i = \frac{x_i - \mu_B}{\sqrt{\sigma_B^2 + \varepsilon}}, \qquad y_i = \gamma \hat{x}_i + \beta$$
  *Dịch sang tiếng Việt:* Với một nhóm nhỏ gồm $m$ ảnh (mini-batch), BN tính giá trị trung bình $\mu_B$ và độ phân tán $\sigma_B^2$ của chính $m$ ảnh đó để đưa tín hiệu về mặt bằng chung ($\hat{x}_i$), tránh các con số vọt lên quá cao hay tụt về 0. Bình thường ở chế độ luyện (`train()`), BN cập nhật trung bình trượt bằng chính batch hiện tại. Nhưng vì ảnh của ta lớn (`400×400`) nên khi mở khóa `layer3+layer4`, VRAM `4 GB` chỉ chứa nổi **$m = 4$ ảnh** mỗi bước! Trung bình và phương sai tính trên chỉ 4 bức ảnh ngẫu nhiên sẽ nhảy loạn xạ, phá hỏng bộ thống kê cực kỳ ổn định mà ImageNet đã tích lũy trên 1,2 triệu ảnh. Vì vậy trong code (`train_resnet50_v1.py`), nhóm áp dụng **Frozen BN stats** (`model.eval(); model.fc.train()`): giữ cố định giá trị $(\mu, \sigma^2)$ chuẩn của ImageNet trong BN, nhưng vẫn cho phép cập nhật các trọng số tích chập của `layer3/layer4` qua lan truyền ngược!
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Logic 2 giai đoạn được cấu hình rõ trong `src/train_resnet50_v2.py` (`warmup_epochs=5`, `head_lr=1e-4`, `backbone_lr=1e-5`) và vòng lặp `train_epoch` giữ BN cố định trong `src/train_resnet50_v1.py` (dòng 44–47).
  - **Nguồn học thuật (IEEE):** [9] (ImageNet Transfer Learning), [10] (Batch Normalization).
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_v1.py` (dòng 44–47), `src/train_resnet50_v2.py` (dòng 6–33), `configs/day1.md`, `configs/day2.md`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Học chuyển giao (`IMAGENET1K_V1` [9]):** Mượn tri thức thị giác từ 1,2 triệu ảnh để tránh quá khớp.
  - **Tinh chỉnh 2 giai đoạn (*Two-Stage Fine-Tuning*):**
    - *Pha 1 (5 epoch):* Khóa backbone, warm-up đầu MLP ($\eta = 10^{-3}$).
    - *Pha 2 (tối đa 15 epoch):* Mở `layer4` hoặc `layer3+layer4` ($\eta_{\text{backbone}} = 10^{-5} \ll \eta_{\text{head}} = 10^{-4}$).
  - **Giữ thống kê Batch Normalization (*Frozen BN* [10]):** Batch vật lý nhỏ ($m=4$) gây nhiễu $\mu_B, \sigma_B^2$ $\Rightarrow$ khóa `BN eval()` bảo toàn running stats của ImageNet khi tinh chỉnh tầng sâu.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ thanh thời gian 2 pha ở nửa trên (`Epoch 1–5: Khóa Backbone` → `Epoch 6–20: Mở layer3+4`); ở nửa dưới so sánh 2 hộp: `BN train() với m=4 (Nhiễu nặng)` vs `BN eval() + Cập nhật Conv (Ổn định)`.
  - **Lời thuyết trình:**
    > "Trên nền ResNet50, nhóm dùng học chuyển giao từ ImageNet. Tuy nhiên, nếu chỉ khóa nguyên backbone thì mạng khó phân biệt chất liệu gần nhau, còn nếu mở khóa toàn bộ ngay từ đầu thì sai số từ lớp phân loại mới sẽ phá hỏng trọng số tiền huấn luyện. Giải pháp của nhóm là tinh chỉnh hai giai đoạn: 5 epoch đầu chỉ khởi động đầu MLP, sau đó mới mở khóa layer3, layer4 với tốc độ học 10 mũ trừ 5, đồng thời khóa thống kê Batch Normalization ở chế độ eval vì batch vật lý chỉ có 4 ảnh trên GPU 4 GB sẽ làm nhiễu trung bình theo lô."

---

### Slide 7: Lý Thuyết Luồng Huấn Luyện, Tối Ưu Hóa & Tăng Cường Dữ Liệu
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời toàn diện phần kỹ thuật huấn luyện (**Yêu cầu 2: Phương pháp**) — giải thích từng mắt xích trong 1 vòng lặp `epoch` để người mới đọc cũng hiểu máy học như thế nào.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Một vòng lặp **1 epoch** (máy xem hết một lượt toàn bộ ảnh Train) trong mã nguồn [13] thực chất chạy qua 5 mắt xích liên hoàn sau:

  **Mắt xích 1 — Nạp ảnh & Tăng cường dữ liệu (Data Augmentation):** Ảnh Train được đưa về $400\times400$, chuẩn hóa kênh màu RGB theo ImageNet rồi biến đổi ngẫu nhiên ngay lúc đọc (*online*): lật ngang và xoay/thu phóng nhẹ (ở mọi bản `V0–V4`), cộng thêm thay đổi độ sáng/tương phản $\pm 10\%$ gọi là `ColorJitter` (ở `V3`, `V4`). Lưu ý: tập Validation và Test **không bao giờ** chạy tăng cường ngẫu nhiên này để kết quả chấm thi luôn công bằng và lặp lại được.

  **Mắt xích 2 — Hàm mất mát Cross-Entropy (CE) và bản có trọng số (WCE):** Sau khi mô hình xuất xác suất $\hat{p}_c$ cho 10 lớp, ta cần một công thức phạt khi máy đoán sai:
  $$\mathcal{L}_{\text{CE}} = -\sum_{c=1}^{10} w_c \, y_c \log(\hat{p}_c), \qquad w_c^{\text{V1}} = \frac{N_{\text{train}}}{10 \cdot n_c}$$
  *Dịch sang tiếng Việt từng ký hiệu:* $y_c$ bằng $1$ nếu $c$ là nhãn thật của bức ảnh và bằng $0$ với 9 lớp còn lại; $\hat{p}_c$ là độ tự tin mô hình gán cho lớp đúng. Vì $-\log(\hat{p}_c)$ bằng $0$ khi $\hat{p}_c = 1$ (đoán trúng 100%) và tăng vọt lên vô cực khi $\hat{p}_c \to 0$ (đoán sai hẳn), hàm này ép máy đẩy xác suất lớp đúng lên cao. Với hầu hết các phiên bản, $w_c = 1$ (mọi lớp phạt như nhau); riêng phiên bản **`V1`** thử nhân thêm trọng số nghịch đảo tần suất $w_c^{\text{V1}}$ (với $N_{\text{train}} = 9.802$, $n_c$ là số ảnh lớp $c$) để phạt nặng hơn gấp ~4 lần khi đoán sai lớp hiếm `trash`.

  **Mắt xích 3 — Chạy 16-bit tiết kiệm VRAM (`AMP`) & Tích lũy gradient (`Gradient Accumulation`):** Chạy 32-bit (`fp32`) cho ảnh $400\times400$ tốn rất nhiều bộ nhớ card đồ họa. Kỹ thuật **Automatic Mixed Precision (AMP)** [11] cho phép PyTorch tự chọn 16-bit (`fp16`) ở các phép tích chập nặng để nhanh hơn và nhẹ RAM hơn, đồng thời dùng bộ phóng đại mất mát `GradScaler` bảo vệ các đạo hàm nhỏ không bị làm tròn về 0. Do VRAM chỉ chứa được batch vật lý $b = 8$ (khi đóng băng) hoặc $b = 4$ (khi tinh chỉnh), máy cộng dồn (*tích lũy*) gradient qua $S = 4$ hoặc $S = 8$ bước liên tiếp trước khi cập nhật trọng số một lần, giữ **batch hiệu dụng luôn bằng $B_{\text{eff}} = b \times S = 32$ ảnh**. Khi chạy trọng số lớp (`V1`), mã nguồn còn chuẩn hóa gradient tích lũy bằng tỷ lệ `nominal / group_mass` để trọng số lớp trong mỗi nhóm 32 ảnh không bị lệch thang đo.

  **Mắt xích 4 — Bộ tối ưu Adam & Giảm tốc độ học (`ReduceLROnPlateau`):** Nhóm dùng bộ tối ưu **Adam** [12] ($\epsilon = 10^{-7}$), thuật toán tự động giữ "quán tính" (mô-men bậc 1) và điều chỉnh độ lớn bước đi theo từng trọng số (mô-men bậc 2). Kết thúc mỗi epoch, máy kiểm tra điểm mất mát trên tập Validation ($\mathcal{L}_{\text{val}}$): nếu $\mathcal{L}_{\text{val}}$ không giảm thêm ít nhất $10^{-4}$ sau 1 epoch (`patience=1`), bộ lập lịch `ReduceLROnPlateau` giảm tốc độ học xuống $5$ lần (`factor=0,2`) để mô hình đi từng bước nhỏ, dò kỹ đáy cực tiểu.

  **Mắt xích 5 — Dừng sớm (`Early Stopping`) & Lưu mô hình tốt nhất:** Nếu $\mathcal{L}_{\text{val}}$ không cải thiện suốt **3 epoch liên tiếp** (`patience=3`), vòng lặp tự động dừng trước hạn 20 epoch để tránh học tủ. Đồng thời hệ thống luôn lưu hai tệp: `best.pth` (tại epoch có Validation Accuracy cao nhất) và `last.pth` (epoch mới nhất).
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Toàn bộ 5 mắt xích này nằm gọn trong `src/train_resnet50_v1.py` (`train_epoch`, `make_optimizer`, `fit`), dùng chung cho `V1a`, `V1`, `V2a`, `V2b`, `V3`, `V4` và đồng nhất siêu tham số gốc với `V0` (`src/train_resnet50_baseline.py`).
  - **Nguồn học thuật (IEEE):** [11] (AMP Mixed Precision), [12] (Adam), [13] (PyTorch).
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_v1.py` (dòng 44–160), `src/train_resnet50_baseline.py`, `configs/day1.md`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Tăng cường dữ liệu (chỉ Train):** Hình học (`Flip + Affine 72°, 0,8–1,2`) + Quang học (`ColorJitter ±10%` ở `V3, V4`).
  - **Mất mát & Tối ưu:** Cross-Entropy chuẩn ($w_c=1$) vs Weighted CE ở `V1` ($w_c = \frac{N}{10 n_c}$); bộ tối ưu **Adam** ($\epsilon = 10^{-7}$) [12].
  - **Vượt giới hạn GPU 4 GB:** **AMP `fp16` + `GradScaler`** [11] & **Tích lũy gradient** ($8\times4$ hoặc $4\times8 = 32$ ảnh hiệu dụng).
  - **Kiểm soát hội tụ:** `ReduceLROnPlateau` (`factor=0,2, patience=1`) + **Early Stopping** (`patience=3` trên `val_loss`); lưu `best.pth` theo `val_acc`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ lưu đồ vòng tròn/ngang khép kín gồm 5 hộp đánh số `1 → 5` (từ `DataLoader + Augmentation` đến `Val + ReduceLR / EarlyStop`), đặt công thức Cross-Entropy gọn gàng ở phía dưới.
  - **Lời thuyết trình:**
    > "Trên slide này là luồng huấn luyện thống nhất của cả 7 phiên bản. Dù card đồ họa laptop chỉ có 4 GB VRAM, nhóm kết hợp kỹ thuật độ chính xác hỗn hợp AMP 16-bit và tích lũy gradient qua 4 hoặc 8 bước để mọi phiên bản đều cập nhật tương đương batch 32 ảnh. Bộ tối ưu Adam kết hợp bộ giảm tốc độ học khi đi ngang và dừng sớm sau 3 epoch không cải thiện validation loss giúp mô hình tự động hội tụ an toàn mà không bị quá khớp."

---

### Slide 8: Lý Thuyết Đánh Giá (Macro $F_1$, Bootstrap) & Giải Thích Grad-CAM
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Giải thích tiêu chí chấm điểm công bằng khi dữ liệu lệch lớp, cách kiểm chứng thống kê khi điểm sát nút và công cụ giải thích "hộp đen" AI.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi đánh giá mô hình trên một bộ dữ liệu có độ lệch lớn (lớp nhiều nhất `clothes` có $1.892$ ảnh, gấp **$4{,}18$ lần** lớp ít nhất `trash` chỉ có $453$ ảnh), dùng mỗi chỉ số tổng thể **Accuracy** sẽ dễ gây ảo giác. Vì vậy, nhóm tính riêng cho từng lớp $c$ ba chỉ số: **Precision** (trong các ảnh máy *hô* là lớp $c$, có bao nhiêu % là đúng thật — tránh báo nhầm), **Recall** (trong toàn bộ ảnh *thực sự* là lớp $c$, máy nhặt được bao nhiêu % — tránh bỏ sót) và **$F_{1,c}$** (trung bình điều hòa cân bằng cả Precision và Recall). Từ 10 giá trị $F_{1,c}$, có hai cách gộp:
  $$\text{Macro-}F_1 = \frac{1}{10}\sum_{c=1}^{10} F_{1,c}, \qquad \text{Weighted-}F_1 = \sum_{c=1}^{10} \frac{n_c}{N} F_{1,c}$$
  *Dịch sang tiếng Việt từng ký hiệu:* Ở **Weighted-$F_1$**, mỗi lớp nhân với tỷ trọng số ảnh $\frac{n_c}{N}$ nên lớp lớn lấn át lớp nhỏ; ngược lại **Macro-$F_1$** chia đều tuyệt đối $\frac{1}{10}$ cho mọi lớp, coi sai sót ở lớp hiếm `trash` quan trọng ngang lớp phổ biến `clothes`. Do đó, nhóm chọn **Macro-$F_1$ trên tập Validation** làm tiêu chí xếp hạng chính để khóa mô hình.

  Tuy nhiên, nếu hai mô hình tốt nhất (`V4` và `V2b`) chỉ hơn kém nhau vài phần nghìn trên 1 lần chạy (`seed=42`), liệu mức hơn đó có chắc chắn lặp lại nếu đổi mẫu ảnh? Ta dùng **Paired Stratified Bootstrap 95% CI** [14]: trên cùng `1.221` ảnh Validation, máy bốc ngẫu nhiên *có hoàn lại* đúng số ảnh của từng lớp thành một tập giả lập mới rồi tính hiệu số $\text{Macro-}F_1(\text{V4}) - \text{Macro-}F_1(\text{V2b})$. Lặp lại quy trình bốc này nhiều lần để thu được dải phân phối $95\%$ (*Confidence Interval*). Nếu khoảng $95\%$ đó chứa số **$0$**, nghĩa là ở lần chạy khác có lúc `V4` hơn và có lúc `V2b` hơn — nhóm phải kết luận trung thực là chưa đủ chứng cứ khẳng định `V4` vượt trội hoàn toàn về mặt thống kê trên 1 seed.

  Cuối cùng, để mở "hộp đen" xem vì sao mô hình sửa được lỗi, nhóm dùng thuật toán **Grad-CAM** (*Gradient-weighted Class Activation Mapping*) [15] tại bản đồ đặc trưng cuối của `layer4` ($A \in \mathbb{R}^{2048 \times 13 \times 13}$):
  $$\alpha_k^c = \frac{1}{Z} \sum_{i=1}^{13} \sum_{j=1}^{13} \frac{\partial y^c}{\partial A_{i,j}^k}, \qquad L_{\text{Grad-CAM}}^c = \text{ReLU}\!\left(\sum_{k=1}^{2048} \alpha_k^c A^k\right)$$
  *Dịch sang tiếng Việt cực kỳ trực giác:* $\frac{\partial y^c}{\partial A_{i,j}^k}$ đo xem nếu tăng độ sáng ở ô $(i,j)$ của bản đồ kênh thứ $k$ thì điểm số dự đoán lớp $c$ tăng nhiều hay ít; $\alpha_k^c$ là điểm trung bình mức độ quan trọng của kênh thứ $k$ đối với lớp $c$. Nhân từng bản đồ $A^k$ với trọng số quan trọng $\alpha_k^c$, cộng cả $2.048$ kênh lại rồi qua $\text{ReLU}$ (chỉ giữ vùng góp phần ủng hộ nhãn $c$, bỏ vùng nhiễu âm), ta thu được bản đồ nhiệt $13\times13$ rồi phóng lên $400\times400$ phủ lên ảnh gốc: chỗ nào rực **đỏ** là chỗ đôi mắt `ResNet50` đang tập trung nhìn!
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bộ độ đo, kiểm định Bootstrap CI được tổng hợp trong `results/day2_comparison.csv` và `log.md`; thuật toán Grad-CAM được lập trình tại hàm `explain()` trong `scripts/visualize_gradcam.py` (dòng 36–51) chạy tại `model.layer4`.
  - **Nguồn học thuật (IEEE):** [14] (Bootstrap), [15] (Grad-CAM).
  - **Nguồn thực nghiệm nội bộ (Repo):** `scripts/visualize_gradcam.py` (dòng 36–51), `configs/day1.md`, `report/Chuong/1_Bai_toan_va_ly_thuyet.tex` (Mục 1.7).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Tiêu chí chọn chính:** **Macro $F_1$** $= \frac{1}{10}\sum F_{1,c}$ (công bằng cho lớp hiếm `trash`), kết hợp Accuracy & Precision/Recall theo lớp.
  - **Kiểm định Bootstrap ghép cặp 95% CI [14]:** Kiểm tra độ tin cậy chênh lệch hai mô hình trên cùng Validation (`1.221` ảnh); chứa `0` $\Rightarrow$ giữ diễn giải thận trọng.
  - **Grad-CAM tại `layer4` [15]:** Trọng số gradient $\alpha_k^c$ + $\text{ReLU}(\sum \alpha_k^c A^k)$ phóng từ $13\times13$ lên $400\times400$ để xác minh AI nhìn đúng vật thể chứ không học vẹt nền.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Chia làm 2 cột cân đối: Cột trái minh họa sự khác nhau giữa Accuracy và Macro $F_1$ cùng ý nghĩa Bootstrap CI; Cột phải minh họa quy trình Grad-CAM: `[layer4 (2048×13×13)] × [Gradient α_k^c] → [ReLU + Resize 400×400] → [Heatmap]`.
  - **Lời thuyết trình:**
    > "Khép lại phần cơ sở lý thuyết là cách nhóm đánh giá và giải thích mô hình. Vì dữ liệu lệch hơn 4 lần giữa lớp nhiều nhất và ít nhất, nhóm dùng Macro F1 làm thước đo chọn mô hình chính để bảo vệ lớp hiếm trash, kết hợp Bootstrap ghép cặp 95% khi hai mô hình sát điểm nhau. Ngoài các con số, nhóm áp dụng Grad-CAM ngay tại khối layer4 để tạo bản đồ nhiệt vùng chú ý, kiểm chứng mô hình cải tiến thực sự nhìn vào thân vật thể rác chứ không đoán mò theo nền ảnh."

---

## CHƯƠNG 3 — DỮ LIỆU ĐẦU VÀO & KIỂM TOÁN 0-LEAKAGE (SLIDE 9–11)

### Slide 9: Bộ Dữ Liệu Gốc *Garbage Dataset* (`12.259` Ảnh, 10 Lớp) & Thách Thức
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời trực tiếp **Yêu cầu 4: Dữ liệu đầu vào** (quy mô, phân bố 10 lớp và bản chất khó của dữ liệu).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Chất lượng của bất kỳ mô hình học máy có giám sát nào cũng phụ thuộc trước hết vào dữ liệu đầu vào (*garbage in, garbage out*). Trong đồ án này, nhóm sử dụng phiên bản ảnh gốc đã làm sạch mang tên **The Garbage Dataset (`gd_original`)** do Kunwar (2026) [1] tổng hợp và công bố kèm kho mã nguồn [2]. Tổng cộng có **`12.259` ảnh RGB** chia làm **10 lớp** rác thải sinh hoạt. Ở bước tiền thân trong nguồn gốc, dữ liệu đã trải qua lọc trùng tuyệt đối bằng hàm băm MD5, lọc ảnh gần trùng, lọc ảnh dính chữ bản quyền (TrustMark watermark) và loại ảnh hỏng/kênh trong suốt alpha [1].

  Tuy nhiên, khi kiểm kê từng lớp trên thực tế (`dataset_manifest.csv`), bộ dữ liệu đặt ra bốn thách thức rất rõ cho mạng nơ-ron tích chập:
  1. **Mất cân bằng lớp nghiêm trọng ($4{,}18\times$):** Lớp đông nhất là `clothes` có tới **`1.892` ảnh** (`15,43%`), tiếp theo là `glass` (`1.736` ảnh) và `plastic` (`1.597` ảnh); trong khi lớp ít nhất là `trash` chỉ có vỏn vẹn **`453` ảnh** (`3,70%`), tiếp đến `biological` (`699` ảnh) và `battery` (`756` ảnh). Nếu mô hình không được đánh giá cẩn thận bằng Macro $F_1$, nó có thể bỏ mặc lớp `trash`.
  2. **Nền ảnh phức tạp và độ nổi bật vật thể thấp:** Khác với các bộ ảnh chụp phòng thí nghiệm đặt vật thể gọn trên nền trắng sạch, nhiều ảnh chụp rác ngoài thực tế có nền cỏ, sàn gạch, bàn gỗ hoặc vật dụng khác gây nhiễu.
  3. **Chênh lệch ánh sáng và mẫu ngoại lệ:** Nhiều ảnh bị phơi sáng gắt tạo vệt lóa bóng trên bề mặt, hoặc chụp quá cận cảnh bị cắt mất miệng chai/mép hộp.
  4. **Chồng lấn đặc trưng giữa các vật liệu:** Đây là nguyên nhân gây nhầm lẫn lớn nhất — chai thủy tinh (`glass`) và chai nhựa trong (`plastic`) đều xuyên sáng; hộp bìa mỏng (`cardboard`) chụp gần rất giống giấy (`paper`); còn đáy/nắp chai thủy tinh phản quang lại trông giống lon kim loại (`metal`).
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Số lượng chính xác từng lớp trong `results/dataset_analysis/dataset_manifest.csv` trên tổng `12.259` ảnh (`Train / Val / Test`): `battery` (`756 = 604/75/77`), `biological` (`699 = 559/69/71`), `cardboard` (`1.411 = 1.128/141/142`), `clothes` (`1.892 = 1.513/189/190`), `glass` (`1.736 = 1.388/173/175`), `metal` (`930 = 744/93/93`), `paper` (`1.336 = 1.068/133/135`), `plastic` (`1.597 = 1.277/159/161`), `shoes` (`1.449 = 1.159/144/146`), `trash` (`453 = 362/45/46`).
  - **Nguồn học thuật (IEEE):** [1], [2].
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/dataset_analysis/dataset_manifest.csv`, `results/dataset_analysis/class_distribution.png`, `report/Chuong/2_Du_lieu_dau_vao.tex` (Bảng `tab:dataset_distribution`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Quy mô:** `12.259` ảnh RGB thuộc `10` lớp từ *The Garbage Dataset* (`gd_original`) [1].
  - **Mất cân bằng `4,18×`:** Nhiều nhất `clothes` (`1.892`, `15,43%`) vs ít nhất `trash` (`453`, `3,70%`).
  - **Thách thức thị giác:** Nền phức tạp ngoài đời thực · chênh lệch phơi sáng gắt · giống nhau giữa `glass–plastic`, `cardboard–paper`, `glass–metal`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt biểu đồ thật `results/dataset_analysis/class_distribution.png` chiếm 60% bên phải slide; bên trái tóm tắt quy mô `12.259` ảnh và 4 thách thức lớn dạng thẻ gọn.
  - **Lời thuyết trình:**
    > "Sang Chương 3 về dữ liệu đầu vào, nhóm sử dụng bộ Garbage Dataset phiên bản gốc gồm 12.259 ảnh thuộc 10 lớp từ nghiên cứu của Kunwar năm 2026. Nhìn trên biểu đồ phân bố thực tế của nhóm, dữ liệu lệch khá mạnh tới 4,18 lần giữa lớp clothes với 1.892 ảnh và lớp trash chỉ có 453 ảnh. Bên cạnh độ lệch lớp, ảnh thực tế còn có nền phức tạp, phơi sáng gắt và sự tương đồng rất cao giữa nhựa trong, thủy tinh, kim loại cũng như giữa giấy với bìa."

---

### Slide 10: Kiểm Toán Độc Lập MD5 + pHash 64-bit (`0` Rò Rỉ) & Tập Chia Khóa 80/10/10
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Chứng minh dữ liệu đã qua kiểm toán kỹ thuật chặt chẽ (**Yêu cầu 4**), bảo đảm điểm số Validation và Test hoàn toàn trung thực.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Một lỗi kinh điển khi làm đề tài thị giác máy tính là **rò rỉ dữ liệu (*Data Leakage*)**: nếu hai bức ảnh chụp cùng một vật thể (hoặc giống hệt nhau chỉ đổi tên tệp) bị chia đôi — một tấm vào tập học (`Train`) và tấm kia vào tập thi (`Test`) — thì mô hình đạt điểm cao chỉ nhờ nhớ mặt ảnh cũ chứ không phải biết phân loại rác mới. Vì vậy, nhóm không tin tưởng mặc định mà tự viết công cụ kiểm toán độc lập trước khi chạy bất kỳ mô hình nào.

  Quy trình kiểm toán dùng hai lớp bảo vệ giống như hai vòng soi chiếu:
  - **Vòng 1 — Kiểm tra trùng lặp tuyệt đối (SHA-256 / MD5):** Máy tạo một "dấu vân tay số" (*hash*) cho từng tệp ảnh. Kết quả quét toàn bộ **`12.259` ảnh** thu được đủ **`12.259` mã SHA-256 khác nhau** — tức không có bất kỳ hai tệp ảnh nào giống hệt nhau từng byte.
  - **Vòng 2 — Kiểm tra ảnh gần giống nhau (*pHash 64-bit*):** Hai ảnh cùng một cái chai chụp lệch nhau 1 độ hoặc nén JPEG lại sẽ khác mã SHA-256, nên ta dùng **Perceptual Hash (pHash) 64-bit** rút gọn cấu trúc thị giác ảnh thành chuỗi 64 bit (`0/1`), rồi đo **khoảng cách Hamming** (số bit khác nhau). Nếu hai ảnh ở hai tập khác nhau (ví dụ `Train` và `Test`) lệch nhau dưới 5 bit, máy sẽ đánh dấu nghi ngờ. Khi quét toàn bộ **`25.592.670` cặp ảnh** xuyên ranh giới giữa ba tập, thuật toán chỉ phát hiện đúng **3 cặp ứng viên** đều lệch 4 bit (`Train↔Val` có 2 cặp là hai viên pin khác nhãn tem và một hộp giấy dừa với chai thủy tinh; `Val↔Test` có 1 cặp là hai lon kim loại khác hãng, và **`Train↔Test` có `0` cặp**). Nhóm mở ảnh thật xem tận mắt và xác nhận 100% là vật thể khác nhau (cảnh báo nhầm), chốt **0 rò rỉ dữ liệu**.

  Sau khi sạch hoàn toàn, nhóm khóa cứng tỷ lệ chia **80% Train / 10% Validation / 10% Test** bằng **`seed=42`** (giá trị hạt giống ngẫu nhiên cố định để mọi lần chạy lại đều chia y hệt nhau): **`9.802` ảnh Train**, **`1.221` ảnh Validation**, **`1.236` ảnh Test**. Riêng bản Baseline `V0` áp dụng cắt trần mỗi lớp tối đa `1.000` ảnh (`CAP=1000`) giống mã nguồn tác giả [2] nên còn **`8.269` ảnh Train**; còn toàn bộ `V1a–V4` giữ đủ `9.802` ảnh Train. Toàn bộ danh sách ảnh chia tập được băm SHA-256 trong `src/day1.py` để đảm bảo không ai vô tình xê dịch dù chỉ 1 bức ảnh!
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Nhật ký xem trực tiếp từng cặp nghi ngờ (có ảnh chụp cặp `battery_405` vs `battery_345`, `cardboard_1333` vs `glass_499`, `metal_158` vs `metal_435`) được ghi rõ tại `results/data_audit/review.md`.
  - **Nguồn học thuật (IEEE):** [1], [2], [3] (nguyên tắc tách Train/Val/Test chống rò rỉ).
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/data_audit/review.md`, `results/data_audit/leakage_phash_report.json`, `results/data_audit/manual_review.json`, `src/day1.py`, `configs/day1.md`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Kiểm toán 2 lớp trước khi huấn luyện:**
    - `SHA-256`: `12.259` ảnh = `12.259` mã duy nhất (`0` trùng tuyệt đối).
    - `pHash 64-bit` (`Hamming < 5`): Quét **`25.592.670` cặp** $\to$ `3` cặp nghi ngờ (`Train↔Test`: `0` cặp) $\to$ xem tay xác nhận **`0` rò rỉ**.
  - **Bộ chia khóa 80/10/10 (`seed=42`):**
    - **Train:** `9.802` ảnh (`V0` dùng `CAP=1000` $\to$ `8.269`; `V1a–V4` dùng đủ `9.802`).
    - **Validation:** `1.221` ảnh · **Test (niêm phong):** `1.236` ảnh.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ phễu lọc 4 tầng từ trái sang phải: `12.259 ảnh gốc` → `SHA-256 (0 trùng)` → `pHash 25,59M cặp (3 cảnh báo giả)` → `Khóa 80/10/10 (9.802 / 1.221 / 1.236)`.
  - **Lời thuyết trình:**
    > "Để bảo đảm kết quả đánh giá không bị ảo do rò rỉ dữ liệu, nhóm đã tự kiểm toán hai lớp toàn bộ 12.259 ảnh. Kết quả băm SHA-256 cho thấy không có tệp trùng lặp tuyệt đối; tiếp tục quét hơn 25,5 triệu cặp xuyên tập bằng pHash 64-bit chỉ ghi nhận 3 cặp nghi ngờ 4 bit và đều là vật thể khác nhau khi kiểm tra trực tiếp bằng mắt. Từ tập sạch đó, nhóm khóa cố định tỷ lệ 80/10/10 với seed 42 gồm 9.802 ảnh Train, 1.221 Validation và 1.236 Test, kèm kiểm tra SHA-256 tự động trước mỗi lần chạy."

---

### Slide 11: Tiền Xử Lý $400 \times 400$ Theo Mã Nguồn Tác Giả & Quy Chuẩn OOD
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Làm rõ ảnh đầu vào đi qua những phép biến đổi gì trước khi vào ResNet50 và thống nhất giữa lúc học với lúc chạy Web Demo (**Yêu cầu 4**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi đưa một bức ảnh có kích thước bất kỳ (như `512×384` hoặc ảnh chụp điện thoại `4000×3000`) vào mạng ResNet50, ta bắt buộc phải đưa về một kích thước đồng nhất để máy xếp thành từng batch. Một chi tiết rất quan trọng mà nhóm đã rà soát kỹ: dù văn bản bài báo Kunwar (2026) [1] nhắc tới 3 bản `Original`, `Standardized_256` và `Standardized_384`, nhưng **mã nguồn thực nghiệm thực tế của tác giả** [2] lại đọc ảnh từ thư mục `Original` rồi thay đổi kích thước thẳng về **`400×400`** bằng nội suy song tuyến (`BILINEAR`). Để đảm bảo bản Baseline `V0` phản ánh đúng hệ thống mà tác giả đã chạy và để toàn bộ chuỗi cải tiến so sánh trên cùng mặt bằng độ phân giải, nhóm chuẩn hóa thống nhất tất cả ảnh ở `Train`, `Val`, `Test` và cả ứng dụng web `EcoSort AI` về **`400×400` RGB**, kèm trừ trung bình và chia độ lệch chuẩn theo chuẩn ImageNet ($\mu = [0{,}485;\, 0{,}456;\, 0{,}406]$, $\sigma = [0{,}229;\, 0{,}224;\, 0{,}225]$) [9] để phù hợp với trọng số `IMAGENET1K_V1` [13].

  Điểm khác nhau duy nhất nằm ở **nhánh Train**: khi luyện mô hình, ảnh đi qua các phép **Tăng cường dữ liệu (Data Augmentation)** tạo biến thể ngẫu nhiên trên từng epoch: mọi bản `V0–V4` đều dùng lật gương ngang (`RandomHorizontalFlip`) và biến đổi affine (`RandomAffine`, xoay tối đa $\pm 72^\circ$, thu phóng tỷ lệ `0,8–1,2`) mô phỏng gần đúng phép biến đổi Keras của tác giả [2]; riêng `V3` và `V4` bật thêm **`ColorJitter(brightness=0.1, contrast=0.1)`** giúp mô hình tập làm quen với việc ảnh ngoài đời sáng hơn hoặc tối hơn $10\%$. Ngoài ra, cho mục tiêu đánh giá ảnh thực địa tại Việt Nam (**OOD — Out-of-Distribution**), nhóm đã lập trình sẵn quy trình kiểm trùng SHA-256 và khóa `manifest.csv` [repo] để sẵn sàng tiếp nhận 30–50 ảnh tự chụp độc lập.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Pipeline biến đổi ảnh được định nghĩa tại hàm `transform()` trong `src/train_resnet50_baseline.py` (dòng 56–63), mở rộng thêm `ColorJitter` trong `src/train_resnet50_v3.py`, và đồng nhất tại `backend/app/services/classifier.py` (chuẩn `Resize((400, 400), BILINEAR)`).
  - Bộ công cụ OOD nằm ở `scripts/prepare_ood.py` & `docs/OOD_BENCHMARK_GUIDE.md` *(trạng thái thực tế: chưa có ảnh OOD thu thập)*.
  - **Nguồn học thuật (IEEE):** [1], [2], [9], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_baseline.py` (dòng 26–63), `src/train_resnet50_v3.py`, `backend/app/services/classifier.py`, `scripts/prepare_ood.py`, `docs/OOD_BENCHMARK_GUIDE.md`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Chuẩn hóa chung (`Train / Val / Test / Web`):** `RGB → Resize(400×400, BILINEAR) → Chuẩn hóa ImageNet` (theo đúng mã nguồn tác giả [2]).
  - **Tăng cường dữ liệu (chỉ bật ở `Train`):**
    - *Hình học (`V0–V4`):* `RandomHorizontalFlip` + `RandomAffine (±72°, zoom 0,8–1,2)`.
    - *Quang học (`V3, V4`):* `ColorJitter` độ sáng & tương phản `±10%`.
  - **Chuẩn bị OOD Việt Nam (`T10`):** Đã hoàn thiện script `prepare_ood.py` (kiểm trùng SHA-256, khóa `manifest.csv`); hiện chờ chụp 30–50 ảnh thực tế.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ 2 luồng rẽ nhánh song song từ `Ảnh gốc`: luồng trên (`Train`) đi qua hộp `[400×400] → [Flip + Affine] → [+ColorJitter (V3/V4)] → [Norm ImageNet]`; luồng dưới (`Val / Test / EcoSort Web`) đi thẳng `[400×400] → [Norm ImageNet]`.
  - **Lời thuyết trình:**
    > "Ở khâu tiền xử lý, tất cả các tập Train, Validation, Test cũng như dịch vụ suy luận trên web EcoSort AI đều dùng chung quy chuẩn Resize về 400×400 nội suy bilinear và chuẩn hóa kênh màu theo ImageNet. Nhóm giữ kích thước 400×400 này theo đúng mã nguồn thực nghiệm thực tế của tác giả trên tập ảnh gốc. Trên tập Train, nhóm áp dụng lật ngang, xoay phóng hình học và bật thêm ColorJitter ±10% độ sáng, tương phản cho V3 và V4; còn công cụ chuẩn bị tập ảnh thực tế Việt Nam OOD cũng đã sẵn sàng chờ dữ liệu chụp."

---

## CHƯƠNG 4 — GIẢ LẬP BASELINE V0 & CHẨN ĐOÁN LỖI (SLIDE 12–14)

### Slide 12: Đối Chiếu Bài Báo vs Mã Nguồn (`eddeaaaa`) & Thiết Lập Baseline Giả Lập `V0`
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Giải thích minh bạch quyết định phương pháp luận quan trọng nhất của đồ án (**Yêu cầu 7: Cơ sở thiết lập Baseline đối chứng**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi đọc song song văn bản bài báo khoa học của Kunwar (2026) [1] với kho mã nguồn thực nghiệm công khai của chính tác giả trên GitHub (`commit eddeaaaa`) [2], nhóm phát hiện **ba điểm mâu thuẫn/lệch nhau trực tiếp**:
  1. **Kích thước ảnh đầu vào:** Văn bản bài báo mô tả 3 tập dữ liệu là `Original` (nhiều cỡ, phổ biến `512×384`), `Standardized_256` (`256×256` có đệm viền) và `Standardized_384` (`384×384` có đệm viền) — tuyệt nhiên không nhắc số `400×400` [1]. Ngược lại, trong notebook mã nguồn của tác giả [2], mã lệnh lại đọc thư mục `Original` rồi ép thẳng ảnh về **`400×400`** không đệm viền.
  2. **Có hay không tăng cường dữ liệu ở Baseline:** Mục 5.2 của bài báo viết dùng chiến lược *"undersampling without augmentation"* (cắt giảm bớt lớp nhiều và không tăng cường ảnh) [1]. Nhưng trong mã nguồn thực tế [2], tác giả có bật biến đổi hình học trên tập huấn luyện bằng Keras `ImageDataGenerator` (lật ngang, xoay, thu phóng).
  3. **Khác biệt framework, phần cứng, chia tập & định nghĩa F1:** Tác giả chạy bằng Keras/TensorFlow trên Kaggle hai card Tesla T4 và không tách rõ cột `F1` trong Bảng 2 là Macro $F_1$ hay Weighted $F_1$, đồng thời không công bố danh sách từng tệp ảnh trong mỗi tập Train/Val/Test [1].

  Từ phát hiện này, nếu ta cứ lấy kết quả của nhóm rồi so ngang với các con số trong Bảng 2 bài báo, phép so sánh đó sẽ **không công bằng về mặt khoa học** (khác ảnh `400×400` vs `256/384`, khác split, khác framework). Vì vậy, nhóm chọn hướng làm nghiêm ngặt hơn: **lấy đúng mã nguồn thực nghiệm của tác giả (`eddeaaaa`) [2] trên bộ ảnh gốc (`gd_original`) chuyển thể sang PyTorch [13] tạo thành phiên bản `V0` (*Baseline giả lập*)**, khóa chung 1 bộ chia 0 rò rỉ và 1 máy RTX 3050 Laptop. Toàn bộ chuỗi cải tiến `V1a–V4` sau đó được đối chứng trực tiếp với chính `V0` trên cùng điều kiện tuyệt đối!
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Tham chiếu commit gốc lưu tại `references/paper_commit.txt` (`eddeaaaa595bf080ef3e3bf64d8ac7e4794237e5`), mã nguồn chuyển thể là `src/train_resnet50_baseline.py` với `SIZE = 400`, `CAP = 1000` (`8.269` ảnh trong `train_subset.json`), đóng băng toàn bộ `conv1–layer4`, giữ BN `eval()`, thêm `MLP(2048→128→Dropout 0,2→10)`.
  - **Nguồn học thuật (IEEE):** [1], [2], [6], [9], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `references/paper_commit.txt`, `src/inspect_paper.py`, `src/train_resnet50_baseline.py`, `report/Chuong/3_Phuong_phap_va_mo_hinh.tex` (Bảng `tab:paper_code_v0_diff`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **3 sai khác kiểm chứng giữa Bài báo [1] và Mã nguồn tác giả [2]:**
    - *Kích thước ảnh:* Bài báo ghi `Original/256/384` $\neq$ Code resize `Original` về **`400×400`**.
    - *Augmentation:* Bài báo ghi *"without augmentation"* $\neq$ Code có **flip & affine Keras**.
    - *Hạ tầng & đo lường:* Khác Keras/Kaggle T4$\times$2, khác split, Bảng 2 không rõ Macro/Weighted F1.
  - **Quyết định khoa học:** Thiết lập **`V0`** là **Baseline giả lập đúng code & dataset gốc tác giả (`400×400`, `CAP=1000`)** trên PyTorch làm trục đối chứng chuẩn cho `V1a–V4`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt một bảng 3 cột rõ nét ở giữa slide: `Văn bản bài báo [1]` | `Mã nguồn tác giả (eddeaaaa) [2]` | `Baseline giả lập V0 (PyTorch)` gồm 5 dòng (`Kích thước ảnh`, `Augmentation`, `Tập Train`, `Kiến trúc & BN`, `Môi trường & Split`).
  - **Lời thuyết trình:**
    > "Ở Chương 4, khi rà soát song song văn bản bài báo với mã nguồn công khai của tác giả ở commit eddeaaaa, nhóm phát hiện ba sai khác đáng chú ý: thứ nhất bài báo mô tả 256 và 384 nhưng code thực tế lại ép ảnh gốc về 400×400; thứ hai bài báo ghi không augmentation nhưng code vẫn dùng biến đổi hình học Keras; và thứ ba là khác biệt về framework, phần cứng, tập chia cũng như chưa rõ cách tính F1 ở Bảng 2. Vì vậy, thay vì so sánh khập khiễng với bảng số bài báo, nhóm giả lập nghiêm ngặt mô hình Baseline V0 theo đúng code và dữ liệu gốc của tác giả làm mốc đối chứng công bằng cho mọi cải tiến."

---

### Slide 13: Chẩn Đoán Định Lượng `71` Lỗi Validation của Baseline `V0`
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Cho giảng viên thấy mọi cải tiến sau này không phải "đoán mò thử bừa", mà đều bắt nguồn từ việc mổ xẻ sai số của `V0` trên tập Validation (**Yêu cầu 2: Phương pháp**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Sau khi huấn luyện xong Baseline `V0` (dừng tốt nhất ở **epoch 15**), nhóm mang mô hình đi chấm trên **`1.221` ảnh Validation** (`V0` đạt **`94,19%` Accuracy** tức đúng `1.150` ảnh và **`93,73%` Macro $F_1$**). Thay vì hài lòng với con số 94%, nhóm xuất toàn bộ **`71` bức ảnh đoán sai** ra xem từng tấm và lập **Ma trận nhầm lẫn** (*Confusion Matrix* — bảng ô vuông trong đó hàng là nhãn thật, cột là nhãn máy đoán; những ô nằm trên đường chéo là đoán đúng, mọi ô nằm ngoài đường chéo đều là lỗi).

  Phân tích kỹ 71 ca sai đã chỉ ra hai "căn bệnh" cốt lõi của `V0`:
  - **Bệnh thứ nhất — `49,30%` lỗi (`35/71` ca) kẹt ở đúng 3 cặp vật liệu:** Khi tổng hợp hai chiều, ba cặp `glass ↔ plastic` (**15 lỗi**: 8 thủy tinh thành nhựa, 7 nhựa thành thủy tinh), `cardboard ↔ paper` (**11 lỗi**: 7 bìa thành giấy, 4 giấy thành bìa) và `glass ↔ metal` (**9 lỗi**: 8 thủy tinh thành kim loại, 1 kim loại thành thủy tinh) chiếm gần một nửa tổng sai sót! Lý do rất dễ hiểu: ở `V0` toàn bộ phần mắt ResNet50 (`conv1–layer4`) bị **đóng băng từ ImageNet**, không được học thêm về độ trong suốt của nhựa/thủy tinh hay thớ giấy ép của bìa các-tông.
  - **Bệnh thứ hai — Nghẽn ở lớp hiếm `trash` và báo nhầm ở `metal`:** Lớp ít ảnh nhất là `trash` chỉ đạt **$85,11\%$ $F_1$** (chỉ có 45 ảnh Validation, hay bị nhầm với bao bì nhựa), còn lớp `metal` chỉ đạt **`88,66%` Precision** vì có tới **11 ca báo nhầm** (*dương tính giả*), trong đó 8 ảnh thực ra là chai lọ thủy tinh phản chiếu ánh sáng lấp lánh như kim loại!
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Chi tiết 71 ảnh sai, báo cáo 10 lớp và 6 ảnh ví dụ điển hình (`plastic_804` hộp sữa chua bị đoán thành bìa `98,70%`, `glass_1484` đáy chai thủy tinh bị đoán thành kim loại `85,55%`, v.v.) nằm ở `results/resnet50_baseline/val_analysis.md`.
  - **Nguồn học thuật (IEEE):** [6], [9].
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/resnet50_baseline/val_analysis.md`, `results/resnet50_baseline/val_confusion_matrix.png`, `results/resnet50_baseline/val_mistakes.csv`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Tổng quan `V0` (epoch 15, `1.221` ảnh Val):** `94,19%` Acc · `93,73%` Macro $F_1$ · **`71` lỗi**.
  - **3 cặp nhầm vật liệu chiếm `35/71` lỗi (`49,30%`):** `glass↔plastic` (`15`), `cardboard↔paper` (`11`), `glass↔metal` (`9`).
  - **2 điểm nghẽn lớp:** `trash` $F_1$ thấp nhất (`85,11%`), `metal` dính `11` dương tính giả (`Precision 88,66%`, `8` từ thủy tinh phản sáng).
  - **Nguyên nhân gốc:** Backbone đóng băng trên ImageNet chưa tách tinh tế chất liệu gần nhau.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Chèn hình thật **`results/resnet50_baseline/val_confusion_matrix.png`** ở bên phải; bên trái khoanh 3 thẻ số liệu lớn nổi bật (`35/71 = 49,3%`, `F1 trash 85,11%`, `11 FP metal`).
  - **Lời thuyết trình:**
    > "Sau khi có Baseline V0, nhóm tiến hành mổ xẻ toàn bộ 71 lỗi của V0 trên 1.221 ảnh Validation thay vì tinh chỉnh cảm tính. Trên ma trận nhầm lẫn, gần một nửa tổng số lỗi, tức 35 trên 71 ảnh, rơi vào đúng ba cặp vật liệu tương đồng là thủy tinh–nhựa, bìa–giấy và thủy tinh–kim loại. Bên cạnh đó, lớp thiểu số trash có F1 thấp nhất 85,11% và kim loại bị 11 ca dự đoán nhầm từ thủy tinh phản sáng. Điều này cho thấy giữ đóng băng hoàn toàn backbone từ ImageNet là chưa đủ."

---

### Slide 14: Thí Nghiệm Thăm Dò Độ Nhạy Ánh Sáng Trên `159` Ảnh `plastic`
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trình bày thí nghiệm kiểm tra độ bền của `V0` trước ánh sáng và bối cảnh viền, giải thích nguồn gốc trực tiếp của cải tiến quang học (`ColorJitter`) (**Yêu cầu 2**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi xem 71 bức ảnh sai của `V0` bằng mắt, nhóm thấy nhiều chai nhựa và thủy tinh bị nhầm khi chụp dưới đèn quá chói hoặc nền viền có sự tương phản lạ. Để kiểm chứng giả thuyết này một cách định lượng thay vì suy đoán, nhóm thực hiện một **phép thử độ nhạy ngay trong bộ nhớ**: lấy toàn bộ **`159` bức ảnh lớp `plastic`** trên tập Validation (sau khi đã resize `400×400`), tạo 4 phiên bản biến đổi nhẹ mà **không hề thay đổi vật thể bên trong**:
  - Nhân độ sáng toàn ảnh lên `0,8` (tối đi 20%) hoặc `1,2` (sáng gắt hơn 20%).
  - Hoặc giữ nguyên phần tâm vật thể `320×320`, chỉ nhân độ sáng phần **viền `40` pixel** ngoài rìa lên `0,8` hoặc `1,2`.

  Kết quả thu được rất đáng suy ngẫm: ở ảnh gốc `V0` đoán đúng `143/159` ảnh (`89,94%` Recall). Khi giảm sáng `×0,8`, kết quả gần giữ nguyên (`144` ảnh). Nhưng khi **tăng sáng toàn ảnh `×1,2`**, số ảnh đúng tụt mất **5 ảnh** xuống còn `138` (`86,79%`, có 12 ảnh bị đổi nhãn và 8 ảnh từ đúng chuyển thành sai!). Tương tự, chỉ cần chỉnh sáng phần **viền `40` pixel** ở mức `×0,8` hoặc `×1,2`, mô hình đều tụt mất **6 ảnh đúng** xuống còn `137` (`86,16%`). Tuy nhóm ghi nhận trung thực rằng viền 40 px đôi khi cắt qua một góc vật thể lớn và tạo biên nhân tạo nên chưa đủ kết luận mô hình chỉ học vẹt nền, nhưng kết quả chắc chắn chứng minh **`V0` còn yếu trước biến thiên phơi sáng** — tạo động lực trực tiếp để thêm kỹ thuật `ColorJitter` cho `V3` và `V4`.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Số liệu từng phép thử nằm nguyên vẹn tại `results/resnet50_baseline/val_analysis.md` (mục *Kiểm tra riêng độ nhạy với độ sáng trên 159 ảnh plastic*) và `results/resnet50_baseline/val_plastic_probe.csv`.
  - **Nguồn học thuật (IEEE):** [1] (chênh lệch phơi sáng dữ liệu GD), [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/resnet50_baseline/val_analysis.md` (dòng 43–56), `results/resnet50_baseline/val_plastic_probe.json`, `scripts/probe_plastic_validation.py`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Thiết kế phép thử (`159` ảnh `plastic` Val, `400×400`):** Biến đổi nhẹ độ sáng toàn ảnh & riêng viền `40 px` ở mức `×0,8` và `×1,2`.
  - **Kết quả định lượng:**
    - Ảnh gốc: `143/159` (`89,94%`) · Toàn ảnh `×0,8`: `144` (`90,57%`).
    - Toàn ảnh `×1,2`: **`138` (`86,79%`, mất `5` ảnh, `12` ảnh đổi nhãn)**.
    - Viền `40 px` (`×0,8` & `×1,2`): đều còn **`137` (`86,16%`, mất `6` ảnh mỗi mức)**.
  - **Kết luận thẳng thắn:** `V0` nhạy cảm với phơi sáng mạnh $\Rightarrow$ động lực trực tiếp thử nghiệm `ColorJitter ±10%` ở `V3` và `V4`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt bảng 5 dòng số liệu gọn ở bên trái; bên phải vẽ khung giải thích minh họa `400×400` với dải viền `40 px` bao quanh lõi `320×320` và hộp kết luận mũi tên dẫn sang `ColorJitter (V3/V4)`.
  - **Lời thuyết trình:**
    > "Không dừng ở đếm lỗi, nhóm thực hiện thêm thí nghiệm thăm dò độ nhạy ánh sáng trên đủ 159 ảnh plastic của Validation. Khi chỉ tăng độ sáng toàn ảnh lên 1,2 lần hoặc thay đổi độ sáng vùng viền 40 pixel, mô hình V0 đều mất từ 5 đến 6 dự đoán đúng. Dù chưa đủ cơ sở tách riêng hoàn toàn yếu tố nền do viền 40 pixel có thể chạm vào vật thể, phép thử này chứng minh mô hình nền còn nhạy với biến thiên ánh sáng và trực tiếp gợi ý đưa ColorJitter vào V3 và V4."

---

## CHƯƠNG 5 — THIẾT KẾ CHUỖI CẢI TIẾN CÓ KIỂM SOÁT (`V1a–V4`) (SLIDE 15–16)

### Slide 15: Lộ Trình Cô Lập Biến Số & Ánh Xạ Điểm Nghẽn (`V1a → V4`)
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời **Yêu cầu 2: Phương pháp** — chứng minh tư duy khoa học thực nghiệm (*Controlled Ablation*).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Trong nghiên cứu khoa học, sai lầm hay gặp nhất của người mới làm Deep Learning là "sửa 4–5 thứ cùng lúc" rồi thấy điểm tăng thì không biết kỹ thuật nào thực sự có ích, kỹ thuật nào vô tác dụng hoặc thậm chí gây hại. Vì vậy, nhóm áp dụng phương pháp **Thực nghiệm cô lập biến số (*Controlled Ablation Study*)**: giữ nguyên tuyệt đối một tập chia, một kích thước ảnh `400×400`, một `seed=42`, một batch hiệu dụng `32` và chỉ thay đổi **đúng một yếu tố giả thuyết ở mỗi bước**:

  1. **Nhóm 1 — Kiểm chứng Dữ liệu đầy đủ (`V1a`) & Trọng số lớp (`V1`):** `V0` bị cắt trần `1.000` ảnh/lớp còn `8.269` ảnh Train. Ở `V1a`, nhóm giữ nguyên backbone đóng băng nhưng mở lại toàn bộ **`9.802` ảnh Train** xem có cải thiện tổng quát hóa không. Ở `V1`, nhóm thử thêm **Weighted Cross-Entropy** ($w_c = \frac{N}{10 n_c}$) trên đúng tập `9.802` ảnh để xem phạt nặng có cứu lớp hiếm `trash` hay không.
  2. **Nhóm 2 — Kiểm chứng Tinh chỉnh hai giai đoạn + Frozen BN (`V2a`, `V2b`):** Để giải quyết `35/71` lỗi nhầm giữa 3 cặp vật liệu giống nhau, nhóm áp dụng lý thuyết ở Chương 2 [9], [10]: giữ nguyên `9.802` ảnh và Cross-Entropy chuẩn (chọn nhánh tốt hơn từ Nhóm 1 là `V1a`), chỉ đổi việc mở khóa tầng sâu sau 5 epoch warm-up: `V2a` mở riêng **`layer4`**; `V2b` mở sâu hơn gồm cả **`layer3 + layer4`**, kết hợp giữ thống kê BatchNorm ở `eval()`.
  3. **Nhóm 3 — Kiểm chứng Quang học cô lập (`V3`) & Kết hợp cuối (`V4`):** Ở `V3`, nhóm quay về nền `V1a` (đóng băng backbone) và chỉ thêm **`ColorJitter ±10%`** để đo riêng xem chỉnh sáng đơn lẻ có tác dụng gì không. Cuối cùng ở **`V4`**, nhóm ghép bộ kỹ thuật tinh chỉnh sâu tốt nhất (`V2b`: `layer3+layer4`, Frozen BN) với `ColorJitter ±10%` (`V3`).
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Thiết kế từng phiên bản tương ứng lần lượt với các tệp: `src/train_resnet50_baseline.py` (`V0`), `src/train_resnet50_v1.py` (`V1`, `V1a` với `--unweighted`), `src/train_resnet50_v2.py` (`V2a`, `V2b`), `src/train_resnet50_v3.py` (`V3`), `src/train_resnet50_v4.py` (`V4`).
  - **Nguồn học thuật (IEEE):** [6], [9], [10], [11], [12], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `configs/day1.md`, `configs/day2.md`, `src/train_resnet50_v1.py`, `src/train_resnet50_v2.py`, `src/train_resnet50_v3.py`, `src/train_resnet50_v4.py`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Nguyên tắc *Controlled Ablation*:** Cố định `400×400`, `seed=42`, batch hiệu dụng `32`; mỗi bước đổi đúng 1 giả thuyết:
    1. `V0 → V1a`: Gỡ trần `CAP=1000` (`8.269 → 9.802` ảnh).
    2. `V1a → V1`: Thử **Weighted CE** phạt nặng lớp thiểu số.
    3. `V1a → V2a / V2b`: Tinh chỉnh 2 pha mở `layer4` / `layer3+layer4` + **Frozen BN**.
    4. `V1a → V3`: Thử riêng **`ColorJitter ±10%`** trên backbone đóng băng.
    5. `V2b + V3 → V4`: Hợp nhất tinh chỉnh sâu `layer3+layer4` + `ColorJitter ±10%`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ sơ đồ nhánh cây phả hệ từ trái sang phải: `[V0]` → `[V1a]` rẽ ra 3 nhánh (`[V1: +WCE]`, `[V2a/V2b: +Fine-tuning]`, `[V3: +ColorJitter]`), rồi hai nhánh `[V2b]` và `[V3]` hội tụ thành **`[V4]`**.
  - **Lời thuyết trình:**
    > "Bước sang Chương 5, nhóm thiết kế chuỗi cải tiến theo phương pháp cô lập từng biến số để chứng minh rõ nhân quả. Từ Baseline V0, V1a mở lại đủ 9.802 ảnh Train và V1 thử nghiệm thêm trọng số lớp. Trên nền tốt hơn là V1a, nhánh V2a và V2b kiểm chứng tinh chỉnh hai giai đoạn mở khóa layer4 và layer3 cộng layer4 với Frozen BatchNorm, nhánh V3 tách riêng tác động của ColorJitter, và phiên bản V4 là sự kết hợp của hai hướng cải tiến đó."

---

### Slide 16: Ma Trận 7 Phiên Bản, Khóa Ngày 3 & Nguyên Mẫu `SE-ResNet50`
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trình bày bảng cấu hình tổng thể của cả 7 mô hình đối chứng (**Yêu cầu 2 & 3**), đồng thời nhấn mạnh kỷ luật niêm phong quy trình đánh giá trước khi đụng tới tập Test.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Bảng ma trận trên slide này đóng vai trò như "bản thiết kế kỹ thuật" tóm gọn toàn bộ 7 thí nghiệm đã chạy. Tất cả đều xuất phát từ cùng một nền tảng `ResNet50` (`23,77M` tham số) tiền huấn luyện ImageNet [6], [9], tối đa `20` epoch, bộ tối ưu `Adam` [12], AMP `fp16` [11], và dừng sớm `patience=3`. Hai cột khác biệt cốt lõi giữa các hàng là *số tầng được phép học* và *loại hàm mất mát / tăng cường dữ liệu*.

  Trước khi mở khóa tập Test (`1.236` ảnh), nhóm thiết lập một tệp khóa kỷ luật gọi là `configs/day3.lock.json` với ba cam kết bất di bất dịch:
  - **Chỉ chọn đúng 1 mô hình thắng cuộc trên tập Validation**, khóa chặt rồi mới chấm điểm trên Test — tuyệt đối không được phép "nhìn trộm kết quả Test rồi đổi ý".
  - **Suy luận đơn ảnh tiêu chuẩn**, không dùng TTA (*Test-Time Augmentation* — xoay lật ảnh nhiều lần lúc thi để lấy trung bình điểm) và tạm bỏ qua huấn luyện đa seed (`T15`, `T16`) để khớp tiến độ 3 ngày.
  - Ngoài 7 mô hình trục chính, nhóm có lập trình thêm một nhánh kiến trúc mở rộng mang tên **`SE-ResNet50`** (tích hợp khối chú ý kênh *Squeeze-and-Excitation* của Hu và cộng sự [16] giúp mạng tự chấm điểm xem kênh màu hay kết cấu nào đáng chú ý hơn, nâng nhẹ quy mô lên **`24.295.882` tham số**). Nhánh này đã chạy kiểm tra thông suốt luồng lệnh trên CPU (*CPU sanity check*) làm tài sản mở rộng cho tương lai chứ không đưa vào vòng chọn mô hình chính.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Tệp khóa `configs/day3.lock.json` và kế hoạch trong `configs/day2.md`; mã nguồn nguyên mẫu `SE-ResNet50` tại `src/train_resnet50_v0_se.py` (số liệu sanity lưu trong `results/resnet50_v0_se_prototype/sanity_result.json` nếu có trên máy nhánh hoặc `log.md`).
  - **Nguồn học thuật (IEEE):** [6], [9], [11], [12], [16] (Squeeze-and-Excitation Networks).
  - **Nguồn thực nghiệm nội bộ (Repo):** `configs/day2.md`, `configs/day3.lock.json`, `src/train_resnet50_v0_se.py`, `report/Chuong/3_Phuong_phap_va_mo_hinh.tex` (Bảng `tab:ablation_matrix`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Bảng ma trận 7 cấu hình (`400×400`, `seed=42`, `Adam`, batch hiệu dụng `32`):**
    - `V0`: `8.269` | `CE` | Đóng băng | Hình học *(Baseline giả lập)*
    - `V1a`: `9.802` | `CE` | Đóng băng | Hình học
    - `V1`: `9.802` | `WCE` | Đóng băng | Hình học
    - `V2a`: `9.802` | `CE` | `layer4` (Frozen BN) | Hình học
    - `V2b`: `9.802` | `CE` | `layer3+layer4` (Frozen BN) | Hình học
    - `V3`: `9.802` | `CE` | Đóng băng | Hình học + `ColorJitter`
    - **`V4`**: `9.802` | `CE` | `layer3+layer4` (Frozen BN) | Hình học + `ColorJitter`
  - **Khóa Ngày 3 (`configs/day3.lock.json`):** Chọn đúng 1 winner từ Validation; suy luận đơn ảnh (bỏ TTA `T15` & multi-seed `T16`).
  - **Prototype mở rộng (`T13`):** `SE-ResNet50` [16] (`24.295.882` tham số) qua kiểm tra CPU sanity, lưu hướng phát triển.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Bảng 7 dòng x 6 cột sạch sẽ ở phần trên slide (tô màu nhấn riêng dòng `V0` và dòng `V4`); ở phần dưới đặt 2 khung chú thích song song cho `Khóa kỷ luật day3.lock.json` và `Nhánh mở rộng SE-ResNet50`.
  - **Lời thuyết trình:**
    > "Bảng này tổng hợp trọn vẹn ma trận 7 cấu hình thử nghiệm với cùng điều kiện kích thước 400×400, seed 42 và batch hiệu dụng 32. Trước khi chấm tập Test, nhóm khóa chặt quy tắc tại day3.lock.json: chọn duy nhất một mô hình thắng cuộc trên tập Validation và đánh giá bằng một lượt suy luận chuẩn. Ngoài ra, nhóm cũng đã xây dựng thử nghiệm nguyên mẫu SE-ResNet50 tích hợp khối chú ý kênh và kiểm tra thông suốt trên CPU làm hướng mở rộng."

---

## CHƯƠNG 6 — KẾT QUẢ THỰC NGHIỆM TRÊN VALIDATION & TEST KHÓA SỔ (SLIDE 17–19)

### Slide 17: Kết Quả Trên Tập Validation (`1.221` Ảnh) & Quyết Định Chốt `V4`
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời **Yêu cầu 6: Kết quả đánh giá** — trình bày kết quả từng phiên bản trên tập chọn mô hình (`Validation`) và cách chốt `V4` một cách minh bạch, có kiểm chứng thống kê.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Trên tập Validation gồm **`1.221` ảnh**, quy luật biến thiên qua từng cải tiến hiện ra rất rõ nét (xem `results/day2_comparison.csv` và đường học tại `results/day2_curves.png`):
  - **Nhóm đóng băng backbone (`V0`, `V1a`, `V1`, `V3`):** Mở toàn bộ `9.802` ảnh Train ở `V1a` giúp `Macro F1` nhích từ **`93,73%` (`V0`)** lên **`94,13%`** và giảm từ `71` xuống còn `67` ảnh sai. Tuy nhiên, việc bật trọng số lớp Weighted CE ở `V1` lại kéo điểm tụt xuống **`93,12%`** (`77` lỗi, $F_1$ lớp `trash` giảm từ `86,67%` xuống `81,63%`) vì khi backbone còn đóng băng, ép phạt nặng làm đầu MLP đoán nhầm hàng loạt ảnh lớp khác thành lớp hiếm (*dương tính giả*). Tương tự, chỉ thêm `ColorJitter` khi giữ cứng backbone ở `V3` đạt **`93,60%`**, chưa vượt được `V1a`.
  - **Bước nhảy vọt từ Tinh chỉnh hai giai đoạn + Frozen BN (`V2a`, `V2b`, `V4`):** Ngay khi mở khóa `layer4` ở `V2a`, số lỗi trên Validation rơi mạnh từ `67` xuống **`42` lỗi** (`Macro F1 96,27%`, `F1 trash 90,32%`)! Khi mở sâu thêm `layer3+layer4` ở `V2b`, lỗi giảm tiếp xuống **`36` lỗi** (`Macro F1 96,60%`, `Acc 97,05%`). Và khi kết hợp tinh chỉnh sâu đó với `ColorJitter ±10%` ở **`V4`**, mô hình đạt đỉnh cao nhất trên Validation: **`96,81%` Macro $F_1$**, **`97,38%` Accuracy**, chỉ còn **`32` ảnh sai trên `1.221` ảnh**!

  Một chi tiết thể hiện sự trung thực khoa học: khi so `V4` với `V2b` theo giá trị chưa làm tròn, `V4` nhỉnh hơn `V2b` **`+0,22` điểm phần trăm** Macro $F_1$. Nhưng khi nhóm chạy kiểm định **Paired Stratified Bootstrap 95% CI** [14] trên chính `1.221` ảnh Validation, khoảng tin cậy $95\%$ trải từ **`-0,62` đến `+1,02` điểm phần trăm** — nghĩa là khoảng này **chứa giá trị `0`**. Do toàn bộ mới chạy ở **1 `seed = 42`**, nhóm giữ `V4` (epoch 17) làm ứng viên thắng cuộc duy nhất theo đúng tiêu chí đã khóa, nhưng trình bày thẳng là chưa đủ bằng chứng kết luận `V4` luôn thắng `V2b` ở mọi seed khác.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Số liệu đầy đủ 7 mô hình Validation: `V0` (`ep 15`, `93,73%` F1 / `94,19%` Acc / `71` lỗi / `19:56`), `V1a` (`ep 19`, `94,13%` / `94,51%` / `67` / `22:03` / `26,52 Wh`), `V1` (`ep 12`, `93,12%` / `93,69%` / `77` / `18:51` / `22,53 Wh`), `V2a` (`ep 14`, `96,27%` / `96,56%` / `42` / `28:47` / `31,96 Wh`), `V2b` (`ep 17`, `96,60%` / `97,05%` / `36` / `39:39` / `43,69 Wh`), `V3` (`ep 16`, `93,60%` / `94,02%` / `73` / `24:58` / `26,55 Wh`), **`V4`** (`ep 17`, **`96,81%`** / **`97,38%`** / **`32`** / `40:21` / **`43,42 Wh`**).
  - **Nguồn học thuật (IEEE):** [14] (Bootstrap CI), [17] (CodeCarbon).
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/day2_comparison.csv`, `results/day2_curves.png`, `log.md`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Bảng `tab:val_ablation`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Hiệu quả mở khóa tầng sâu trên `1.221` ảnh Val:** `V0` (`93,73%`, `71` lỗi) $\to$ `V1a` (`94,13%`, `67` lỗi) $\to$ `V2a` (`96,27%`, `42` lỗi) $\to$ `V2b` (`96,60%`, `36` lỗi) $\to$ **`V4` (`96,81%` Macro $F_1$, `97,38%` Acc, `32` lỗi)**.
  - **Bài học thất bại có ích (`V1` & `V3`):** Weighted CE (`93,12%`) và `ColorJitter` đơn lẻ (`93,60%`) khi khóa backbone đều không vượt `V1a`.
  - **Kiểm định thống kê [14]:** `V4 − V2b = +0,22 đpt`, Bootstrap 95% CI = `[-0,62; +1,02]` (chứa `0` trên 1 seed) $\Rightarrow$ chốt **`V4` (epoch 17)** làm Final Winner.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt bảng kết quả 7 dòng Validation gọn bên trái (tô đậm dòng `V4`) kèm hộp Bootstrap CI bên dưới; chèn biểu đồ đường học thật **`results/day2_curves.png`** bên phải.
  - **Lời thuyết trình:**
    > "Bước sang Chương 6 về kết quả đánh giá, trên 1.221 ảnh Validation, việc thêm trọng số lớp ở V1 làm điểm giảm xuống 93,12% do tăng dương tính giả. Ngược lại, bước ngoặt đến từ tinh chỉnh hai giai đoạn kèm giữ thống kê BatchNorm: mở layer4 ở V2a giảm ngay xuống 42 lỗi, mở thêm layer3 ở V2b còn 36 lỗi, và kết hợp ColorJitter ở V4 đạt đỉnh 96,81% Macro F1 cùng 97,38% Accuracy, chỉ còn 32 lỗi. Tuy khoảng Bootstrap 95% giữa V4 và V2b chứa giá trị 0 trên một seed, nhóm chốt V4 epoch 17 trước khi mở khóa tập Test."

---

### Slide 18: Kết Quả Chính Thức Trên `1.236` Ảnh Test Cho Toàn Bộ 7 Mô Hình
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Báo cáo kết quả kiểm thử độc lập trên dữ liệu chưa từng thấy (**Yêu cầu 6**) và minh chứng tuân thủ nguyên tắc chống gian lận tập Test.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Sau khi đã chốt xong `V4` trên Validation, nhóm mới mở niêm phong **`1.236` ảnh Test** để đánh giá cùng lúc cả 7 checkpoint (`V0`, `V1a`, `V1`, `V2a`, `V2b`, `V3`, `V4`). Lưu ý về mặt phương pháp: tất cả mô hình đều chạy đúng quy chuẩn suy luận đơn ảnh trong `configs/day3.lock.json` trên PyTorch [13]. Kết quả Test chứng thực hoàn toàn những gì đã quan sát trên Validation:
  - Baseline giả lập `V0` đạt **`92,72%` Accuracy** (`1.146` ảnh đúng / **`90` lỗi**) và **`92,06%` Macro $F_1$**.
  - Nhóm tinh chỉnh hai giai đoạn bứt xa hoàn toàn nhóm đóng băng: `V2a` lên `95,39%` Acc (`57` lỗi), `V2b` đạt `95,79%` Acc / `95,46%` Macro $F_1$ (`52` lỗi) và mô hình đã chốt **`V4`** đạt **`95,71%` Accuracy** (`1.183` ảnh đúng / **`53` lỗi**) cùng **`95,12%` Macro $F_1$** (`95,71%` Weighted $F_1$).

  Một câu hỏi rất hay thường được giảng viên đặt ra ở đây: *"Ơ, trên Test thì `V2b` đúng 1.184 ảnh, nhiều hơn `V4` (1.183 ảnh) đúng 1 ảnh, sao không chọn `V2b`?"* Câu trả lời nằm ở **kỷ luật khoa học cốt lõi của Học máy** [3], [4]: tập Test chỉ dùng **một lần cuối để đo lường**, không dùng để chọn mô hình! Nếu thấy kết quả Test của `V2b` nhỉnh hơn 1 ảnh rồi đổi sang `V2b`, bản thân việc chọn đó đã bị rò rỉ thông tin từ Test (*test-set peeking*), làm mất ý nghĩa đánh giá khách quan. Do chênh lệch 1/1.236 ảnh chỉ là dao động ngẫu nhiên nhỏ hơn 0,1%, việc giữ nguyên `V4` là hoàn toàn chuẩn xác.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bảng đầy đủ cả 7 mô hình trong `results/day3/test/comparison.csv`: `V0` (`1146` / `92,72%` Acc / `92,06%` Macro F1 / `92,74%` W-F1 / `83,15%` trash / `79,28%` Prec metal), `V1a` (`1158` / `93,69%` / `92,95%` / `93,68%` / `83,72%` / `81,13%`), `V1` (`1153` / `93,28%` / `92,73%` / `93,29%` / `84,78%` / `79,65%`), `V2a` (`1179` / `95,39%` / `94,96%` / `95,37%` / `86,67%` / `91,92%`), `V2b` (`1184` / `95,79%` / `95,46%` / `95,79%` / `89,36%` / `91,00%`), `V3` (`1157` / `93,61%` / `92,93%` / `93,64%` / `83,15%` / `78,57%`), **`V4`** (`1183` / **`95,71%`** / **`95,12%`** / `95,71%` / `85,71%` / **`91,75%`**).
  - **Nguồn học thuật (IEEE):** [3], [4], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/day3/test/comparison.csv`, `report/Hinhve/day3_comparison.png`, `configs/day3.lock.json`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Bảng `tab:test_v0_v4`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Kết quả trên `1.236` ảnh Test độc lập:**
    - `V0` *(Baseline giả lập)*: `92,72%` Acc · `92,06%` Macro $F_1$ · **`90` lỗi**.
    - `V1a` / `V1` / `V3`: `93,28%–93,69%` Acc · `78–83` lỗi.
    - `V2a`: `95,39%` Acc · `94,96%` Macro $F_1$ · `57` lỗi.
    - **`V4` *(Đã chốt)*:** **`95,71%` Acc** · **`95,12%` Macro $F_1$** · **`53` lỗi** (`−37` lỗi so với `V0`).
  - **Kỷ luật khoa học [3], [4]:** `V2b` (`1.184`) hơn `V4` (`1.183`) đúng **1 ảnh** trên Test $\Rightarrow$ **giữ nguyên `V4`** đã khóa trên Validation, không chọn lại theo Test.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Chèn biểu đồ song song Validation và Test **`report/Hinhve/day3_comparison.png`** ở bên phải; bên trái đặt bảng Test 7 mô hình rút gọn (đánh dấu nổi dòng `V0` và `V4`) cùng ghi chú giữ nguyên `V4`.
  - **Lời thuyết trình:**
    > "Khi đánh giá chính thức cả 7 checkpoint trên 1.236 ảnh Test độc lập, xu hướng trên biểu đồ khớp hoàn toàn với Validation: toàn bộ các bản tinh chỉnh hai giai đoạn đều bỏ xa nhóm đóng băng backbone. Mô hình V4 đã chốt đạt 95,71% Accuracy và 95,12% Macro F1, giảm từ 90 lỗi của V0 xuống còn 53 lỗi. Mặc dù V2b đúng nhiều hơn đúng 1 ảnh trên Test, nhóm tuyệt đối giữ nguyên lựa chọn V4 từ Validation để bảo đảm không làm rò rỉ quyết định từ tập kiểm thử."

---

### Slide 19: Tổng Hợp Tiến Hóa Hiệu Năng & Chi Phí Điện Năng (`V0 → V4`)
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Phân tích định lượng đóng góp của từng kỹ thuật trong chuỗi nâng cấp và đánh giá chi phí năng lượng huấn luyện (**Yêu cầu 2 & 6**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi đặt toàn bộ chuỗi `V0 → V1a → V2a → V2b → V4` lên bàn cân trên `1.236` ảnh Test, ta thấy rất rõ vai trò của từng kỹ thuật:
  - **Bước 1 (`V0 → V1a` — Mở lại toàn bộ dữ liệu Train):** Tăng từ `8.269` lên `9.802` ảnh giúp Accuracy tăng **`+0,97` điểm phần trăm** (`92,72% → 93,69%`), Macro $F_1$ tăng **`+0,89` điểm** và giảm bớt **`12` lỗi** (`90 → 78`). Điều này chứng minh việc cắt trần dữ liệu ở V0 đã bỏ phí dữ liệu sạch quý giá.
  - **Bước 2 (`V1a → V2a` — Tinh chỉnh `layer4` + Frozen BN):** Đây là cú nhảy vọt lớn nhất: Accuracy tăng thêm **`+1,70` điểm** (`93,69% → 95,39%`), Macro $F_1$ nhảy **`+2,01` điểm** (`92,95% → 94,96%`) và Precision lớp `metal` tăng vọt hơn **10,7 điểm** (`81,13% → 91,92%`)! Khi tầng sâu được điều chỉnh nhẹ, mạng mới thực sự học được sự khác nhau giữa kim loại và thủy tinh phản sáng.
  - **Bước 3 (`V2a → V4` — Mở rộng `layer3+layer4` + `ColorJitter ±10%`):** Giảm thêm `4` lỗi nữa về mức `53` lỗi (`-37` lỗi, tức **giảm `41,1%` tổng lượng lỗi** so với `V0`).

  Xét về **chi phí tính toán và môi trường**, nhóm tích hợp thư viện **CodeCarbon** [17] (cấu hình lưới điện Việt Nam `--country VNM`) để đo thời gian và điện năng ước tính cho mỗi lần huấn luyện trên GPU RTX 3050 Laptop: phiên bản `V1a` mất `22 phút 03 giây` tiêu tốn `26,52 Wh`; trong khi `V4` mở khóa 2 khối sâu mất `40 phút 21 giây` với **`43,42 Wh`** (tương đương **`20,01 g CO₂e`** — thậm chí thấp hơn nhẹ so với `43,69 Wh` của `V2b`, bằng chưa tới một nửa năng lượng sạc đầy một chiếc laptop). Quan trọng nhất: khi mang ra chạy thực tế, kích thước mô hình `V4` vẫn giữ nguyên **`23.771.594` tham số (`90,97 MiB`)** như `V0`, hoàn toàn không làm chậm tốc độ suy luận!
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Số liệu thời gian và Wh từng lần chạy nằm ở `results/day2_comparison.csv` và `log.md`; thông số điện năng `V4` ghi nhận `43,42 Wh` / `20,01 g CO₂e`. *(Lưu ý: tệp `emissions.csv` của V0 ban đầu bị thiếu nên được ghi ký hiệu `--` một cách trung thực).*
  - **Nguồn học thuật (IEEE):** [17] (CodeCarbon).
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/day2_comparison.csv`, `results/day3/test/comparison.csv`, `configs/day1.md`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Bảng `tab:val_ablation` và `tab:v0_vs_improvements`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Đóng góp từng bước trên Test (`1.236` ảnh):**
    - `+ Dữ liệu đủ (V0→V1a)`: `+0,97 đpt Acc`, `−12 lỗi`.
    - `+ Tinh chỉnh layer4 + Frozen BN (V1a→V2a)`: **`+1,70 đpt Acc`, `+2,01 đpt Macro F1`**, Prec `metal` `+10,79 đpt`.
    - `+ Mở rộng layer3+4 & ColorJitter (V2a→V4)`: tổng cộng **`+3,06 đpt Macro F1`, giảm `41,1%` lỗi (`90 → 53`)** so với `V0`.
  - **Chi phí hợp lý [17]:** `V4` train `40:21` hết **`43,42 Wh`** (`20,01 g CO₂e`); kích thước suy luận **`23,77M` params (`90,97 MiB`) không đổi**.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Bên trái vẽ biểu đồ bậc thang/thác nước cho thấy mức tăng Macro $F_1$ Test qua từng cột (`92,06% V0 → 92,95% V1a → 94,96% V2a → 95,12% V4`); bên phải đặt 3 thẻ tóm tắt: `Giảm 41,1% lỗi`, `Điện năng train 43,42 Wh`, `Kích thước giữ nguyên 90,97 MiB`.
  - **Lời thuyết trình:**
    > "Tổng hợp lại mức tiến hóa từ V0 lên V4 trên 1.236 ảnh Test, phần đóng góp lớn nhất đến từ tinh chỉnh hai giai đoạn kèm giữ thống kê BatchNorm, giúp tổng số lỗi giảm tới 41,1% từ 90 xuống 53 ảnh. Dù hiệu năng tăng hơn 3 điểm phần trăm Macro F1, mô hình V4 tiêu thụ chỉ 43,42 Wh điện năng trong 40 phút huấn luyện trên laptop và giữ nguyên dung lượng 90,97 MiB khi triển khai."

---

## CHƯƠNG 7 — ĐỐI CHỨNG V4 vs BASELINE V0, PHÂN TÍCH LỖI & GRAD-CAM (SLIDE 20–22)

### Slide 20: Đối Chứng Chi Tiết Theo 10 Lớp: Baseline `V0` vs `V4` Trên Tập Test
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Chứng minh hiệu quả cải thiện của `V4` so với `V0` không chỉ là con số trung bình mà lan tỏa thực chất xuống các lớp dễ nhầm lẫn (**Yêu cầu 6 & 7**).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi mở bảng báo cáo từng lớp trên `1.236` ảnh Test (`V0` đối đầu trực diện `V4`), sự cải thiện rõ nhất rơi đúng vào 4 lớp từng là "tử huyệt" của Baseline `V0` trong bước chẩn đoán ở Slide 13:
  - **`metal` (Kim loại):** Precision vọt từ **`79,28%`** lên **`91,75%`** (**tăng `+12,47` điểm phần trăm**, đúng `89/93` ảnh), $F_1$ tăng từ `86,27%` lên **`93,68%` (`+7,41` đpt)**. Lý do là `V4` không còn gán nhầm các chai lọ thủy tinh lấp lánh sang kim loại nữa!
  - **`glass` (Thủy tinh):** $F_1$ tăng từ `89,94%` lên **`94,89%` (`+4,95` đpt)**, đặc biệt Recall nhảy vọt từ `86,86%` lên `95,43%` (ít bỏ sót chai thủy tinh hơn hẳn).
  - **`plastic` (Nhựa) & `cardboard` (Bìa) & `paper` (Giấy):** `plastic` $F_1$ tăng **`+4,51` đpt** (`88,41% → 92,92%`), `cardboard` tăng lên **`96,45%`**, `paper` tăng lên **`92,78%`**.
  - **Các lớp an toàn & thiểu số:** Lớp pin nguy hại **`battery`** đạt **`100,00%` Precision** ($F_1$ `98,68%`, tức không báo nhầm rác thường thành pin và bắt được hầu như trọn vẹn pin); rác hữu cơ **`biological`** đạt **`100,00%` Recall** ($F_1$ `97,93%`, không bỏ sót rác hữu cơ); lớp ít nhất **`trash`** tăng $F_1$ từ `83,15%` lên **`85,71%`** (`39/46` ảnh đúng); quần áo **`clothes`** đạt `99,47%` và giày **`shoes`** giữ `98,63%`.

  Bên cạnh thành tích đó, ma trận nhầm lẫn của `V4` vẫn chỉ rõ giới hạn còn lại: trên `1.236` ảnh Test vẫn còn **5 ảnh thủy tinh bị đoán thành nhựa** và **5 ảnh nhựa bị đoán thành thủy tinh** (tổng `10` ca nhầm `glass↔plastic` trong số `53` lỗi) cùng với lớp `trash` vốn mang tính ranh giới ngữ nghĩa rộng.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Số liệu đầy đủ từng lớp cho `V0` và `V4` nằm trong bảng `tab:per_class_f1` của `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` và ma trận nhầm lẫn `report/Hinhve/day3_test_v4.png`.
  - **Nguồn học thuật (IEEE):** [1], [6], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/day3/test/v4/classification_report.json`, `results/day3/test/v4/confusion_matrix.png`, `report/Hinhve/day3_test_v4.png`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Mục 4.4 & Bảng `tab:per_class_f1`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Mức tăng vượt bậc ở các lớp khó (`V0 → V4` trên `1.236` ảnh Test):**
    - `metal` Precision: `79,28% →` **`91,75%` (`+12,47 đpt`)** · $F_1$: `86,27% → 93,68%`.
    - `glass` $F_1$: `89,94% →` **`94,89%` (`+4,95 đpt`)** · Recall lên `95,43%`.
    - `plastic` $F_1$: `88,41% →` **`92,92%` (`+4,51 đpt`)** · `cardboard`: `96,45%` · `paper`: `92,78%`.
    - `battery` Precision **`100%`** (`98,68%` $F_1$) · `biological` Recall **`100%`** · `trash` `85,71%` (`39/46`).
  - **Tồn đọng thực tế trên Test `V4`:** Vẫn còn `5 + 5` ca nhầm hai chiều `glass ↔ plastic`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt bảng so sánh $F_1$ 10 lớp (`V0` | `V4` | `Chênh lệch`) bên trái; đặt ma trận nhầm lẫn thật **`report/Hinhve/day3_test_v4.png`** bên phải để giảng viên thấy đường chéo chính đậm nét hẳn.
  - **Lời thuyết trình:**
    > "Khi đối chứng chi tiết từng lớp giữa V4 và V0 trên 1.236 ảnh kiểm thử, bốn lớp từng yếu nhất đều cải thiện mạnh. Precision của kim loại tăng tới 12,47 điểm phần trăm nhờ giảm hẳn nhầm lẫn từ thủy tinh; F1 của thủy tinh và nhựa cùng tăng từ 4,5 đến gần 5 điểm phần trăm. Nhóm nguy hại pin đạt 100% Precision và hữu cơ đạt 100% Recall; tồn đọng chính hiện tại là 5 cặp nhầm hai chiều giữa nhựa trong và thủy tinh."

---

### Slide 21: Trực Quan Hóa Grad-CAM Trên `12` Ca Khó (`V0 vs V4`)
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Dùng bằng chứng thị giác trực quan từ **Grad-CAM** [15] chứng minh `V4` thông minh hơn nhờ nhìn đúng vùng đặc trưng vật thể chứ không phải "ăn may".
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi làm AI phân loại ảnh, một rủi ro rất lớn là mô hình học sai nguyên nhân (*Clever Hans effect* — ví dụ thấy nền gỗ thì đoán hộp bìa chứ không nhìn cái hộp). Để kiểm chứng `V4` thực sự sửa lỗi đúng cách, nhóm áp dụng thuật toán **Grad-CAM** [15] (đã giải thích công thức ở Slide 8) gắn trực tiếp vào khối `layer4` cho cả `V0` và `V4`. Cách đọc hình Grad-CAM rất trực quan: vùng màu **xanh dương đậm** là chỗ mô hình lờ đi, còn vùng phủ sắc **vàng – cam – đỏ rực** chính là nơi tập trung trọng số quyết định nhãn của mô hình.

  Nhóm lọc ra **`12` ảnh Validation khó nhất mà `V0` từng đoán sai tự tin** (`results/day3/gradcam/cases.csv`) rồi chạy song song `V0` và `V4`. Kết quả: **`V4` sửa đúng `5/12` ca**. Trên bức ảnh điển hình `case_01` (một chiếc hộp nhựa trong đựng thực phẩm), bản đồ nhiệt cho thấy `V0` bị phân tán sự chú ý ra viền hộp và phông nền nên kết luận nhầm là `cardboard` (bìa các-tông); ngược lại, **`V4` tập trung điểm nóng đỏ đúng vào bề mặt và đường gân hộp nhựa**, phân loại chính xác thành `plastic`! Đồng thời, để bảo đảm tính trung thực, nhóm cũng trưng ra một ca mà cả hai mô hình cùng thất bại là `case_07` (viên `battery` nhưng cả `V0` lẫn `V4` đều đoán thành `cardboard`), và ghi nhận rõ mẫu 12 ca chọn lọc này phục vụ giải thích định tính chứ không thay thế tỷ lệ thống kê toàn tập.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bộ 12 hình `case_01.png`–`case_12.png` và bảng `cases.csv` sinh bởi `scripts/visualize_gradcam.py` tại `results/day3/gradcam/`; hình tiêu biểu đặt tại `report/Hinhve/day3_gradcam.png`.
  - **Nguồn học thuật (IEEE):** [15] (Grad-CAM).
  - **Nguồn thực nghiệm nội bộ (Repo):** `scripts/visualize_gradcam.py`, `results/day3/gradcam/cases.csv`, `report/Hinhve/day3_gradcam.png`, `results/day3/gradcam/case_07.png`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Mục 4.4).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Thiết lập kiểm chứng (`T11`):** Chạy **Grad-CAM** [15] tại `layer4` trên **12 ca khó chọn từ tập lỗi của `V0`** trên Validation.
  - **Kết quả (`V4` sửa `5/12` ca):**
    - *Ca sửa thành công (`case_01` — hộp nhựa):* `V0` nhìn lệch và đoán `cardboard` $\to$ **`V4` tập trung vào thân hộp nhựa và nhận đúng `plastic`**.
    - *Ca cùng sai trung thực (`case_07` — `battery`):* Cả `V0` và `V4` đều nhầm sang `cardboard`.
  - **Ý nghĩa:** Trực quan hóa xác nhận tinh chỉnh `layer3+layer4` + `ColorJitter` giúp mô hình bám đúng kết cấu vật thể.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt **`report/Hinhve/day3_gradcam.png`** (`case_01`: Ảnh gốc | V0 sai | V4 sửa đúng) làm ảnh lớn trung tâm; đặt ảnh thu nhỏ **`results/day3/gradcam/case_07.png`** ở góc dưới bên phải kèm chú thích ngắn *"Ca khó cả 2 cùng sai (battery → cardboard)"*.
  - **Lời thuyết trình:**
    > "Để kiểm chứng lý do V4 sửa được lỗi của V0, nhóm trích xuất bản đồ nhiệt Grad-CAM từ khối layer4 trên 12 ca khó chọn lọc từ tập lỗi của V0. Màu đỏ cam biểu thị vùng khiến mô hình đưa ra quyết định. Trên trường hợp tiêu biểu là case_01, V4 sửa đúng 5 trên 12 ca nhờ tập trung chính xác vào bề mặt nhựa thay vì bị đánh lạc hướng thành hộp bìa như V0; đồng thời nhóm cũng trình bày thẳng ca case_07 mà cả hai mô hình còn nhầm lẫn để giữ đánh giá khách quan."

---

### Slide 22: Minh Bạch Phương Pháp Luận: Vì Sao Đối Chứng `V0` Thay Vì Bảng 2 Bài Báo
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời trọn vẹn **Yêu cầu 7: So sánh / Đối chứng Baseline**, chốt lại lập luận chặt chẽ tại sao đối chứng với `V0` là chuẩn khoa học cao nhất trong điều kiện thực tế của đề tài.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Một nhà nghiên cứu giỏi không bao giờ đặt hai con số đo trên hai thước đo khác nhau lên bàn cân chỉ để tuyên bố mình "vượt qua bài báo". Như đã đối chiếu kỹ ở Chương 3 và Chương 4, giữa thí nghiệm của nhóm với bảng kết quả (Bảng 2) công bố trong văn bản bài báo Kunwar (2026) [1] tồn tại **3 sai khác nền tảng**:
  1. **Sai khác dữ liệu & tăng cường:** Văn bản bài báo [1] ghi `256×256` / `384×384` / `Original` và *"undersampling without augmentation"*, còn mã nguồn công khai [2] và mô hình của nhóm lại xử lý ảnh gốc về **`400×400`** kèm tăng cường hình học.
  2. **Sai khác môi trường & cách chia:** Bài báo dùng Keras trên Kaggle T4$\times$2, còn nhóm dùng PyTorch trên RTX 3050 Laptop [13]; không có danh sách file từng tập của bài báo để bảo đảm hai bên thi trên cùng từng bức ảnh Test.
  3. **Mơ hồ về định nghĩa chỉ số:** Bảng 2 của bài báo [1] chỉ ghi một cột `F1` mà không nói rõ đó là `Macro F1` hay `Weighted F1`, khiến việc so trực tiếp với Macro $F_1$ trở nên khập khiễng.

  Chính vì vậy, cách làm trung thực và có giá trị khoa học nhất là đặt **`V4` đối chứng song hành trực diện với Baseline giả lập `V0`** (chính là mã nguồn tác giả [2] chạy trên **cùng bộ dữ liệu `400×400`, cùng 1.236 ảnh Test khóa 0 rò rỉ, cùng PyTorch, cùng GPU**): `V4` nâng Accuracy từ `92,72%` lên **`95,71%` (`+2,99` đpt)**, nâng Macro $F_1$ từ `92,06%` lên **`95,12%` (`+3,06` đpt)**, cắt giảm lỗi từ `90` xuống **`53` (`-37` lỗi)** và đẩy Precision `metal` tăng **`+12,47` đpt**. Bài báo Kunwar (2026) [1] được tôn trọng trích dẫn đúng vai trò **công trình nguồn dữ liệu và bối cảnh bài toán**.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Tổng hợp bảng đối chứng `V1a–V4` vs `V0` đã được đưa thành Mục 4.5 chính thức trong `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Bảng `tab:v0_vs_improvements`) và so sánh trực tiếp 2 ma trận nhầm lẫn Test: `results/resnet50_baseline/confusion_matrix.png` (`V0`) với `report/Hinhve/day3_test_v4.png` (`V4`).
  - **Nguồn học thuật (IEEE):** [1], [2], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/resnet50_baseline/confusion_matrix.png`, `report/Hinhve/day3_test_v4.png`, `results/day3/test/comparison.csv`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Mục 4.5).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Đối chứng công bằng trên cùng `1.236` ảnh Test (`400×400`, PyTorch, 0-leakage):**
    - `V0` *(Baseline giả lập)*: `92,72%` Acc · `92,06%` Macro $F_1$ · `90` lỗi · `79,28%` Metal Prec.
    - **`V4` *(Cải tiến chốt)*:** **`95,71%` Acc (`+2,99`)** · **`95,12%` Macro $F_1$ (`+3,06`)** · **`53` lỗi (`−37`)** · **`91,75%` Metal Prec (`+12,47`)**.
  - **3 lý do không so trực tiếp số liệu Bảng 2 bài báo [1]:** Lệch kích thước/augmentation so với code [2] · Khác framework/GPU/split · Bảng 2 không tách rõ Macro vs Weighted $F_1$.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Đặt 2 ma trận nhầm lẫn Test cạnh nhau ở phần trên: Trái là **`results/resnet50_baseline/confusion_matrix.png`** (`V0 — 90 lỗi`), Phải là **`report/Hinhve/day3_test_v4.png`** (`V4 — 53 lỗi`); bên dưới đóng khung 3 lý do minh bạch phương pháp luận.
  - **Lời thuyết trình:**
    > "Khép lại Chương 7 là đối chứng trực diện trên cùng tập Test 1.236 ảnh giữa Baseline giả lập V0 và phiên bản cải tiến V4. Nhìn vào hai ma trận nhầm lẫn đặt cạnh nhau, V4 giảm 37 lỗi, tăng gần 3 điểm phần trăm Accuracy và hơn 3 điểm Macro F1 so với V0. Nhóm chủ động không lấy các con số từ Bảng 2 của bài báo Kunwar để so sánh trực tiếp vì tồn tại ba sai khác về kích thước 400×400, phép tăng cường dữ liệu trong code, hạ tầng chạy và chưa rõ cách tính F1; việc đối chứng nội bộ với V0 giúp mọi kết luận cải tiến đều sạch và đáng tin cậy tuyệt đối."

---

## CHƯƠNG 8 — KIẾN TRÚC DEMO ECOSORT AI & BENCHMARK TRIỂN KHAI (SLIDE 23–24)

### Slide 23: Kiến Trúc Đường Ống Suy Luận & Demo EcoSort AI Tích Hợp `V4`
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời **Yêu cầu 5: Kiến trúc hệ thống** — trình bày gọn nhẹ kiến trúc phần mềm đóng gói mô hình `V4` thành sản phẩm minh họa chạy được thực tế.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Một mô hình AI tốt trong file `.pth` chỉ thực sự hữu ích khi người dùng cuối có thể đưa ảnh vào và nhận kết quả tức thì. Do đó, nhóm đóng gói checkpoint **`V4` (epoch 17, `90,97 MiB`)** vào ứng dụng web **EcoSort AI** theo kiến trúc 3 tầng gọn nhẹ:
  1. **Tầng Giao diện (Frontend Demo):** Xây dựng bằng React 19 + TypeScript (tại cổng giao diện chính) kèm một bản giao diện thử nghiệm nhanh bằng Streamlit, cho phép chụp ảnh qua camera WebRTC hoặc tải ảnh từ máy tính.
  2. **Tầng Dịch vụ & Suy luận AI (Backend FastAPI):** Khi ảnh gửi lên endpoint **`POST /api/predict`** dưới dạng `multipart/form-data`, dịch vụ `ClassifierService` ép chặt quy trình tiền xử lý **`400×400` (`BILINEAR`) + chuẩn hóa ImageNet** giống 100% lúc huấn luyện và chấm Test, rồi đẩy qua `V4` ở chuẩn **FP32** (*Float 32-bit* — suy luận chính xác đầy đủ, lưu ý xác suất đầu ra có thể chênh cực nhẹ ở chữ số thập phân cuối so với khi chấm bằng CUDA AMP 16-bit). Kiến trúc vẫn giữ biến môi trường `MODEL_CHECKPOINT_PATH` để giảng viên có thể đổi nóng về `V0` ngay khi muốn kiểm chứng so sánh trực tiếp!
  3. **An toàn sản phẩm & Kiểm thử tích hợp:** Để tránh AI đoán bừa gây hiểu lầm, nếu xác suất cao nhất dưới ngưỡng tin cậy **`0,70`**, giao diện bật danh sách gợi ý **Top-3** để người dùng tự xác nhận; nếu gửi ảnh hỏng hoặc vượt dung lượng, API trả về mã lỗi chuẩn **`400 / 413 / 422 / 5xx`** chứ tuyệt đối không bịa kết quả giả. Toàn hệ thống đã vượt qua **`157` bài kiểm thử backend tự động** (`pytest`), bao gồm kiểm tra nạp model thật `V0` & `V4`, đối chiếu Top-3 khớp PyTorch FP32, kiểm tra `8.652` dự đoán qua `scripts/verify_day3.py` và chạy thử ứng dụng Streamlit không lỗi.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Đường dẫn code & kết quả kiểm chứng: `backend/app/core/config.py`, `backend/app/services/classifier.py`, `backend/API_CONTRACT.md`, `results/day3/backend_checks.txt` (`157 passed`), `scripts/verify_day3.py` (`8.652` predictions verified).
  - **Nguồn học thuật (IEEE):** [13] (PyTorch runtime).
  - **Nguồn thực nghiệm nội bộ (Repo):** `backend/API_CONTRACT.md`, `backend/app/services/classifier.py`, `results/day3/backend_checks.txt`, `results/day3_summary.md`, `scripts/verify_day3.py`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Kiến trúc 3 tầng đóng gói `V4` (`checkpoints/resnet50_v4/best.pth`, `90,97 MiB`):**
    - `React 19 / Streamlit` $\to$ `FastAPI POST /api/predict` $\to$ `ClassifierService` (`400×400` FP32) $\to$ `SQLite (WAL)`.
  - **An toàn suy luận:** Ngưỡng `< 0,70` cho chọn lại **Top-3**; trả mã lỗi rõ `400/413/422/5xx`, không giả lập AI; hỗ trợ chuyển về `V0` qua `MODEL_CHECKPOINT_PATH`.
  - **Kiểm chứng tự động:** **`157` backend tests PASSED** (gồm tải model thật `V0/V4` khớp PyTorch FP32) & xác minh toàn vẹn `8.652` dự đoán.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ sơ đồ kiến trúc ngang 4 hộp sạch sẽ: `[Trình duyệt WebRTC / Upload] → [FastAPI /api/predict] → [PyTorch ResNet50 V4 (400×400 FP32)] → [Top-1 / Top-3 + SQLite]`, góc trên gắn huy hiệu **`157 PASSED`**.
  - **Lời thuyết trình:**
    > "Sang Chương 8 về kiến trúc hệ thống, nhóm đóng gói mô hình V4 90,97 MiB vào ứng dụng web demo EcoSort AI dùng FastAPI và React 19, kèm giao diện Streamlit. Điểm quan trọng nhất là đường ống API /api/predict đồng bộ hoàn toàn bước Resize 400×400 và chuẩn hóa ImageNet với lúc huấn luyện, trả về nhãn Top-1 kèm Top-3 gợi ý khi độ tin cậy dưới 0,70. Toàn bộ backend, gồm cả bài test tải model thật V0 và V4, đã đạt 157 trên 157 kiểm thử tự động."

---

### Slide 24: Benchmark Độ Trễ FP32 GPU/CPU & Kịch Bản Live Demo
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Chứng minh tính khả thi chạy thời gian thực ở cả môi trường có GPU lẫn chỉ dùng CPU thông thường (**Yêu cầu 5 & 6**), đồng thời trình diễn trực tiếp phần mềm cho giảng viên kiểm chứng.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi đánh giá tốc độ thực tế của một mô hình AI, người ta không đo 1 lần ngẫu nhiên (vì lần đầu máy phải nạp cache nên rất chậm) và cũng ít dùng trung bình cộng thông thường (dễ bị méo nếu một lần bị hệ điều hành làm giật lag). Thay vào đó, chuẩn kỹ thuật đo bằng quy trình **10 lượt làm nóng (*warmup*) + 100 lượt đo đơn ảnh ở FP32**, rồi báo cáo hai chỉ số trong `results/day3/benchmark.csv`:
  - **Trung vị (*Median / p50*):** Thời gian phổ biến ở chính giữa 100 lần chạy.
  - **Phân vị 95 (*p95*):** Ngưỡng thời gian chậm tối đa của `95%` trường hợp (đo độ ổn định, tránh giật cục).

  Kết quả thực đo cho thấy `V4` hoàn toàn ngang bằng `V0` về tốc độ trên phần cứng cùng cấu hình (`23,77M` tham số): trên **GPU RTX 3050 Laptop**, `V4` chỉ tốn trung vị **`11,39 ms`** (`p95 = 15,42 ms`, tức xử lý được hơn **87 ảnh/giây** — tương đương `V0` là `11,29 ms`); còn trên **CPU Intel Core i5-12500H (4 luồng)** không dùng GPU, `V4` tốn trung vị **`133,97 ms`** (`p95 = 233,76 ms`, tức **~0,13 giây/ảnh** — nhanh đủ dùng mượt mà trên máy tính thông thường, so với `V0` là `151,05 ms`). Lưu ý minh bạch: con số này đo riêng lượt truyền xuôi mạng nơ-ron (*forward pass*), chưa tính thời gian đọc/giải mã tệp ảnh và truyền mạng HTTP.

  Ngay sau slide này, nhóm sẽ trình diễn **Live Demo 3 màn hình** trên `http://127.0.0.1:8000` để thầy quan sát `V4` phân loại ảnh thật theo thời gian thực.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Số liệu benchmark chuẩn xác tại `results/day3/benchmark.csv`; luồng màn hình web thiết kế theo `docs/UI_DESIGN_IFML.md` (`/` Quét AI, `/management` Thống kê & Giỏ ve chai, `/account` Đăng nhập JWT).
  - **Nguồn học thuật (IEEE):** [13] (PyTorch).
  - **Nguồn thực nghiệm nội bộ (Repo):** `results/day3/benchmark.csv`, `docs/UI_DESIGN_IFML.md`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Mục 4.6), `report/Chuong/5_Kien_truc_va_demo_he_thong.tex`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Benchmark FP32 đơn ảnh (`T18`, 10 warmup + 100 runs):**
    - *GPU RTX 3050 Laptop:* `V0` `11,29 ms` (`p95 14,72`) vs **`V4` `11,39 ms` (`p95 15,42`)**.
    - *CPU i5-12500H (4 luồng):* `V0` `151,05 ms` (`p95 238,24`) vs **`V4` `133,97 ms` (`p95 233,76`)**.
    - *(Đo riêng forward pass, chưa gồm giải mã ảnh & HTTP web).*
  - **Kịch bản Live Demo EcoSort AI (3 màn hình):**
    1. `/` — Upload / Camera trực tiếp nhận diện `V4` + Top-3.
    2. `/management` — Biểu đồ thống kê & Giỏ ve chai (tự loại `trash`, `battery`, `biological`).
    3. `/account` — Đăng nhập JWT & đối chiếu lưu lịch sử SQLite.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Bên trái đặt bảng so sánh tốc độ GPU/CPU giữa `V0` và `V4`; bên phải đặt 3 khung mô tả kịch bản Live Demo (hoặc chèn trực tiếp ảnh chụp màn hình ứng dụng EcoSort AI đang chạy V4 nếu đã chụp).
  - **Lời thuyết trình:**
    > "Về chi phí suy luận thực tế ở chuẩn FP32 đơn ảnh, sau 10 lượt làm nóng và 100 lượt đo, mô hình V4 đạt độ trễ trung vị 11,39 mili-giây trên GPU RTX 3050 và 133,97 mili-giây trên CPU bốn luồng, giữ nguyên tốc độ so với V0 dù độ chính xác tăng vượt bậc. Sau đây em xin phép mở trực tiếp ứng dụng EcoSort AI đang nạp checkpoint V4 để demo nhanh 3 màn hình: nhận diện ảnh trực tiếp ở trang chủ, quản lý thống kê loại trừ rác không tái chế, và lưu lịch sử người dùng."

---

## CHƯƠNG 9 — KẾT LUẬN, HẠN CHẾ & HƯỚNG PHÁT TRIỂN (SLIDE 25–26)

### Slide 25: Tổng Kết Đóng Góp & Hạn Chế Trung Thực Của Đồ Án
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Tổng kết ngắn gọn những gì đã kiểm chứng được và nêu thẳng những giới hạn thực nghiệm để thể hiện thái độ khoa học chuẩn mực.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Nhìn lại toàn bộ đồ án, bốn đóng góp cốt lõi đều có mã nguồn và tệp log chứng minh:
  1. **Hệ thống hóa cơ sở lý thuyết AI & Học sâu [3]–[15]:** Trình bày tường minh từ mô hình hóa tác tử PEAS, bài toán học có giám sát $(T,P,E)$ đến cơ chế phần dư ResNet50, tinh chỉnh hai giai đoạn với Frozen BatchNorm, AMP + tích lũy gradient và Grad-CAM.
  2. **Minh bạch phương pháp luận & Kiểm toán dữ liệu sạch:** Phát hiện và làm rõ sai khác `400×400` cùng augmentation giữa bài báo [1] và mã nguồn tác giả [2]; kiểm toán độc lập `12.259` ảnh (`25.592.670` cặp pHash) xác nhận `0` rò rỉ dữ liệu trước khi khóa bộ chia 80/10/10 và giả lập chuẩn Baseline `V0`.
  3. **Cải tiến có kiểm soát đạt bước nhảy lớn trên cả Val lẫn Test:** Chẩn đoán `71` lỗi và độ nhạy sáng dẫn tới **`V4`** đạt **`96,81%` Macro $F_1$ / `97,38%` Acc** trên Validation (`32` lỗi) và **`95,71%` Acc / `95,12%` Macro $F_1$** trên `1.236` ảnh Test (**giảm `90 → 53` lỗi**, tức `-41,1%` lỗi so với `V0`), kèm Grad-CAM sửa đúng `5/12` ca khó và Benchmark `11,39 ms` GPU / `133,97 ms` CPU.
  4. **Đóng gói hoàn chỉnh:** EcoSort AI chạy `V4` đạt `157` kiểm thử backend tự động.

  Song song đó, nhóm tự nhìn nhận **ba hạn chế trung thực**: *(a)* Toàn bộ 7 phiên bản mới chạy với **1 seed duy nhất (`42`)**, chưa chạy TTA hay đa seed, và khoảng Bootstrap 95% CI giữa `V4` với `V2b` trên Validation chứa `0` (`[-0,62; +1,02]`); *(b)* **Chưa thu thập đủ bộ `30–50` ảnh OOD tự chụp tại Việt Nam** (`T10/T18`) nên chưa có con số đo thực tế khi đổi phân phối môi trường; *(c)* Phạm vi hiện mới giải quyết **phân loại đơn vật thể trên mỗi ảnh**, lớp `trash` vẫn là lớp yếu nhất (`85,71%` $F_1$ trên Test).
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Đối chiếu trực tiếp trạng thái thực tế trong `Checklist 2 người – 3 ngày`, `log.md`, `results/day3_summary.md`, và Chương 6 báo cáo.
  - **Nguồn học thuật (IEEE):** [1]–[15], [17].
  - **Nguồn thực nghiệm nội bộ (Repo):** `log.md`, `results/day3_summary.md`, `report/Chuong/6_Ket_luan.tex`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **4 đóng góp kiểm chứng:**
    1. Cơ sở lý thuyết AI + Học sâu đầy đủ gắn sát mã nguồn.
    2. Kiểm toán `0` rò rỉ (`12.259` ảnh) & minh bạch giả lập `V0` (`400×400` theo code tác giả).
    3. `V4` vượt trội `V0` (`+3,06 đpt Macro F1`, giảm `90 → 53` lỗi Test), Grad-CAM `5/12`, `11,39 ms` GPU.
    4. Tích hợp thành công vào EcoSort AI (`157` backend tests PASSED).
  - **3 hạn chế trung thực:** Mới chạy 1 `seed=42` (Bootstrap `V4–V2b` chứa `0`) · Chưa có dữ liệu ảnh OOD Việt Nam · Mới xử lý đơn vật thể/ảnh.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Chia 2 cột cân đối: Cột trái (xanh) liệt kê 4 đóng góp kèm con số thật; Cột phải (cam nhạt) liệt kê 3 hạn chế còn tồn tại.
  - **Lời thuyết trình:**
    > "Tổng kết lại ở Chương 9, nhóm đã hoàn thiện bốn kết quả chính đã kiểm chứng: chuẩn hóa cơ sở lý thuyết AI và học sâu, kiểm toán sạch 12.259 ảnh không rò rỉ và minh bạch sai khác 400×400 để giả lập Baseline V0, cải tiến có kiểm soát tới V4 giúp giảm 37 lỗi trên tập Test kèm giải thích Grad-CAM, và tích hợp hoàn chỉnh vào Demo EcoSort AI. Bên cạnh đó, nhóm ghi nhận thẳng ba hạn chế gồm chỉ mới huấn luyện một seed 42, chưa có bộ ảnh tự chụp OOD Việt Nam và mô hình mới phân loại đơn vật thể trên mỗi khung hình."

---

### Slide 26: Hướng Phát Triển Tương Lai & Lời Cảm Ơn
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Đề xuất lộ trình nâng cấp tiếp nối logic từ chính nền tảng code và các hạng mục còn dang dở của đồ án.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Từ ba hạn chế vừa chỉ ra, nhóm vạch ra ba chặng phát triển cụ thể dựa trên chính các công cụ đã xây sẵn trong dự án:
  - **Ngắn hạn — Đánh giá thực địa Việt Nam (`OOD Benchmark`):** Chụp bổ sung 30–50 ảnh rác thực tế trong bối cảnh thùng rác, ánh sáng và bao bì Việt Nam; chạy ngay bộ script đã chuẩn bị (`scripts/prepare_ood.py` kiểm trùng SHA-256 và `scripts/evaluate_day3.py --ood`) để đo độ sụt giảm thực tế và phân tích lỗi bằng Grad-CAM [15].
  - **Trung hạn — Mở rộng kiến trúc `SE-ResNet50` & Thử nghiệm đa seed:** Đưa nguyên mẫu `SE-ResNet50` (`src/train_resnet50_v0_se.py`, tích hợp khối *Squeeze-and-Excitation* [16], `24.295.882` tham số — hiện mới kiểm tra sanity CPU) lên huấn luyện đầy đủ trên GPU; đồng thời chạy lặp nhiều seed (3–5 seeds) để kiểm định ý nghĩa thống kê Bootstrap [14] vững chắc hơn cho chênh lệch `V4` vs `V2b`.
  - **Dài hạn — Phát hiện đa vật thể (*Object Detection*):** Nâng cấp từ phân loại 1 vật thể mỗi ảnh sang mô hình phát hiện vật thể để khoanh vùng và phân loại đồng thời nhiều loại rác nằm lẫn trên cùng một khay hoặc băng chuyền tái chế.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - Bộ script và tài liệu chờ sẵn: `scripts/prepare_ood.py`, `scripts/evaluate_day3.py`, `docs/OOD_BENCHMARK_GUIDE.md`, `src/train_resnet50_v0_se.py`.
  - **Nguồn học thuật (IEEE):** [14], [15], [16] (`SE-Net`).
  - **Nguồn thực nghiệm nội bộ (Repo):** `scripts/prepare_ood.py`, `docs/OOD_BENCHMARK_GUIDE.md`, `src/train_resnet50_v0_se.py`, `report/Chuong/6_Ket_luan.tex`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Ngắn hạn (Thực địa VN):** Chụp 30–50 ảnh OOD Việt Nam & chạy ngay pipeline `prepare_ood.py` + `evaluate_day3.py --ood`.
  - **Trung hạn (Mô hình & Thống kê):** Huấn luyện GPU đầy đủ nhánh `SE-ResNet50` [16] (`24,30M` params) và chạy đa seed kiểm định Bootstrap [14].
  - **Dài hạn (Ứng dụng thực tế):** Mở rộng sang **Object Detection** xử lý khung hình nhiều vật thể rác cùng lúc.
  - **Lời kết:** *Trân trọng cảm ơn thầy và các bạn đã lắng nghe — Kính mời thầy đặt câu hỏi phản biện.*
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Vẽ lộ trình 3 bậc thang hướng lên (`Ngắn hạn: OOD Việt Nam` → `Trung hạn: SE-ResNet50 + Đa seed` → `Dài hạn: Đa vật thể`), kèm dòng cảm ơn trang trọng ở đáy slide.
  - **Lời thuyết trình:**
    > "Trong thời gian tới, hướng mở rộng gần nhất của nhóm là thu thập 30 đến 50 ảnh rác thực tế tại Việt Nam để kích hoạt ngay bộ công cụ đánh giá OOD đã chuẩn bị sẵn; về mặt nghiên cứu sẽ huấn luyện đầy đủ kiến trúc chú ý kênh SE-ResNet50 với nhiều seed khác nhau để kiểm chứng thống kê; và về lâu dài là nâng cấp lên bài toán phát hiện đa vật thể trong cùng một khung hình. Em xin trân trọng cảm ơn thầy và các bạn đã lắng nghe phần trình bày của nhóm, rất mong nhận được câu hỏi và góp ý của thầy ạ."

---

## PHỤ LỤC Q&A — 6 TÌNH HUỐNG PHẢN BIỆN DỰ PHÒNG (SLIDE Q1–Q6)

### Slide Q1 (Phụ lục): Tại sao dùng ảnh $400\times400$ khi bài báo ghi $256/384$ & không so trực tiếp Bảng 2?
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Chuẩn bị câu trả lời sắc bén và minh bạch nhất nếu giảng viên đối chiếu báo cáo với PDF bài báo gốc [1].
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Nếu thầy cầm file PDF bài báo Kunwar (2026) [1] và hỏi *"Sao bài báo viết `Standardized_256` và `Standardized_384` mà tụi em lại chạy `400×400`, rồi sao không bê Bảng 2 của họ vào so?"*, bạn có đầy đủ bằng chứng từ mã nguồn thực nghiệm công khai của chính tác giả (`commit eddeaaaa`) [2]: đúng là bài báo mô tả `Original`, `256` và `384` (và còn viết *"without augmentation"* ở Mục 5.2), nhưng ngay trong đoạn code tải dữ liệu và huấn luyện của tác giả [2], tác giả lại lấy bộ ảnh `Original` rồi viết lệnh ép kích thước thẳng về **`400×400`** kèm tăng cường hình học bằng Keras! Vì vậy nhóm quyết định giữ **`400×400`** để tái lập sát nhất quy trình thực sự tác giả đã chạy (tạo thành Baseline giả lập `V0` [repo]), rồi giữ cố định chuẩn `400×400` cùng bộ chia 0 rò rỉ và cùng GPU cho toàn bộ `V0–V4`. Còn lý do không đem số `V4` đi so ngang với Bảng 2 của bài báo là vì khác framework (Keras trên Kaggle T4$\times$2 vs PyTorch [13] trên RTX 3050), khác danh sách ảnh Test và Bảng 2 không tách rõ Macro hay Weighted $F_1$ [1].
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - **Nguồn học thuật (IEEE):** [1], [2], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `references/paper_commit.txt`, `src/inspect_paper.py`, `src/train_resnet50_baseline.py`, `report/Chuong/3_Phuong_phap_va_mo_hinh.tex`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Mục 4.5).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Bằng chứng kiểm tra code tác giả (`eddeaaaa`) [2]:** Tác giả đọc tập `Original` và resize về **`400×400`** + bật tăng cường hình học Keras (dù bài báo [1] nêu `256/384` và *"without augmentation"*).
  - **Xử lý chuẩn khoa học:** Giả lập **`V0`** theo đúng code tác giả (`400×400`), cố định cùng split 0 rò rỉ & GPU cho `V1a–V4`. Không so chéo Bảng 2 vì khác framework/split/định nghĩa F1.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Bảng đối chiếu ngắn 3 dòng: `Bài báo viết [1]` | `Code tác giả chạy [2]` | `V0 giả lập & V1–V4`.
  - **Lời thuyết trình:**
    > "Dạ thưa thầy, khi kiểm tra kho mã nguồn công khai của chính tác giả Kunwar ở commit eddeaaaa, tụi em phát hiện code thực tế của tác giả đọc bộ ảnh Original rồi resize về 400×400 kèm tăng cường hình học, khác với mô tả 256/384 và không tăng cường trong văn bản bài báo. Vì vậy nhóm giữ đúng kích thước 400×400 để giả lập Baseline V0 theo code tác giả và đối chứng trực tiếp các bản cải tiến với V0 trên cùng bộ chia 0 rò rỉ, thay vì so sánh khập khiễng với các số ở Bảng 2 khác hoàn toàn framework và điều kiện chạy ạ."

---

### Slide Q2 (Phụ lục): Tại sao `V2b` đạt `95,79%` trên Test lại không đổi sang chọn `V2b` thay `V4` (`95,71%`)?
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Bảo vệ nguyên tắc chống rò rỉ thông tin từ tập kiểm thử (*test-set leakage*).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Trên tập Test `1.236` ảnh, `V2b` đoán đúng `1.184` ảnh (`95,79%`) còn `V4` đoán đúng `1.183` ảnh (`95,71%`) — chênh đúng **1 ảnh** (`0,08` điểm phần trăm). Về nguyên tắc học máy [3], [4], tập Validation (`1.221` ảnh) mới là nơi duy nhất có quyền ra quyết định chọn mô hình; tập Test chỉ đóng vai trò "phòng thi độc lập cuối cùng". Trên Validation, `V4` thắng cả Macro $F_1$ (`96,81%` vs `96,60%`) lẫn Accuracy (`97,38%` vs `97,05%`), nên nhóm khóa `V4` trong `day3.lock.json` trước khi chạy Test. Nếu sau khi xem điểm Test lại quay xe chọn `V2b`, ta đã vô tình dùng tập Test để lựa chọn mô hình (*test-set peeking*), vi phạm tính khách quan khoa học. Hơn nữa kiểm định Bootstrap 95% trên Val chứa `0` [14] cho thấy hiệu năng của `V2b` và `V4` tương đương nhau trên một seed đơn lẻ.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - **Nguồn học thuật (IEEE):** [3], [4], [14].
  - **Nguồn thực nghiệm nội bộ (Repo):** `configs/day3.lock.json`, `results/day2_comparison.csv`, `results/day3/test/comparison.csv`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Val (Quyền chọn mô hình):** **`V4` thắng** cả Macro $F_1$ (`96,81%` vs `96,60%`) và Acc (`97,38%` vs `97,05%`).
  - **Test (`1.236` ảnh):** Chênh đúng **1 ảnh** (`1.184` vs `1.183`).
  - **Kỷ luật khoa học [3], [4]:** Tuyệt đối không nhìn kết quả Test để chọn lại mô hình (tránh *test-set leakage*).
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Hai cột đặt cạnh nhau: `Validation (Nơi chốt lựa chọn): V4 > V2b` vs `Test (Chỉ báo cáo độc lập): V4 1.183 / V2b 1.184`.
  - **Lời thuyết trình:**
    > "Dạ thưa thầy, theo kỷ luật thực nghiệm trong học máy, mọi quyết định chọn mô hình phải khóa cứng trên tập Validation trước khi mở tập Test. Trên Validation, V4 dẫn đầu cả Macro F1 lẫn Accuracy nên được chốt tại day3.lock.json. Trên 1.236 ảnh Test, V2b chỉ hơn đúng 1 ảnh, tức khoảng 0,08 điểm phần trăm; nếu quay lại chọn V2b sau khi đã biết điểm Test thì sẽ vi phạm lỗi rò rỉ quyết định từ tập kiểm thử ạ."

---

### Slide Q3 (Phụ lục): Tại sao thêm Trọng số lớp (`V1` — Weighted CE) lại làm giảm Macro $F_1$?
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Giải thích hiện tượng thực nghiệm phản trực giác ở phiên bản `V1` (`94,13% → 93,12%` Val Macro $F_1$).
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Thoạt nghe, ai cũng nghĩ khi lớp `trash` chỉ có `362` ảnh Train còn `clothes` có `1.513` ảnh thì dùng trọng số nghịch đảo $w_c = \frac{N}{10 n_c}$ (nhân hệ số phạt lớp `trash` lên gấp hơn `4,18` lần) sẽ giúp `trash` tăng điểm. Nhưng thực tế trên Validation, `V1` làm `Macro F1` tụt từ `94,13%` (`V1a`) xuống `93,12%`, riêng `F1 trash` tụt từ `86,67%` xuống `81,63%`! Lý do nằm ở việc **ở `V1`, toàn bộ backbone ResNet50 vẫn đang bị đóng băng**: bộ đặc trưng thô của ImageNet [9] chưa đủ sắc nét để tách rạch ròi bao bì nhựa với `trash`. Khi ta ép phạt thật nặng mỗi lần bỏ sót `trash`, đầu MLP rơi vào trạng thái "thà bắt nhầm còn hơn bỏ sót" — nó gán bừa hàng loạt ảnh biên sang nhãn `trash`, làm tăng vọt số ca dương tính giả khiến Precision sụt mạnh hơn lợi ích của Recall. Ngược lại, khi bỏ Weighted CE và mở khóa tinh chỉnh `layer3+layer4` (`V2a–V4`), mạng tự học được ranh giới đặc trưng tốt hơn hẳn.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - **Nguồn học thuật (IEEE):** [9].
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_v1.py` (dòng 38–40), `results/day2_comparison.csv`, `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` (Bảng `tab:val_ablation`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - Hệ số $w_c = \frac{N}{10 n_c}$ đẩy phạt `trash` gấp `4,18×` `clothes` khi backbone **vẫn đóng băng**.
  - Hệ quả: Đầu MLP bị đẩy thành "thà bắt nhầm còn hơn bỏ sót" $\to$ tăng mạnh dương tính giả $\to$ kéo sụt Precision & Macro $F_1$ (`94,13% → 93,12%`).
  - Cách giải quyết hiệu quả hơn: Bỏ WCE, dùng tinh chỉnh tầng sâu (`V2b / V4`).
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Biểu đồ so sánh 3 thanh ngang: `V1a (CE, đóng băng): 94,13%` → `V1 (WCE, đóng băng): 93,12%` → `V4 (CE, tinh chỉnh sâu): 96,81%`.
  - **Lời thuyết trình:**
    > "Dạ thưa thầy, khi backbone còn đóng băng ở V1, các đặc trưng tầng sâu chưa tách tốt ranh giới vật liệu nên việc nhân trọng số phạt lớp hiếm lên hơn 4 lần làm đầu phân loại bị thiên lệch, dự đoán nhầm nhiều ảnh lớp khác thành trash, khiến Precision sụt sâu hơn mức tăng của Recall và kéo tụt Macro F1. Mở khóa tinh chỉnh tầng sâu bằng Cross-Entropy chuẩn ở V2 và V4 giải quyết đúng gốc rễ hơn ạ."

---

### Slide Q4 (Phụ lục): Vì sao khi mở khóa `layer3+layer4` lại giữ BatchNorm ở chế độ `eval()` (*Frozen BN*)?
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Chứng minh hiểu sâu nguyên lý Batch Normalization [10] và xử lý giới hạn VRAM 4 GB.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Khi tinh chỉnh `layer3+layer4` với ảnh lớn `400×400`, ngoài việc lưu ảnh và bản đồ đặc trưng xuôi, PyTorch phải giữ thêm toàn bộ đạo hàm ngược nên card RTX 3050 Laptop 4 GB VRAM chỉ chứa tối đa **batch vật lý `m = 4` ảnh** mỗi lượt. Ở lớp Batch Normalization [10], nếu để chế độ `train()`, nó sẽ tính trung bình $\mu_B$ và phương sai $\sigma_B^2$ ngay trên đúng 4 bức ảnh ngẫu nhiên đó rồi ghi đè dần vào thống kê toàn cục! Tính thống kê trên 4 mẫu tạo ra sai số ước lượng cực lớn và phá vỡ mặt bằng chuẩn hóa hoàn hảo đã hội tụ trên 1,2 triệu ảnh ImageNet [9]. Vì vậy, nhóm gọi `model.eval(); model.fc.train()` trong `train_epoch`: giữ nguyên thống kê chuẩn running mean/variance của ImageNet (không nhảy loạn theo batch 4), trong khi mọi tham số tích chập và lớp `layer3/layer4` vẫn tính gradient và được cập nhật bình thường qua bộ tích lũy 8 bước (hiệu dụng `32` ảnh).
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - **Nguồn học thuật (IEEE):** [9], [10], [13].
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_v1.py` (dòng 45–47), `src/train_resnet50_v2.py` (`batch_size=4, accum_steps=8`).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - `400×400` + tinh chỉnh `layer3+4` trên GPU `4 GB` ép batch vật lý còn **`m = 4`**.
  - Nếu `BN.train()`: $\mu_B, \sigma_B^2$ ước lượng trên `4` ảnh bị nhiễu nặng $\to$ hỏng running stats ImageNet [10].
  - **`Frozen BN (eval())`:** Bảo toàn running stats ổn định, nhưng trọng số tích chập `layer3+4` vẫn học qua Adam + tích lũy `4×8 = 32`.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Hộp đối chiếu 2 luồng từ `Batch m = 4`: nhánh đỏ `BN train() → Nhiễu μ, σ²` vs nhánh xanh `BN eval() + GradAccum 32 → Hội tụ 97,38% Val`.
  - **Lời thuyết trình:**
    > "Dạ thưa thầy, do ảnh 400×400 kết hợp mở khóa layer3 và layer4 chiếm gần hết 4 GB VRAM nên batch vật lý buộc phải giảm xuống còn 4 ảnh. Ở kích thước 4 mẫu, ước lượng trung bình và phương sai theo lô của BatchNorm bị dao động cực mạnh và phá hỏng thống kê ổn định của ImageNet. Vì vậy nhóm giữ các lớp BatchNorm ở chế độ eval() để bảo toàn running stats, trong khi vẫn tính gradient cập nhật trọng số các lớp tích chập bình thường qua 8 bước tích lũy ạ."

---

### Slide Q5 (Phụ lục): Chưa có ảnh OOD Việt Nam (`T10/T18`) thì đánh giá rủi ro triển khai thực tế thế nào?
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Trả lời trung thực phần chưa hoàn thành theo đúng hiện trạng trên `main` và chỉ rõ các cơ chế giảm thiểu rủi ro đã dựng sẵn.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Nhóm báo cáo hoàn toàn trung thực rằng tại thời điểm chốt trên nhánh chính (`main`), nhóm **chưa thu thập đủ bộ `30–50` ảnh rác tự chụp thực tế tại Việt Nam** (`T10/T18`), nên tuyệt đối không ước đoán hay bịa bất kỳ con số độ chính xác OOD nào. Trong thực tế triển khai, sự khác biệt về bao bì tiếng Việt, chai nhựa địa phương, ánh sáng và nền vỉa hè chắc chắn tạo ra *dịch chuyển phân phối* (*distribution shift*) so với bộ ảnh huấn luyện. Để sẵn sàng đón đầu và kiểm soát rủi ro này ngay khi có ảnh, nhóm đã xây xong ba lớp hạ tầng: *(1)* Bộ script `scripts/prepare_ood.py` & tài liệu `docs/OOD_BENCHMARK_GUIDE.md` tự động kiểm tra trùng lặp SHA-256 với tập gốc và khóa `manifest.csv`; *(2)* Bộ lệnh `scripts/evaluate_day3.py --ood` và Grad-CAM [15] sẵn sàng chấm điểm ngay khi chép ảnh vào thư mục; và *(3)* Trên ứng dụng EcoSort AI, nếu độ tự tin của `V4` dưới ngưỡng **`0,70`**, giao diện bật danh sách **Top-3** để người dùng kiểm tra chéo.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - **Nguồn học thuật (IEEE):** [15].
  - **Nguồn thực nghiệm nội bộ (Repo):** `scripts/prepare_ood.py`, `scripts/evaluate_day3.py`, `docs/OOD_BENCHMARK_GUIDE.md`, `backend/API_CONTRACT.md` (ngưỡng `0,70` & Top-3).
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **Trung thực hiện trạng:** Chưa có 30–50 ảnh OOD Việt Nam thu thập đủ $\to$ **không bịa số liệu OOD**.
  - **Công cụ đã lập trình sẵn sàng:** `prepare_ood.py` (SHA-256, `manifest.csv`), `evaluate_day3.py --ood`, `visualize_gradcam.py`.
  - **Phòng vệ trên Demo:** Độ tự tin `< 0,70` $\to$ giao diện đề xuất chọn lại từ **Top-3**.
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** Sơ đồ pipeline sẵn sàng chờ dữ liệu: `[30–50 ảnh chụp VN] → [prepare_ood.py (SHA-256)] → [evaluate_day3.py --ood + Grad-CAM]`.
  - **Lời thuyết trình:**
    > "Dạ thưa thầy, nhóm xin báo cáo trung thực là hiện tại chưa thu thập xong bộ 30 đến 50 ảnh tự chụp tại Việt Nam cho hạng mục OOD nên chưa có kết quả đánh giá trên tập này. Tuy nhiên, toàn bộ công cụ kiểm tra trùng lặp SHA-256 bằng prepare_ood.py, kịch bản đánh giá và ngưỡng an toàn 0,70 kèm gợi ý Top-3 trên ứng dụng EcoSort AI đều đã được chuẩn bị sẵn sàng để chạy ngay khi có ảnh ạ."

---

### Slide Q6 (Phụ lục): Tại sao chọn `ResNet50` làm trục nghiên cứu mà không thử thêm `MobileNet` hay `EfficientNetV2`?
- **1. Mục tiêu slide & Ánh xạ yêu cầu giảng viên:** Giải thích chiến lược tập trung chiều sâu nghiên cứu thay vì dàn trải nhiều kiến trúc trên phần cứng và thời gian 3 ngày giới hạn.
- **2. Diễn giải chi tiết để bạn đọc hiểu sâu (Văn xuôi & Trích dẫn IEEE):**
  Trong tài liệu tham khảo của Kunwar (2026) [1] có nhắc tới nhiều họ mạng như `MobileNet` [18], `EfficientNetV2` [19], `ResNet50` và `ResNet101` [6]. Lý do nhóm chọn riêng **`ResNet50`** làm trục xương sống xuyên suốt đồ án xuất phát từ ba yếu tố thực tế:
  1. **Khớp trực tiếp với mã nguồn công khai của tác giả [2]:** Nhánh thực nghiệm `ResNet50` có mã nguồn đầy đủ để nhóm kiểm chứng mọi chi tiết (`400×400`, augmentation, cấu trúc đầu MLP) và dựng chuẩn Baseline `V0`.
  2. **Nghiên cứu nhân quả sâu trong ngân sách GPU 4 GB & 3 ngày:** Mỗi lượt huấn luyện tinh chỉnh trên RTX 3050 Laptop mất gần `40 phút`. Nếu chia thời gian để train hời hợt 3–4 kiến trúc khác nhau, ta sẽ không đủ ngân sách thử nghiệm để giải thích *tại sao* mô hình tốt lên. Bằng cách giữ cố định `ResNet50`, nhóm thực hiện trọn vẹn 7 biến thể đối chứng có kiểm soát (`V0 → V1a → V1 → V2a → V2b → V3 → V4`), thêm phân tích 71 lỗi, phép thử độ nhạy sáng, Grad-CAM [15] và Benchmark FP32!
  3. **Sẵn sàng cho bước tiếp theo:** Nhóm cũng đã xây sẵn nguyên mẫu kiến trúc nâng cấp **`SE-ResNet50`** [16] (`24,30M` tham số) làm nền tảng mở rộng tiếp sau đồ án.
- **3. Liên hệ trực tiếp vào dự án EcoSort AI & Nguồn dẫn chứng:**
  - **Nguồn học thuật (IEEE):** [1], [2], [6], [15], [16], [18] (`MobileNet`), [19] (`EfficientNetV2`).
  - **Nguồn thực nghiệm nội bộ (Repo):** `src/train_resnet50_baseline.py`, `src/train_resnet50_v0_se.py`, `results/day2_comparison.csv`.
- **4. Gợi ý ý chính để đưa lên mặt slide:**
  - **1. Bám sát mã nguồn gốc [2]:** `ResNet50` [6] cho phép giả lập chuẩn xác nhất Baseline `V0`.
  - **2. Ưu tiên chiều sâu nhân quả thay vì dàn trải:** Với ~40 phút/run trên `4 GB` VRAM, giữ một trục `ResNet50` giúp cô lập rõ từng cải tiến (`dữ liệu → WCE → layer4 → layer3+4 → ColorJitter`).
  - **3. Mở rộng sẵn sàng:** Đã tạo nguyên mẫu **`SE-ResNet50`** [16] (`24.295.882` params, qua CPU sanity).
- **5. Gợi ý bố cục, hình ảnh / biểu đồ thật & Lời thuyết trình (Speaker Notes):**
  - **Bố cục gợi ý:** 3 luận điểm ngắn gọn bên trái; bên phải đặt thẻ thông số chứng minh hiệu quả của trục `ResNet50`: `23,77M params | 90,97 MiB | 11,39 ms GPU | +3,06 đpt Macro F1 Test`.
  - **Lời thuyết trình:**
    > "Dạ thưa thầy, tuy trong bài báo gốc có đề cập cả MobileNet hay EfficientNetV2, nhưng nhóm chọn tập trung sâu vào ResNet50 vì hai lý do chính: thứ nhất, đây là kiến trúc giúp nhóm giả lập chính xác nhất mã nguồn thực nghiệm công khai của tác giả ở V0; thứ hai, với giới hạn thời gian và GPU laptop 4 GB mất khoảng 40 phút cho mỗi lần chạy tinh chỉnh, việc giữ một xương sống ResNet50 cho phép nhóm bóc tách rõ ràng đóng góp của từng cải tiến từ V1 đến V4 thay vì chỉ chạy nông nhiều kiến trúc khác nhau. Nhóm cũng đã chuẩn bị sẵn nguyên mẫu SE-ResNet50 cho giai đoạn phát triển tiếp theo ạ."

---

## TÀI LIỆU THAM KHẢO CHUẨN IEEE

*(Đồng bộ 100% với tệp BibTeX [`report/Danh_sach_tai_lieu_tham_khao.bib`](Danh_sach_tai_lieu_tham_khao.bib))*

- **[1]** S. Kunwar, "The Garbage Dataset (GD): A Multi-Class Image Benchmark for Automated Waste Segregation," *Journal of the Brazilian Computer Society*, vol. 32, no. 1, 2026, doi: `10.5753/jbcs.2026.7774`.
- **[2]** S. Kunwar, "garbage-dataset-experiments (Commit `eddeaaaa595bf080ef3e3bf64d8ac7e4794237e5`)," GitHub Repository, 2026. [Online]. Available: `https://github.com/sumn2u/garbage-dataset-experiments`
- **[3]** Lê Thanh Hương, Đỗ Tiến Dũng, Phạm Văn Hải và Ngô Văn Linh, *Giáo trình Nhập môn Trí tuệ nhân tạo*. Hà Nội: Trường Công nghệ Thông tin và Truyền thông – Đại học Bách khoa Hà Nội, 2023.
- **[4]** S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson, 2020.
- **[5]** T. M. Mitchell, *Machine Learning*. McGraw-Hill, 1997.
- **[6]** K. He, X. Zhang, S. Ren, and J. Sun, "Deep Residual Learning for Image Recognition," in *Proc. IEEE Conf. on Computer Vision and Pattern Recognition (CVPR)*, 2016, pp. 770–778.
- **[7]** M. Lin, Q. Chen, and S. Yan, "Network In Network," in *Proc. Int. Conf. on Learning Representations (ICLR)*, 2014.
- **[8]** N. Srivastava, G. Hinton, A. Krizhevsky, I. Sutskever, and R. Salakhutdinov, "Dropout: A Simple Way to Prevent Neural Networks from Overfitting," *Journal of Machine Learning Research*, vol. 15, no. 56, pp. 1929–1958, 2014.
- **[9]** J. Deng, W. Dong, R. Socher, L.-J. Li, K. Li, and L. Fei-Fei, "ImageNet: A Large-Scale Hierarchical Image Database," in *Proc. IEEE Conf. on Computer Vision and Pattern Recognition (CVPR)*, 2009, pp. 248–255.
- **[10]** S. Ioffe and C. Szegedy, "Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift," in *Proc. Int. Conf. on Machine Learning (ICML)*, 2015, pp. 448–456.
- **[11]** P. Micikevicius et al., "Mixed Precision Training," in *Proc. Int. Conf. on Learning Representations (ICLR)*, 2018.
- **[12]** D. P. Kingma and J. Ba, "Adam: A Method for Stochastic Optimization," in *Proc. Int. Conf. on Learning Representations (ICLR)*, 2015.
- **[13]** A. Paszke et al., "PyTorch: An Imperative Style, High-Performance Deep Learning Library," in *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 32, 2019.
- **[14]** B. Efron, "Bootstrap Methods: Another Look at the Jackknife," *The Annals of Statistics*, vol. 7, no. 1, pp. 1–26, Jan. 1979.
- **[15]** R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh, and D. Batra, "Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization," in *Proc. IEEE Int. Conf. on Computer Vision (ICCV)*, 2017, pp. 618–626.
- **[16]** J. Hu, L. Shen, and G. Sun, "Squeeze-and-Excitation Networks," in *Proc. IEEE/CVF Conf. on Computer Vision and Pattern Recognition (CVPR)*, 2018, pp. 7132–7141.
- **[17]** B. Courty et al., "mlco2/codecarbon," Zenodo, 2024, doi: `10.5281/zenodo.11171501`.
- **[18]** A. G. Howard et al., "MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications," *arXiv preprint arXiv:1704.04861*, 2017.
- **[19]** M. Tan and Q. Le, "EfficientNetV2: Smaller Models and Faster Training," in *Proc. Int. Conf. on Machine Learning (ICML)*, 2021, pp. 10096–10106.

---

## DANH MỤC NGUỒN THỰC NGHIỆM NỘI BỘ TRONG REPO

| Nhóm nguồn | Tệp trong dự án | Nội dung kiểm chứng |
| :--- | :--- | :--- |
| **Dữ liệu & Kiểm toán** | `results/dataset_analysis/dataset_manifest.csv`, `results/data_audit/review.md`, `results/data_audit/leakage_phash_report.json` | Thống kê `12.259` ảnh 10 lớp, SHA-256 và pHash 64-bit (`25.592.670` cặp, 0 rò rỉ), chia khóa `80/10/10` (`seed=42`). |
| **Mã nguồn huấn luyện** | `src/day1.py`, `src/inspect_paper.py`, `src/train_resnet50_baseline.py`, `src/train_resnet50_v1.py`, `src/train_resnet50_v2.py`, `src/train_resnet50_v3.py`, `src/train_resnet50_v4.py`, `src/train_resnet50_v0_se.py` | Giả lập `V0` (`400×400`, `CAP=1000`), luồng train (`AMP`, tích lũy gradient `32`, `Frozen BN`, `Two-Stage FT`, `ColorJitter`, `Adam`, `ReduceLROnPlateau`, `Early Stopping`) và prototype `SE-ResNet50`. |
| **Phân tích lỗi & Kết quả** | `results/resnet50_baseline/val_analysis.md`, `results/resnet50_baseline/val_plastic_probe.json`, `results/day2_comparison.csv`, `results/day3/test/comparison.csv`, `results/day3/test/v4/classification_report.json`, `results/day3/benchmark.csv` | `71` lỗi Val `V0`, thí nghiệm nhạy sáng `159` ảnh `plastic`, bảng Validation & Test 7 mô hình (`V4`: `96,81%` Val F1 / `95,71%` Test Acc / `95,12%` Test F1), Benchmark `11,39 ms` GPU / `133,97 ms` CPU. |
| **Grad-CAM & Cấu hình khóa** | `scripts/visualize_gradcam.py`, `results/day3/gradcam/cases.csv`, `configs/day1.md`, `configs/day2.md`, `configs/day3.lock.json`, `references/paper_commit.txt` | Trực quan hóa `layer4` 12 ca khó (`V4` sửa `5/12`), khóa chọn `V4` epoch 17 trước khi mở Test, lưu commit gốc `eddeaaaa`. |
| **Hệ thống Demo & OOD** | `backend/API_CONTRACT.md`, `backend/app/services/classifier.py`, `results/day3/backend_checks.txt`, `scripts/verify_day3.py`, `scripts/prepare_ood.py`, `docs/OOD_BENCHMARK_GUIDE.md`, `docs/SPEC.md`, `docs/UI_DESIGN_IFML.md` | API `/api/predict` (`400×400` FP32, ngưỡng `0,70`, Top-3), `157` backend tests đạt, `8.652` dự đoán hợp lệ và công cụ OOD sẵn sàng. |
