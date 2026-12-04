# Thư mục nộp của nhóm

## Cấu hình teamA hiện tại — 2026-12-04

- Có 10 Task/Job cho 10 clip. Tên hiển thị được đánh số 01–10; ID CVAT gốc là 1, 2, 4, 5, 6, 7, 8, 10, 11, 12. Assignee được đặt ở cấp Task; xem TEAM_ASSIGNMENT.md.
- Hai bản gán độc lập thứ hai cho c02/c08 đã bị xóa khi gộp job. Không còn overlap hoạt động; IAA là N/A.
- Guideline vận hành hiện tại: guideline_v0.md. Mỗi Task có 20 ảnh rời ở mode annotation; export là CVAT for images 1.1.
- Cả 10 Task dùng đúng 5 nhãn CVAT: lane/polyline, road_curb/polyline, crosswalk/polygon, traffic_light/rectangle, traffic_sign/rectangle. Thuộc tính và enum Road v2.0 chưa được cấu hình; pre-label chỉ đề xuất nhãn/hình học.
- Pre-label Mask2Former/Mapillary Vistas + bộ lọc lane YOLOP đã chạy trên 200 frame. Đã import 2.126 shape nháp vào 10 task CVAT và đối chiếu số shape theo từng task với XML nguồn. Report, revision, checkpoint SHA-256, ngưỡng và hạn chế ở prelabel_report.md. XML/preview nằm trên server tại /home/django/data/prelabel_runs/teamA/ensemble_v2/NN_cXX/; chưa có human-reviewed acceptance metrics.
- c05 là nguồn duy nhất hiện có xác nhận quyền chủ kênh trong sources.csv. Xác minh các nguồn khác trước khi chia sẻ/nộp.

Tạo thư mục riêng trên Drive lớp theo mã nhóm. Dùng cấu trúc dưới đây; raw video và dữ liệu cá nhân chỉ lưu trong vùng Drive được lớp cho phép.

    teamA/
    ├── sources.csv
    ├── contact_sheet.jpg
    ├── contact_sheets/
    ├── frames/                  # c01…c10, mỗi thư mục 20 ảnh JPG 1280×720
    ├── guideline_v0.pdf
    ├── guideline_v1.pdf
    ├── changelog.md
    ├── cvat_export/             # CVAT for images 1.1 cho mode annotation hiện tại
    ├── iaa_report.md            # N/A hiện tại; không có overlap độc lập
    ├── prelabel_report.md
    ├── edge_cases.csv
    ├── qc2_sheet.csv
    ├── decision.md
    └── present.pdf              # 5 slide, ảnh đã được làm mờ

Không commit video nguồn, frame có dữ liệu cá nhân, token CVAT hoặc mật khẩu vào repository công khai.
