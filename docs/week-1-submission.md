## Báo cáo tuần 1

### Công việc và kết quả

Nhóm đã nghiên cứu các dịch vụ cần dùng cho ChatOps trên Telegram và thiết kế hai luồng:

- **Điều khiển EC2:** Telegram → API Gateway → Lambda → EC2.
- **Gửi cảnh báo:** CloudWatch → SNS → Lambda → Telegram.

Nhóm đã vẽ sơ đồ kiến trúc; kiểm tra VPC mặc định và 6 subnet tại `us-east-1`; xác minh `LabRole` và `LabInstanceProfile`; tạo bucket S3 `chatops-019191924926-week1`, bật chặn truy cập công khai và gắn tag `Project=ChatOps`, `Owner=24110377-24110313`.

Bot có tên **ChatOps**, username `@AWSOps_bot`. Nhóm đã gửi lệnh `/start`; chức năng phản hồi của bot chưa được triển khai.

### Phân công

| Thành viên | Nhiệm vụ | Thời gian dự kiến |
|---|---|---:|
| Phạm Long Tứ (24110377) | Tìm hiểu Telegram, thiết kế luồng lệnh, vẽ sơ đồ và tổng hợp báo cáo | 10 tiếng |
| Lê Chí Quốc (24110313) | Tìm hiểu dịch vụ AWS, kiểm tra VPC/IAM/S3, gắn tag và thu thập minh chứng | 10 tiếng |

### Kế hoạch tuần 2

Triển khai webhook, Lambda và kiểm tra từng lệnh của bot.

**Mã nguồn, tài liệu và ảnh minh chứng:** [GitHub ChatOps](https://github.com/PhamLongTu/ChatOps).
