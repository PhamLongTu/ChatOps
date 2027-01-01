# Nhật ký ChatOps

## Tổng hợp giờ thực tế

| Thành viên | Tuần 1 (08/12/2026) | Tuần 2 (16/12/2026) | Tuần 3 (25/12/2026) | Tuần 4 (01/01/2027) | Tổng thực tế |
|---|---:|---:|---:|---:|---:|
| Phạm Long Tứ (24110377) | 9 tiếng | 10 tiếng | 10 tiếng | 10 tiếng | 39 tiếng |
| Lê Chí Quốc (24110313) | 9 tiếng | 10 tiếng | 10 tiếng | 10 tiếng | 39 tiếng |
| **Tổng giờ công** | **18 tiếng** | **20 tiếng** | **20 tiếng** | **20 tiếng** | **78 tiếng** |

## Tuần 1

Thời gian dự kiến cho tuần 1:

| Thành viên | Phân công | Giờ dự kiến |
|---|---|---:|
| Phạm Long Tứ (24110377) | Telegram, thiết kế luồng lệnh, sơ đồ và báo cáo | 10 tiếng |
| Lê Chí Quốc (24110313) | Dịch vụ AWS, VPC/IAM/S3, tag và minh chứng | 10 tiếng |

[Báo cáo tuần 1](week-1-report.docx)

## Tuần 2 – 16/12/2026

| Thành viên | Phân công dự kiến | Giờ dự kiến |
|---|---|---:|
| Phạm Long Tứ (24110377) | Viết hàm Lambda, xử lý lệnh, kết nối Telegram với API Gateway và tổng hợp báo cáo | 10 tiếng |
| Lê Chí Quốc (24110313) | Cấu hình EC2, LabRole và DynamoDB, kiểm thử bật tắt máy và đối chiếu CloudWatch | 10 tiếng |

Nhóm dự kiến 20 giờ công trong tuần 2. Hai thành viên cùng kiểm tra kết quả trên Telegram và AWS Console.

| Công việc | Kết quả | Minh chứng |
|---|---|---|
| Chuẩn bị EC2 | Máy t3.micro có đủ hai tag của nhóm | [Tag EC2](../evidence/week-2/02-ec2-tags.png) |
| Lập trình và kiểm thử | 13/13 ca mô phỏng đạt | [Pytest](../evidence/week-2/04-pytest.png) |
| Kết nối webhook | POST /telegram gọi chatops-command-handler | [API Gateway](../evidence/week-2/09-api-integration.png) |
| Điều khiển EC2 | Máy dừng rồi chạy lại sau xác nhận | [Dừng](../evidence/week-2/12-telegram-stop.png) · [Bật](../evidence/week-2/14-telegram-start.png) |
| Theo dõi Lambda | 26 lượt gọi trong ba giờ, không ghi nhận lỗi thực thi hay giới hạn lượt gọi | [CloudWatch](../evidence/week-2/17-lambda-metrics.png) |

[Báo cáo tuần 2](week-2-report.docx) · [Kết quả kiểm thử](test-results.md)

## Tuần 3 – 25/12/2026

| Thành viên | Phân công | Giờ thực tế |
|---|---|---:|
| Lê Chí Quốc (24110313) | Viết và triển khai Lambda cảnh báo; cấu hình biến môi trường, Secrets Manager, SNS trigger; tạo alarm; kiểm thử và thu thập minh chứng | 10 tiếng |
| Phạm Long Tứ (24110377) | Rà soát thiết kế luồng; đối chiếu cấu hình alarm/topic và kết quả kiểm thử; phối hợp hoàn thiện tài liệu, kiểm tra trước khi nộp | 10 tiếng |

Nhóm thực hiện 20 giờ công trong tuần 3.

| Công việc | Kết quả | Minh chứng |
|---|---|---|
| EC2 và metric CPU | Máy `chatops-ec2-test` đủ tag, chọn metric `CPUUtilization` | [EC2](../evidence/week-3/01-ec2-running-tags.png) · [Metric](../evidence/week-3/02-cloudwatch-cpu-metric.png) |
| SNS và Lambda cảnh báo | Topic `chatops-alerts` nối `chatops-alert-handler` (Confirmed) | [SNS](../evidence/week-3/03-sns-topic-subscription.png) · [Lambda](../evidence/week-3/04-lambda-sns-trigger.png) |
| Kiểm thử SNS TEST và OK | Gửi tin mô phỏng qua SNS và ghi nhận trạng thái OK ban đầu (ngưỡng 70%) | [Alarm OK](../evidence/week-3/05-alarm-ok-initial.png) · [Telegram](../evidence/week-3/06-telegram-sns-test-ok.png) |
| Kiểm thử ALARM thật | Hạ ngưỡng tạm 0,1%, alarm chuyển `ALARM` lúc 18:20:53 UTC | [In alarm](../evidence/week-3/07-alarm-in-alarm-test.png) · [Telegram](../evidence/week-3/08-telegram-alarm.png) |
| Phục hồi OK | Khôi phục ngưỡng 70%, alarm trở lại `OK` lúc 18:27:24 UTC | [Telegram](../evidence/week-3/09-telegram-recovered-ok.png) |

[Báo cáo tuần 3](week-3-report.docx) · [Báo cáo Markdown](week-3-report.md) · [Mã nguồn Lambda cảnh báo](../infra/chatops_alert_handler.py)

## Tuần 4 – 01/01/2027

| Thành viên | Phân công | Giờ dự kiến |
|---|---|---:|
| Lê Chí Quốc (24110313) | Đối chiếu EC2 và CloudWatch, theo dõi chi phí, thu thập minh chứng và tổng hợp báo cáo. | 10 tiếng |
| Phạm Long Tứ (24110377) | Rà soát chức năng bot, kiểm tra các lệnh thông thường, cập nhật README và sơ đồ, chuẩn bị trình diễn. | 10 tiếng |

Nhóm dự kiến 20 giờ công trong tuần 4.

| Công việc | Kết quả | Minh chứng |
|---|---|---|
| Chi phí và EC2 | Chi phí tháng hiện tại 0,00 USD (dự báo 0,78 USD); máy `chatops-ec2-test` đủ tag, trạng thái Running | [Chi phí](../evidence/week-4/01-cost-and-usage.png) · [EC2](../evidence/week-4/02-ec2-running-tags.png) |
| Truy vấn qua Telegram | `/help`, `/list`, `/status` trả về đúng hướng dẫn, danh sách và trạng thái `running` | [Help/List](../evidence/week-4/03-telegram-help-list.png) · [Status](../evidence/week-4/04-telegram-status.png) |
| Dừng máy | Bot báo `stopping`; Console hiển thị Stopping/Stopped | [Telegram](../evidence/week-4/05-telegram-stop.png) · [EC2](../evidence/week-4/06-ec2-stopping.png) |
| Bật lại máy | Bot báo `pending` rồi `/status` là `running`; Console hiển thị Running | [Telegram](../evidence/week-4/07-telegram-start.png) · [EC2](../evidence/week-4/08-ec2-running-after-start.png) |
| Cấu hình và lịch sử alarm | Ngưỡng > 70%, 2/2 datapoints; History chuyển sang `OK` lúc 07:16:31 UTC ngày 01/01/2027 | [Cấu hình](../evidence/week-4/09-alarm-config.png) · [Lịch sử](../evidence/week-4/10-alarm-history.png) · [Đối chiếu tuần 3](../evidence/week-4/11-telegram-alarm-ok-week3.png) |
| Kiểm thử lỗi mã xác nhận | Kiểm tra trường hợp mã xác nhận hết hạn và mã dùng lại | [Mã hết hạn](../evidence/week-4/12-confirmation-expired-code.png) · [Mã dùng lại](../evidence/week-4/13-confirmation-reused-code.png) |

[Báo cáo tuần 4](week-4-report.docx) · [Báo cáo Markdown](week-4-report.md)
