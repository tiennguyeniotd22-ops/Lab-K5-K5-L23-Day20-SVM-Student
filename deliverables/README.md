# Thư mục sản phẩm nộp — teamA

Danh mục đầy đủ các sản phẩm đã hoàn thiện từ **Task 0 đến Task 7** đối chiếu theo mục **7. Sản phẩm nộp & mẫu** của [`Lab_Day_20.html`](../README.md). Toàn bộ file XML trong `deliverables/cvat_export/` đã được ẩn địa chỉ IP máy chủ trước khi đưa vào Git; riêng video gốc (`raw/`), ảnh frame (`frames/`), `contact_sheet.jpg` và ảnh chụp minh chứng bình luận xin phép nguồn lưu trên **thư mục Drive của nhóm**.

## Danh mục sản phẩm đã hoàn thiện trong `deliverables/`

| STT | Yêu cầu (`#san-pham`) | Tệp trong `deliverables/` | Trạng thái | Tóm tắt số liệu thực tế |
|---:|---|---|---|---|
| 1 | `sources.csv` | [`../sources.csv`](../sources.csv) | **Cần coach xác nhận QCD-25** | Đã bổ sung đủ cột và mốc cắt gốc; ngày quay không công bố nên để trống. Nguồn online hiện được ghi là `owner_permission`, nhưng Lab chỉ liệt kê tự quay, dashcam có đồng ý và Creative Commons; cần coach chấp nhận ngoại lệ hoặc thay nguồn. |
| 2 | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md` | [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.pdf`](guideline_v1.pdf), [`guideline_v1.md`](guideline_v1.md), [`changelog.md`](changelog.md) | Hoàn thiện *(v1 dự thảo)* | Đủ 1 trang v0 & v1; 4 quy tắc cập nhật gắn mã `CR-teamA-01…04` (chờ coach duyệt form). |
| 3 | `cvat_export/` (CVAT for video 1.1) | [`cvat_export/`](cvat_export/) (16 file XML) | Hoàn thiện | Đủ 8 clip riêng (`c01, c03–c07, c09, c10`), 4 bản overlap (`c02`, `c08`), 2 bản `team-gold` baseline, 2 bản Task `#19` (`prelabel_tracks` & `prelabel_reviewed`). Xem kiểm kê tại [`task3_round1.md`](task3_round1.md). |
| 4 | `iaa_report.md` | [`iaa_report.md`](iaa_report.md) + `iaa_c02_v0.*`, `iaa_c08_v0.*` | Hoàn thiện phần v0 | `c02`: micro F1 `0.679`, lệch polyline `7.28 px`, ID switch `0`; `c08`: micro F1 `0.200`, ID switch `0`; κ/flicker `N/A` (thuộc tính trống). Chờ Round 2 đo v1. |
| 5 | `prelabel_report.md` | [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) | **Hoàn thiện (Task 2)** | Task `#19` / Job `#16` (`c03`, `interpolation`, 69 track → 60 track): giữ `31` (`44.9%`), sửa `19` (`27.5%`), xoá `19` (`27.5%`), bỏ sót `10`, ID switch `0`. |
| 6 | `edge_cases.csv` & mã form | [`edge_cases.csv`](edge_cases.csv), [`guideline_change_requests.csv`](guideline_change_requests.csv) | Hoàn thiện *(chưa gửi form)* | 7 edge case thật (`EC-01`…`EC-07`, đủ loại A–D) và 4 bản nháp đề xuất (`CR-teamA-01`…`CR-teamA-04`). |
| 7 | `qc2_sheet.csv`, `gold_compare`, `decision.md` | [`qc2_sheet.csv`](qc2_sheet.csv), [`gold_compare_c02.md`](gold_compare_c02.md), [`gold_compare_c08.md`](gold_compare_c08.md), [`decision.md`](decision.md) | **Task 6 có dữ liệu; chưa đạt Release** | Mẫu 60 nhãn: `49/60` (`81.7%`) lỗi chính (`QCV-22` thiếu thuộc tính), `2/60` (`3.3%`) lỗi nhẹ (`QCV-23`) → phải **Rework**; QCD-25 còn chờ xác nhận nguồn/minh chứng. |
| 8 | `present.pdf` (5 slide) | [`present.pdf`](present.pdf) | **Hoàn thiện (Task 7)** | 5 slide 16:9 đầy đủ số liệu, biểu đồ giữ/sửa/xoá, bảng IAA, 2 edge case, kết quả QC2 & bài học (không chứa ảnh PII chưa làm mờ). |

## Hạng mục chưa thể hoàn tất từ repo

- `frames/` (200 JPG), `contact_sheet.jpg` và `contact_sheets/` hiện có trên máy nhưng được `.gitignore` loại khỏi Git theo quy tắc bảo vệ dữ liệu hình ảnh. Lab yêu cầu nộp các mục này trong Drive nhóm; người dùng đã chọn bỏ qua Drive/Sheet ở phiên làm việc này.
- Chưa có ảnh chụp minh chứng QCD-25 trong repo; cần lưu ảnh thật vào thư mục Drive nếu coach xác nhận chấp nhận nguồn xin phép chủ kênh.
- Form `CR-teamA-01…04` chưa gửi; `guideline_v1` vẫn là dự thảo và Round 2/IAA v1 chưa hoàn thành.
