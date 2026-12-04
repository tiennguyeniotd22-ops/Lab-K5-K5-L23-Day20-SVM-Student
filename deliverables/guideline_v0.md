# Guideline v0 — Road/SVM, teamA

**Ngày:** 2026-12-04 · **Phạm vi:** 10 clip, mỗi clip 20 frame (4 giây/5 fps). Bộ class và geometry dưới đây khớp CVAT. Contact sheet: vạch rõ c01/c06/c10; hẻm/thiếu vạch c02/c05; giao lộ có đèn c03/c08/c09; nhiều biển c04/c07.

## 1. Năm class đang gắn trên CVAT

| Class CVAT | Hình học / thuộc tính | Lý do chọn theo clip |
|---|---|---|
| `lane` | polyline; `lane.style`: đơn/đôi; `lane.color`: trắng/vàng | Vạch rõ c01/c06/c10; thuộc tính cố định theo track. |
| `road_curb` | polyline | Mép bó vỉa nhìn thấy giúp xác định ranh đường ở cảnh đô thị. |
| `crosswalk` | polygon | Vạch qua đường tại cảnh giao lộ/đô thị c03/c08/c09. |
| `traffic_light` | bbox chữ nhật; `traffic_light.color`: xanh/vàng/đỏ | Giao lộ c03/c08/c09; màu đèn có thể đổi theo thời gian. |
| `traffic_sign` | bbox chữ nhật; `traffic_sign.group`: biển báo cấm / biển hiệu lệnh / biển báo nguy hiểm và cảnh báo / biển chỉ dẫn / biển phụ, biển viết bằng chữ | Nhiều biển c04/c07; không nhầm bảng hiệu/chữ chèn. |

Tên class/geometry khớp CVAT: `lane`/polyline, `road_curb`/polyline, `crosswalk`/polygon, `traffic_light`/bbox, `traffic_sign`/bbox. Thuộc tính dropdown mới được thử trên Task 12/14; các task khác chưa có. Năm giá trị `traffic_sign.group` là đề xuất theo QCVN 41:2024, cần coach xác nhận trước khi đồng bộ.

## 2. Năm quy tắc track

1. **Giữ ID:** một track mỗi instance; giữ ID khi còn nhận diện cùng đối tượng. Không tạo shape rời từng frame. `occluded` dùng khi bị che nhưng vẫn nhận diện được.
2. **Bị che:** bật `occluded` nếu che >20% nhưng instance còn nhận diện; vẽ phần thấy được. Giữ tối đa 5 frame liên tiếp bị che hoàn toàn.
3. **Bắt đầu/kết thúc:** bắt đầu khi thấy rõ; `outside` khi rời hình/khuất hoàn toàn quá 5 frame. Nếu trở lại sau ngưỡng, tạo ID mới.
4. **Thuộc tính:** chỉ đổi theo trạng thái thật. Màu đèn có thể đổi; kiểu/màu vạch và nhóm biển giữ nguyên. Chói/che không phải đổi thuộc tính; không đoán.
5. **Keyframe:** đặt lúc đầu, mỗi 3–5 frame và khi hình học đổi mạnh. Giữ loại, thứ tự/số điểm; kiểm nội suy, sửa lệch/nhảy >10 px.

## 3. Vùng không gán và ca cần log

Không gán HUD/GPS, chữ giờ/tốc độ chèn, nắp capo, vết bẩn/phản chiếu kính, watermark, bảng hiệu, xe/người hoặc lớp ngoài năm lớp đã chọn.

- c02/c05: ranh bó vỉa với mép đường/lề/chỗ đỗ không rõ.
- c02/c08 overlap: xe che lane/crosswalk; giữ hay kết thúc ID?
- c01 ban đêm/chói: màu đèn không rõ.
- `traffic_sign.group`: phân nhóm theo đặc điểm mờ/nhỏ khó xác định; chờ coach phân xử.

Log clip/frame, người gán, cách hiểu và lý do tại [`templates/edge_cases.csv`](../templates/edge_cases.csv). Chỉ sửa v1 sau khi coach duyệt form.

## 4. Pilot và tự kiểm tra

Gán thử ≥3 frame khác nhau, mỗi người một frame; đủ 4 frame nếu cả nhóm tham gia, gồm frame khó ở c02/c08. CVAT đang ở mode `annotation`; cần task video/Track mode để thử track và nội suy. Ghi điểm phân vân vào edge-case log.

**Tự kiểm tra:** Quy tắc nào khiến hai người có thể gán khác nhau? Thử frame overlap khó nhất và ghi câu hỏi trước khi chốt v0.
