# Thư mục sản phẩm nộp — teamA

Danh mục sản phẩm từ **Task 0 đến Task 7**, đối chiếu mục **7. Sản phẩm nộp & mẫu** của `Lab_Day_20.html`. XML đã ẩn địa chỉ máy chủ. Video/ảnh nằm ngoài Git; trạng thái Drive chưa xác nhận (người dùng đã chọn bỏ qua Drive). Chưa có ảnh chụp phản hồi chấp thuận nguồn.

## Danh mục sản phẩm trong `deliverables/`

| STT | Yêu cầu (`#san-pham`) | Tệp trong `deliverables/` | Trạng thái | Tóm tắt số liệu thực tế |
|---:|---|---|---|---|
| 1 | `sources.csv` | [`../sources.csv`](../sources.csv) | **Chưa đạt QCD-25** | 10 clip × 20 frame, đủ 4 nhóm cảnh; chưa có giấy phép/chấp thuận nguồn cho 10/10 clip. |
| 2 | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md` | [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.pdf`](guideline_v1.pdf), [`guideline_v1.md`](guideline_v1.md), [`changelog.md`](changelog.md) | **V1 thử nghiệm; chờ coach** | Có 4 đề xuất `CR-teamA-01…04`; Google Form chưa gửi, chưa có coach approval. |
| 3 | `cvat_export/` (Round 1) & `round2_exports/` (Round 2) | [`cvat_export/`](cvat_export/) (16 XML R1 giữ nguyên) · [`round2_exports/`](round2_exports/) (6 XML R2 độc lập + `team-gold`) | **Có trong bundle; chờ reviewer** | Sáu XML khác nhau; cần reviewer xem ảnh, chốt team-gold và bốn ca Round 2. |
| 4 | `iaa_report.md` (v0 → v1) | [`iaa_report.md`](iaa_report.md) + [`round2_results/`](round2_results/) | **Đã tính; chờ reviewer** | `c02`: F1 `0.679 → 0.947`, lệch `7.28 → 5.36 px`; `c08`: F1 `0.200 → 1.000`, lệch `0.63 px`. Chỉ số tính từ XML, chưa xác nhận nhãn. |
| 5 | `prelabel_report.md` | [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) | **Hoàn thiện (con người review)** | Task `#19` / Job `#16` (`c03`, `interpolation`, `69 → 60` track): giữ `31` (`44.9%`), sửa `19` (`27.5%`), xoá `19` (`27.5%`), sót `10`, ID switch `0`. |
| 6 | `edge_cases.csv` & mã form | [`edge_cases.csv`](edge_cases.csv), [`guideline_change_requests.csv`](guideline_change_requests.csv), [`round2_human_review_queue.md`](round2_human_review_queue.md) | **Còn chờ duyệt** | 7 edge case, 4 mã đề xuất; form chưa gửi; còn 4 ca Round 2 chờ reviewer. |
| 7 | `qc2_sheet.csv`, `gold_compare`, `decision.md` | [`qc2_sheet.csv`](qc2_sheet.csv), [`round2_results/gold_compare.md`](round2_results/gold_compare.md), [`decision.md`](decision.md) | **Cờ XML; chưa reviewer xác nhận** | 60 dòng; 49/60 `QCV-22`; hai cờ `QCV-23`; reviewer cần xem đủ 60 ảnh. Chất lượng nhãn **Rework**; nguồn **Hold**. |
| 8 | `present.pdf` (5 slide) & trạng thái sẵn sàng | [`present.pdf`](present.pdf), [`submission_readiness.md`](submission_readiness.md) | **Draft; chưa sẵn sàng nộp** | Có số liệu v0 → v1 và kết quả QC; trình bày Hold/Rework cùng các việc còn chờ. |
