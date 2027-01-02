# ChatOps trên Telegram

Nhóm dùng bot **@AWSOps_bot** để xem, bật và dừng máy EC2 trong AWS Academy Learner Lab tại us-east-1. Telegram gửi yêu cầu qua API Gateway đến Lambda. Hàm kiểm tra người gửi và tag của máy trước khi gọi EC2 qua Boto3.

## Video demo

[Xem demo ChatOps trên Telegram (5 phút 44 giây)](https://drive.google.com/file/d/1qeMw_XYSUwBzaE2QRwdfzdRMJPIhBzQo/view?usp=drive_link)

Video giới thiệu kiến trúc ChatOps và cách điều khiển máy EC2 từ Telegram. Khi bật hoặc dừng máy, người dùng có 60 giây để xác nhận bằng mã dùng một lần.

## Lệnh Telegram

| Lệnh | Kết quả |
|---|---|
| `/start`, `/help` | Hiện hướng dẫn |
| `/list` | Liệt kê máy có đúng hai tag của nhóm |
| `/status <id>` | Xem trạng thái máy, dùng ID đầy đủ gồm tiền tố `i-` |
| `/start <id>`, `/stop <id>` | Tạo yêu cầu bật hoặc dừng máy |
| `/confirm <mã>` | Xác nhận trong 60 giây, dùng một lần |
| `/cancel` | Hủy yêu cầu đang chờ |

## Chạy kiểm thử trên Windows

Từ thư mục gốc của dự án, chạy các lệnh sau trong PowerShell với Python 3.13.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests -v
```

Các bài kiểm thử mô phỏng AWS. Xem [kết quả kiểm thử](docs/test-results.md) để phân biệt với các thao tác trên EC2 thật.

## Tiến độ và tài liệu

| Tuần | Kết quả | Báo cáo | Minh chứng |
|---|---|---|---|
| 1 | Thiết kế kiến trúc, kiểm tra VPC, IAM, tạo S3 và gắn tag | [Word](docs/week-1-report.docx) · [Markdown](docs/week-1-report.md) | [Ảnh tuần 1](evidence/week-1/) |
| 2 | Kết nối webhook, điều khiển EC2, xác nhận qua DynamoDB và kiểm tra CloudWatch | [Word](docs/week-2-report.docx) · [Markdown](docs/week-2-report.md) | [17 ảnh tuần 2](evidence/week-2/) |
| 3 | Cảnh báo CPU EC2 qua CloudWatch Alarm, SNS, Secrets Manager và Lambda đến Telegram | [Word](docs/week-3-report.docx) · [Markdown](docs/week-3-report.md) | [9 ảnh tuần 3](evidence/week-3/) |
| 4 | Kiểm thử điều khiển EC2, lỗi mã xác nhận, đối chiếu CloudWatch Alarm và chi phí | [Word](docs/week-4-report.docx) · [Markdown](docs/week-4-report.md) | [13 ảnh tuần 4](evidence/week-4/) |

- [Phân công và giờ dự kiến](docs/worklog.md)
- [Kiến trúc](docs/architecture.md) và [sơ đồ](diagrams/architecture.svg)
- [Nền tảng Learner Lab](docs/aws-foundation.md) và [hướng dẫn triển khai](docs/deployment-guide.md)
- [Hướng dẫn chụp ảnh](docs/evidence-guide.md)

Lab giới hạn ở us-east-1 hoặc us-west-2. Dùng LabRole và LabInstanceProfile có sẵn khi cần. Gắn tag Project và Owner, dừng máy sau buổi thử và theo dõi ngân sách. Giữ token, khóa và tệp .env ngoài Git.
