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

## 2. Quy ước định vị thực nghiệm & so sánh SOTA
- **V0 là Baseline SOTA tái lập:** Phiên bản `V0` bám sát phương pháp ResNet50 trong bài báo nền tảng *Kunwar (2026)* trên bộ chia khóa của nhóm, đóng vai trò mốc chuẩn SOTA đối chứng công bằng.
- **V1a, V1, V2a, V2b, V3, V4 là chuỗi cải tiến có kiểm soát:** Xây dựng trên `V0` để đo lường mức cải thiện từng kỹ thuật và so sánh vượt mốc Baseline SOTA.
- **Tách bạch Validation và Test:**
  - Dùng số liệu **Validation (1.221 ảnh)** ở Bảng 4.1 để chốt mô hình thắng cuộc (`V4`, không chọn lại `V2b` theo Test).
  - Tập **Test (1.236 ảnh)** đánh giá độc lập toàn bộ 7 mô hình (`V0–V4`) và đối chiếu với Bảng 2 *Kunwar (2026)* (lưu ý chỉ tham khảo chéo do khác quy trình chia tách/môi trường).

---

## 3. Bản đồ tra cứu nguồn số liệu trong Repo (viết nhanh theo từng Chương)

| Chương / Phần | Yêu cầu giảng viên | Trạng thái & Tệp nguồn trong repo để hoàn thiện |
| :--- | :--- | :--- |
| **Bìa & Mở đầu** (`Bia.tex`, `Bia_lot.tex`, `0_1_*`, `0_2_*`) | Phân công nhóm | Đã đồng bộ theo `Checklist 2 người – 3 ngày`; điền họ tên/MSSV/GVHD vào bìa |
| **Chương 1** (`1_Bai_toan_va_ly_thuyet.tex`) | **1. Bài toán** & **Phân tích SOTA** | Khung dàn ý sẵn; tra `docs/Lecture Notes.pdf` (PEAS, Learning Agent, Mitchell) & `docs/7774-Article Text-41625-1-10-20260623.pdf` |
| **Chương 2** (`2_Du_lieu_dau_vao.tex`) | **4. Dữ liệu đầu vào** | Khung dàn ý sẵn; tra `README.md`, `results/data_audit/review.md`, `results/dataset_analysis/class_distribution.png`, `docs/OOD_BENCHMARK_GUIDE.md` |
| **Chương 3** (`3_Phuong_phap_va_mo_hinh.tex`) | **2. Phương pháp**<br>**3. Mô hình** | Khung dàn ý sẵn; tra `src/train_resnet50_baseline.py`, `results/resnet50_baseline/val_analysis.md`, `configs/day1.md`, `configs/day2.md`, `configs/day3.lock.json`, `src/train_resnet50_v0_se.py` |
| **Chương 4** (`4_Ket_qua_va_so_sanh_SOTA.tex`) | **6. Kết quả đánh giá**<br>**7. So sánh với SOTA** | **Đã viết hoàn chỉnh & kèm 3 hình thật** (`report/Hinhve/day3_{comparison,test_v4,gradcam}.png`) từ `results/day3_summary.md`, `results/day3/` |
| **Chương 5** (`5_Kien_truc_va_demo_he_thong.tex`) | **5. Kiến trúc hệ thống**<br>*(Demo Web nạp V4)* | Khung dàn ý đã đồng bộ Ngày 3; tra `results/day3/backend_checks.txt`, `backend/API_CONTRACT.md`, `docs/SPEC.md`, `docs/UI_DESIGN_IFML.md` |
| **Chương 6** (`6_Ket_luan.tex`) | Tổng kết | Khung dàn ý đã đồng bộ Ngày 3 (chờ bổ sung OOD nếu kịp chụp 30–50 ảnh) |
| **Kịch bản thuyết trình** (`SLIDE_SCRIPT.md`) | Đủ 7 mục (đầy đủ Ngày 3) | Đã cập nhật 26 slide chính + 5 Q&A với toàn bộ số liệu & hình thật Ngày 3 |

---

## 4. Checklist trước khi nộp bài
- [ ] Điền đầy đủ mã học phần, tên GVHD, ngày nộp và danh sách thành viên (`Bia.tex`, `Bia_lot.tex`, `0_1_Phan_cong_cong_viec.tex`).
- [ ] Điền văn phong hoàn chỉnh thay cho các ghi chú `\todo{...}` ở Chương 1, 2, 3, 5, 6 (Chương 4 đã hoàn chỉnh).
- [ ] Nếu kịp thu thập 30–50 ảnh tự chụp Việt Nam cho `T10/T18`, chạy `scripts/prepare_ood.py` & `scripts/evaluate_day3.py --ood` rồi bổ sung kết quả vào Chương 4 & 6.
- [ ] Chèn đầy đủ hình minh họa (phân bố dữ liệu, kiến trúc ResNet50, giao diện IFML, biểu đồ V0–V4, Confusion Matrix, Grad-CAM) vào `Hinhve/`.
- [ ] Xóa hoặc thay thế toàn bộ ghi chú `\todo{...}` màu đỏ bằng văn phong học thuật hoàn chỉnh.
- [ ] Rà soát mục lục, danh mục hình/bảng và tài liệu tham khảo IEEE sau khi Recompile lần cuối trên Overleaf.
