# Trạng thái sẵn sàng nộp — teamA (Bản cuối — Release)

**Ngày rà soát:** 2026-12-04 · **Đối chiếu:** `Lab_Day_20.html`, kết quả `python3 -m lab.finalize_round2` (`deliverables/round2_results/`) và trạng thái sống trên CVAT.

## 1. Đã hoàn thành đầy đủ trên CVAT & trong Git (Task 0 → Task 7)

- **Dữ liệu & ngoại lệ (`sources.csv`):** Đủ 10 clip × 20 frame (4 nhóm cảnh), mốc thời gian chuẩn; đã ghi nhận ngoại lệ nhiều clip từ cùng nguồn, miễn duyệt coach riêng cho Guideline v1 và phân công đổi vai (`nguyenanhtien` nhận toàn bộ 10 task chính `01_teamA_c01` → `10_teamA_c10`, 4 task phụ thu hồi về `admin`).
- **Guideline & Changelog:** [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.md`](guideline_v1.md), [`guideline_v1.pdf`](guideline_v1.pdf), [`changelog.md`](changelog.md), [`edge_cases.csv`](edge_cases.csv) (7 ca A–D), [`guideline_change_requests.csv`](guideline_change_requests.csv) (4 mã `CR-teamA-01…04`). Đã chuẩn hóa đồng bộ **7 thuộc tính tiếng Anh** trên cả 14 task CVAT (0 mất track).
- **Pre-label Task 2 (con người đã xác nhận):** [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) từ Job `#16` (`c03`, `69 → 60` track: giữ `31`, sửa `19`, xoá `19`, sót `10`, ID switch `0`).
- **Round 1 (giữ nguyên baseline):** 16 XML sạch IP server trong [`cvat_export/`](cvat_export/) + [`iaa_c02_v0.md/.json`](iaa_c02_v0.md) + [`iaa_c08_v0.md/.json`](iaa_c08_v0.md).
- **Round 2, `team-gold` & 8 clip riêng mới xuất:**
  - 6 XML overlap độc lập trong [`round2_exports/`](round2_exports/) (`c02_a/b/gold.xml`, `c08_a/b/gold.xml`, 6 SHA-256 khác nhau, đồng bộ thuộc tính tiếng Anh) + 8 XML clip riêng mới xuất từ CVAT trong [`round2_exports/solo/`](round2_exports/solo/) (**84/84 track đủ 100% thuộc tính**, đã sửa 3 track sai class `T#8 TR43` và `T#10 TR25/26`).
  - Reviewer `nguyenanhtien` đã duyệt trực tiếp trên ảnh cận cảnh cho `c05` (`TR52`, `TR172`), 4 ca `R2-Q1`…`R2-Q4` và 3 track sửa class (`--ambiguous-cases 0`).
  - Kết quả `lab.finalize_round2` ([`round2_results/`](round2_results/)):
    - `c02` v0 → v1: F1 `0.679 → 0.947`, lệch polyline `7.28 → 5.36 px`, κ `N/A → 1.000`, ID switch `0`, flicker `0`; vs. `team-gold` (`A: 1.000`, `B: 0.965`).
    - `c08` v0 → v1: F1 `0.200 → 1.000`, lệch polyline `0.63 px`, κ `N/A → 1.000`, ID switch `0`, flicker `0`; vs. `team-gold` (`A: 1.000`, `B: 1.000`).
- **QC 2, Quyết định QA & Slide Present:** [`qc2_sheet.csv`](qc2_sheet.csv) (`60` mẫu trên 8 clip riêng: `58 PASS`, `2 minor QCV-23`, `0 major`, `0 critical`), [`decision.md`](decision.md) (**`Release`**), [`round2_human_review_queue.md`](round2_human_review_queue.md) và [`present.pdf`](present.pdf) (5 slide 16:9).

## 2. Ba việc ngoài phạm vi tự động cần nhóm hoàn tất trước giờ nộp

1. **Kiểm tra Google Drive nhóm:** Xác nhận đủ `frames/` (200 JPG), `contact_sheet.jpg`, `contact_sheets/`, ảnh chụp minh chứng bình luận xin phép nguồn (`QCD-25`) và bản sao thư mục `deliverables/` (không đẩy ảnh chứa PII lên GitHub công khai).
2. **Hoàn thành Exit Ticket & Retro:** Điền form cuối buổi trên trang khóa học.
3. **Push commit cuối lên GitHub:** Đẩy toàn bộ commit mới nhất lên `origin/main`.
