# Mẫu Báo Cáo Chung LaTeX — Dự án EcoSort AI (Nhập môn Trí tuệ nhân tạo)

Thư mục này chứa bộ mẫu báo cáo LaTeX (`subfiles`) dùng chung cho cả nhóm, được chuyển thể từ mẫu ĐATN của Trường CNTT\&TT (SOICT -- ĐHBK Hà Nội) và bổ sung bảng phân công công việc theo mẫu báo cáo môn học.

## 1. Cách biên dịch trên Overleaf (khuyên dùng)
1. Nén toàn bộ thư mục `report/` thành file `.zip` (hoặc đồng bộ trực tiếp lên Overleaf qua Git/GitHub).
2. Trong phần **Settings** của Overleaf:
   - **Compiler:** chọn `pdfLaTeX`
   - **Main document:** chọn `BaoCao_AI.tex`
3. Nhấn **Recompile**. Tài liệu tham khảo dùng `backend=biber` (hỗ trợ UTF-8 tiếng Việt gốc, Overleaf tự động chạy `biber`). Nếu biên dịch lại sau khi sửa `.bib`, hãy dùng **Recompile from scratch** nếu cần làm mới cache.
4. Mọi hình vẽ cần chèn hãy đặt trong `Hinhve/` và bỏ chú thích đoạn `\includegraphics` tương ứng.
5. **Quy chuẩn bảng biểu:** Toàn bộ bảng dùng `tabularx` kết hợp các cột tự ngắt dòng `L`, `P{...}`, `M{...}`, tiêu đề 2 dòng `\makecell` và cỡ chữ `\small`/`\footnotesize` để luôn vừa khít bề rộng `15 cm` ở khổ dọc, giữ kẻ khung đầy đủ chuẩn SOICT và tên bảng (`\caption`) đặt phía trên.

> **Làm việc song song không xung đột:** Mỗi thành viên chỉ chỉnh sửa file chương được giao trong `Chuong/*.tex` và có thể bấm Recompile ngay trên file chương đó (hoặc trên `BaoCao_AI.tex`).

---

## 2. Quy ước định vị thực nghiệm & đối chứng Baseline V0
- **Làm rõ sai khác giữa Bài báo và Mã nguồn tác giả:** Bài báo *Kunwar (2026)* mô tả kích thước ảnh `Original` / `256×256` / `384×384` và viết không dùng tăng cường dữ liệu ở bước baseline, trong khi mã nguồn thực nghiệm của tác giả (`commit eddeaaaa`) đọc ảnh `Original` rồi resize về `400×400` kèm tăng cường hình học.
- **V0 là Baseline giả lập theo mã nguồn và dữ liệu gốc của tác giả:** Phiên bản `V0` được nhóm giả lập trên PyTorch với ảnh `400×400`, `CAP=1000` (`8.269` ảnh Train) và đóng băng backbone trên tập chia khóa 0 rò rỉ (`seed=42`). **Không** dùng số Bảng 2 của bài báo để so sánh trực tiếp do lệch điều kiện thực thi và cách đo.
- **V1a, V1, V2a, V2b, V3, V4 là chuỗi cải tiến có kiểm soát đối chứng trực tiếp với V0:**
  - Dùng số liệu **Validation (1.221 ảnh)** ở Bảng 4.1 để chốt mô hình thắng cuộc (`V4`, không chọn lại `V2b` theo Test).
  - Dùng tập **Test (1.236 ảnh)** ở Bảng 4.2 & Bảng 4.4 để định lượng mức cải thiện của toàn bộ chuỗi `V1a–V4` so với mốc chuẩn **V0**.

---

## 3. Bản đồ tra cứu nguồn số liệu trong Repo (viết nhanh theo từng Chương)

| Chương / Phần | Yêu cầu giảng viên | Trạng thái & Tệp nguồn trong repo để hoàn thiện |
| :--- | :--- | :--- |
| **Bìa & Mở đầu** (`Bia.tex`, `Bia_lot.tex`, `0_1_*`, `0_2_*`) | Phân công nhóm | Đã đồng bộ theo `Checklist 2 người – 3 ngày` và định vị giả lập V0; điền họ tên/MSSV/GVHD vào bìa |
| **Chương 1** (`1_Bai_toan_va_ly_thuyet.tex`) | **1. Bài toán** & **Cơ sở lý thuyết** | **Đã viết đầy đủ nội dung & công thức**: PEAS, Learning Agent, $(T,P,E)$, CNN & ResNet50 Bottleneck, Transfer Learning, Two-Stage FT + Frozen BN, AMP/Grad-Accum/Adam/CE/WCE/Augmentation, Macro F1/Bootstrap/Grad-CAM |
| **Chương 2** (`2_Du_lieu_dau_vao.tex`) | **4. Dữ liệu đầu vào** | Đã điền đủ Bảng 10 lớp (`12.259` ảnh) & kiểm toán 0 rò rỉ; bổ sung chèn `results/dataset_analysis/class_distribution.png` |
| **Chương 3** (`3_Phuong_phap_va_mo_hinh.tex`) | **2. Phương pháp**<br>**3. Mô hình** | Đã điền đủ Bảng đối chiếu Paper vs Code vs V0 (`400×400`), chẩn đoán 71 lỗi, thử nghiệm sáng `plastic` & ma trận `V0–V4` |
| **Chương 4** (`4_Ket_qua_va_so_sanh_SOTA.tex`) | **6. Kết quả đánh giá**<br>**7. Đối chứng với Baseline V0** | **Đã hoàn chỉnh** các bảng Val/Test/10 lớp của Phú + 3 hình thật (`day3_*.png`); Mục 4.5 đã cập nhật bảng đối chứng `V1a–V4` vs `V0` |
| **Chương 5** (`5_Kien_truc_va_demo_he_thong.tex`) | **5. Kiến trúc hệ thống**<br>*(Demo Web nạp V4)* | Khung dàn ý đã đồng bộ Ngày 3; bổ sung ảnh chụp màn hình Demo & sơ đồ luồng `POST /api/predict` |
| **Chương 6** (`6_Ket_luan.tex`) | Tổng kết | Đã hoàn thiện ý chính (chỉ cần chỉnh văn phong kết nối hoặc thêm kết quả OOD nếu kịp chụp 30–50 ảnh) |
| **Kịch bản thuyết trình** (`SLIDE_SCRIPT.md`) | Đủ 7 mục (đầy đủ Ngày 3) | Đã viết theo văn xuôi đầy đủ cho người mới học Deep Learning (kèm Từ điển thuật ngữ DL, diễn giải 3 tầng công thức, trích dẫn IEEE `[1]`–`[19]` đồng bộ `.bib` & nguồn nội bộ repo; 9 chương + 6 Q&A) |

---

## 4. Checklist trước khi nộp bài
- [ ] Điền đầy đủ mã học phần, tên GVHD, ngày nộp và danh sách thành viên (`Bia.tex`, `Bia_lot.tex`, `0_1_Phan_cong_cong_viec.tex`).
- [ ] Chỉnh lại hoặc xóa các ghi chú `\todo{...}` còn lại trong Chương 0.2, 2, 3, 5, 6 (Chương 1 và Chương 4 đã sẵn sàng biên dịch).
- [ ] Nếu kịp thu thập 30–50 ảnh tự chụp Việt Nam cho `T10/T18`, chạy `scripts/prepare_ood.py` & `scripts/evaluate_day3.py --ood` rồi bổ sung kết quả vào Chương 4 & 6.
- [ ] Chèn đầy đủ hình minh họa (phân bố dữ liệu, kiến trúc ResNet50, giao diện IFML/Demo) vào `Hinhve/`.
- [ ] Rà soát mục lục, danh mục hình/bảng và tài liệu tham khảo IEEE sau khi Recompile lần cuối trên Overleaf.
