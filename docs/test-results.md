# Kết quả kiểm thử tuần 2

**Cục bộ.** Cả 13 ca pytest đều đạt. Các ca mô phỏng kiểm tra webhook, người gửi, cú pháp, lọc tag, xác nhận và hủy. [Ảnh kết quả](../evidence/week-2/04-pytest.png)

**Trên AWS và Telegram ngày 16/12/2026**

| Tình huống | Quan sát | Ảnh |
|---|---|---|
| /start, /help, /list và /status | Bot hiển thị hướng dẫn và một máy running | [10](../evidence/week-2/10-telegram-list.png) |
| ID thiếu i- hoặc mã sai | Bot từ chối | [12](../evidence/week-2/12-telegram-stop.png) |
| Dừng máy sau xác nhận | Telegram báo stopped, khớp AWS Console | [13](../evidence/week-2/13-ec2-stopped.png) |
| Bật lại máy | pending chuyển thành running | [14](../evidence/week-2/14-telegram-start.png) |
| Nhập mã sau hơn 60 giây và hủy yêu cầu mới | Bot từ chối mã cũ và xác nhận hủy | [15](../evidence/week-2/15-confirmation-errors.png) |
| CloudWatch | 26 lượt gọi trong ba giờ. Duration trung bình 1.007 ms, tối đa 5.408 ms. Errors và Throttles đều có mức tối đa bằng 0 | [16](../evidence/week-2/16-cloudwatch-logs.png) · [17](../evidence/week-2/17-lambda-metrics.png) |

CloudWatch đo lỗi thực thi Lambda. Bot vẫn có thể từ chối lệnh sai trong một lần thực thi thành công. Chưa có ảnh kiểm thử riêng cho trường hợp dùng lại mã đã xác nhận thành công.
