# Phân công thành viên và CVAT — teamA

**Cập nhật:** 2026-12-04. Đối chiếu với CVAT live của teamA. Danh sách Task/Job, nhãn và trạng thái dưới đây là cấu hình hiện tại; nếu CVAT đổi, cập nhật bảng này cùng deliverables/guideline_v0.md. Thông tin kết nối server không lưu trong repository.

## Thành viên và nhiệm vụ

| Thành viên | Username CVAT | Vai trò | Nhiệm vụ |
|---|---|---|---|
| Nguyễn Anh Tiến | nguyenanhtien | Nhóm trưởng, Guideline Owner | Theo dõi tiến độ; giữ Guideline v0/v1, form thay đổi và changelog; xin coach duyệt thay đổi; điều phối nộp bài; gán nhãn c10 và overlap c08 (Task/Job 14). |
| Lương Hoàng Bảo Trân | luonghoangbaotran | Reviewer / QA | Review ít nhất 10 shape pre-label, ghi accept/edit/delete/missed sau khi đối chiếu bản đã sửa; rà QCD-25…27, quyền riêng tư, edge case và QC2; gán nhãn c09 và overlap c02 (Task/Job 13). |
| Vũ Tuyết Trinh | vutuyettrinh | Annotator + Data Lead | Gán nhãn c01–c04; quản lý sources.csv, nguồn/bằng chứng, frame/contact sheet và registry Task; kiểm tên/thứ tự frame, theo dõi import pre-label và lưu log. |
| Lê Trung Sang | letrungsang | Annotator | Gán nhãn c05–c08; ghi edge case; rà kỹ c05 để loại chữ/logo chèn và bảng hiệu cửa hàng khỏi traffic_sign. |

Data Lead là Vũ Tuyết Trinh (tương ứng vai “bạn” trong phân công ban đầu). Bốn tài khoản CVAT đã được tạo; không đưa mật khẩu hoặc token vào Git.

## Danh sách 12 Task/Job hiện hành

Thứ tự theo tên task được sắp tăng dần; 10 task cho 10 clip và 2 task sao chép cho overlap. Job 3 và 9 cũ đã xóa; task/job bản sao mới nhận ID 13 và 14. Task ID và Job ID hiện trùng nhau trong cấu hình 1 Task = 1 Job.

| STT | Job ID | Task ID | Tên Task CVAT | Clip / loại cảnh | Người được giao |
|---:|---:|---:|---|---|---|
| 01 | 1 | 1 | 01_teamA_c01_vutuyettrinh | c01 — đường có vạch rõ, ban đêm | Vũ Tuyết Trinh |
| 02a | 2 | 2 | 02_teamA_c02_vutuyettrinh | c02 — đường dưới cầu bộ hành, không có vạch rõ (overlap A) | Vũ Tuyết Trinh |
| 02b | 13 | 13 | 02b_teamA_c02_luonghoangbaotran_overlap | c02 — bản overlap độc lập | Lương Hoàng Bảo Trân |
| 03 | 4 | 4 | 03_teamA_c03_vutuyettrinh | c03 — giao lộ có đèn | Vũ Tuyết Trinh |
| 04 | 5 | 5 | 04_teamA_c04_vutuyettrinh | c04 — đoạn nhiều biển | Vũ Tuyết Trinh |
| 05 | 6 | 6 | 05_teamA_c05_letrungsang | c05 — hẻm nhỏ ở Hà Nội, clip thay thế | Lê Trung Sang |
| 06 | 7 | 7 | 06_teamA_c06_letrungsang | c06 — đường có vạch rõ | Lê Trung Sang |
| 07 | 8 | 8 | 07_teamA_c07_letrungsang | c07 — đoạn nhiều biển | Lê Trung Sang |
| 08a | 10 | 10 | 08_teamA_c08_letrungsang | c08 — giao lộ có đèn (overlap B) | Lê Trung Sang |
| 08b | 14 | 14 | 08b_teamA_c08_nguyenanhtien_overlap | c08 — bản overlap độc lập | Nguyễn Anh Tiến |
| 09 | 11 | 11 | 09_teamA_c09_luonghoangbaotran | c09 — giao lộ có đèn | Lương Hoàng Bảo Trân |
| 10 | 12 | 12 | 10_teamA_c10_nguyenanhtien | c10 — đường có vạch rõ | Nguyễn Anh Tiến |

Các cặp được chọn cho overlap: c02 so sánh Task/Job 2 (Vũ Tuyết Trinh) với 13 (Lương Hoàng Bảo Trân); c08 so sánh Task/Job 10 (Lê Trung Sang) với 14 (Nguyễn Anh Tiến).

## Trạng thái annotation hiện tại

Trạng thái CVAT API hiện tại: Task 2 có 12 track, Task 10 có 3, Task 11 có 5, Task 12 có 4 và Task 14 có 2; task còn lại không có annotation. Cả 12 task vẫn báo mode `annotation`, chưa đạt Track/Interpolation mode. Attribute pilot đã thêm trên Task 12 và 14; track count sau khi thêm không đổi. Task 13 trống còn Task 2 có 12 track, nên cặp c02 chưa có baseline cân bằng để tính IAA. Không xem/chia sẻ chỉnh sửa trước khi hoàn tất các lượt gán độc lập.

## Tải công việc và dữ liệu

- Tổng dữ liệu: 10 clip × 20 frame = 200 ảnh; mỗi ảnh 1280×720.
- Phân công: Vũ Tuyết Trinh 4 Job / 80 frame; Lê Trung Sang 4 Job / 80 frame; Lương Hoàng Bảo Trân 2 Job / 40 frame; Nguyễn Anh Tiến 2 Job / 40 frame. Hai clip overlap làm tổng số task-frame là 240 cho 200 frame nguồn duy nhất.
- Phủ cảnh sau khi xem frame: giao lộ có đèn c03/c08/c09; đường có vạch rõ c01/c06/c10; nhóm hẻm/vạch mờ/không vạch gồm c02 (đường không vạch rõ) và c05 (hẻm nhỏ); đoạn nhiều biển c04/c07. c01 là cảnh ban đêm.
- c05 thay clip cũ bằng đoạn 00:00:05–00:00:09 trong video Vietnam Road. Người yêu cầu xác nhận đã có phép của chủ kênh; tệp cục bộ là clip 4 giây và mốc nguồn ghi trong sources.csv.
- sources.csv mới ghi nhận xác nhận quyền chủ kênh cho c05. Quyền/giấy phép của c01–c04 và c06–c10 còn chờ xác minh; xử lý QCD-25 trước khi chia sẻ hoặc nộp.
- Bảng hiệu cửa hàng, chữ/logo chèn, xe và người không thuộc năm nhãn CVAT.

## Schema CVAT hiện tại

Cả 12 Task dùng 5 nhãn và hình học dưới đây:

| Nhãn | Hình học |
|---|---|
| lane | polyline |
| road_curb | polyline |
| crosswalk | polygon |
| traffic_light | bbox (rectangle) |
| traffic_sign | bbox (rectangle) |

CVAT hiện vẫn ghi mode `annotation`; đây chưa đạt chuẩn Track/Interpolation mode đã chốt trong guideline. Thử nghiệm thuộc tính đang có trên Task 12/14: `lane.style` (đơn/đôi), `lane.color` (trắng/vàng), `traffic_light.color` (xanh/vàng/đỏ) và `traffic_sign.group` (5 nhóm QCVN 41:2024, chờ coach xác nhận Road v2.0). Các task khác chưa có bộ thuộc tính này. Chi tiết nằm trong deliverables/guideline_v0.md.

## Handoff cho nhóm

1. Vũ Tuyết Trinh xác nhận nguồn/frame và theo dõi trạng thái 12 Task/Job.
2. Trân chỉ rà pre-label sau khi có baseline được thống nhất; không tính IAA c02 khi Task 2 còn 12 track nhưng Task 13 trống. Với c08, Task 10/14 hiện có 3/2 track; nhận đủ export độc lập sau khi task chuyển đúng Track mode rồi mới tính IAA.
3. Mỗi annotator rà hết 20 frame của các Task được giao theo Guideline v0; không xem/chuyển nhãn từ Task của thành viên khác.
4. Nguyễn Anh Tiến ghi vấn đề Guideline vào form/changelog; chỉ đổi quy tắc sau khi có coach decision.
5. Với từng cặp overlap, không trao đổi hoặc xem bản sửa của người kia trước khi cả hai export xong. IAA chỉ tính sau đó; image mode không có ID switch/flicker theo thời gian.

Kiểm tra nguồn/frame cho cấu hình teamA:

    python -m lab.check_dataset --root . --team teamA --expected-overlaps 2

`sources.csv` đánh dấu c02 và c08 là hai clip overlap; mỗi cặp có hai task độc lập như bảng trên.
