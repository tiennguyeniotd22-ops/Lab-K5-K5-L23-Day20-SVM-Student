# Thư mục nộp của nhóm

## Cấu hình teamA hiện tại — 2026-12-04

- Có 12 Task/Job: 10 task cho 10 clip và hai task overlap. ID CVAT hiện tại là 1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14. Overlap c02 là Task 2/13; c08 là Task 10/14. Assignee được đặt ở cấp Task và ở hai Job overlap; xem TEAM_ASSIGNMENT.md.
- API hiện có track ở Task 2 (12), 10 (3), 11 (5), 12 (4), 14 (2); task khác trống. Tất cả task vẫn ở mode `annotation`. Attribute pilot chỉ có trên Task 12/14.
- Guideline vận hành hiện tại: guideline_v0.md. Mỗi Task có 20 ảnh rời ở mode annotation; export là CVAT for images 1.1.
- Cả 12 Task dùng đúng 5 nhãn CVAT: lane/polyline, road_curb/polyline, crosswalk/polygon, traffic_light/bbox (rectangle), traffic_sign/bbox (rectangle). Attribute pilot đã cấu hình trên Task 12/14; các task khác chưa có.
- Report pre-label ghi lại số liệu lịch sử trước lần dọn: 2.126 shape trên 200 frame duy nhất và 2.474 shape tính cả bản sao overlap. API hiện có track ở Task 2 (12), 10 (3), 11 (5), 12 (4), 14 (2). Chi tiết mô hình, revision, checkpoint SHA-256, ngưỡng và giới hạn ở prelabel_report.md; XML/preview nằm trên server tại /home/django/data/prelabel_runs/teamA/ensemble_v2/NN_cXX/.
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
    ├── iaa_report.md            # c02 Task 2/13 và c08 Task 10/14; điền sau hai export/cặp
    ├── prelabel_report.md
    ├── edge_cases.csv
    ├── qc2_sheet.csv
    ├── decision.md
    └── present.pdf              # 5 slide, ảnh đã được làm mờ

Không commit video nguồn, frame có dữ liệu cá nhân, token CVAT hoặc mật khẩu vào repository công khai.
