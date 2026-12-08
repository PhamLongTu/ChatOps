# Thiết kế kiến trúc tuần 1

## Mục tiêu và phạm vi

Bot Telegram nhận lệnh xem danh sách/trạng thái EC2, đề nghị bật/tắt EC2 được gắn tag dự án và gửi cảnh báo CloudWatch về Telegram. Tuần 1 chốt thiết kế và nền tảng. Phần xử lý lệnh và tích hợp chạy thật thuộc tuần 2–3.

## Các dịch vụ cần tìm hiểu

| Thành phần | Nhiệm vụ | Điểm cần xác minh trên Learner Lab |
|---|---|---|
| Telegram Bot API | Nhận lệnh, gửi phản hồi | Bot và chat ID có thể dùng |
| API Gateway | Endpoint HTTPS nhận webhook | Có quyền tạo API và kết nối Lambda |
| Lambda | Xác thực, xử lý lệnh, gửi thông báo | Có thể dùng LabRole |
| EC2 | Máy được giám sát và điều khiển | Instance type, tag, giới hạn lab |
| CloudWatch | Log và alarm | Có thể tạo log/alarm |
| SNS | Chuyển sự kiện alarm tới Lambda | Có thể tạo topic/subscription |
| Secrets Manager | Lưu token bot | Quyền tạo/đọc secret và chi phí |
| S3 | Lưu gói triển khai/tài liệu kỹ thuật nếu cần | Quyền tạo bucket, region, tag |

## Luồng dự kiến

1. Telegram gửi webhook đến API Gateway; API Gateway gọi Lambda xử lý lệnh.
2. Lambda kiểm tra nguồn yêu cầu, user ID/chat ID được phép, cú pháp và quyền thao tác.
3. Với `list`/`status`, Lambda chỉ đọc EC2 có tag `Project=ChatOps` và `Owner=<mã nhóm>`.
4. Với `start`/`stop`, Lambda tạo yêu cầu xác nhận gắn với người, tài nguyên, thao tác và hạn dùng. Chỉ sau xác nhận hợp lệ mới gọi EC2. Nơi lưu yêu cầu xác nhận sẽ chốt sau khi kiểm tra dịch vụ được lab cho phép.
5. Lambda ghi nhật ký gồm thời gian, user ID, lệnh, instance ID, kết quả; không ghi token.
6. CloudWatch Alarm phát sự kiện qua SNS; Lambda thông báo định dạng lại và gửi vào chat Telegram được phép.

Sơ đồ ở `diagrams/architecture.svg` là thiết kế. Nó không thay cho ảnh màn hình AWS hoặc Telegram trong báo cáo.

## Lệnh dự kiến

| Lệnh | Kết quả | Kiểm soát |
|---|---|---|
| `/help` | Hiện hướng dẫn | Giới hạn chat nhận phản hồi |
| `/list` | Liệt kê EC2 thuộc dự án | Lọc theo tag |
| `/status <id>` | Hiện trạng thái EC2 | Lọc theo tag |
| `/start <id>` | Đề nghị bật EC2 | Xác nhận hai bước |
| `/stop <id>` | Đề nghị tắt EC2 | Xác nhận hai bước |

## Quyết định an toàn

- Dùng `LabRole/LabInstanceProfile` có sẵn. Quyền thực tế phải được kiểm tra trước khi triển khai.
- Token Telegram để trong Secrets Manager nếu lab hỗ trợ; không đưa vào mã nguồn/Git/ảnh.
- Chỉ xử lý EC2 có đủ tag dự án và owner; từ chối instance ID khác.
- Xác nhận lệnh nguy hiểm chỉ dùng một lần, có thời hạn, chỉ đúng người và đúng thao tác.
- Ghi lỗi thiếu quyền hoặc dịch vụ không khả dụng vào báo cáo, không ghi là đã hoàn tất.
