# Guideline v0 — Road/SVM, teamA

**Phiên bản:** v0 · **Cập nhật:** 2026-12-04 · **Phạm vi:** gán track/keyframe cho 5 lớp Road của teamA
**Trạng thái:** bản làm việc, chưa có bằng chứng coach duyệt khóa Round 1. Quy trình yêu cầu CVAT Interpolation/Track mode; cấu hình live hiện chưa đạt điều kiện này.

Tài liệu này thay bản dự thảo cũ theo dữ liệu và cấu hình CVAT thực tế của teamA. Chỉ hướng dẫn 5 nhãn dưới đây. Không tự suy rộng thành toàn bộ Road v2.0: bản schema đầy đủ và enum thuộc tính chính thức chưa có trong repository.

## 1. Dữ liệu và cấu hình hiện tại

- 10 clip c01–c10; mỗi clip 4 giây, 5 fps, 20 ảnh JPG 1280×720; tổng 200 frame.
- Phủ cảnh sau khi xem frame: giao lộ có đèn c03/c08/c09; đường có vạch rõ c01/c06/c10; nhóm hẻm/vạch mờ/không vạch gồm c02 (đường dưới cầu bộ hành, không có vạch rõ) và c05 (hẻm nhỏ); đoạn nhiều biển c04/c07. c01 có cảnh ban đêm.
- c05 thay clip cũ bằng đoạn 00:00:05–00:00:09 của video Vietnam Road; đây là hẻm nhỏ ở Hà Nội. Nguồn và mốc gốc ở sources.csv. Người yêu cầu xác nhận đã có phép của chủ kênh.
- Quyền/giấy phép của c01–c04 và c06–c10 chưa được xác nhận trong sources.csv. Hoàn tất QCD-25 trước khi chia sẻ hoặc nộp dữ liệu.
- CVAT có 12 Task/Job: 10 task cho 10 clip và 2 bản overlap. ID hiện tại là 1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14; Job ID trùng Task ID. Job 3/9 cũ đã xóa, bản sao mới là Task/Job 13 (c02) và 14 (c08). Danh sách tên/assignee ở TEAM_ASSIGNMENT.md.
- Cặp được chọn cho overlap c02: Task 2 của Vũ Tuyết Trinh và Task 13 của Lương Hoàng Bảo Trân. Cặp c08: Task 10 của Lê Trung Sang và Task 14 của Nguyễn Anh Tiến. API hiện có track ở Task 2 (12), Task 10 (3), Task 11 (5), Task 12 (4) và Task 14 (2); các task khác không có annotation. Task 13 trống nên c02 chưa có baseline cân bằng.
- Thử nghiệm thuộc tính đã được cấu hình riêng trên Task 12 (c10) và Task 14 (c08); track hiện có vẫn được giữ. Các task còn lại chưa có thuộc tính này.
- Quy trình lớp yêu cầu gán video bằng Track mode, keyframe và nội suy; export `CVAT for video 1.1`. Tuy nhiên, API hiện ghi cả 12 Task đang ở mode `annotation` (image mode), kể cả các task có track record. Không coi trạng thái này là đã đáp ứng Track mode; cần chuyển/tạo lại task đúng mode và xác nhận frame trước Round 1.

## 2. Phạm vi và nhãn

Chỉ gán phần tử đường thuộc đúng 5 nhãn trong bảng. Một nhãn chỉ xuất hiện khi có bằng chứng trực quan đủ rõ trong chính frame đó. Không gán xe, người đi bộ/đi xe đạp, biển số, khuôn mặt, tọa độ GPS, nắp capo, vết bẩn kính, HUD, logo, chữ chèn, bảng hiệu cửa hàng hoặc lớp Road/SVM khác ngoài phạm vi 5 nhãn.

| Nhãn CVAT | Hình học | Thuộc tính | Quy tắc gán |
|---|---|---|---|
| `lane` | polyline | `lane.style`: `đơn`/`đôi`; `lane.color`: `trắng`/`vàng` | Đi dọc tâm nét vạch phân làn nhìn thấy. Giữ đoạn quan sát được; dừng khi mất dấu/che khuất, không nối theo suy đoán. Không coi mép đường, bóng, vết vá hay chữ sơn là lane. |
| `road_curb` | polyline | Chưa có thuộc tính được xác nhận | Theo ranh giới bó vỉa nhìn thấy; không theo bóng, mép xe, vũng nước hoặc mép tối không chắc chắn. |
| `crosswalk` | polygon | Chưa có thuộc tính được xác nhận | Khoanh phần vạch qua đường nhìn thấy; không lấy toàn bộ mặt đường, không gộp stop line. Quy ước một polygon cho cả cụm hay từng vạch phải được coach xác nhận. |
| `traffic_light` | bbox (rectangle) | `traffic_light.color`: `xanh`/`vàng`/`đỏ` | Vẽ bounding box chữ nhật bao sát đầu/cụm đèn theo đơn vị instance được coach xác nhận; không lấy cột hoặc nền. Gán màu chỉ khi tín hiệu đọc được. |
| `traffic_sign` | bbox (rectangle) | `traffic_sign.group`: 5 nhóm dưới đây | Vẽ bounding box chữ nhật bao sát mặt biển báo giao thông thật; không lấy cột hoặc bảng hiệu cửa hàng. Chọn nhóm theo bằng chứng và danh sách enum, không đoán khi biển quá mờ/nhỏ. |

`traffic_sign.group` được đề xuất theo 5 nhóm cơ bản của QCVN 41:2024/BGTVT, Điều 11: biển báo cấm; biển hiệu lệnh; biển báo nguy hiểm và cảnh báo; biển chỉ dẫn; biển phụ, biển viết bằng chữ ([văn bản QCVN chính thức](https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/11/51-bgtvt-kem.pdf)). Nếu enum Road v2.0 của lớp khác các nhóm này, ưu tiên schema giảng viên cung cấp và sửa pilot trước Round 1. Geometry, đơn vị instance của crosswalk và đơn vị cụm đèn vẫn cần coach xác nhận.

## 3. Quy tắc gán track và keyframe

1. Tạo một **track cho mỗi đối tượng/instance** và giữ cùng track ID qua các frame khi nhận diện chắc cùng đối tượng. Không tạo một shape rời mới ở mỗi frame trong quy trình video.
2. Đặt keyframe khi đối tượng xuất hiện lần đầu; thêm/sửa keyframe khi vị trí, hình học hoặc trạng thái thay đổi đến mức nội suy không còn khớp. Rà các frame trung gian; không mặc định nội suy là đúng.
3. Với polygon/polyline, giữ nhất quán thứ tự điểm; với polygon giữ cùng điểm bắt đầu và chiều đi để nội suy không xoắn/gãy. Dùng đúng geometry: polyline cho `lane`/`road_curb`, polygon cho `crosswalk`, bbox chữ nhật cho `traffic_light`/`traffic_sign`.
4. Đánh dấu `occluded` khi đối tượng bị che một phần nhưng vẫn nhận diện được. Đánh dấu `outside` khi đối tượng không còn xuất hiện; nếu trở lại và chắc chắn cùng đối tượng thì tiếp tục/merge track theo CVAT. Nếu không chắc danh tính, không nối track và ghi edge case.
5. Chỉ vẽ phần nhìn thấy; không kéo geometry qua vùng khuất, ngoài ảnh hoặc frame không có bằng chứng. Nếu lớp/ranh giới không chắc, không đoán; ghi clip/frame/lý do để QA.
6. Không thêm nhãn cho drivable, stop_line, road_arrow, road_text, xe, người hoặc class Road/SVM ngoài 5 lớp đã chọn.

## 4. Thuộc tính

Bốn thuộc tính đang được thử trên Task 12 và 14 dưới dạng dropdown `select`; giá trị mặc định để trống để annotator tự xác nhận. CVAT lưu tên attribute cục bộ trên label (`style`, `color`, `group`); cách ghi `lane.style` là `label.attribute`.

- `lane.style`: `đơn`, `đôi` — immutable.
- `lane.color`: `trắng`, `vàng` — immutable.
- `traffic_light.color`: `xanh`, `vàng`, `đỏ` — mutable vì tín hiệu có thể đổi theo frame.
- `traffic_sign.group`: `biển báo cấm`, `biển hiệu lệnh`, `biển báo nguy hiểm và cảnh báo`, `biển chỉ dẫn`, `biển phụ, biển viết bằng chữ` — immutable; đây là đề xuất theo QCVN 41:2024, chờ coach xác nhận có khớp Road v2.0 của lớp.
- Không suy màu/nhóm từ đèn bị tắt, chói, che khuất hoặc biển quá nhỏ/mờ; không tự thêm giá trị `unknown`/`other`.
- Attribute mới chưa tự gán giá trị lên track có sẵn. Annotator cần chọn giá trị sau khi xem frame; kiểm tra thay đổi `traffic_light.color` theo frame và tránh flicker giả.
- Các Task khác ngoài 12/14 chưa có attribute pilot. Trước Round 1, Guideline Owner cần đồng bộ schema đã được coach chốt lên các task còn lại.

## 5. Cảnh đặc biệt và loại trừ

- c05: chữ/logo chèn như “Hanoi, Vietnam / Afternoon commute” và watermark không phải traffic_sign; bảng hiệu cửa hàng không phải biển giao thông. Không gán người, xe hoặc các nội dung đó.
- Biển hoặc đèn bị che/chói: gán geometry khi vẫn nhận diện chắc; chỉ gán `traffic_light.color`/`traffic_sign.group` nếu enum và bằng chứng cho phép. Ghi frame cần adjudicate.
- Cảnh tối/mưa, phản chiếu, bóng, vết bẩn kính hoặc vùng mờ: chỉ gán nét/biên thật sự nhìn thấy; không nội suy qua vùng khuất nếu keyframe trung gian không thể được kiểm chứng.
- Trước khi chia sẻ ảnh ngoài vùng dữ liệu riêng của nhóm, làm mờ biển số/khuôn mặt và che GPS theo QCD-26. Đây là yêu cầu riêng tư, không phải nhãn.

## 6. Pre-label và review

Pre-label là gợi ý, không phải ground truth. Pipeline Mapillary/YOLOP trước đây sinh shape theo từng frame (2.126 shape trên 200 frame); shape rời **không phải track** và không được nhập như track nếu chưa liên kết cùng instance qua thời gian, gán keyframe/outside/occluded và review. Shape cũ đã bị xóa. API hiện ghi track ở Task 2 (12), 10 (3), 11 (5), 12 (4) và 14 (2), nhưng cả 12 task vẫn báo mode `annotation`; đây chưa phải cấu hình Track mode hợp lệ.

Khi có pre-label đúng track mode, đối chiếu video gốc, kiểm từng frame và sửa geometry/keyframe/thuộc tính. Ghi `accept`, `edit`, `delete` theo track và `missed` cho đối tượng bị bỏ sót; nêu task/clip/frame, lớp, lý do, model/version và cách tạo track. IAA c02 chưa sẵn sàng: Task 2 có 12 track, Task 13 trống. C08 đang có 3 track ở Task 10 và 2 ở Task 14; chỉ tính sau khi hai lượt hoàn tất, export và task được chuyển đúng Track mode.

Sau khi review, lưu export CVAT đã sửa và so với XML gốc bằng lab.prelabel_acceptance. Chạy lại model/ngưỡng chỉ khi review tìm được lỗi mà pipeline có thể cải thiện; sau mỗi lần chạy phải lưu phiên bản/report riêng và kiểm lại bằng người.

## 7. Điều kiện cần xác nhận trước Round 1

1. Coach xác nhận geometry/đơn vị instance cùng enum đã thử; đặc biệt xác nhận đề xuất 5 nhóm cho `traffic_sign.group` có khớp Road v2.0 của lớp.
2. Tạo/chuyển đủ 12 task sang CVAT Interpolation/Track mode; xác nhận video/chuỗi frame đúng 4 giây, 5 fps, 20 frame 1280×720 và thứ tự khớp frame chuẩn. Nếu tạo task mới, cập nhật ID/assignee trong TEAM_ASSIGNMENT.md.
3. Xác minh quyền/giấy phép cho c01–c04 và c06–c10; hiện chỉ c05 có xác nhận quyền trong nguồn dữ liệu. QCD-25 chưa đạt thì Hold, không chia sẻ/nộp.
4. Coach quyết định cách xử lý baseline c02: Task 2 còn 12 track còn Task 13 trống. Không sao chép nhãn của Trinh sang Trân rồi gọi đó là hai lượt độc lập. C08 hiện có 3 track ở Task 10 và 2 ở Task 14; tiếp tục hai lượt độc lập và không trao đổi trước export.
5. Chạy pilot trên 3 frame liên tiếp, kiểm nội suy/keyframe, thuộc tính, `outside`/`occluded`, các lớp và edge case; coach/nhóm duyệt v0 trước khi Round 1.

## 8. Export, review và IAA

- Export track annotation bằng `CVAT for video 1.1`; giữ file v0 bất biến trước khi sửa theo v1. Kiểm XML có `<track>` và keyframe đúng 20 frame, không export shape rời thay cho track.
- Dùng `lab.prelabel_acceptance` theo track-level khi so pre-label và bản người sửa. Ghi `accept/edit/delete/missed`; không lấy count model làm ground truth.
- IAA chỉ so hai export của cùng clip, cùng 20 frame, cùng schema và baseline đã thống nhất; không so clip khác nhau. Không xem/chia sẻ chỉnh sửa giữa hai annotator trước khi cả hai export.
- Báo F1 theo lớp, Cohen’s κ chỉ cho thuộc tính có enum đã cấu hình, polyline deviation và các kiểm tra ID switch/flicker theo track; diễn giải với clip gốc và ghi giới hạn pre-label nếu hai bên cùng dùng một baseline.

Tham khảo thao tác CVAT: [Track mode](https://docs.cvat.ai/docs/manual/basics/track-mode-basics/) và [Vocabulary — Interpolation/Annotation modes](https://docs.cvat.ai/docs/manual/basics/vocabulary/). Guideline v1 chỉ thay đổi sau khi có mã form và coach decision; ghi ngày, phạm vi nhãn/task và căn cứ trong `templates/changelog.md`.
