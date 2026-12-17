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
  - Dùng số liệu **Validation (1.221 ảnh)** ở Bảng 4.3 để chọn chiến lược tốt nhất (`V1`–`V4` vs `V0`).
  - Tuyệt đối không gộp số Validation vào bảng **Test (1.236 ảnh)** và bảng **SOTA (Bảng 4.2, 4.5, 4.6)**; giữ tập Test độc lập cho đánh giá cuối sau Ngày 3.

---

## 3. Bản đồ tra cứu nguồn số liệu trong Repo (viết nhanh theo từng Chương)

| Chương / Phần | Yêu cầu giảng viên | Tệp nguồn trong repo để lấy thông tin & số liệu |
| :--- | :--- | :--- |
| **Bìa & Mở đầu** (`Bia.tex`, `Bia_lot.tex`, `0_1_*`, `0_2_*`) | Phân công nhóm | Google Sheet `Checklist 2 người – 3 ngày`; `docs/Baocao_PTTKHT_HUST_sample_ai.docx` |
| **Chương 1** (`1_Bai_toan_va_ly_thuyet.tex`) | **1. Bài toán** & **Phân tích SOTA** | `docs/Lecture Notes.pdf` (Ch. 1, 2, 5: PEAS, Learning Agent, Mitchell $(T,P,E)$); Bảng 2 & mục phân tích của `docs/7774-Article Text-41625-1-10-20260623.pdf` |
| **Chương 2** (`2_Du_lieu_dau_vao.tex`) | **4. Dữ liệu đầu vào** | `README.md` (10 lớp, chia 80/10/10: `9.802 / 1.221 / 1.236`); `results/data_audit/review.md`; `results/dataset_analysis/class_distribution.png`; `configs/day1.md` |
| **Chương 3** (`3_Phuong_phap_va_mo_hinh.tex`) | **2. Phương pháp**<br>**3. Mô hình**<br>*(Tái lập V0 & Cải tiến)* | `src/train_resnet50_baseline.py` (tái lập V0); `results/resnet50_baseline/val_analysis.md` (71 lỗi & thử độ sáng `plastic`); `configs/day1.md`, `configs/day2.md` |
| **Chương 4** (`4_Ket_qua_va_so_sanh_SOTA.tex`) | **6. Kết quả đánh giá**<br>**7. So sánh với SOTA** | `log.md`, `results/day1_summary.md`, `results/day2_summary.md`, `results/day2_comparison.csv`, `results/day2_class_f1.csv`, `results/resnet50_baseline/test_metrics.json`, Bảng 2 của `docs/7774-Article Text-...pdf` |
| **Chương 5** (`5_Kien_truc_va_demo_he_thong.tex`) | **5. Kiến trúc hệ thống**<br>*(Demo Web EcoSort AI)* | `backend/API_CONTRACT.md`, `docs/SPEC.md`, `docs/UI_DESIGN_IFML.md`, `docs/WORKLOG.md`, `run_server.py` |
| **Chương 6** (`6_Ket_luan.tex`) | Tổng kết | Tổng hợp từ `log.md`, `results/day2_summary.md`, Google Sheet Checklist |
| **Kịch bản thuyết trình** (`SLIDE_SCRIPT.md`) | Đủ 7 mục (trọng tâm SOTA) | Kịch bản 25 slide chính + 5 Q&A đồng bộ 1–1 với cấu trúc Chương 1–6 |

---

## 4. Checklist trước khi nộp bài
- [ ] Điền đầy đủ mã học phần, tên GVHD, ngày nộp và danh sách thành viên (`Bia.tex`, `Bia_lot.tex`, `0_1_Phan_cong_cong_viec.tex`).
- [ ] Hoàn thành đánh giá Test Ngày 3 cho `V4` và điền số liệu thật vào Bảng 4.4, 4.5, 4.6.
- [ ] Chèn đầy đủ hình minh họa (phân bố dữ liệu, kiến trúc ResNet50, giao diện IFML, biểu đồ V0–V4, Confusion Matrix, Grad-CAM) vào `Hinhve/`.
- [ ] Xóa hoặc thay thế toàn bộ ghi chú `\todo{...}` màu đỏ bằng văn phong học thuật hoàn chỉnh.
- [ ] Rà soát mục lục, danh mục hình/bảng và tài liệu tham khảo IEEE sau khi Recompile lần cuối trên Overleaf.
