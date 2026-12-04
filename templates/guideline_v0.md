# Guideline v0 — nhóm [mã nhóm]

Đây là mẫu trống cho nhóm khác. Guideline teamA đã điền nằm tại [deliverables/guideline_v0.md](../deliverables/guideline_v0.md); không dùng các ô trống bên dưới làm quy tắc đang áp dụng.

## Phạm vi và dữ liệu

- Nhóm / ngày: …
- Hai overlap clip: … / … (loại cảnh: …)
- Nguồn guideline: Road v2.0, giữ nguyên taxonomy và quy tắc QCVN 41.
- Vùng không gán (HUD, GPS, vùng không nhìn rõ): …

## 4–5 lớp chính và lý do chọn

| Lớp | Hình học / thuộc tính | Vì sao cần trong các clip của nhóm |
|---|---|---|
| `drivable` | `polygon` (+ `occluded`) | Bao phủ vùng mặt đường xe chạy được; đặc biệt cần cho cảnh hẻm, đường vạch mờ/không vạch và đường phố đông xe máy. |
| `lane` | `polyline` (+ `style` / màu vạch, `occluded`) | Phủ cảnh đường có vạch rõ; theo dõi liên tục vạch kẻ đường qua các frame khi bị xe che khuất. |
| `traffic_light` | `box` + màu (`color`, `occluded`) | Phủ cảnh giao lộ có đèn; theo dõi đèn tín hiệu và thay đổi trạng thái màu theo thời gian. |
| `traffic_sign` | `box` (+ `occluded`, không phân nhóm) | Phủ cảnh đoạn nhiều biển; gộp chung mọi biển báo giao thông đường bộ thành một lớp `traffic_sign` duy nhất. |
| `crosswalk` | `polygon` (+ `occluded`) | Xuất hiện nhiều ở giao lộ có đèn/đô thị; dễ bị xe cộ che khuất nên giúp kiểm tra quy tắc `occluded` và track. |

## Quy tắc video

1. ID ổn định: giữ cùng ID cho cùng một đối tượng vật lý xuyên suốt 20 frame của clip (kể cả khi bị che khuất tạm thời hoặc camera rung nhẹ); chỉ tạo ID mới nếu đối tượng bị che vượt ngưỡng tối đa rồi xuất hiện lại.
2. Bị che: giữ track và đánh dấu `occluded` khi đối tượng bị che khuất trên **20%** diện tích/chiều dài; tối đa **5 frame liên tiếp** (tương đương 1 giây ở 5 fps trong clip 4s / 20 frame). Nếu bị che hoàn toàn quá 5 frame liên tiếp hoặc không thể xác định vị trí thì kết thúc track (`outside`).
3. Kết thúc / bắt đầu track mới: bắt đầu track ở frame đầu tiên đối tượng xuất hiện rõ trong khung hình; kết thúc track (`outside`) khi đối tượng biến mất hoàn toàn và không còn xuất hiện trong các frame về sau (hoặc bị che quá 5 frame liên tiếp).
4. Thuộc tính theo thời gian (màu đèn, kiểu/màu vạch): chỉ cập nhật thuộc tính khi trạng thái thực tế ngoài đời thay đổi (ví dụ đèn chuyển pha `red → green → yellow`, vạch đổi nét đứt ↔ nét liền hoặc màu trắng ↔ vàng) để tránh lỗi flicker (`A→B→A`); `traffic_sign` gộp chung một lớp, không gán thuộc tính nhóm. Nếu bị chói/che ở frame lẻ, giữ nguyên giá trị thuộc tính trước đó.
5. Hình học và nội suy keyframe: dùng interpolation trong CVAT bằng cách đặt keyframe ở frame đầu, frame cuối và định kỳ mỗi **3–5 frame** (hoặc dày hơn khi xe rẽ/tốc độ cao); giữ **cùng loại hình học và cùng số lượng điểm** giữa các keyframe của `polyline`/`polygon` để nội suy tuyến tính mượt, không bị xoắn hoặc nhảy điểm `>10 px` giữa hai frame liền kề.

## Ca còn chưa rõ

- [clip + frame] …
- [clip + frame] …
