# Thư mục sản phẩm nộp — teamA

Tài liệu này đối chiếu danh mục sản phẩm nộp theo mục **7. Sản phẩm nộp & mẫu** của hướng dẫn bài lab (`Lab_Day_20.html`). Gói nộp chính thức được đặt trên **thư mục Drive của nhóm**; repository GitHub chỉ lưu mã nguồn, báo cáo, biểu mẫu và các file XML đã ẩn thông tin máy chủ (không đẩy video gốc hay ảnh có biển số, mặt người, toạ độ GPS).

## 1. Cấu trúc gói nộp trên Drive nhóm

```text
teamA/
├── sources.csv                  # Đủ 10 clip, ghi nhận nguồn và việc xin phép chủ kênh
├── contact_sheet.jpg            # Ảnh tổng quan 10 clip
├── contact_sheets/              # Contact sheet 20 frame cho từng clip (c01…c10)
├── frames/                      # 10 clip × 20 ảnh JPG rộng 1280 px
├── guideline_v0.pdf             # Xuất từ templates/guideline_v0.md
├── guideline_v1.pdf             # Cập nhật sau khi coach duyệt form ở Task 5
├── changelog.md                 # Nhật ký thay đổi v0 → v1 kèm mã form
├── cvat_export/                 # File CVAT for video 1.1 của từng clip + team-gold
├── iaa_report.md                # Đồng thuận v0 → v1 (đã có số liệu v0)
├── prelabel_report.md           # Model, thống kê giữ/sửa/xoá/bỏ sót và 3 ca bỏ sót
├── edge_cases.csv               # Ít nhất 5 ca khó (phân loại A–D)
├── qc2_sheet.csv                # Phiếu QC 2 (≥ 60 nhãn thực tế đã kiểm)
├── decision.md                  # Memo 5 dòng quyết định Release / Hold / Rework
└── present.pdf                  # Khuôn 5 slide (ảnh đã làm mờ biển số, mặt người, che GPS)
```

## 2. Trạng thái hiện có trong `deliverables/`

| Tệp / thư mục | Trạng thái | Ghi chú |
|---|---|---|
| [`guideline_v0.md`](guideline_v0.md) | Trỏ về [`templates/guideline_v0.md`](../templates/guideline_v0.md) | Đủ 1 trang, 5 class, 5 quy tắc track; cần xuất `guideline_v0.pdf` khi nộp Drive. |
| [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) | **Hoàn thành (Task 2)** | Đã review Job `#16` (`c03`, `interpolation`, 69 track): giữ `32` (`46.4%`), sửa `19` (`27.5%`), xoá `18` (`26.1%`), bỏ sót `10`, ID switch `0`. |
| [`task3_round1.md`](task3_round1.md) | Hoàn thiện cho 2 overlap clip | Kiểm kê 4 bản export độc lập `c02` (#13/#17) và `c08` (#10/#14). |
| [`cvat_export/`](cvat_export/) | Đã có 4 XML overlap + 2 XML Task `#19` (`prelabel_tracks` & `prelabel_reviewed`) | Cần bổ sung 8 clip riêng, Round 2 và `team-gold` sau Task 5–6. |
| [`iaa_report.md`](iaa_report.md) + `iaa_c02_v0.*`, `iaa_c08_v0.*` | Hoàn thiện phần v0 | Đã sửa lỗi `κ = 1.000` giả trên thuộc tính rỗng và ghi nhận `ID switch = 0` từ thẻ `<track>`; chờ bổ sung IAA v1 sau Round 2. |
| [`qc_plan.md`](qc_plan.md) | Sẵn sàng cho Task 6 | Quy trình lấy mẫu ≥ 60 nhãn, mã lỗi `QCV-21…24`, `QCD-25…27` và quy tắc quyết định QA. |
