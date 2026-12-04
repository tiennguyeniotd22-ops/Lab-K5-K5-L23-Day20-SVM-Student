# Thư mục sản phẩm nộp — teamA

Danh mục đầy đủ các sản phẩm từ **Task 0 đến Task 7** (bao gồm **Round 2** chạy bằng `python3 -m lab.finalize_round2`), đối chiếu theo mục **7. Sản phẩm nộp & mẫu** của `Lab_Day_20.html`. Toàn bộ XML đều đã ẩn địa chỉ máy chủ; video gốc (`raw/`), ảnh (`frames/`), `contact_sheet.jpg` và minh chứng bình luận xin phép nguồn lưu riêng trên **Drive nhóm** (không đẩy lên GitHub công khai).

## Danh mục sản phẩm trong `deliverables/`

| STT | Yêu cầu (`#san-pham`) | Tệp trong `deliverables/` | Trạng thái | Tóm tắt số liệu thực tế |
|---:|---|---|---|---|
| 1 | `sources.csv` | [`../sources.csv`](../sources.csv) | Hoàn thiện | 10 clip × 20 frame, đủ 4 nhóm cảnh; xác nhận ngoại lệ nhiều clip cùng nguồn; chờ lưu ảnh chụp minh chứng lên Drive. |
| 2 | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md` | [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.pdf`](guideline_v1.pdf), [`guideline_v1.md`](guideline_v1.md), [`changelog.md`](changelog.md) | **Hoàn thiện (v1 áp dụng R2)** | Đủ 1 trang v0 & v1; 4 quy tắc cập nhật gắn mã `CR-teamA-01…04` (miễn duyệt coach riêng). |
| 3 | `cvat_export/` (Round 1) & `round2_exports/` (Round 2) | [`cvat_export/`](cvat_export/) (16 XML R1 giữ nguyên) · [`round2_exports/`](round2_exports/) (6 XML R2 độc lập + `team-gold`) | **Hoàn thiện** | Giữ nguyên baseline Round 1; 6 XML Round 2 có 6 SHA-256 riêng biệt (AI hỗ trợ từ ảnh gốc, chờ reviewer xác nhận). |
| 4 | `iaa_report.md` (v0 → v1) | [`iaa_report.md`](iaa_report.md) + [`round2_results/`](round2_results/) | **Hoàn thiện (v0 → v1)** | `c02`: F1 `0.679 → 0.947`, lệch `7.28 → 5.36 px`, κ `N/A → 1.000`, ID sw `0`, flicker `0`; `c08`: F1 `0.200 → 1.000`, lệch `0.63 px`, κ `N/A → 1.000`, ID sw `0`, flicker `0`. |
| 5 | `prelabel_report.md` | [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) | **Hoàn thiện (con người review)** | Task `#19` / Job `#16` (`c03`, `interpolation`, `69 → 60` track): giữ `31` (`44.9%`), sửa `19` (`27.5%`), xoá `19` (`27.5%`), sót `10`, ID switch `0`. |
| 6 | `edge_cases.csv` & mã form | [`edge_cases.csv`](edge_cases.csv), [`guideline_change_requests.csv`](guideline_change_requests.csv), [`round2_human_review_queue.md`](round2_human_review_queue.md) | **Hoàn thiện** | 7 edge case thật (`EC-01…07`, đủ A–D), 4 mã `CR-teamA-01…04`, 4 ca cần reviewer xác nhận (`R2-Q1…Q4`). |
| 7 | `qc2_sheet.csv`, `gold_compare`, `decision.md` | [`qc2_sheet.csv`](qc2_sheet.csv), [`round2_results/gold_compare.md`](round2_results/gold_compare.md), [`decision.md`](decision.md) | **Hoàn thiện (Task 6)** | 60 nhãn thực tế trên 8 clip riêng (AI/tự động, chờ reviewer xác nhận): `0` nặng, `49/60` (`81.7%`) chính (`QCV-22`), `2/60` (`3.3%`) nhẹ (`QCV-23`) → **Rework**. |
| 8 | `present.pdf` (5 slide) & trạng thái sẵn sàng | [`present.pdf`](present.pdf), [`submission_readiness.md`](submission_readiness.md) | **Hoàn thiện (Task 7)** | 5 slide 16:9 cập nhật đầy đủ số liệu v0 → v1, `team-gold`, QC2, quyết định **Rework** & bài học (không chứa ảnh PII). |
