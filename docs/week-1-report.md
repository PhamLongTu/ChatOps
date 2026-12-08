# Báo cáo tuần 1 — nội dung kiểm chứng

**Đề tài:** ChatOps: điều khiển và giám sát hạ tầng AWS qua bot Telegram  
**Nhóm:** Phạm Long Tứ (24110377, trưởng nhóm), Lê Chí Quốc (24110313)  
**Thời gian dự kiến:** 10 giờ/sinh viên  
**Thời gian thực tế:** điền từ worklog sau khi hoàn tất  
**Hạn báo cáo:** 15:00 ngày 11/12/2026

## 1. Mục tiêu và công việc

Tuần 1 tìm hiểu Telegram Bot API, API Gateway, Lambda, EC2, CloudWatch, SNS, Secrets Manager và S3; thiết kế kiến trúc, vẽ sơ đồ; kiểm tra và thiết lập nền tảng VPC, LabRole/LabInstanceProfile, S3; gắn tag Project/Owner. Kiến trúc và luồng an toàn được mô tả trong `architecture.md`.

## 2. Thiết kế

Telegram gửi webhook đến API Gateway và Lambda. Lambda xác thực người gửi, lọc EC2 theo tag và xử lý lệnh. Lệnh bật/tắt cần xác nhận hai bước. CloudWatch chuyển cảnh báo qua SNS đến Lambda gửi tin Telegram. Token được giữ trong Secrets Manager nếu quyền lab cho phép.

**Hình 1:** Sơ đồ kiến trúc thiết kế (`diagrams/architecture.svg`).  
**Hình 2:** Ảnh thật AWS Console thể hiện Account ID `019191924926`, region `us-east-1` và thời gian 21:07 ngày 08/12/2026 — `evidence/week-1/01-console-region-account.png`.

## 3. Nền tảng AWS và kết quả kiểm tra

| Hạng mục | Kết quả đã xác minh | Ảnh |
|---|---|---|
| VPC và subnet | VPC mặc định `vpc-0c3d121066fea9efd`, CIDR `172.31.0.0/16`, 6 subnet | H2, H3 |
| LabRole/LabInstanceProfile | Có `LabRole` và `LabInstanceProfile` | H4 |
| S3 bucket và Block Public Access | Đã tạo `chatops-019191924926-week1`, `us-east-1`; chặn public: On | H5 |
| Tag Project/Owner | S3 có `Project=ChatOps`, `Owner=24110377-24110313` | H6 |
| Telegram bot | Tên ChatOps, username `@AWSOps_bot`; ảnh cho thấy đã gửi `/start` nhưng bot chưa phản hồi | H7 |
| EC2 thử nghiệm, nếu tạo | Chờ kiểm tra | H8 |

## 4. Phân công và thời gian

| Thành viên | Việc phụ trách | Dự kiến | Thực tế |
|---|---|---:|---:|
| Phạm Long Tứ (24110377) | Tìm hiểu Telegram/API Gateway/Lambda; thiết kế luồng lệnh, xác thực và xác nhận hai bước; vẽ sơ đồ, tổng hợp báo cáo | 10 giờ | Chờ ghi |
| Lê Chí Quốc (24110313) | Tìm hiểu EC2/CloudWatch/SNS/S3; kiểm tra VPC, subnet, LabRole; tạo và gắn tag S3, thu ảnh AWS | 10 giờ | Chờ ghi |

Chỉ ghi giờ thực tế từ công việc đã làm. Ghi rõ phần dùng AI để tham khảo, tạo nháp hoặc hỗ trợ mã nguồn và cách nhóm kiểm tra lại.

## 5. Vấn đề và kế hoạch tuần 2

Ghi lỗi quyền/dịch vụ của Learner Lab nếu gặp. Tuần 2 triển khai webhook Telegram, Lambda xử lý `/list`, `/status`, `/start`, `/stop`, lọc tag và kiểm tra từng thành phần. Cập nhật mục này theo kết quả thật trước khi nộp.
