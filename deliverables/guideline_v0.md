# Guideline v0 — Road/SVM, teamA

**Phiên bản:** v0 · **Cập nhật:** 2026-12-04 · **Phạm vi:** pilot/pre-label trên các Task CVAT hiện tại
**Trạng thái:** quy tắc vận hành cho 5 nhãn đang có; chưa có bằng chứng coach duyệt bản khóa Round 1.

Tài liệu này thay bản dự thảo cũ theo dữ liệu và cấu hình CVAT thực tế của teamA. Chỉ hướng dẫn 5 nhãn dưới đây. Không tự suy rộng thành toàn bộ Road v2.0: bản schema đầy đủ và enum thuộc tính chính thức chưa có trong repository.

## 1. Dữ liệu và cấu hình hiện tại

- 10 clip c01–c10; mỗi clip 4 giây, 5 fps, 20 ảnh JPG 1280×720; tổng 200 frame.
- Phủ cảnh sau khi xem frame: giao lộ có đèn c03/c08/c09; đường có vạch rõ c01/c06/c10; nhóm hẻm/vạch mờ/không vạch gồm c02 (đường dưới cầu bộ hành, không có vạch rõ) và c05 (hẻm nhỏ); đoạn nhiều biển c04/c07. c01 có cảnh ban đêm.
- c05 thay clip cũ bằng đoạn 00:00:05–00:00:09 của video Vietnam Road; đây là hẻm nhỏ ở Hà Nội. Nguồn và mốc gốc ở sources.csv. Người yêu cầu xác nhận đã có phép của chủ kênh.
- Quyền/giấy phép của c01–c04 và c06–c10 chưa được xác nhận trong sources.csv. Hoàn tất QCD-25 trước khi chia sẻ hoặc nộp dữ liệu.
- CVAT có 12 Task/Job: 10 task cho 10 clip và 2 bản overlap. ID hiện tại là 1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14; Job ID trùng Task ID. Job 3/9 cũ đã xóa, bản sao mới là Task/Job 13 (c02) và 14 (c08). Danh sách tên/assignee ở TEAM_ASSIGNMENT.md.
- Cặp được chọn cho overlap c02: Task 2 của Vũ Tuyết Trinh và Task 13 của Lương Hoàng Bảo Trân. Cặp c08: Task 10 của Lê Trung Sang và Task 14 của Nguyễn Anh Tiến. Hiện Task 2 còn 12 track, Task 13 trống; Task 10/14 đều trống. Chưa tính IAA c02 cho tới khi coach thống nhất baseline.
- Mỗi Task ở CVAT mode annotation, gồm 20 ảnh rời. Export tương ứng là CVAT for images 1.1; ID switch/flicker/track interpolation không áp dụng.

## 2. Phạm vi và nhãn

Chỉ gán phần tử đường thuộc đúng 5 nhãn trong bảng. Một nhãn chỉ xuất hiện khi có bằng chứng trực quan đủ rõ trong chính frame đó. Không gán xe, người đi bộ/đi xe đạp, biển số, khuôn mặt, tọa độ GPS, nắp capo, vết bẩn kính, HUD, logo, chữ chèn, bảng hiệu cửa hàng hoặc lớp Road/SVM khác ngoài phạm vi 5 nhãn.

| Nhãn CVAT | Hình học hiện có | Quy tắc gán |
|---|---|---|
| lane | polyline | Vẽ dọc tim nét vạch phân làn nhìn thấy. Giữ từng đoạn quan sát được; dừng ở chỗ bị che hoặc mất dấu, không nối theo suy đoán. Không coi mép đường, bóng, vết vá hay chữ sơn là lane. |
| road_curb | polyline | Theo ranh giới bó vỉa giữa mặt đường và bó vỉa nhìn thấy. Không theo bóng đổ, mép xe, vũng nước hoặc mép tối không chắc là bó vỉa. |
| crosswalk | polygon | Khoanh phần vạch qua đường nhìn thấy. Không lấy toàn bộ mặt đường và không gộp stop line. Nếu không xác định được phạm vi vạch qua đường, ghi clip/frame để Reviewer adjudicate. |
| traffic_light | rectangle | Box sát cụm đầu đèn giao thông; không lấy cột đèn hoặc nền xung quanh. Không gán màu khi không đọc được tín hiệu trong frame. |
| traffic_sign | rectangle | Box sát mặt biển báo giao thông thật; không lấy cột, biển phụ không nhận diện được, bảng chỉ dẫn thương mại hoặc bảng hiệu cửa hàng. Gộp biển hợp lệ vào một nhãn chung, không chia nhóm. |

Hình học trong bảng phản ánh cấu hình CVAT hiện tại, không thay thế schema chính thức. Bản Road v2.0 đầy đủ chưa có trong repo để xác nhận geometry, đơn vị instance của crosswalk và các enum thuộc tính. Ghi ca không rõ vào edge_cases.csv; không tự sửa schema để làm vừa model.

## 3. Quy tắc gán frame

1. Mỗi shape thuộc một frame cụ thể; gán đúng phần nhìn thấy trong frame đó. Không kéo shape qua vùng bị khuất, ngoài ảnh hoặc frame khác.
2. Nếu chỉ thấy một phần đối tượng nhưng phần nhìn thấy đủ nhận diện, gán phần quan sát được. Nếu lớp hoặc ranh giới không đủ rõ, không đoán; ghi clip/frame và lý do để QA.
3. Không dùng track ID, keyframe, outside hay flicker trong các Task annotation ảnh rời. Chỉ dùng thuộc tính occluded nếu CVAT task đã được cấu hình rõ; cấu hình hiện tại chưa có thuộc tính này.
4. Dùng box sát đối tượng cho traffic_light/traffic_sign; đặt điểm polyline theo nét/ranh giới nhìn thấy; polygon không bao gồm mặt đường không có vạch crosswalk.
5. Không thêm nhãn cho drivable, stop_line, road_arrow, road_text hoặc class khác chưa được chọn.

## 4. Thuộc tính

Deliverable nguồn liệt kê lane.style, lane.color và traffic_light.color. Các thuộc tính và danh sách enum chính thức hiện chưa được cấu hình trên 12 Task CVAT và không có schema đầy đủ trong repository. `traffic_sign` là một lớp chung, không có thuộc tính chia nhóm.

- Pre-label và pilot hiện chỉ tạo/review class cùng hình học; để trống thuộc tính.
- Không tự tạo unknown/other hoặc suy ra enum từ màu pixel hay dự đoán model.
- Trước Round 1, Guideline Owner cần đưa schema Road v2.0 chính thức vào repo/CVAT và ghi chính xác enum/điều kiện dùng. Nếu thuộc tính là bắt buộc mà chưa có enum, dừng khóa Round 1 và chuyển câu hỏi cho coach.

## 5. Cảnh đặc biệt và loại trừ

- c05: chữ/logo chèn như “Hanoi, Vietnam / Afternoon commute” và watermark không phải traffic_sign; bảng hiệu cửa hàng không phải biển giao thông. Không gán người, xe hoặc các nội dung đó.
- Biển hoặc đèn bị che/chói: gán geometry khi vẫn nhận diện chắc; không đoán màu đèn. `traffic_sign` giữ chung một lớp, không gán nhóm biển. Ghi frame cần adjudicate.
- Cảnh tối/mưa, phản chiếu, bóng, vết bẩn kính hoặc vùng mờ: chỉ gán nét/biên thật sự nhìn thấy; không nội suy sang phần khuất.
- Trước khi chia sẻ ảnh ngoài vùng dữ liệu riêng của nhóm, làm mờ biển số/khuôn mặt và che GPS theo QCD-26. Đây là yêu cầu riêng tư, không phải nhãn.

## 6. Pre-label và review

Pre-label là gợi ý hình học, không phải ground truth. Sau lần dọn annotation ngày 2026-12-04, chỉ Task 2 còn 12 track; 11 task khác trống. Vì cặp c02 hiện có baseline khác nhau (Task 2 có track, Task 13 trống), chưa dùng cặp này để tính IAA cho tới khi coach thống nhất cách đồng bộ. Cặp c08 (Task 10/14) đều trống và có thể bắt đầu cùng baseline rỗng. Khi review, đối chiếu frame gốc và ghi accept, edit, delete; ghi missed riêng cho đối tượng bị bỏ sót.

Sau khi review, lưu export CVAT đã sửa và so với XML gốc bằng lab.prelabel_acceptance. Chạy lại model/ngưỡng chỉ khi review tìm được lỗi mà pipeline có thể cải thiện; sau mỗi lần chạy phải lưu phiên bản/report riêng và kiểm lại bằng người.

## 7. Điều kiện cần xác nhận trước Round 1

1. Bổ sung schema Road v2.0 chính thức: geometry/đơn vị instance, thuộc tính bắt buộc và enum cho 5 nhãn; đồng bộ với CVAT.
2. Coach xác nhận mode annotation ảnh rời là chấp nhận được. Nếu cần video/track interpolation, tạo lại task và viết lại quy tắc theo thời gian trước khi bắt đầu.
3. Xác minh nguồn/giấy phép cho c01–c04 và c06–c10; nguồn thiếu/không phép phải Hold hoặc thay.
4. Chỉ tính IAA sau khi hai task trong cặp có baseline phù hợp và đủ hai export độc lập. Hiện c02 (Task 2/13) chưa đủ điều kiện vì Task 2 giữ 12 track còn Task 13 trống; c08 (Task 10/14) đều trống. Vì task hiện ở image mode, không báo ID switch/flicker theo thời gian.
5. Coach/nhóm duyệt pilot, edge case và bản Guideline v0 trước khi đánh dấu Round 1 sẵn sàng.

Guideline v1 chỉ thay đổi sau khi có mã form và coach decision; ghi ngày, phạm vi nhãn/task và căn cứ trong templates/changelog.md.
