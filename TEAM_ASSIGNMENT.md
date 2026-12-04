# Phân công thành viên và CVAT — teamA

**Cập nhật:** 2026-12-04. Đối chiếu với CVAT live của teamA. Danh sách Task/Job, nhãn và trạng thái dưới đây là cấu hình hiện tại; nếu CVAT đổi, cập nhật bảng này cùng deliverables/guideline_v0.md. Thông tin kết nối server không lưu trong repository.

## Thành viên và nhiệm vụ

| Thành viên | Username CVAT | Vai trò | Nhiệm vụ |
|---|---|---|---|
| Nguyễn Anh Tiến | nguyenanhtien | Nhóm trưởng, Guideline Owner | Theo dõi tiến độ; giữ Guideline v0/v1, form thay đổi và changelog; xin coach duyệt thay đổi; điều phối nộp bài; gán nhãn c10. |
| Lương Hoàng Bảo Trân | luonghoangbaotran | Reviewer / QA | Review ít nhất 10 shape pre-label trên các clip, ghi accept/edit/delete/missed sau khi đối chiếu bản đã sửa; rà QCD-25…27, quyền riêng tư, edge case và QC2; gán nhãn c09. |
| Vũ Tuyết Trinh | vutuyettrinh | Annotator + Data Lead | Gán nhãn c01–c04; quản lý sources.csv, nguồn/bằng chứng, frame/contact sheet và registry Task; kiểm tên/thứ tự frame, theo dõi import pre-label và lưu log. |
| Lê Trung Sang | letrungsang | Annotator | Gán nhãn c05–c08; ghi edge case; rà kỹ c05 để loại chữ/logo chèn và bảng hiệu cửa hàng khỏi traffic_sign. |

Data Lead là Vũ Tuyết Trinh (tương ứng vai “bạn” trong phân công ban đầu). Bốn tài khoản CVAT đã được tạo; không đưa mật khẩu hoặc token vào Git.

## Danh sách 10 Task/Job hiện hành

Thứ tự 01–10 nằm trong tên Task để sắp xếp dễ nhìn. ID CVAT gốc được giữ nguyên sau khi xóa hai bản gán độc lập trùng clip; vì vậy có khoảng trống ở ID 3 và 9. Task ID và Job ID hiện trùng nhau trong cấu hình 1 Task = 1 Job.

| STT | Job ID | Task ID | Tên Task CVAT | Clip / loại cảnh | Người được giao |
|---:|---:|---:|---|---|---|
| 01 | 1 | 1 | 01_teamA_c01_vutuyettrinh | c01 — đường có vạch rõ, ban đêm | Vũ Tuyết Trinh |
| 02 | 2 | 2 | 02_teamA_c02_vutuyettrinh | c02 — đường dưới cầu bộ hành, không có vạch rõ | Vũ Tuyết Trinh |
| 03 | 4 | 4 | 03_teamA_c03_vutuyettrinh | c03 — giao lộ có đèn | Vũ Tuyết Trinh |
| 04 | 5 | 5 | 04_teamA_c04_vutuyettrinh | c04 — đoạn nhiều biển | Vũ Tuyết Trinh |
| 05 | 6 | 6 | 05_teamA_c05_letrungsang | c05 — hẻm nhỏ ở Hà Nội, clip thay thế | Lê Trung Sang |
| 06 | 7 | 7 | 06_teamA_c06_letrungsang | c06 — đường có vạch rõ | Lê Trung Sang |
| 07 | 8 | 8 | 07_teamA_c07_letrungsang | c07 — đoạn nhiều biển | Lê Trung Sang |
| 08 | 10 | 10 | 08_teamA_c08_letrungsang | c08 — giao lộ có đèn | Lê Trung Sang |
| 09 | 11 | 11 | 09_teamA_c09_luonghoangbaotran | c09 — giao lộ có đèn | Lương Hoàng Bảo Trân |
| 10 | 12 | 12 | 10_teamA_c10_nguyenanhtien | c10 — đường có vạch rõ | Nguyễn Anh Tiến |

Job 3 (bản c02 của Sang) và Job 9 (bản c08 của Trinh) đã được xóa theo yêu cầu gộp. c02 và c08 từng được chọn làm clip overlap; hiện mỗi clip chỉ còn một Task/người gán nên **không còn overlap độc lập và không tính IAA**. Assignee được cấu hình ở cấp Task; trường assignee cấp Job hiện để trống.

## Tải công việc và dữ liệu

- Tổng dữ liệu: 10 clip × 20 frame = 200 ảnh; mỗi ảnh 1280×720.
- Phân công: Vũ Tuyết Trinh 4 clip / 80 frame; Lê Trung Sang 4 clip / 80 frame; Lương Hoàng Bảo Trân 1 clip / 20 frame; Nguyễn Anh Tiến 1 clip / 20 frame.
- Phủ cảnh sau khi xem frame: giao lộ có đèn c03/c08/c09; đường có vạch rõ c01/c06/c10; nhóm hẻm/vạch mờ/không vạch gồm c02 (đường không vạch rõ) và c05 (hẻm nhỏ); đoạn nhiều biển c04/c07. c01 là cảnh ban đêm.
- c05 thay clip cũ bằng đoạn 00:00:05–00:00:09 trong video Vietnam Road. Người yêu cầu xác nhận đã có phép của chủ kênh; tệp cục bộ là clip 4 giây và mốc nguồn ghi trong sources.csv.
- sources.csv mới ghi nhận xác nhận quyền chủ kênh cho c05. Quyền/giấy phép của c01–c04 và c06–c10 còn chờ xác minh; xử lý QCD-25 trước khi chia sẻ hoặc nộp.
- Bảng hiệu cửa hàng, chữ/logo chèn, xe và người không thuộc năm nhãn CVAT.

## Schema CVAT hiện tại

Cả 10 Task dùng 5 nhãn và hình học dưới đây:

| Nhãn | Hình học |
|---|---|
| lane | polyline |
| road_curb | polyline |
| crosswalk | polygon |
| traffic_light | rectangle |
| traffic_sign | rectangle |

Task mode là annotation với 20 ảnh rời; gán từng frame, không tạo track/keyframe nội suy. Các thuộc tính lane.style, lane.color và traffic_light.color chưa được cấu hình cùng enum chính thức. `traffic_sign` là một nhãn chung, không chia nhóm. Không tự tạo hoặc đoán giá trị thuộc tính. Chi tiết và điều kiện cần xác nhận nằm trong deliverables/guideline_v0.md.

## Handoff cho nhóm

1. Vũ Tuyết Trinh xác nhận nguồn/frame và theo dõi trạng thái 10 Task.
2. Reviewer rà pre-label trên tối thiểu 10 shape, sửa/xóa dự đoán sai và ghi shape bị bỏ sót; chưa báo acceptance trước khi có export review.
3. Mỗi annotator rà hết 20 frame của các Task được giao theo Guideline v0; không xem/chuyển nhãn từ Task của thành viên khác.
4. Nguyễn Anh Tiến ghi vấn đề Guideline vào form/changelog; chỉ đổi quy tắc sau khi có coach decision.
5. Không báo IAA cho cấu hình hiện tại. Khôi phục overlap độc lập chỉ khi nhóm được giao lại hai Task cho cùng clip và có hai export độc lập.

Kiểm tra nguồn/frame cho cấu hình teamA:

    python -m lab.check_dataset --root . --team teamA --expected-overlaps 0

Với quy trình chung có hai clip overlap độc lập, dùng cấu hình validator tương ứng; teamA hiện không ở cấu hình đó.
