# Guideline v0 — Road/SVM, teamA

**Ngày:** 2026-12-04 · **Phạm vi:** 10 clip, mỗi clip 20 frame (4 giây/5 fps). Contact sheet: vạch rõ c01/c06/c10; hẻm/thiếu vạch c02/c05; giao lộ có đèn c03/c08/c09; nhiều biển c04/c07. Coach xác nhận theo Road v2.0 trước Round 1.

## 1. Năm lớp v0 đề xuất

| Lớp | Hình học / thuộc tính | Lý do chọn |
|---|---|---|
| `drivable` | polygon; `occluded` | Mặt đường xe chạy được, nhất là c02/c05 thiếu vạch rõ. |
| `lane` | polyline; `style` đơn/đôi, `color` trắng/vàng; `occluded` | Vạch rõ c01/c06/c10; thuộc tính cố định theo track. |
| `traffic_light` | bbox; `color` xanh/vàng/đỏ; `occluded` | Giao lộ c03/c08/c09; màu đổi theo thời gian. |
| `traffic_sign` | bbox; `occluded`; không có nhóm | Nhiều biển c04/c07; loại trừ bảng hiệu/chữ chèn. |
| `crosswalk` | polygon; `occluded` | Vạch qua đường tại cảnh đô thị. |

Road v2.0 chưa có trong repo. CVAT đang dùng `road_curb` thay `drivable`; Task 12/14 có pilot `traffic_sign.group`, còn v0 không yêu cầu nhóm. Coach chốt hai lệch này trước Round 1.

## 2. Năm quy tắc track

1. **Giữ ID:** một track mỗi instance; giữ ID khi còn nhận diện cùng đối tượng. Không tạo shape rời từng frame.
2. **Bị che:** bật `occluded` nếu che >20% nhưng instance còn nhận diện; vẽ phần thấy được. Giữ tối đa 5 frame liên tiếp bị che hoàn toàn.
3. **Bắt đầu/kết thúc:** bắt đầu khi thấy rõ; `outside` khi rời hình/khuất hoàn toàn quá 5 frame. Nếu trở lại sau ngưỡng, tạo ID mới.
4. **Thuộc tính:** chỉ đổi theo trạng thái thật. Màu đèn có thể đổi; kiểu/màu vạch không đổi. Chói/che không phải đổi màu; không đoán.
5. **Keyframe:** đặt lúc đầu, mỗi 3–5 frame và khi hình học đổi mạnh. Giữ loại, thứ tự/số điểm; kiểm nội suy, sửa lệch/nhảy >10 px.

## 3. Vùng không gán và ca cần log

Không gán HUD/GPS, chữ giờ/tốc độ chèn, nắp capo, vết bẩn/phản chiếu kính, watermark, bảng hiệu, xe/người hoặc lớp ngoài năm lớp đã chọn.

- c02/c05: ranh giới mặt đường/vỉa hè/lề/chỗ đỗ.
- c02/c08 overlap: xe che lane/crosswalk; giữ hay kết thúc ID?
- c01 ban đêm/chói: màu đèn không rõ.
- `traffic_sign.group`: có enum pilot, chưa dùng trong v0; chờ coach chốt.

Log clip/frame, người gán, cách hiểu và lý do tại [`templates/edge_cases.csv`](../templates/edge_cases.csv). Chỉ sửa v1 sau khi coach duyệt form.

## 4. Pilot và tự kiểm tra

Gán thử ≥3 frame khác nhau, mỗi người một frame; đủ 4 frame nếu cả nhóm tham gia, gồm frame khó ở c02/c08. CVAT đang ở mode `annotation`; cần task video/Track mode để thử track và nội suy. Ghi điểm phân vân vào edge-case log.

**Tự kiểm tra:** Quy tắc nào khiến hai người có thể gán khác nhau? Thử frame overlap khó nhất và ghi câu hỏi trước khi chốt v0.
