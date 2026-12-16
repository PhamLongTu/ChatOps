Nhóm đã triển khai bot @AWSOps_bot qua API Gateway và Lambda tại us-east-1. Bot truy vấn EC2 theo tag, yêu cầu xác nhận trong 60 giây khi bật hoặc dừng máy và cho phép hủy yêu cầu. DynamoDB lưu yêu cầu theo người gửi và cuộc trò chuyện.

Nhóm đã kiểm tra máy chatops-ec2-test chuyển từ running sang stopped và trở lại running. Cả 13 ca kiểm thử cục bộ đều đạt. CloudWatch ghi nhận 26 lượt gọi Lambda trong ba giờ quan sát.

Phạm Long Tứ (24110377) phụ trách mã nguồn Lambda, Telegram, API Gateway và báo cáo. Lê Chí Quốc (24110313) phụ trách EC2, IAM, DynamoDB, kiểm thử và CloudWatch. **Mỗi người dự kiến 10 tiếng.**

Tuần 3, nhóm dự kiến triển khai cảnh báo CloudWatch Alarm qua SNS và Lambda đến Telegram.

[Mã nguồn và minh chứng](https://github.com/PhamLongTu/ChatOps)
