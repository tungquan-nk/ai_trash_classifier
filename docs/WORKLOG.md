# EcoSort AI — Nhật Ký Tiến Độ & Handoff Context (`WORKLOG.md`)

> **Quy tắc bắt buộc cho mọi Agent / Conversation:**
> 1. **Đầu phiên:** Đọc file này cùng `docs/SPEC.md` và `docs/PLAN.md` để nắm trạng thái thực tế của code trước khi làm việc.
> 2. **Cuối phiên:** Ghi nối tiếp (append-only) một mục mới ở cuối file, **tối đa 10–15 dòng** gồm: *Branch/Commit, API & Files đã tạo/sửa, Điểm lệch Spec (nếu có), Kết quả test/build, Lưu ý cho mục tiếp theo*. Không chép dài dòng.

---

## Mục 0: Khởi tạo Spec, Thiết kế IFML & Kế hoạch (2026-12-05)
- **Branch hiện tại:** `model_ai` (tài liệu `docs/` vừa tạo trên workspace; mã nguồn FastAPI gốc nằm trên branch `backend`).
- **Tài liệu đã chốt trong `docs/`:**
  - `docs/SPEC.md`: V1 scope (React + Vite + Tailwind + `shadcn/ui` + `Montserrat` | FastAPI + SQLite + JWT). Bỏ Eco Points, CO₂, Waste Delivery, ví điểm; Khách chỉ cache 1 phiên gần nhất (không sync khi login); cho phép nhập số lượng/kg.
  - `docs/UI_DESIGN_IFML.md`: Sơ đồ IFML, Quy chuẩn giao diện (`#00C471`, mật độ `< 50%` ở Trang chủ, Top-3 fallback khi `confidence < 0.70`), Storyboard Desktop & Mobile.
  - `docs/PLAN.md` & `docs/CONVERSATION_PROMPTS.md`: Lộ trình 6 Mục + prompt chạy từng conversation.
- **Trạng thái Backend trên branch `backend`:** Đã có `GET /health` và `POST /api/predict` (`backend/API_CONTRACT.md`); **chưa có** Auth (`/api/auth/*`), Database/History (`/api/history/*`), và CORS.
- **Next step (Mục 1):** Tách nhánh mới từ branch `backend` (ví dụ `feat/fullstack-v1`), giữ nguyên `/api/predict`, và xây dựng Auth + SQLite + History API bằng TDD.

---

## Mục 1: Backend Foundation — Auth, SQLite & History API (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` tách từ `backend` (`c7fa070`, chưa commit; giữ nguyên `docs/`).
- **API đã thêm (giữ nguyên 100% `GET /health`, `POST /api/predict`):**
  - Auth JWT (`bcrypt` + `PyJWT` HS256): `POST /api/auth/register` (`201`/`409`), `POST /api/auth/login` (`200`/`401`), `GET /api/auth/me` (`200`/`401`).
  - History & Summary (Bearer JWT, phạm vi theo `user_id`): `POST /api/history` (`201`), `GET /api/history` (`period=week|month|year|all`, `waste_type`, `search` Unicode, `page`/`page_size`), `GET /api/history/summary` (`total_estimated_value`, `recyclable_rate`, `scrap_basket` loại trừ `trash`, `daily_series` hỗ trợ `tz_offset_minutes`), `DELETE /api/history/{id}` (`204`/`403`/`404`).
- **Files đã tạo/sửa:** Cập nhật `backend/API_CONTRACT.md`, `backend/requirements.txt`, `.gitignore`, `backend/app/core/config.py`, `backend/app/main.py`, `backend/tests/conftest.py`; tạo `database.py`, `pricing.py`, `security.py`, `time_utils.py`, `models/{user,history}.py`, `schemas/{auth,history}.py`, `services/{auth_service,history_service}.py`, `api/deps.py`, `api/routes/{auth,history}.py`, và 4 bộ test mới (`test_pricing.py`, `test_db_config.py`, `test_auth.py`, `test_history.py`).
- **Điểm lệch Spec / Quyết định kỹ thuật:** Dùng `bcrypt` trực tiếp thay `passlib[bcrypt]` (tương thích Python 3.13); `POST /api/history` luôn tính `estimated_value` phía server từ bảng đơn giá chuẩn (`0 < quantity <= 1,000,000`, `unit in ['item', 'kg']`); SQLite bật `PRAGMA foreign_keys=ON`, `busy_timeout=5000`, `WAL`; trả `403` khi xóa bản ghi của user khác và `404` khi không tồn tại.
- **Kết quả kiểm thử:** `pytest backend/tests -v` → **131 passed, 1 skipped** (`test_real_model.py`, mặc định skip khi không có `RUN_REAL_MODEL_TESTS=1`; `backend/ecosort.db` không bị tạo khi chạy test); đã smoke-test live `uvicorn` với ResNet-18 thật (`/health`, `/api/predict`, `/api/auth/*`, `/api/history/*`).
- **Lưu ý cho Mục 2:** Backend chạy bằng `.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000` (chú ý `--app-dir backend`, không phải `backend.app.main:app`); CORS mặc định mở cho `http://localhost:5173,http://127.0.0.1:5173`; Vite proxy `/api` và `/health` phải giữ nguyên multipart boundary.

---

## Mục 2: Frontend Foundation — React + Vite + Tailwind + shadcn/ui + Montserrat (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` (base commit `1cb4d26`, chưa commit; xóa hoàn toàn prototype HTML/CSS/JS cũ trong `frontend/`).
- **Cấu trúc & Files `frontend/` đã tạo:** React 19 + TypeScript strict (`DOM.Iterable`) + Vite 8 + Tailwind CSS v4 (`@tailwindcss/vite`) + `react-router-dom` + `lucide-react` + `shadcn/ui` (`base-nova` trên `@base-ui/react`: `button`, `card`, `badge`, `input`, `select`, `tabs`, `dialog`, `table`, `sonner` bỏ `next-themes`, đồng bộ chiều cao chạm `44px`/`h-11` & nhãn tiếng Việt); `index.html` nạp Google Fonts `Montserrat` (400–800); `src/index.css` cấu hình token `#00C471`, `#E6F9F0`, `#F8FAFC`, `#FFFFFF`, `#EF4444`, `#F59E0B`, `--radius: 1rem`; `src/components/layout/{AppLayout,TopNavbar,BottomDock,nav-items}` (Desktop Top Navbar + Mobile Bottom Dock 3 nút); `src/pages/{HomePage,ManagementPage,AccountPage}.tsx` & `src/App.tsx` (`/`, `/management`, `/account`).
- **Vite Proxy (`frontend/vite.config.ts`):** Proxy `/api` và `/health` → `http://127.0.0.1:8000` cho cả `server` và `preview` (`VITE_BACKEND_TARGET`), kèm plugin `Expect: 100-continue` riêng cho `POST /api/predict` để giữ nguyên multipart boundary và trả sạch HTTP `413` kể cả khi upload > `MAX_REQUEST_BYTES` (`11 MiB`), không bị `ECONNRESET`/`502`.
- **Kết quả kiểm thử/build:** `pytest backend/tests` → 131 passed, 1 skipped; `npm run lint` (`oxlint`) → 0 errors (3 warnings fast-refresh mặc định của shadcn `button/tabs/badge`); `npx tsc -b --noEmit` & `npm run build` → pass sạch lỗi; kiểm thử thật trên Chrome headless (`1280px`, `390px`, `320px`) xác nhận `Montserrat` load đủ, 0 console errors, 0 overflow ngang, `BottomDock` không đè nội dung (`gap >= 34px`), `TabsList`/`Input`/`Button` đúng `44px`, KPI header nằm ngang, chuyển tab/route & `sonner` toast hoạt động; live proxy dev + preview qua FastAPI ResNet-18 pass `200`/`400`/`401`/`413` (`10.5 MiB`, `11.5 MiB`, `15 MiB`)/`422`/`502`.
- **Lưu ý cho Mục 3:** `shadcn/ui` v4 dùng `@base-ui/react` (`Button` dùng prop `render` hoặc `buttonVariants()` thay cho `asChild` của Radix); `Input`, `SelectTrigger`, `TabsList`, `Button` đều mặc định `h-11` (`44px`); `Toaster` (`sonner`) đã gắn sẵn trong `AppLayout`; chạy dev Frontend bằng `cd frontend; npm run dev` song song với uvicorn port `8000`.

---

## Mục 3: Slice 1 — Trang chủ `/` (Scan & Lưu phiên cho Khách + Tài khoản) (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` (base commit `1cb4d26`, chưa commit; không sửa Backend vì rà soát `predictions.py`, `history.py`, `pricing.py` khớp 100% `backend/API_CONTRACT.md` và `docs/UI_DESIGN_IFML.md`).
- **Files đã tạo/sửa (`frontend/src/`):**
  - Core/API/Auth: `lib/wasteCatalog.ts` (6 lớp rác, đơn vị mặc định `item`/`kg`, đơn giá khớp `pricing.py`), `lib/guestCache.ts` (`localStorage` key `ecosort_guest_latest_session`, ghi đè đúng 1 phiên), `lib/api.ts` (`predictWasteImage` dùng `FormData` không tự set `Content-Type`, map lỗi `400`/`413`/`422`/`5xx` chung, `getCurrentUser`, `createHistory`, `getLatestHistory`), `lib/auth-context.ts` & `lib/auth.tsx` (`AuthProvider` đọc `ecosort_auth_token` + validate `/api/auth/me`).
  - Scanner UI & Layout: `features/scanner/{StatusBanner,RecentSessionCard,UploadTab,LiveCameraTab,ScanResultAndSaveCard}.tsx`, cập nhật `pages/HomePage.tsx`, `App.tsx`, `components/layout/TopNavbar.tsx`.
- **Tính năng đã hoàn thiện:** Banner phân biệt **Chế độ Khách** vs **Đã đăng nhập**; 2 tab **Tải ảnh lên** (kéo thả + chọn file + fallback ảnh hỏng) & **Chụp Live** (WebRTC camera + chụp JPEG + fix race condition StrictMode/reset + fallback lỗi camera), tách biệt lỗi/kết quả giữa 2 tab; hiển thị kết quả AI kèm chọn Top 2–3 khi `confidence < 0.70`, xử lý tường minh nhãn lạ (không tự đổi sang `trash`); Form số lượng/kg tự gợi ý đơn vị, gợi ý lỗi real-time, cắt tên file `<= 255` ký tự, chặn lưu trùng sau khi đã lưu; Lưu ghi đè 1 phiên Khách hoặc gọi `POST /api/history` (tách biệt hoàn toàn cache Khách, gặp `401` tự xóa token về `/account`).
- **Kết quả kiểm thử/build:** `pytest backend/tests` → 131 passed, 1 skipped; `npx tsc -b --noEmit`, `npm run lint` (`oxlint`, 0 errors / 0 warnings mới), `npm run build` → pass sạch; E2E thật trên Edge headless (22/22 assertions pass; đã kiểm tra trực quan screenshot Desktop `1280px` & Mobile `390px`, 0 overflow tại `1280/390/320px`, 0 console/page errors) qua Vite proxy + FastAPI ResNet-18 pass: drag-and-drop `DataTransfer` & WebRTC live capture `POST /api/predict` (`200`), lỗi thật `400` (ảnh hỏng & 0 byte) + `413` (`>11 MiB`), mock `422`/`500`/`503` (0 kết quả giả), `confidence < 0.70` Top-3, nhãn lạ, filename `>255` ký tự, chặn lưu trùng, và luồng User thật (`POST /api/history` `201`, không dính cache Khách, `401` → `/account`).
- **Lưu ý cho Mục 4:** `AuthProvider` (`src/lib/auth.tsx`) và `useAuth()` (`src/lib/auth-context.ts`, key `ecosort_auth_token`) đã gắn sẵn ở `App.tsx` + `TopNavbar` + `HomePage`; Mục 4 (`/account`) chỉ cần thêm `login`/`register` vào `src/lib/api.ts`, gọi `setSession(access_token, user)` khi đăng nhập/đăng ký (tuyệt đối không đụng `guestCache.ts`) và `clearSession()` khi đăng xuất.

---

## Mục 4: Slice 2 — Trang Tài khoản `/account` (JWT Auth & Hồ sơ) (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` (base commit `1cb4d26`, chưa commit; đã rà soát `backend/app/api/routes/auth.py` và `backend/app/schemas/auth.py` khớp 100% `backend/API_CONTRACT.md` mục 13, không sửa Backend).
- **Files đã tạo/sửa (`frontend/src/`):**
  - `lib/api.ts`: thêm `loginUser` (`POST /api/auth/login`), `registerUser` (`POST /api/auth/register`), `AuthTokenResponse`, kiểm tra cấu trúc JSON runtime (`isValidAuthUser`, `isValidAuthTokenResponse`) và map lỗi `400`/`401`/`409`/`422`/`5xx`.
  - `features/account/`: tạo `validation.ts` (email, mật khẩu `>= 6` ký tự và `<= 72` byte UTF-8 khớp `bcrypt`, xác nhận mật khẩu, họ tên `<= 100` ký tự), `AuthErrorAlert.tsx`, `PasswordInput.tsx`, `LoginForm.tsx`, `RegisterForm.tsx` (kèm nút chuyển sang Đăng nhập điền sẵn email khi `409`), `ProfileCard.tsx`; cập nhật `pages/AccountPage.tsx` theo IFML `<<XOR>>` (Skeleton loading / Tabs Đăng nhập-Đăng ký / Hồ sơ + Đăng xuất).
- **Kết quả kiểm thử/build:** `pytest backend/tests` → 131 passed, 1 skipped; `npm run lint` (`oxlint`, 0 errors / 0 warnings mới), `npx tsc -b --noEmit`, `npm run build` → pass sạch lỗi; E2E thật trên Edge headless + FastAPI & Vite proxy pass toàn bộ luồng: validation client, Đăng ký `201` → Hồ sơ, cô lập hoàn toàn không đồng bộ cache Khách lên DB (`total: 0`), F5 giữ phiên qua `/api/auth/me`, Đăng xuất về Khách, trùng email `409` → chuyển Đăng nhập, sai mật khẩu `401`, Đăng nhập `200` → F5 → Đăng xuất; 0 lỗi JS/console, 0 overflow ngang ở `320/390/768/1280px` và đã kiểm tra trực quan screenshot Desktop + Mobile.
- **Lưu ý cho Mục 5:** Trang `/management` dùng `useAuth()` (`token`, `isAuthenticated`, `isLoading`, `clearSession`) để hiển thị màn hình nhắc đăng nhập khi là Khách hoặc gọi `GET /api/history` & `GET /api/history/summary` (nên truyền `tz_offset_minutes = -new Date().getTimezoneOffset()`) và `DELETE /api/history/{id}`; khi nhận `401` thì gọi `clearSession()` để chuyển hướng về `/account`.

---

## Mục 5: Slice 3 — Trang Quản lý `/management` (KPI, Bộ lọc, Giỏ ve chai, Biểu đồ & Lịch sử) (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` (base commit `1cb4d26`, chưa commit; đã rà soát `backend/app/api/routes/history.py`, `history_service.py`, `schemas/history.py` khớp 100% logic tính tổng tiền tiết kiệm và gom Giỏ ve chai loại trừ `trash`, không sửa Backend).
- **Files đã tạo/sửa (`frontend/src/`):**
  - `lib/api.ts`: thêm `getHistoryList`, `getHistorySummary`, `deleteHistoryItem`, các kiểu `HistoryPeriod`, `ScrapBasketItem`, `DailySeriesPoint`, `HistorySummaryResponse`, và map lỗi `403`/`404`.
  - `features/management/`: tạo `formatters.ts`, `GuestGateCard.tsx` (nhắc đăng nhập khi là Khách), `KpiSummaryGrid.tsx` (3 KPI), `ManagementFilterBar.tsx` (Tabs `Tuần/Tháng/Năm/Tất cả`, Select loại rác, tìm kiếm debounced), `ScrapBasketCard.tsx` (Giỏ ve chai loại trừ `trash`), `SavingsOverviewChart.tsx` (chuyển đổi biểu đồ theo ngày / theo loại rác), `HistoryListSection.tsx` (Table Desktop + Card list Mobile + phân trang), `HistoryDetailDialog.tsx` (Modal chi tiết + xác nhận 2 bước xóa phiên); hoàn thiện `pages/ManagementPage.tsx`.
- **Kết quả kiểm thử/build:** `pytest backend/tests` → 131 passed, 1 skipped (`backend/ecosort.db` không phát sinh); `npm run lint` (`oxlint`, 0 errors / 0 warnings mới), `npx tsc -b --noEmit`, `npm run build` → pass sạch; E2E thật trên Edge headless + FastAPI & Vite proxy pass toàn bộ (0 errors): Guest gate, 3 KPI (`16.150 đ` / `5 lần` / `80,0%`), Giỏ ve chai 4 nhóm (loại trừ `trash`), chuyển chế độ biểu đồ, lọc `Tuần` (`10.150 đ`), lọc `waste_type=plastic`, tìm kiếm Unicode `"thùng carton"`, Modal chi tiết + xóa `204` cập nhật tức thì KPI (`13.750 đ`) & Giỏ ve chai, và layout Desktop Table / Mobile Card không tràn ngang ở `320/390/768/1280px`.
- **Lưu ý cho Mục 6:** Chạy full E2E toàn hệ thống (Desktop `1280x800` & Mobile `390x844`), rà soát bảo mật/WCAG, cấu hình route-level code splitting giảm chunk `>500 kB`, cấu hình FastAPI serve `frontend/dist` cho chế độ 1 lệnh, và commit sạch trên `feat/fullstack-v1`.

---

## Mục 6: E2E Audit, Bảo mật, Accessibility & Chế độ chạy 1-lệnh (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` (base commit `1cb4d26`, sẵn sàng để commit nguyên trạng sạch sẽ).
- **Files đã tạo/sửa:**
  - Backend & Launcher: `backend/app/core/config.py` (`FRONTEND_DIST_DIR`), `backend/app/main.py` (`SecurityHeadersMiddleware`, cảnh báo dev `JWT_SECRET_KEY`, `mount_frontend_static` phục vụ `frontend/dist` + chặn path traversal + giữ JSON `404` cho `/api/*`), `backend/API_CONTRACT.md` (mục 16), `run_server.py` (thay prototype cũ bằng launcher 1-lệnh `uvicorn`), `backend/tests/test_static_serving.py`.
  - Frontend (A11y & Performance): `frontend/src/App.tsx` (lazy-load `ManagementPage` & `AccountPage`), `frontend/src/index.css` (`prefers-reduced-motion`), nâng tap target Mobile `>= 44px` tại `TopNavbar.tsx`, `RecentSessionCard.tsx`, `HomePage.tsx`, `AccountPage.tsx`, `PasswordInput.tsx`, `ManagementFilterBar.tsx`, `SavingsOverviewChart.tsx`, `HistoryListSection.tsx`, `UploadTab.tsx`, `LiveCameraTab.tsx`.
- **Kết quả kiểm thử cuối cùng:** `pytest backend/tests -v` → **134 passed, 1 skipped** (`test_real_model.py`, `backend/ecosort.db` không phát sinh); `npm run lint` (`0 errors`), `npx tsc -b --noEmit` (`0 errors`), `npm run build` (`pass`), `npm audit --omit=dev` (`0 vulnerabilities`); E2E single-origin trên Edge headless (CDP) + ResNet-18 thật + smoke test `run_server.py` pass toàn bộ Desktop `1280x800` & Mobile `390x844` (Khách, Đăng ký/Đăng nhập không dính cache Khách, lưu DB, lọc `Tuần/Tháng/Năm/Tất cả`, Xóa phiên, 0 lỗi Console/Network, 0 tràn ngang, 0 tap target Mobile `< 44px`).
- **Cách chạy 1-lệnh & Ghi chú bàn giao:** Chạy `cd frontend && npm run build` (một lần) rồi chạy `.venv\Scripts\python.exe run_server.py` tại root (hoặc `uvicorn app.main:app --app-dir backend --host 127.0.0.1 --port 8000`) và mở `http://127.0.0.1:8000`. Khi deploy thực tế bắt buộc đặt biến môi trường `JWT_SECRET_KEY` mạnh (>= 32 ký tự).

---

## Cập nhật Model: Chuyển mặc định sang ResNet50 V2 (`resnet50_v2_best.pth`) (2026-12-05)
- **Branch/Base:** `feat/fullstack-v1` (copy `checkpoints/resnet50_v2_best.pth` và `artifacts/resnet50_v2_classes.json` từ `model_ai`, chưa commit).
- **Files đã sửa:** `backend/app/core/config.py` (thêm `MODEL_ARCH` mặc định `resnet50`, đổi `DEFAULT_MODEL_CHECKPOINT_PATH` → `checkpoints/resnet50_v2_best.pth`, `DEFAULT_MODEL_CLASSES_PATH` → `artifacts/resnet50_v2_classes.json`), `backend/app/services/classifier.py` (khởi tạo model theo `config.MODEL_ARCH`, hỗ trợ `resnet50` & `resnet18`), `backend/app/main.py` (cập nhật mô tả OpenAPI), `frontend/src/features/scanner/UploadTab.tsx` & `frontend/src/pages/HomePage.tsx` (cập nhật nhãn UI `ResNet-50` + rebuild `frontend/dist`), và tests (`test_model_config.py`, `test_model_lifecycle.py`, `test_real_model.py`).
- **Kết quả kiểm thử:** `.venv\Scripts\python.exe -m pytest backend/tests -v` → **137 passed, 1 skipped** (`test_real_model.py` skip do không có `datasets/split_v2/test`); `npx tsc -b --noEmit` & `npm run build` pass; smoke test trực tiếp `ClassifierService().load()` & `predict()` với `checkpoints/resnet50_v2_best.pth` thật trên `cuda` trả về 6 classes & Top-3 predictions bình thường.

---

## Bổ sung tài liệu Backend & Push `feat/fullstack-v1` (2026-12-06)
- **Files đã tạo:** `backend/DEVELOPMENT.md` (hướng dẫn cấu trúc `backend/app/`, chạy uvicorn/`run_server.py` trên Windows, bảng biến môi trường, quy trình thêm endpoint/model/service và chạy `pytest`).
- **Git:** Commit toàn bộ thay đổi trên `feat/fullstack-v1` và push lên `origin/feat/fullstack-v1`.

---

## Tinh gọn Trang chủ `/` & Đồng bộ ResNet-50 + Luồng Khách `sessionStorage` (2026-12-06)
- **Branch/Base:** `feat/fullstack-v1` (base commit `a419efe`, chưa commit).
- **Đồng bộ ResNet-50:** Cập nhật nốt các tham chiếu model chính sang `ResNet-50` (`checkpoints/resnet50_v2_best.pth`, `artifacts/resnet50_v2_classes.json`) tại `backend/tests/test_inference.py`, `backend/API_CONTRACT.md`, `backend/README.md`, `docs/SPEC.md` và `docs/PLAN.md` (vẫn giữ tùy chọn `MODEL_ARCH=resnet18`).
- **Trang chủ `/` & Luồng Khách mới (`frontend/src/`):**
  - `pages/HomePage.tsx`: bỏ `StatusBanner.tsx` và `RecentSessionCard.tsx` (đã xóa cả 2 file); đặt **Khung quét AI** lên trên cùng (đặc biệt trên Mobile); đặt **Chụp Live** làm tab mặc định và đứng trước **Tải ảnh lên**; thêm nút **"Xem phiên lưu gần đây"** (`/management`) cho User đã đăng nhập.
  - `lib/wasteCatalog.ts`, `lib/guestCache.ts`, `features/scanner/GuestScanResultCard.tsx`, `ScanResultAndSaveCard.tsx`: Khách không còn form nhập số lượng/kg mà hiển thị loại rác AI nhận diện + câu gợi ý tiết kiệm ví dụ cố định + nút đăng nhập; lưu tạm kết quả bằng `sessionStorage` (`ecosort_guest_latest_scan`, giữ khi chuyển tab trong app, tự xóa khi đóng tab trình duyệt).
- **Kết quả kiểm thử:** `.venv\Scripts\python.exe -m pytest backend/tests -v` → **137 passed, 1 skipped**; `npm run lint` (`0 errors`), `npm run build` (`pass`); E2E Edge headless trên FastAPI single-origin (`ResNet-50` thật) pass toàn bộ Desktop `1280x800` & Mobile `390x844` (0 lỗi Console/Network, 0 tràn ngang, 0 tap target Mobile `< 44px`).


---

## Tích hợp Model `resnet50_baseline` (10 lớp) & Hợp nhất vào `main` (2026-12-16)
- **Git/Branch:** Hợp nhất `main` (`5ef646b`) với `feat/fullstack-v1` (`2cb946a`) qua nhánh `integrate/resnet50-baseline`, dọn các checkpoint/artifact cũ (`resnet18_*`, `resnet50_v2_*`, `artifacts/`, `datasets/split_v2/`, script train cũ) và gộp `.gitignore`, `requirements.txt`, `README.md`.
- **Backend (`backend/`):**
  - Tạo `results/resnet50_baseline/classes.json` (10 lớp); cập nhật `app/core/config.py`, `app/services/classifier.py`, `app.py` để mặc định nạp `checkpoints/resnet50_baseline/best.pth` (head MLP `2048 -> 128 -> ReLU -> Dropout(0.2) -> 10`, dict `ckpt["model"]`, preprocessing `Resize((400, 400), BILINEAR)` + ImageNet RGB).
  - Cập nhật `app/core/pricing.py` & `backend/API_CONTRACT.md` cho 10 lớp: giữ 5 nhóm tái chế cũ, thêm `clothes` (`2.000 đ/cái`, `5.000 đ/kg`, `recyclable=True`) & `shoes` (`3.000 đ/đôi`, `4.000 đ/kg`, `recyclable=True`), xếp `battery` & `biological` (`0 đ`, `recyclable=False`, loại trừ khỏi Giỏ ve chai).
  - Cập nhật & chạy `test_model_config.py`, `test_model_lifecycle.py`, `test_inference.py`, `test_real_model.py`, `test_pricing.py`, `test_history.py` (**154 passed, 1 skipped**).
- **Frontend (`frontend/`):** Đồng bộ `lib/wasteCatalog.ts` (10 lớp + `WasteStatusBadge.tsx` phân biệt Tái chế/Thu gom, Pin nguy hại, Rác hữu cơ, Rác thường), `formatters.ts`, `HomePage.tsx`, `GuestScanResultCard.tsx`, `ScanResultAndSaveCard.tsx`, `HistoryDetailDialog.tsx`, `ScrapBasketCard.tsx`; `npm run lint` (`0 errors`), `npx tsc -b --noEmit` & `npm run build` pass.


---

## Tạo Mẫu Báo Cáo Chung LaTeX (`report/`) & Task Breakdown (`tasks/`) (2026-12-16)
- **Branch/Trạng thái:** `main` (chỉ thêm tài liệu báo cáo & checklist; không sửa code `backend/`, `frontend/`, `configs/`, `results/`).
- **Files đã tạo:**
  - Bộ mẫu LaTeX (`subfiles`, tương thích Overleaf `pdflatex`) chuyển thể từ `SOICT_DATN_Application_VIE_Template` + mẫu môn học: `report/BaoCao_AI.tex`, `report/Bia.tex`, `report/Bia_lot.tex`, `report/Tu_viet_tat.tex`, `report/Danh_sach_tai_lieu_tham_khao.bib`, `report/README.md`, `report/Hinhve/.gitkeep` và 8 subfiles `report/Chuong/{0_1,0_2,1..6}_*.tex`.
  - Kế hoạch & checklist thực thi: `tasks/plan.md`, `tasks/todo.md`.
- **Cấu trúc & Định vị:** Khung xương nhẹ 6 chương phủ đủ 7 mục thầy yêu cầu + bảng phân công công việc; định vị **V0 là Baseline SOTA tái lập theo Kunwar (2026)**, **V1–V4 là các bản cải tiến đối chứng**, tách bạch bảng Validation và bảng Test/SOTA.
- **Kiểm tra:** Script `.venv\Scripts\python.exe` rà soát 12 file `.tex`, 9 mục `.bib`, 17 thuật ngữ (`0 errors`: cân bằng ngoặc/môi trường, đủ khóa `\cite`, `\subfile`, không lỗi `&` hay chuỗi mẫu ĐATN cũ; chưa biên dịch PDF cục bộ do máy không cài `pdflatex`).

---

## Sửa lỗi BibLaTeX UTF-8, sửa tràn lề toàn bộ 15 bảng & đồng bộ chuẩn SOICT (2026-12-16)
- **Nguyên nhân đã xử lý:** `BaoCao_AI.tex` dùng `backend=bibtex` gây lỗi cắt byte ký tự `Đ` (`Đỗ Tiến Dũng`) khi rút gọn tên tác giả; toàn bộ bảng cũ dùng cột `l`/`c` hoặc `tabularx` thiếu cột `X` nên tràn lề phải `15.0 cm`, và `tab:sota_comparison` trộn `\midrule` làm đứt kẻ dọc.
- **Files đã cập nhật:** `report/BaoCao_AI.tex` (đổi sang `backend=biber`, thêm `makecell` + `ragged2e` + cột `L/C/P/M`, ẩn số trang đến hết Tóm tắt theo chuẩn SOICT), `report/Bia.tex`, `report/Bia_lot.tex`, `report/Chuong/{0_1,1..5}_*.tex` (chuyển cả 15 bảng sang `tabularx` khổ dọc `\small`/`\footnotesize` + `\makecell` + `\hline` và bổ sung gợi ý Mở đầu/Kết chương), `report/README.md`.
- **Kiểm tra:** Script `.venv\Scripts\python.exe` rà soát 12 file `.tex` và 15 bảng `tabularx` → **0 lỗi** (mọi bảng còn `4.32–10.88 cm` cho cột `L` co giãn, chuẩn `backend=biber`).

---

## Soạn Kịch Bản Slide Chi Tiết (`report/SLIDE_SCRIPT.md`) (2026-12-16)
- **Tài liệu đã đối chiếu:** Đọc trực tiếp Google Sheet `Checklist 2 người – 3 ngày` (21 task `T01–T21`: xong đến `T14` chọn V4 trên Val; chưa làm `T17` Test V4, `T10/T18` OOD & latency, `T11` Grad-CAM, `T21` thay V4 lên web) cùng `log.md`, `results/day2_comparison.csv`, `results/day2_class_f1.csv`, `results/resnet50_baseline/test_metrics.json`.
- **Files đã tạo:** `report/SLIDE_SCRIPT.md` (25 slide chính + 5 slide Q&A phản biện cho 1 người trình bày + Live Demo web EcoSort AI, phủ đủ 7 yêu cầu giảng viên, trỏ 5 biểu đồ PNG sẵn có trong `results/`, tách bạch số Validation V4 với Test V0 & Kunwar 2026).
- **Kiểm tra:** Script `.venv\Scripts\python.exe` xác nhận đủ 25 slide + 5 Q&A, 7 mục giảng viên, 15 đường dẫn file cục bộ hợp lệ → **0 errors**.

---

## Tái cấu trúc Báo cáo LaTeX & Kịch bản Slide theo trục Phân tích – Tái lập – Cải tiến SOTA (2026-12-16)
- **Định hướng mới:** Đặt nghiên cứu SOTA làm xương sống cho cả `report/` lẫn `report/SLIDE_SCRIPT.md` (~85% AI/SOTA: Phân tích Kunwar 2026 & 4 khoảng trống → Tái lập V0 PyTorch & xác thực Test `92,72%` → Chẩn đoán 71 lỗi & độ nhạy sáng `plastic` → Cải tiến V1–V4 → So sánh SOTA), hạ Web App EcoSort AI thành phần minh họa triển khai/demo mô hình (~10–15%).
- **Files đã cập nhật/thay thế:** Xóa `4_Kien_truc_he_thong.tex` & `5_Ket_qua_va_so_sanh_SOTA.tex`; cập nhật `BaoCao_AI.tex`, `0_2_*`, `1_*`, `2_*`, `3_*`, `6_*`, `README.md`; tạo mới `4_Ket_qua_va_so_sanh_SOTA.tex` & `5_Kien_truc_va_demo_he_thong.tex`; viết lại `SLIDE_SCRIPT.md` (25 slide + 5 Q&A).
- **Kiểm tra:** Script `.venv\Scripts\python.exe` xác nhận 12 file `.tex`, 18 bảng `tabularx` (khổ dọc `<= 15 cm`, `backend=biber`), 25+5 slide và 13 đường dẫn tham chiếu hợp lệ → **0 errors**.

---

## Chuẩn bị công cụ OOD (T10) & Benchmark V0 (T18) trên `feat/ood-benchmark-v0` (2026-12-17)
- **Branch/Base:** `feat/ood-benchmark-v0` tách từ `main` (`b4a8099`, chưa commit).
- **Files đã tạo:** `scripts/prepare_ood_manifest.py` (khởi tạo 10 thư mục lớp trong `datasets/ood_vn_test/`, kiểm tra ảnh lỗi & sinh `manifest.csv` kèm SHA-256), `scripts/benchmark_model.py` (đo model size, latency batch=1 CPU/CUDA, đọc `emissions.csv` và đánh giá OOD khi có ảnh), `docs/OOD_BENCHMARK_GUIDE.md`.
- **Kết quả kiểm thử:** Chạy `.venv\Scripts\python.exe scripts\prepare_ood_manifest.py --init-dirs` (tạo 10 thư mục lớp) và `.venv\Scripts\python.exe scripts\benchmark_model.py --run v0 --warmup 5 --runs 20` trên CPU (`PyTorch 2.15.0+cpu`): V0 `90.968 MiB` (`23,771,594` params), latency forward `88.842 ms` (`11.26 FPS`), preprocess+forward `88.148 ms` (`11.34 FPS`), OOD `pending_dataset` (0 ảnh); kết quả lưu tại `results/benchmark/resnet50_baseline/`.
- **Lưu ý bước tiếp theo:** Chép bộ ảnh OOD vào `datasets/ood_vn_test/<10_classes>/`, chạy lại `prepare_ood_manifest.py` và `benchmark_model.py --run v0` (và `--run v4` nếu cần) để có bảng OOD đầy đủ.

---

## Hoàn thành toàn bộ tác vụ Người hỗ trợ (T10, T11, T13, T18, T19) trên `feat/ood-benchmark-v0` (2026-12-17)
- **T10 (OOD Dataset):** Cài `pillow-heif 1.9.0` (`--no-deps`) để đọc `.HEIC`; `scripts/prepare_ood_manifest.py` xác nhận **71 ảnh hợp lệ** đủ 10 lớp trong `datasets/ood_vn_test/manifest.csv`.
- **T11 (Grad-CAM):** Tạo `scripts/visualize_gradcam.py` (tương thích V0–V4, hỗ trợ `.HEIC` & EXIF); xuất **15 hình Grad-CAM** các ca sai của V0 tại `results/gradcam/resnet50_baseline/`.
- **T13 (Nhánh mở rộng V0):** Tạo `src/train_resnet50_v0_se.py` (ResNet50 V0 + `SEBlock` + `AdamW`/`CosineAnnealingLR`); chạy `--sanity` trên CPU pass (`0.94s`, `results/resnet50_v0_se_prototype/sanity_result.json`); không train full vì máy không có CUDA.
- **T18 (Benchmark & OOD):** Chạy `scripts/benchmark_model.py` trên 71 ảnh OOD (CPU): **V0** (`54.93%` Acc, `52.37%` Macro F1, `134.675 ms` fwd, `90.968 MiB`) vs **V4** (`56.34%` Acc, `53.77%` Macro F1, `133.246 ms` fwd, `0.043424 kWh`).
- **T19 (App V0):** `ClassifierService` (`backend/app/services/classifier.py`) load V0 (10 lớp) và dự đoán pass 10/10 ảnh OOD `.jpg`; `pytest backend/tests` chưa chạy hết do `.venv` thiếu `sqlalchemy`.

---

## Đánh giá và tích hợp V4 trên `feature/resnet50-day3` (2026-12-16)
- Khóa V4 epoch 17 bằng validation. Test 1.236 ảnh cho 7 mô hình, xác minh 8.652 dự đoán. V4 đạt 95,71% accuracy và 95,12% macro F1.
- Cập nhật checkpoint FastAPI và Streamlit, giữ nguyên kiến trúc và thứ tự 10 lớp. 157 kiểm thử backend đạt, gồm upload V0/V4 và đối chiếu top 3 với PyTorch.
- Đo độ trễ FP32 batch 1, tạo Grad-CAM cho 12 ca validation, cập nhật Chương 5 và hướng dẫn trong `results/day3_summary.md`.
- Chưa có ảnh OOD độc lập. Đã kiểm tra logic manifest bằng dữ liệu thử. Chưa biên dịch LaTeX hoặc chạy kiểm thử giao diện React trên trình duyệt.

---

## Đồng bộ Báo cáo & Kịch bản Slide theo Tiến độ Ngày 3 (2026-12-17)
- **Đối chiếu tiến độ:** Khớp Google Sheet (`17/21` Đã làm) và các kết quả đã gộp trên `main` (`5e00bce`: Test 7 mô hình `1.236` ảnh với `V4` `95,71% Acc / 95,12% Macro F1`, Grad-CAM `5/12`, benchmark `11,39 ms` GPU / `133,97 ms` CPU, tích hợp `V4` với `157` tests, prototype SE CPU, còn chờ ảnh OOD `T10/T18`).
- **Files đã cập nhật:** Giữ nguyên `report/Chuong/4_Ket_qua_va_so_sanh_SOTA.tex` & 3 ảnh `day3_*.png` của Phú; đồng bộ khung `0_1_*`, `0_2_*`, `1_*`, `2_*`, `3_*`, `5_*`, `6_*` và `report/README.md` sang tiến độ Ngày 3; nâng cấp `report/SLIDE_SCRIPT.md` (26 slide chính + 5 Q&A) với đầy đủ số liệu & hình ảnh Ngày 3.
- **Kiểm tra:** Script `.venv\Scripts\python.exe` xác nhận `4_Ket_qua_va_so_sanh_SOTA.tex` nguyên vẹn, 12 file `.tex` / 16 bảng `tabularx` hợp lệ (`backend=biber`), 26+5 slide & 26 đường dẫn tham chiếu tồn tại → **0 errors**.

---

## Tái cấu trúc Kịch bản Slide thành 9 Chương + 1 Phụ lục Q&A (2026-12-17)
- **Phạm vi:** Giữ nguyên toàn bộ 12 tệp LaTeX (`report/*.tex`) theo bố cục 6 chương chuẩn SOICT; tái cấu trúc `report/SLIDE_SCRIPT.md` thành **9 Chương** (1. Bài toán & Lý thuyết AI → 2. Phân tích SOTA Kunwar 2026 → 3. Dữ liệu đầu vào → 4. Phương pháp tái lập V0, chẩn đoán lỗi & Ablation → 5. Mô hình ResNet50 + 2-stage FT & Frozen BN → 6. Kết quả đánh giá toàn diện → 7. So sánh với SOTA → 8. Kiến trúc hệ thống & Live Demo V4 → 9. Kết luận & Hướng phát triển) + **1 Phụ lục Q&A** (`26` slide nội dung chính không chèn slide trắng ngăn chương + `5` Q&A) và cập nhật `report/README.md`.
- **Kiểm tra:** Script `.venv\Scripts\python.exe` xác nhận đủ 9 chương, 1 phụ lục, `26+5` slide và `26/26` đường dẫn cục bộ tham chiếu tồn tại → **0 errors**.

---

## Tái cấu trúc Báo cáo & Slide theo định vị Giả lập Baseline V0 (400×400) + Cơ sở lý thuyết (2026-12-17)
- **Phát hiện mâu thuẫn Paper vs Code:** Văn bản bài báo *Kunwar (2026)* nêu `Original` / `256×256` / `384×384` và ghi *"without augmentation"*, nhưng mã nguồn thực nghiệm công khai của tác giả (`eddeaaaa`) đọc `Original`, resize thẳng về `400×400` và áp dụng tăng cường hình học; đồng thời khác framework (Keras T4×2 vs PyTorch RTX 3050), tập chia và không rõ Macro/Weighted F1 ở Bảng 2.
- **Định hướng tái cấu trúc:** Định vị **V0** là *Baseline giả lập theo mã nguồn và dữ liệu gốc của tác giả (`400×400`, `CAP=1000`)* trên bộ chia khóa 0 rò rỉ; đối chứng trực tiếp toàn bộ chuỗi cải tiến **V1a–V4** với **V0** thay cho so sánh số liệu Bảng 2 trong bài báo; bổ sung đầy đủ cơ sở lý thuyết AI/DL (PEAS, Learning Agent, $(T,P,E)$, CNN/ResNet50 Bottleneck, Transfer Learning, 2-stage FT + Frozen BN, AMP/Grad-Accum/Adam/CE/WCE/Augmentation, Macro F1/Bootstrap/Grad-CAM).
- **Files đã cập nhật:** `report/BaoCao_AI.tex`, `Bia.tex`, `Bia_lot.tex`, `Tu_viet_tat.tex` (+8 thuật ngữ), `Danh_sach_tai_lieu_tham_khao.bib` (+4 trích dẫn), `Chuong/0_1_*`, `0_2_*`, `1_*` (viết đầy đủ lý thuyết + công thức), `2_*` (điền đủ Bảng 10 lớp & giải thích `400×400`), `3_*` (bảng đối chiếu 3 cột Paper vs Code vs V0), `4_*` (giữ nguyên Mục 4.1–4.4 & 4.6 của Phú, thay Mục 4.5 bằng bảng đối chứng `V1a–V4` vs `V0`), `5_*`, `6_*`, `README.md` và `SLIDE_SCRIPT.md` (9 chương + 6 Q&A, dành riêng Ch. 2 cho Cơ sở lý thuyết).
- **Kiểm tra:** `.venv\Scripts\python.exe` kiểm tra 12 file `.tex`, 16 bảng `tabularx` (`<= 12 cm` fixed+pad, `backend=biber`), `26+6` slide và 24 đường dẫn tham chiếu → **0 errors**.

---

## Viết lại Kịch bản Slide Dạng Cẩm Nang Văn Xuôi Đầy Đủ & Chuẩn Trích Dẫn IEEE (2026-12-17)
- **Mục tiêu:** Nâng cấp `report/SLIDE_SCRIPT.md` thành tài liệu tự học và làm slide chi tiết bằng văn xuôi cho người mới học Deep Learning (giải thích trực giác → công thức → dịch từng ký hiệu), đồng bộ trích dẫn chuẩn IEEE `[1]`–`[19]` với `report/Danh_sach_tai_lieu_tham_khao.bib`.
- **Files đã cập nhật:** `report/Danh_sach_tai_lieu_tham_khao.bib` (bổ sung 6 mục chuẩn: `kunwar2026repo`, `lin2014nin`, `paszke2019pytorch`, `efron1979bootstrap`, `hu2018senet`, `codecarbon2024`), `report/README.md` và `report/SLIDE_SCRIPT.md` (thêm Từ điển thuật ngữ DL dễ hiểu, cấu trúc 5 phần rõ cho toàn bộ `26` slide chính + `6` Q&A, tách rõ nguồn học thuật IEEE và nguồn nội bộ repo).
- **Kiểm tra:** `.venv\Scripts\python.exe` xác nhận `19` khóa `.bib` hợp lệ, đủ `32` slide (`26 + 6`), `19/19` trích dẫn `[1]`–`[19]` khớp hai chiều, `49` đường dẫn tệp cục bộ tồn tại → **0 errors**.
