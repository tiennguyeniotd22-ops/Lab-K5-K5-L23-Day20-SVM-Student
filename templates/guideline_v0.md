# Guideline v0 — teamA

**Ngày:** 2026-12-04 · **Phạm vi dữ liệu:** 10 clip (`c01`–`c10`), mỗi clip 20 frame (4 giây, 5 fps, rộng 1280 px).  
**Phủ cảnh theo contact sheet:** đường có vạch rõ (`c01` ban đêm, `c06`, `c10`); giao lộ có đèn (`c03`, `c08`, `c09`); hẻm/đường không có vạch rõ (`c02`, `c05`); đoạn nhiều biển báo (`c04`, `c07`).

## 1. Năm lớp nhãn chính và thuộc tính bắt buộc (theo Road v2.0)

| Lớp nhãn | Hình học | Thuộc tính bắt buộc | Lý do chọn theo bộ dữ liệu của nhóm |
|---|---|---|---|
| `lane` | Polyline | `style` (`đơn`, `đôi`) · `color` (`trắng`, `vàng`) | Xuất hiện ở hầu hết tuyến đường chính (`c01`, `c06`, `c10`) và cần kiểm chứng quy tắc nối vạch khi bị xe máy che. |
| `road_curb` | Polyline | — | Xác định ranh giới mặt đường rõ rệt trên cả đường đô thị lẫn đoạn không có vạch (`c02`, `c05`). |
| `crosswalk` | Polygon | — | Xuất hiện tại các giao lộ đô thị (`c03`, `c08`, `c09`), dễ bị che khuất bởi dòng xe dừng đèn đỏ. |
| `traffic_light` | Rectangle (bbox) | `color` (`xanh`, `vàng`, `đỏ`) | Trọng tâm của nhóm cảnh giao lộ có đèn (`c03`, `c08`, `c09`), dùng kiểm soát lỗi flicker màu đèn. |
| `traffic_sign` | Rectangle (bbox) | `group` (`biển báo cấm`, `biển hiệu lệnh`, `biển báo nguy hiểm và cảnh báo`, `biển chỉ dẫn`, `biển phụ / biển viết bằng chữ` — theo QCVN 41:2024) | Xuất hiện dày đặc ở `c04`, `c07`; cần tách bạch rõ với bảng hiệu cửa hàng và biển quảng cáo. |

*Lưu ý:* Không để trống thuộc tính bắt buộc khi gán nhãn. Không gán xe máy, ô tô, người đi bộ/xe đạp; nếu các phương tiện này che phần tử đường thì bật trạng thái `occluded` trên chính phần tử đường đó.

## 2. Năm quy tắc cốt lõi cho gán nhãn video

1. **Giữ ID nhất quán (`QCV-21`):** Mỗi phần tử đường chỉ mang một `track_id` duy nhất xuyên suốt clip; không tạo shape rời theo từng ảnh và không gộp hai đối tượng khác nhau vào cùng một ID.
2. **Xử lý khi bị xe máy/vật cản che (`QCV-24`):** Bật `occluded` khi đối tượng bị che `> 20%` diện tích/chiều dài nhưng vẫn nhận diện chắc chắn vị trí; chỉ vẽ theo phần nhìn thấy được. Cho phép giữ track tối đa **5 frame liên tiếp** khi bị che khuất hoàn toàn.
3. **Bắt đầu, kết thúc và mở track mới (`QCV-24`):** Mở track ngay khi đối tượng xuất hiện rõ trong khung hình; đặt `outside` khi đối tượng rời khỏi khung hình hoặc bị che hoàn toàn **quá 5 frame liên tiếp**. Nếu đối tượng xuất hiện lại sau ngưỡng 5 frame, tạo track ID mới và ghi chú nếu còn phân vân.
4. **Đổi thuộc tính theo thời gian (`QCV-22`):** Chỉ thay đổi thuộc tính đúng tại frame trạng thái ngoài thực tế thay đổi (ví dụ đèn chuyển màu thật). Thuộc tính tĩnh (`lane.style`, `lane.color`, `traffic_sign.group`) giữ cố định suốt track; không đoán khi bị chói hoặc quá mờ.
5. **Đặt keyframe và kiểm tra nội suy (`QCV-23`):** Đặt keyframe ở frame đầu, mỗi `3–5` frame và tại các điểm hình học thay đổi mạnh (xe rẽ, vào gần). Giữ nguyên thứ tự và số đỉnh của polyline/polygon; rà lại các frame nội suy để bảo đảm không bị lệch hoặc giật `> 10 px` giữa hai frame liền kề.

## 3. Vùng không gán và các ca chưa rõ ban đầu

**Vùng không gán:** chữ ngày giờ, tốc độ, tọa độ GPS in trên hình; nắp capo; vết bẩn hoặc phản chiếu trên kính; watermark/logo kênh; bảng hiệu cửa hàng; phương tiện và người tham gia giao thông.

**Các ca chưa rõ cần theo dõi và log vào [`edge_cases.csv`](edge_cases.csv):**
- `c02`, `c05`: phân định ranh giới `road_curb` khi lề đường trùng với vạch sơn mờ hoặc khu vực đỗ xe máy.
- `c02`, `c08` (overlap): vạch `lane` và `crosswalk` bị dòng xe máy che đứt đoạn — khi nào giữ ID, khi nào cắt `outside`?
- `c01` (ban đêm): đèn tín hiệu hoặc vạch bị chói lóa khiến màu sắc không rõ.
- `c04`, `c07`: biển báo ở xa, kích thước nhỏ hoặc có biển phụ đi kèm — ngưỡng kích thước tối thiểu để gán và cách chọn `traffic_sign.group`.

## 4. Gán thử và tự kiểm tra trước khi chốt v0

Mỗi thành viên gán thử ít nhất 1 frame khác nhau (tổng `≥ 3` frame), ưu tiên các frame khó ở `c02` và `c08`. Ghi điểm còn phân vân vào `edge_cases.csv`. Chỉ cập nhật `guideline_v1.md` và `changelog.md` sau khi coach duyệt Google Form (`Approve`) hoặc xác nhận một ngoại lệ bằng văn bản. Ghi lại ngoại lệ trong changelog.
