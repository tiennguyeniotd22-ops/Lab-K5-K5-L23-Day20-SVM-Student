# Trạng thái sẵn sàng nộp — teamA (Cập nhật sau rà soát Round 2)

**Ngày rà soát:** 2026-12-04 · **Đối chiếu:** `Lab_Day_20.html`, kết quả `python3 -m lab.finalize_round2` (`deliverables/round2_results/`) và trạng thái sống trên CVAT.

## 1. Đã hoàn thành trong Git (đầy đủ cấu trúc Task 0 → Task 7)

- **Dữ liệu & nguồn:** [`sources.csv`](../sources.csv) có 10 clip × 20 frame và 4 nhóm cảnh. Chưa có giấy phép/chấp thuận nguồn đính kèm cho 10/10 clip; chưa có bằng chứng ngoại lệ nhiều clip cùng video.
- **Guideline & Changelog:** Có [`guideline_v0.pdf`](guideline_v0.pdf), [`guideline_v1.md`](guideline_v1.md), [`guideline_v1.pdf`](guideline_v1.pdf), [`changelog.md`](changelog.md), [`edge_cases.csv`](edge_cases.csv) và 4 đề xuất `CR-teamA-01…04`. Guideline v1 là bản thử nghiệm; Google Form chưa gửi và chưa có coach approval.
- **Pre-label Task 2 (con người đã xác nhận):** [`prelabel_report.md`](prelabel_report.md) + [`prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md) từ Job `#16` (`c03`, `interpolation`, `69 → 60` track: giữ `31 = 44.9%`, sửa `19 = 27.5%`, xoá `19 = 27.5%`, bỏ sót `10`, ID switch `0`).
- **Round 1 (giữ nguyên baseline):** 16 XML sạch IP server trong [`cvat_export/`](cvat_export/) + [`iaa_c02_v0.md/.json`](iaa_c02_v0.md) + [`iaa_c08_v0.md/.json`](iaa_c08_v0.md).
- **Round 2 & `team-gold`:** 6 file độc lập trong [`round2_exports/`](round2_exports/) (`c02_a/b/gold.xml`, `c08_a/b/gold.xml` — 6 SHA-256 khác nhau, không sao chép `team-gold` vào A/B) và báo cáo tính bằng `lab.finalize_round2` tại [`round2_results/`](round2_results/). Reviewer chưa chốt annotations hoặc bốn ca mơ hồ:
  - `c02` v0 → v1: F1 `0.679 → 0.947`, lệch polyline `7.28 px → 5.36 px`, κ `N/A → 1.000`, ID switch `0 → 0`, flicker `N/A → 0`; vs. `team-gold` (`A: 1.000`, `B: 0.965`).
  - `c08` v0 → v1: F1 `0.200 → 1.000`, lệch polyline `N/A → 0.63 px`, κ `N/A → 1.000`, ID switch `0 → 0`, flicker `N/A → 0`; vs. `team-gold` (`A: 1.000`, `B: 1.000`).
- **QC 2, Quyết định QA & Slide Present:** [`qc2_sheet.csv`](qc2_sheet.csv) có 60 dòng cờ từ XML; chưa có người kiểm xác nhận trên ảnh. `49/60` dòng có thiếu thuộc tính (`QCV-22`). [`decision.md`](decision.md) ghi **Hold** do QCD-25 và **Rework** cho chất lượng nhãn. Có [`round2_human_review_queue.md`](round2_human_review_queue.md) và [`present.pdf`](present.pdf) (5 slide 16:9).

## 2. Các hạng mục còn cần con người xác nhận / xử lý trước khi chuyển sang `Release`

1. **Giải quyết QCD-25:** bổ sung giấy phép/chấp thuận cho 10 clip hoặc thay nguồn. Yêu cầu xin phép chưa phải là chấp thuận; giữ Hold đến khi có bằng chứng.
2. **Điền thuộc tính bắt buộc trên 8 clip riêng trong CVAT:** `49/60` (`81.7%`) mẫu có `QCV-22` vì thuộc tính (`style`, `color`, `group`) trên XML còn trống. Điền đủ, export lại và kiểm lại mẫu để đưa lỗi chính xuống `≤ 5%`.
3. **Reviewer xác nhận bản Round 2, `team-gold` và 4 ca (`R2-Q1`…`R2-Q4`):** Xem [`round2_human_review_queue.md`](round2_human_review_queue.md); xác nhận đủ 60 mẫu QC2 trên ảnh, hai cờ QCV-23 và lỗi lớp ở `c05`.
4. **Kiểm tra QCD-26:** rà riêng tư trước khi đưa ảnh ra ngoài thư mục nhóm.

**Kết luận:** Git có các báo cáo và XML Round 2, nhưng gói **chưa đủ điều kiện Release/nộp**. Quyết định hiện tại là **Hold** do thiếu bằng chứng QCD-25; QC nhãn đồng thời ở mức **Rework** (`49/60` lỗi chính). Cần xử lý các mục trên và lấy xác nhận reviewer/coach trước khi đổi trạng thái.
