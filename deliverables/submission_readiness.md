# Trạng thái sẵn sàng nộp — teamA (Cập nhật sau Round 2)

**Ngày rà soát:** 2026-12-04 · **Đối chiếu:** `Lab_Day_20.html`, kết quả `python3 -m lab.finalize_round2` (`deliverables/round2_results/`) và trạng thái sống trên CVAT.

## 1. Đã hoàn thành trong Git (đầy đủ cấu trúc Task 0 → Task 7)

- **Dữ liệu & nguồn:** [`sources.csv`](../sources.csv) đủ 10 clip × 20 frame (4 nhóm cảnh), mốc thời gian gốc chính xác; nhóm đã được xác nhận ngoại lệ cắt nhiều clip từ cùng video nguồn và miễn duyệt coach riêng cho Guideline v1.
- **Guideline & Changelog:** [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.md`](guideline_v1.md), [`guideline_v1.pdf`](guideline_v1.pdf), [`changelog.md`](changelog.md), [`edge_cases.csv`](edge_cases.csv) (7 ca A–D), [`guideline_change_requests.csv`](guideline_change_requests.csv) (4 mã `CR-teamA-01…04`).
- **Pre-label Task 2 (con người đã xác nhận):** [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) từ Job `#16` (`c03`, `interpolation`, `69 → 60` track: giữ `31 = 44.9%`, sửa `19 = 27.5%`, xoá `19 = 27.5%`, bỏ sót `10`, ID switch `0`).
- **Round 1 (giữ nguyên baseline):** 16 XML sạch IP server trong [`cvat_export/`](cvat_export/) + [`iaa_c02_v0.md/.json`](iaa_c02_v0.md) + [`iaa_c08_v0.md/.json`](iaa_c08_v0.md).
- **Round 2 & `team-gold` (AI hỗ trợ đối chiếu ảnh thật, chờ reviewer xác nhận):** 6 file độc lập trong [`round2_exports/`](round2_exports/) (`c02_a/b/gold.xml`, `c08_a/b/gold.xml` — 6 SHA-256 khác nhau, không sao chép `team-gold` vào A/B) và toàn bộ báo cáo tạo bởi `lab.finalize_round2` tại [`round2_results/`](round2_results/):
  - `c02` v0 → v1: F1 `0.679 → 0.947`, lệch polyline `7.28 px → 5.36 px`, κ `N/A → 1.000`, ID switch `0 → 0`, flicker `N/A → 0`; vs. `team-gold` (`A: 1.000`, `B: 0.965`).
  - `c08` v0 → v1: F1 `0.200 → 1.000`, lệch polyline `N/A → 0.63 px`, κ `N/A → 1.000`, ID switch `0 → 0`, flicker `N/A → 0`; vs. `team-gold` (`A: 1.000`, `B: 1.000`).
- **QC 2, Quyết định QA & Slide Present:** [`qc2_sheet.csv`](qc2_sheet.csv) (60 mẫu trên 8 clip riêng, tách rõ lỗi tự động phát hiện vs. xác nhận con người), [`decision.md`](decision.md) (quyết định trung thực **`Rework`**), [`round2_human_review_queue.md`](round2_human_review_queue.md) và [`present.pdf`](present.pdf) (5 slide 16:9).

## 2. Các hạng mục còn cần con người xác nhận / xử lý trước khi chuyển sang `Release`

1. **Điền thuộc tính bắt buộc trên 8 clip riêng trong CVAT (`Rework` QC 2):** `49/60` (`81.7%`) nhãn kiểm tự động trên 8 clip riêng bị lỗi chính `QCV-22` do thuộc tính (`style`, `color`, `group`) trên CVAT vẫn trống. Cần điền đủ thuộc tính, export lại và để reviewer kiểm xác nhận trực tiếp trên ảnh (đưa lỗi chính xuống `≤ 5%`).
2. **Reviewer xác nhận bản Round 2, `team-gold` và 4 ca chưa chắc chắn (`R2-Q1`…`R2-Q4`):** Xem chi tiết tại [`round2_human_review_queue.md`](round2_human_review_queue.md) (biển/vạch lối vào sảnh ở `c02`, mốc kết thúc bó vỉa phải bị xe đỗ che `f00–f03`, biển phụ `10.5 × 4.4 px` & `P.130` ở `c08`, đèn đỏ phụ ở `c08`).
3. **Gói Drive & minh chứng nguồn (`QCD-25`):** Đưa `frames/` (200 JPG), `contact_sheet.jpg`, `contact_sheets/`, ảnh chụp minh chứng xin phép chủ kênh và thư mục `deliverables/` lên Drive nhóm (không đẩy ảnh chứa biển số/mặt người lên GitHub công khai).

**Kết luận:** Toàn bộ hồ sơ, công cụ, báo cáo v0 → v1 và slide thuyết trình đã sẵn sàng để nộp/trình bày với quyết định QA trung thực là **`Rework`** (khớp 100% quy tắc và số liệu từ `lab.finalize_round2`). Để chuyển sang trạng thái **`Release`**, nhóm chỉ cần hoàn tất 3 đầu việc xác nhận con người nêu trên.
