# Thiết lập nền tảng AWS Learner Lab

Điền Account ID, region, tên tài nguyên và kết quả thật khi thao tác. Region đề xuất: `us-east-1`; nếu lab đang dùng `us-west-2`, dùng nhất quán region đó. Không tạo IAM user/role mới.

| Bước | Thao tác | Tiêu chí hoàn thành | Kết quả thực tế |
|---|---|---|---|
| 1 | Khởi động lab, mở AWS Console, chọn region | Account ID/region/thời gian được ghi | Đã xác minh: `019191924926`, `us-east-1`; ảnh H1 do sinh viên cung cấp, 21:07 ngày 08/12/2026 |
| 2 | Xem VPC và subnet có sẵn; ghi VPC ID, subnet ID, CIDR | Chọn được mạng phù hợp cho EC2 thử nghiệm | Đã xem: VPC mặc định `vpc-0c3d121066fea9efd`, `172.31.0.0/16`; 6 subnet. Ảnh H2/H3 |
| 3 | Xem `LabRole` và `LabInstanceProfile` có sẵn | Ghi tên và quyền sử dụng quan sát được | Đã xem: `LabRole` và instance profile ARN `arn:aws:iam::019191924926:instance-profile/LabInstanceProfile`. Ảnh H4; quyền theo từng dịch vụ chưa kiểm tra |
| 4 | Tạo S3 bucket `chatops-<account-id>-<suffix>` trong region đã chọn; giữ Block Public Access | Bucket tồn tại, không public, có tag | Đã tạo `chatops-019191924926-week1` tại `us-east-1`; Block all public access: On. Ảnh H5 |
| 5 | Gắn tag `Project=ChatOps`, `Owner=<mã nhóm>` cho bucket và tài nguyên tạo mới | Tags hiển thị trên trang chi tiết | Đã xác minh trên S3: `Project=ChatOps`, `Owner=24110377-24110313`. Ảnh H6 |
| 6 | Kiểm tra quyền mở/tạo API Gateway, Lambda, SNS, Secrets Manager, CloudWatch | Ghi được quyền dùng hoặc lỗi cụ thể | Chưa kiểm tra |
| 7 | Nếu tạo EC2 thử nghiệm: dùng loại máy trong giới hạn đề tài, gắn tag, kiểm tra rồi dừng | EC2 có tag và ở trạng thái stopped cuối phiên | Chưa kiểm tra |
| 8 | Kiểm tra tài nguyên và chi phí sau buổi làm việc | Ghi lại chi phí quan sát được; dừng/xóa tài nguyên không cần | Chưa kiểm tra |

Thông tin cần ghi: Account ID (có thể che một phần trong bản chia sẻ công khai), region, tên bucket, VPC/subnet ID, tên LabRole/LabInstanceProfile, tag, thời gian kiểm tra, kết quả và lỗi. Chỉ đưa ảnh không chứa token hoặc thông tin xác thực lên repo.
