# Thư mục nộp của nhóm

Tạo thư mục riêng trên Drive lớp theo mã nhóm. Dùng cấu trúc dưới đây; video gốc có thông tin cá nhân không gửi qua email hoặc repo công khai.

```text
teamA/
├── sources.csv
├── contact_sheet.jpg
├── contact_sheets/          # contact sheet 20 frame của từng clip
├── frames/                  # c01…c10, mỗi thư mục 20 ảnh JPG 1280 px
├── guideline_v0.pdf
├── guideline_v1.pdf
├── changelog.md
├── cvat_export/             # CVAT video 1.1; mỗi annotator và team-gold
├── iaa_report.md            # IAA v0 và v1 trên cả hai overlap clip
├── prelabel_report.md
├── edge_cases.csv
├── qc2_sheet.csv
├── decision.md
└── present.pdf              # 5 slide, ảnh đã làm mờ
```

`raw/` chỉ giữ trong thư mục Drive được lớp cho phép. Không commit video nguồn, ảnh có biển số/mặt người/GPS, token CVAT hoặc thông tin cá nhân vào repository.
