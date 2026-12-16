# Triển khai ChatOps trên Learner Lab

1. Chọn us-east-1. Gắn hai tag `Project=ChatOps` và `Owner=24110377-24110313` cho máy thử nghiệm. Không cần mở SSH cho bot.
2. Tạo Lambda Event Function `chatops-command-handler` với Python 3.13, x86_64 và LabRole. Tải [gói ZIP](../infra/chatops-lambda.zip) lên, đặt handler `src.lambda_function.lambda_handler`, bộ nhớ 128 MB và timeout 15 giây. Gói sử dụng Boto3 của runtime.
3. Tạo HTTP API `chatops-api`, nối `POST /telegram` với Lambda, chọn payload 2.0 và bật tự triển khai ở stage `$default`.
4. Đặt PROJECT_TAG, OWNER_TAG, TELEGRAM_ALLOWED_USER_IDS, TELEGRAM_ALLOWED_CHAT_IDS và TELEGRAM_WEBHOOK_SECRET trong Lambda theo [.env.example](../.env.example). Tự tạo secret ngẫu nhiên. Mỗi danh sách ID phân cách bằng dấu phẩy. AWS_REGION do Lambda cung cấp.
5. Kiểm tra ENDPOINT và tên bot trong [script kết nối](../infra/connect_telegram.py) trước khi chạy `.\.venv\Scripts\python.exe -X utf8 infra\connect_telegram.py`. Nhập token trong hộp thoại, gửi lệnh nhận dạng theo hướng dẫn và cập nhật ID thật trong Lambda. Script thử /help trước khi đăng ký webhook. Lambda trả sendMessage trực tiếp trong phản hồi webhook.
6. Tạo bảng DynamoDB `chatops-confirmations` với khóa phân vùng `actor` kiểu String, không có khóa sắp xếp. Chọn On-demand và bật TTL trên `expires_at`. Đặt CONFIRMATION_TABLE bằng tên bảng trong Lambda. Bỏ trống biến này nếu chỉ cần truy vấn.
7. Thử /list và /status. Chỉ thử bật, dừng trên máy của nhóm. Kiểm tra CloudWatch Logs tại `/aws/lambda/chatops-command-handler`. Dừng máy khi kết thúc.

Để đóng gói lại sau khi sửa mã nguồn, chạy từ thư mục gốc dự án.

```powershell
python -c "from pathlib import Path; import zipfile; z=zipfile.ZipFile('infra/chatops-lambda.zip','w',zipfile.ZIP_DEFLATED); [z.write(p,p.as_posix()) for p in Path('src').glob('*.py')]; z.close()"
```
