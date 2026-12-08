# Ảnh thật cần chụp cho báo cáo tuần 1

Mở AWS Learner Lab, nhấn **Start Lab**, đợi trạng thái sẵn sàng rồi nhấn **AWS** để mở Console. Chọn `us-east-1` hoặc `us-west-2` và dùng một region xuyên suốt. Trên Windows dùng `Win + Shift + S`, chọn vùng đủ rộng để thấy tên trang và thông tin cần chứng minh. Nếu có thể, giữ đồng hồ hệ thống trong ảnh; ghi thời gian vào chú thích ảnh. Che token bot, khóa, mật khẩu và thông tin riêng tư.

| Mã ảnh | Mở chỗ nào, chụp phần nào | Tên file gợi ý |
|---|---|---|
| H1 | AWS Console: góc phải có region và menu tài khoản/Account ID; kèm đồng hồ hệ thống | `01-console-region-account.png` |
| H2 | VPC Console → Your VPCs: dòng VPC đã chọn, VPC ID và CIDR | `02-vpc.png` |
| H3 | VPC Console → Subnets: subnet ID, VPC ID, Availability Zone | `03-subnet.png` |
| H4 | IAM Console → Roles → `LabRole`: tên role và trang chi tiết. Với Instance profile, chụp trang EC2 khi chọn profile hoặc trang IAM nếu có | `04-labrole.png` |
| H5 | S3 Console → Buckets: bucket của dự án; vào bucket → Properties để thấy region và Permissions để thấy Block Public Access | `05-s3-bucket.png` |
| H6 | Trang chi tiết bucket hoặc EC2 → Tags: hiện `Project` và `Owner` | `06-tags.png` |
| H7 | Telegram: trang chat bot và tin `/start` hoặc `/help` do chính bạn gửi. Che username/chat ID nếu không muốn công khai | `07-telegram-bot.png` |
| H8 | Nếu có EC2 thử nghiệm: EC2 → Instances, hiện tên, tag và trạng thái `Stopped` cuối phiên | `08-ec2-stopped.png` |

Gửi ảnh trực tiếp trong chat này hoặc đặt vào `evidence/week-1/` rồi báo cho tôi biết. Tôi sẽ kiểm tra nội dung từng ảnh và chỉ chèn ảnh thật đạt yêu cầu vào DOCX. Nếu console không hiện đồng thời Account ID, region và giờ, chụp 2 ảnh bổ sung và ghi rõ thời gian trong báo cáo. Không tạo EC2 chỉ để có ảnh nếu phần nền tảng không cần máy thử nghiệm.
