# Tổng hợp tuần 3: ChatOps, cảnh báo CPU EC2 qua Telegram

## 1. Mục tiêu và kết quả

Bổ sung luồng cảnh báo CPU cho máy `chatops-ec2-test`, tách riêng khỏi Lambda xử lý lệnh điều khiển EC2 (`chatops-command-handler`).

```
CloudWatch Alarm → SNS (chatops-alerts) → Lambda (chatops-alert-handler) → Telegram
                                              ↑
                                  Secrets Manager (bot token)
```

**Kết quả:** Telegram nhận được thông báo ở cả hai trạng thái `ALARM` và `OK`, dựa trên metric `CPUUtilization` thật.

## 2. Phân công

| Thành viên | MSSV | Nhiệm vụ | Thời gian |
|---|---|---|---|
| Lê Chí Quốc | 24110313 | Viết và triển khai Lambda; cấu hình biến môi trường, Secrets Manager, SNS trigger; tạo alarm; kiểm thử và thu thập minh chứng | 10 tiếng |
| Phạm Long Tứ | 24110377 | Rà soát thiết kế luồng; đối chiếu cấu hình alarm/topic và kết quả kiểm thử; phối hợp hoàn thiện tài liệu, kiểm tra trước khi nộp | 10 tiếng |

## 3. Thành phần và cấu hình

| Thành phần | Cấu hình |
|---|---|
| EC2 | `chatops-ec2-test`, `i-08205aca288a4ee92`, `t3.micro`, `us-east-1` |
| Tags | `Project=ChatOps`, `Owner=24110377-24110313` |
| CloudWatch Alarm | `chatops-ec2-high-cpu`: `CPUUtilization`, Average, chu kỳ 5 phút, 2/2 datapoints, ngưỡng > 70% |
| SNS | Topic `chatops-alerts` (Standard), subscription Lambda đã Confirmed, nhận cả hành động In alarm và OK |
| Lambda | `chatops-alert-handler`: đọc alarm payload, lấy token, gửi trạng thái, thời điểm, region, lý do và Instance ID |
| Bí mật | Telegram Bot API token lưu trong Secrets Manager |

Biến môi trường của Lambda (theo mã nguồn):

- `TELEGRAM_TOKEN_SECRET_ARN`
- `TELEGRAM_CHAT_ID`
- `SNS_TOPIC_ARN`

## 4. Kiểm thử (ngày 24/12/2026, giờ UTC)

| Bước | Điều kiện | Kết quả |
|---|---|---|
| Thử đường gửi | Bản tin JSON TEST qua SNS | Telegram nhận tin (mô phỏng, không tính là cảnh báo CPU thật) |
| Ban đầu (18:14:58) | Ngưỡng 70% | Alarm `OK` |
| Cảnh báo (18:20:53) | Tạm hạ ngưỡng còn 0,1%; CPU ≈ 0,1983% và 0,1784% | Chuyển `ALARM`, Telegram nhận tin |
| Phục hồi (18:27:24) | Khôi phục 70%; CPU ≈ 0,1836% và 0,1982% | Chuyển `OK`, Telegram nhận tin |

> Ngưỡng 0,1% chỉ dùng để kiểm thử. Cấu hình cuối đã khôi phục về 70%.

## 5. Mã nguồn

File `chatops_alert_handler.py` đã được commit lên GitHub trong thư mục `infra`, và đã triển khai trên AWS Learner Lab.

Các điểm chính trong mã:

- Chỉ xử lý bản tin đến từ đúng SNS topic đã cấu hình.
- Chấp nhận secret dạng token thuần hoặc JSON (`telegram_bot_token`).
- Không in URL hay token ra log.
- Gọi Telegram với timeout 10 giây và báo lỗi nếu phản hồi không `ok`.

[Bản Word](week-3-report.docx) · [Mã nguồn Lambda cảnh báo](../infra/chatops_alert_handler.py) · [Phân công](worklog.md)

## Minh chứng

1. [ec2-running-tags](../evidence/week-3/01-ec2-running-tags.png)
2. [cloudwatch-cpu-metric](../evidence/week-3/02-cloudwatch-cpu-metric.png)
3. [sns-topic-subscription](../evidence/week-3/03-sns-topic-subscription.png)
4. [lambda-sns-trigger](../evidence/week-3/04-lambda-sns-trigger.png)
5. [alarm-ok-initial](../evidence/week-3/05-alarm-ok-initial.png)
6. [telegram-sns-test-ok](../evidence/week-3/06-telegram-sns-test-ok.png)
7. [alarm-in-alarm-test](../evidence/week-3/07-alarm-in-alarm-test.png)
8. [telegram-alarm](../evidence/week-3/08-telegram-alarm.png)
9. [telegram-recovered-ok](../evidence/week-3/09-telegram-recovered-ok.png)
