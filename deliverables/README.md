# Thư mục sản phẩm nộp — teamA

Danh mục đầy đủ các sản phẩm từ **Task 0 đến Task 7** (bao gồm **Round 2 — Release** chạy bằng `python3 -m lab.finalize_round2`), đối chiếu theo mục **7. Sản phẩm nộp & mẫu** của `Lab_Day_20.html`. Toàn bộ XML đều đã ẩn địa chỉ máy chủ; video gốc (`raw/`), ảnh (`frames/`), `contact_sheet.jpg` và minh chứng bình luận xin phép nguồn lưu riêng trên **Drive nhóm** (không đẩy lên GitHub công khai).

## Danh mục sản phẩm trong `deliverables/`

| STT | Yêu cầu (`#san-pham`) | Tệp trong `deliverables/` | Trạng thái | Tóm tắt số liệu thực tế |
|---:|---|---|---|---|
| 1 | `sources.csv` | [`../sources.csv`](../sources.csv) | **Hoàn thiện** | 10 clip × 20 frame, đủ 4 nhóm cảnh; xác nhận ngoại lệ nhiều clip cùng nguồn; lưu ảnh chụp minh chứng vào Drive nhóm. |
| 2 | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md` | [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.pdf`](guideline_v1.pdf), [`guideline_v1.md`](guideline_v1.md), [`changelog.md`](changelog.md) | **Hoàn thiện (v1 chuẩn hóa)** | Đủ 7 thuộc tính tiếng Anh (`lane`: `style/color/pattern`, `road_curb`: `type`, `crosswalk`: `type`, `traffic_light`: `color` mutable, `traffic_sign`: `group`) & 4 mã `CR-teamA-01…04`. |
| 3 | `cvat_export/` (R1) & `round2_exports/` (R2) | [`cvat_export/`](cvat_export/) (16 XML R1 giữ nguyên) · [`round2_exports/`](round2_exports/) (6 XML overlap + 8 XML `solo/`) | **Hoàn thiện** | Giữ nguyên baseline Round 1; 6 XML overlap R2 độc lập + 8 XML clip riêng mới xuất từ CVAT (**84/84 track đủ 100% thuộc tính**, 0 trống). |
| 4 | `iaa_report.md` (v0 → v1) | [`iaa_report.md`](iaa_report.md) + [`round2_results/`](round2_results/) | **Hoàn thiện (v0 → v1)** | `c02`: F1 `0.679 → 0.947`, lệch `7.28 → 5.36 px`, κ `1.000`, ID sw `0`, flicker `0`; `c08`: F1 `0.200 → 1.000`, lệch `0.63 px`, κ `1.000`, ID sw `0`, flicker `0`. |
| 5 | `prelabel_report.md` | [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) | **Hoàn thiện (con người review)** | Task `#19` / Job `#16` (`c03`, `interpolation`, `69 → 60` track): giữ `31` (`44.9%`), sửa `19` (`27.5%`), xoá `19` (`27.5%`), sót `10`, ID switch `0`. |
| 6 | `edge_cases.csv` & mã form | [`edge_cases.csv`](edge_cases.csv), [`guideline_change_requests.csv`](guideline_change_requests.csv), [`round2_human_review_queue.md`](round2_human_review_queue.md) | **Hoàn thiện** | 7 edge case thật (`EC-01…07`, đủ A–D), 4 mã `CR-teamA-01…04`; reviewer `nguyenanhtien` đã duyệt chốt `c05`, `R2-Q1…Q4` và 3 track sửa class. |
| 7 | `qc2_sheet.csv`, `gold_compare`, `decision.md` | [`qc2_sheet.csv`](qc2_sheet.csv), [`round2_results/gold_compare.md`](round2_results/gold_compare.md), [`decision.md`](decision.md) | **Hoàn thiện — Release** | 60 nhãn trên 8 clip riêng mới xuất: `0` nặng, `0` chính (`0.0%`), `2` nhẹ (`3.3%`, `QCV-23`), `58` đạt (`96.7%`), `0` ca mơ hồ → **Release**. |
| 8 | `present.pdf` (5 slide) & trạng thái sẵn sàng | [`present.pdf`](present.pdf), [`submission_readiness.md`](submission_readiness.md) | **Hoàn thiện (Task 7)** | 5 slide 16:9 cập nhật đầy đủ bộ thuộc tính mới, IAA v0 → v1, `team-gold`, QC2 và quyết định **Release** (không chứa ảnh PII). |
