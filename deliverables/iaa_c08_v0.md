# Báo cáo đồng thuận IAA

> Đây là số liệu baseline Round 1 (v0), giữ nguyên để so sánh lịch sử. Kết quả Round 2 mới nhất nằm trong [`iaa_report.md`](iaa_report.md).

**File A (chuẩn so sánh):** `deliverables/cvat_export/teamA_c08_letrungsang.xml`  
**File B:** `deliverables/cvat_export/teamA_c08_vutuyettrinh.xml`  
**Khung đã so:** 20 · **Ngưỡng IoU/độ khớp:** 0.50  
**Định dạng:** Export CVAT video 1.1 (`<track>`); metadata task ghi `annotation` / `annotation` (CVAT đặt `annotation` khi tạo task từ ảnh JPG).

## F1 theo lớp

| Lớp | Box/shape A | Box/shape B | Khớp | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- | --- |
| lane | 40 | 0 | 0 | 0.000 | 0.000 | 0.000 |
| road_curb | 0 | 40 | 0 | 0.000 | 0.000 | 0.000 |
| traffic_light | 20 | 40 | 20 | 0.500 | 1.000 | 0.667 |
| traffic_sign | 0 | 60 | 0 | 0.000 | 0.000 | 0.000 |

**Tổng micro:** 20 khớp trên 60 nhãn A và 140 nhãn B · Precision 0.143 · Recall 0.333 · **F1 0.200**.

## Thuộc tính và tracking

| Thuộc tính | Cohen's κ |
| --- | --- |
| traffic_light.color | N/A (chưa điền giá trị) |

- Độ lệch polyline trung bình đối xứng: không có cặp polyline khớp.
- ID switch giữa A và B: **0**.
- Flicker trên file A: N/A (chưa điền giá trị thuộc tính trên file A).

> Công cụ gắn cờ flicker khi thuộc tính đổi rồi quay lại giá trị cũ ở chuỗi kế tiếp. Công cụ không xem video nên không thể xác nhận đó là thay đổi thật; người rà soát cần đối chiếu hình ảnh.

## Diễn giải và hành động

- Lớp có F1 thấp cần xem lại quy tắc hình học/phạm vi lớp và đối chiếu các frame bất đồng.
- Kappa hiển thị `N/A (chưa điền giá trị)` nghĩa là cả hai bên đều để trống thuộc tính trên các cặp khớp; cần bổ sung thuộc tính theo guideline trước khi tính lại.
- ID switch và flicker cần được xác nhận trực tiếp trên clip; ghi ca khó vào `edge_cases.csv` trước khi gửi form đề xuất sửa guideline.

## Thông tin phương pháp

- Box dùng IoU hình chữ nhật chính xác; polygon dùng ước lượng raster bước 4 px; polyline dùng F1 khoảng cách đối xứng với dung sai 5 px.
- Mỗi frame ghép nhãn một-một bằng Hungarian assignment trong cùng lớp. Chỉ cặp đạt ngưỡng mới được tính khớp.
- Kappa chỉ tính trên cặp khớp khi có ít nhất một giá trị thuộc tính không rỗng.
