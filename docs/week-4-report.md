# Báo cáo tổng hợp tuần 4 – ChatOps

## 1. Mục tiêu

Kiểm tra luồng điều khiển EC2 qua Telegram, đối chiếu trạng thái trên AWS Console và xem lại luồng cảnh báo CPU qua CloudWatch, SNS, Lambda và Telegram.

## 2. Phân công nhiệm vụ

| Thành viên | Nhiệm vụ | Thời gian dự kiến |
|---|---|---|
| Lê Chí Quốc (24110313) | Đối chiếu EC2 và CloudWatch, theo dõi chi phí, thu thập minh chứng và tổng hợp báo cáo. | 10 giờ |
| Phạm Long Tứ (24110377) | Rà soát chức năng bot, kiểm tra các lệnh thông thường, cập nhật README và sơ đồ, chuẩn bị trình diễn. | 10 giờ |

Tổng thời gian dự kiến của nhóm là 20 giờ.

## 3. Kết quả và minh chứng

### 3.1. Chi phí và máy thử nghiệm

AWS Console hiển thị chi phí tháng hiện tại 0,00 USD và dự báo cuối tháng 0,78 USD tại thời điểm chụp. Màn hình này chưa thể hiện ngân sách còn lại của Learner Lab.

Máy chatops-ec2-test, ID i-08205aca288a4ee92, loại t3.micro, vùng us-east-1 được hiển thị ở trạng thái Running. Tags gồm Project=ChatOps và Owner=24110377-24110313.

### 3.2. Truy vấn qua Telegram

/help hiển thị danh sách lệnh. /list trả về một máy EC2. /status trả về tên, loại và trạng thái running của máy thử nghiệm.

### 3.3. Dừng máy

Sau khi xác nhận yêu cầu dừng, bot thông báo trạng thái stopping. EC2 Console hiển thị Stopping trong danh sách và Stopped trong phần chi tiết tại thời điểm chụp.

### 3.4. Bật lại máy

Bot thông báo pending sau yêu cầu bật. Kết quả /status tiếp theo hiển thị running. Console hiển thị Running và status check đang Initializing tại thời điểm chụp.

### 3.5. Cấu hình và lịch sử cảnh báo

Alarm chatops-ec2-high-cpu theo dõi CPUUtilization với Average, chu kỳ 5 phút, 2 trên 2 datapoints trong 10 phút và ngưỡng lớn hơn 70%. Ảnh cấu hình hiển thị OK.

History ghi nhận chuyển từ Insufficient data sang OK lúc 07:16:31 UTC ngày 01/01/2027 và hành động SNS tương ứng. Tin OK trong ảnh Telegram ở mục 3.2 có cùng thời điểm sự kiện.

Ảnh ALARM và OK ngày 24/12/2026 là minh chứng đã lưu từ tuần 3, được dùng để đối chiếu luồng cảnh báo.

## 4. Nhận xét

Các ảnh cho thấy bot trả kết quả truy vấn và phản hồi yêu cầu dừng, bật máy. Trạng thái EC2 trên Console phù hợp với các bước chuyển đổi được ghi nhận. Cấu hình alarm hiển thị ngưỡng 70% và trạng thái OK.


