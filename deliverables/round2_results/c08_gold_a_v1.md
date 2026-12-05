# Báo cáo đồng thuận IAA

**File A (chuẩn so sánh):** `deliverables/round2_exports/c08_gold.xml`  
**File B:** `deliverables/round2_exports/c08_a.xml`  
**Khung đã so:** 20 · **Ngưỡng IoU/độ khớp:** 0.50  
**Định dạng:** Export CVAT video 1.1 (`<track>`); metadata task ghi `annotation` / `annotation` (CVAT đặt `annotation` khi tạo task từ ảnh JPG).

## F1 theo lớp

| Lớp | Box/shape A | Box/shape B | Khớp | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- |
| road_curb | 40 | 40 | 40 | 1.000 | 1.000 | 1.000 |
| traffic_light | 40 | 40 | 40 | 1.000 | 1.000 | 1.000 |
| traffic_sign | 40 | 40 | 40 | 1.000 | 1.000 | 1.000 |

**Tổng micro:** 120 khớp trên 120 nhãn A và 120 nhãn B · Precision 1.000 · Recall 1.000 · **F1 1.000**.

## Thuộc tính và tracking

| Thuộc tính | Cohen's κ |
| --- | --- |
| road_curb.type | 1.000 |
| traffic_light.color | 1.000 |
| traffic_sign.group | 1.000 |

- Độ lệch polyline trung bình đối xứng: 0.52 px.
- ID switch giữa A và B: **0**.
- Flicker trên file A: 0 chuỗi nghi vấn, 0 chuyển tiếp.

> Flicker chỉ được gắn cờ khi thuộc tính đổi rồi quay lại giá trị cũ ở chuỗi kế tiếp. Công cụ không xem video nên không thể xác nhận thay đổi đó là thật; reviewer cần đối chiếu hình ảnh.

## Diễn giải và hành động

- Lớp có F1 thấp cần xem lại quy tắc hình học/phạm vi lớp và đối chiếu các frame bất đồng.
- Nếu thuộc tính nào hiển thị `N/A`, không có đủ giá trị khớp để tính κ và cần kiểm tra lại XML. Trong các kết quả v1 được ghi ở đây, thuộc tính có thể tính đều đạt κ = 1.000.
- ID switch và flicker cần được xác nhận trực tiếp trên clip; ghi ca khó vào `edge_cases.csv` trước khi gửi form đề xuất sửa guideline.

## Thông tin phương pháp

- Box dùng IoU hình chữ nhật chính xác; polygon dùng ước lượng raster bước 4 px; polyline dùng F1 khoảng cách đối xứng với dung sai 5 px.
- Mỗi frame ghép nhãn một-một bằng Hungarian assignment trong cùng lớp. Chỉ cặp đạt ngưỡng mới được tính khớp.
- Kappa chỉ tính trên cặp khớp khi có ít nhất một giá trị thuộc tính không rỗng.
