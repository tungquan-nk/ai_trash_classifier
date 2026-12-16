# Hướng dẫn cho agent làm việc với ResNet50

## Khi bắt đầu phiên hoặc sau khi cập nhật mã

1. Đọc [log.md](log.md) từ mục **Bàn giao hiện tại** trước khi sửa mã hoặc chạy lệnh huấn luyện. Nếu người dùng nói “tiếp tục”, đối chiếu yêu cầu với bước tiếp theo trong nhật ký.
2. Kiểm tra `git status --short --branch` và các tệp thực tế trên máy. Giữ nguyên thay đổi của người khác. Nếu nhật ký và trạng thái thực tế khác nhau, xác minh bằng lịch sử chạy và checkpoint trước khi tiếp tục.
3. Với thực nghiệm, đọc [cấu hình ngày 1](configs/day1.md) và [hướng dẫn ngày 2](configs/day2.md). Các thư mục bị Git bỏ qua có thể thiếu trên máy mới. Việc pull mã không tự khởi động huấn luyện.

## Khi làm thực nghiệm

- Dùng cấu hình và cách chia dữ liệu đã khóa. Chỉ chạy một tác vụ huấn luyện trên GPU tại một thời điểm. Kiểm tra thư mục đích trước khi chạy để giữ các checkpoint cũ.
- Phân biệt chạy thử `--sanity`, huấn luyện đầy đủ, đánh giá validation và đánh giá test. Chọn chiến lược bằng macro F1 trên validation, sau đó xét accuracy và từng lớp. Giữ test cho đánh giá cuối.

## Khi bàn giao

- Sau mỗi STEP hoặc thay đổi ảnh hưởng đến lần chạy tiếp theo, cập nhật **Bàn giao hiện tại** trong `log.md`. Ghi ngày, việc đã kiểm chứng, kết quả, đường dẫn, giới hạn và bước tiếp theo. Giữ các mốc trước trong lịch sử. Ghi rõ nếu công việc còn dở hoặc kết quả chỉ có trên máy chạy.
- Sau mỗi STEP thực nghiệm hoàn thành, cập nhật **cùng một Google Docs bằng tiếng Việt**. Đọc địa chỉ trong `configs/report.local.md` trên máy đã cấu hình. Giữ tệp này và liên kết riêng ngoài Git.
- Đọc báo cáo trước khi sửa. Cập nhật ngày, tiến độ và mục STEP tương ứng. Nếu đã có mục đó, bổ sung tại chỗ và giữ các lần chạy trước để so sánh. Ghi kết quả đã kiểm chứng, tệp đầu ra, hạn chế, bước tiếp theo và tập dữ liệu dùng để đánh giá. Đọc lại để xác nhận.
- Nếu thiếu địa chỉ hoặc quyền ghi, vẫn cập nhật `log.md`, ghi rõ phần chưa đồng bộ và báo cho người dùng. Không tự tạo tài liệu thay thế.
