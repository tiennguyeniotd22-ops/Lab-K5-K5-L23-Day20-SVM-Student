# Guideline v0 — Road/SVM, Day 20 (DỰ THẢO)

**Nhóm:** chưa xác nhận mã · **Phiên bản:** v0 dự thảo trước dữ liệu · **Nguồn:** Road v2.0/QCVN 41 theo README lab. Bản Road v2.0 đầy đủ và schema CVAT lớp cần được đối chiếu trước khi chốt. Không coi nội dung đề xuất dưới đây là quy tắc đã được coach duyệt.

## 1. Phạm vi
10 clip khác nhau, 4 giây/clip, 5 fps, 20 frame rộng 1280 px/clip. Overlap dự kiến c01 (giao lộ có đèn), c02 (hẻm/vạch mờ hoặc bị che); xác nhận sau khi xem contact sheet. Chỉ gán phần tử đường; không gán xe/người, HUD, GPS, chữ/logo chèn, nắp capo, kính bẩn, vùng không đủ rõ hoặc thông tin cá nhân. Chữ/vạch thật trên mặt đường không phải HUD nhưng ngoài phạm vi 5 lớp dự kiến nếu thuộc lớp khác. Không suy diễn phần không quan sát được.

## 2. Năm lớp đề xuất (chốt theo contact sheet)
| Label chính xác | Geometry / thuộc tính | Quy tắc gán và lý do |
|---|---|---|
| lane | polyline; style, color theo schema lớp | Đi theo tim nét vạch nhìn thấy, giữ thứ tự điểm nhất quán; không tự kéo dài qua vùng không rõ. Phục vụ đường có vạch rõ/vạch mờ. |
| road_curb | polyline (xác nhận schema lớp) | Theo đường biên bó vỉa nhìn thấy, không gán bóng đổ hoặc mép xe; hữu ích trong hẻm. |
| crosswalk | polygon (xác nhận schema lớp) | Khoanh vùng vạch qua đường nhìn thấy theo quy tắc Road v2.0; không nhầm stop_line hay vùng drivable; hữu ích tại giao lộ. |
| traffic_light | box; color bắt buộc | Box sát cụm đèn theo đơn vị đối tượng trong Road v2.0; không lấy cả cột, không suy đoán màu khi không rõ. |
| traffic_sign | box; group bắt buộc | Box sát mặt biển, không lấy cột; nhóm biển theo Road v2.0/QCVN 41, không đoán nhóm khi không đọc được. |

Mọi lớp dùng track; thuộc tính che khuất theo CVAT/schema lớp. Danh sách giá trị color/style/group và cách ghi unknown phải lấy từ schema chính thức; nếu không hỗ trợ unknown, đưa QA thay vì tự tạo giá trị. Không đổi label hoặc geometry chính thức. Nếu contact sheet không hỗ trợ đủ lớp, điều chỉnh trước khi khóa v0.

## 3. Năm quy tắc video
1. **ID:** một phần tử vật lý giữ một track ID trong clip; không dùng lại ID cho vật khác, không tách ID khi chỉ đổi góc nhìn/màu đèn. ID giữa clip hoặc annotator không cần giống nhau.
2. **Che khuất:** phần tử bị che một phần vẫn giữ ID, bật occluded và gán phần đủ căn cứ theo Road v2.0; không bật outside chỉ vì che một phần. Nếu hoàn toàn không nhìn thấy và không thể gán hình, không vẽ hình giả; dùng outside để dừng shape hiển thị nếu phù hợp schema/quy tắc lớp. Đề xuất rà thủ công mọi khoảng che >3 frame (0,6 s ở 5 fps), không tự coi 3 frame là giới hạn chính thức hoặc tự đổi ID. Chỉ nối lại khi xác định chắc cùng vật; chờ coach chốt giới hạn.
3. **Vòng đời/mở track mới:** bắt đầu ở frame đầu đủ nhận diện, kết thúc tại frame đầu không còn hiện diện/không thể gán; tạo track mới cho vật khác hoặc không thể xác nhận cùng vật sau gián đoạn (đưa QA khi nghi ngờ). Không kéo track ra ngoài thời gian nhìn thấy.
4. **Thuộc tính:** giữ nhóm biển/kiểu vạch ổn định trừ khi có căn cứ; color đèn đổi tại frame thực tế đổi, không đổi chỉ vì chói/mờ. Thêm keyframe tại thời điểm đổi; A→B→A chỉ là cờ nghi flicker, cần xem clip.
5. **Hình học/keyframe:** đặt keyframe đầu/cuối và tại biến đổi rõ về hình, che khuất, thuộc tính; kiểm toàn bộ frame nội suy, sửa lệch hình; giữ số/thứ tự điểm tương thích khi nội suy polygon/polyline. Bước nhảy >10 px cần xem lại chuyển động camera trước khi kết luận lỗi.

## 4. Pilot và câu hỏi cần xác nhận
Chọn 3 frame khác nhau từ dữ liệu thực, gán thử độc lập, ghi clip/frame và tối thiểu 3 ca chưa rõ. Các tình huống dưới đây chỉ là giả thuyết để tìm khi xem ảnh, chưa phải edge case đã quan sát:
- Vạch mờ/đứt hoặc bị xe che: khi nào dừng polyline, nối lại và giữ ID?
- Đèn chói hoặc đổi màu giữa hai frame: thuộc tính không xác định được ghi thế nào?
- Biển bị che một phần/biển phụ: giới hạn box và nhóm biển?
- Vạch qua đường bị che: phạm vi polygon phần nhìn thấy theo Road v2.0?

**Trạng thái:** chưa có contact sheet, chưa xác nhận 5 lớp, chưa pilot 3 frame. Sau pilot khóa v0 trước Round 1; thay đổi v0→v1 chỉ áp dụng sau form được coach duyệt và ghi changelog. Xuất guideline_v0.pdf một trang từ bản đã chốt để nộp Drive.
