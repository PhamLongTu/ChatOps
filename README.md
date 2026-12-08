# ChatOps trên Telegram — tuần 1

Đề tài: điều khiển và giám sát hạ tầng AWS qua bot Telegram. Tuần 1 tập trung tìm hiểu dịch vụ, thiết kế kiến trúc, vẽ sơ đồ và thiết lập nền tảng VPC, LabRole, S3, tag trên AWS Learner Lab.

## Tài liệu

- `docs/architecture.md`: chức năng, luồng xử lý, quyền và sơ đồ.
- `docs/aws-foundation.md`: các bước thiết lập và tiêu chí kiểm tra trên Learner Lab.
- `docs/evidence-guide.md`: hướng dẫn chụp ảnh thật cho báo cáo.
- `docs/week-1-report.docx`: báo cáo Word có phân công và 10 tiếng dự kiến/người ở đầu, cùng ảnh chụp thật.
- `docs/week-1-report.md`: nội dung báo cáo và trạng thái đã xác minh.
- `docs/week-1-submission.md`: Markdown ngắn để dán vào biểu mẫu báo cáo tuần 1.
- `diagrams/architecture.svg`: sơ đồ thiết kế, không phải ảnh minh chứng triển khai.

## Giới hạn đề tài

Chỉ dùng `us-east-1` hoặc `us-west-2`. Dùng `LabRole` và `LabInstanceProfile` có sẵn; không tạo IAM user hay role mới. Gắn `Project` và `Owner` cho tài nguyên. Dừng hoặc xóa tài nguyên sau buổi làm việc và ghi chi phí cuối đợt. Không đưa token, khóa, mật khẩu hay file `.env` lên Git.

## Trạng thái

Đã kiểm tra VPC, sáu subnet, LabRole/LabInstanceProfile, bucket S3 và tag; đã nhận ảnh Telegram của bot ChatOps (`@AWSOps_bot`). Webhook và lệnh bot chưa triển khai. Thời gian thực tế của hai thành viên cần xác nhận trong worklog trước khi nộp.
