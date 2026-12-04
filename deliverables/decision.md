# Memo quyết định QA — teamA (Round 2)

1. Nhóm: **teamA** · Guideline: **v1** *(áp dụng cho Round 2 theo xác nhận miễn duyệt coach và đã đổi vai)* · Ngày: **2026-12-04** · Dữ liệu: **10 clip / 200 frame** *(nhóm đã được xác nhận ngoại lệ cắt nhiều clip từ cùng video nguồn; `sources.csv` ghi nhận đã gửi bình luận xin phép chủ kênh dùng nội bộ, chờ lưu ảnh chụp minh chứng vào Drive)*.
2. Mẫu kiểm QC 2 (`deliverables/qc2_sheet.csv` trên đủ 8 clip riêng): **60 nhãn** (`≥ 60`) · lỗi nặng: **0** · lỗi chính: **49 (`81.7%`)** *(lỗi `QCV-22` phát hiện tự động do 56/69 track clip riêng trên CVAT còn trống thuộc tính bắt buộc, chờ reviewer xác nhận trên ảnh)* · lỗi nhẹ: **2 (`3.3%`)** *(`QCV-23` nhảy `> 10 px`)* · đạt: **9 (`15.0%`)** · `QCD-25` thiếu/không hợp lệ: **0/0** *(theo xác nhận ngoại lệ nhóm; vẫn cần lưu ảnh chụp minh chứng)* · `QCD-26`: **0** · `QCD-27`: **0**.
3. Đồng thuận IAA v0 → v1 (2 overlap clip, Round 2 AI hỗ trợ chờ reviewer xác nhận): **`c02`** F1 `0.679 → 0.947`, lệch polyline `7.28 px → 5.36 px`, κ `N/A → 1.000`, ID switch `0 → 0`, flicker `N/A → 0` (vs. `team-gold`: A `1.000`, B `0.965`); **`c08`** F1 `0.200 → 1.000`, lệch polyline `N/A → 0.63 px`, κ `N/A → 1.000`, ID switch `0 → 0`, flicker `N/A → 0` (vs. `team-gold`: A `1.000`, B `1.000`).
4. Quyết định: **Rework** — khớp đầu ra của `python3 -m lab.finalize_round2` (`deliverables/round2_results/decision.md`): tỷ lệ lỗi chính trong mẫu QC 2 trên 8 clip riêng đạt **`81.7%` (`49/60`)**, vượt xa ngưỡng `5%` do chưa điền thuộc tính bắt buộc trên CVAT.
5. Rủi ro còn lại: (1) 8 clip riêng chưa điền thuộc tính bắt buộc (`style`, `color`, `group`) và chưa được reviewer kiểm xác nhận trực tiếp từng mẫu trên ảnh; (2) còn **4 ca trực quan chưa chắc chắn (`R2-Q1`…`R2-Q4`)** trên `c02`/`c08` cần reviewer xác nhận (`round2_human_review_queue.md`), khiến độ lệch `c02` còn `5.36 px`; (3) cần bổ sung ảnh chụp minh chứng xin phép nguồn (`QCD-25`) và gói `frames/` vào Drive nhóm trước khi Release.

---

## Đối chiếu trực tiếp với `deliverables/round2_results/summary.json`

| Hạng mục | Kết quả thực tế | Ngưỡng quy định (`Lab_Day_20.html`) | Trạng thái |
|---|---:|---|---|
| Mẫu kiểm QC 2 (`qc2_sheet.csv`) | `60` nhãn (8 clip riêng) | `≥ 60` | Đạt kích thước mẫu *(AI/tự động, chờ reviewer xác nhận)* |
| Lỗi nặng (`critical`) | `0` | `0` | Đạt |
| Lỗi chính (`major` — `QCV-22` thiếu thuộc tính) | `49 / 60` (`81.7%`) | `≤ 5%` (`≤ 3/60`) | **Không đạt → Rework** |
| Lỗi nhẹ (`minor` — `QCV-23` > 10 px) | `2 / 60` (`3.3%`) | Rà keyframe | Cần sửa |
| Ca mơ hồ trực quan cần người chốt | `4` (`R2-Q1`…`R2-Q4`) | `0` trước Release | Cần reviewer xác nhận |
| Overlap Round 2 vs. `team-gold` (`c02` / `c08`) | `A: 1.000, B: 0.965` / `A: 1.000, B: 1.000` | Mục tiêu `≥ 0.85` | Đạt ngưỡng mục tiêu *(chờ reviewer xác nhận)* |
