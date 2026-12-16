# Báo cáo tiến độ tuần 2

Nhóm đã triển khai bot @AWSOps_bot qua API Gateway và Lambda tại us-east-1. Bot truy vấn EC2 theo tag, yêu cầu xác nhận trong 60 giây khi bật hoặc dừng máy và cho phép hủy yêu cầu. DynamoDB lưu yêu cầu theo người gửi và cuộc trò chuyện.

Nhóm đã kiểm tra máy chatops-ec2-test chuyển từ running sang stopped và trở lại running. Cả 13 ca kiểm thử cục bộ đều đạt. CloudWatch ghi nhận 26 lượt gọi Lambda trong ba giờ quan sát.

Phạm Long Tứ (24110377) phụ trách mã nguồn Lambda, Telegram, API Gateway và báo cáo. Lê Chí Quốc (24110313) phụ trách EC2, IAM, DynamoDB, kiểm thử và CloudWatch. **Mỗi người dự kiến 10 tiếng.**

Tuần 3, nhóm dự kiến triển khai cảnh báo CloudWatch Alarm qua SNS và Lambda đến Telegram.

[Bản Word](week-2-report.docx) · [Kiểm thử](test-results.md) · [Phân công](worklog.md)

## Minh chứng

1. [ec2-running](../evidence/week-2/01-ec2-running.png)
2. [ec2-tags](../evidence/week-2/02-ec2-tags.png)
3. [lambda-source](../evidence/week-2/03-lambda-source.png)
4. [pytest](../evidence/week-2/04-pytest.png)
5. [lambda-code](../evidence/week-2/05-lambda-code.png)
6. [labrole](../evidence/week-2/06-labrole.png)
7. [lambda-test](../evidence/week-2/07-lambda-test.png)
8. [api-route](../evidence/week-2/08-api-route.png)
9. [api-integration](../evidence/week-2/09-api-integration.png)
10. [telegram-list](../evidence/week-2/10-telegram-list.png)
11. [dynamodb-ttl](../evidence/week-2/11-dynamodb-ttl.png)
12. [telegram-stop](../evidence/week-2/12-telegram-stop.png)
13. [ec2-stopped](../evidence/week-2/13-ec2-stopped.png)
14. [telegram-start](../evidence/week-2/14-telegram-start.png)
15. [confirmation-errors](../evidence/week-2/15-confirmation-errors.png)
16. [cloudwatch-logs](../evidence/week-2/16-cloudwatch-logs.png)
17. [lambda-metrics](../evidence/week-2/17-lambda-metrics.png)
