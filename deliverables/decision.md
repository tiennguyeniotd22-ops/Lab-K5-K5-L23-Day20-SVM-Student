# Memo quyết định QA — teamA (Round 2)

1. Nhóm: **teamA** · Guideline v1 là **bản thử nghiệm** trong phân tích Round 2; form chưa gửi và chưa có coach approval trong hồ sơ. Ngày rà soát: **2026-12-04** · Dữ liệu: **10 clip / 200 frame**.
2. QC2 có **60 dòng** trên 8 clip riêng: 49/60 (`81.7%`) thiếu thuộc tính bắt buộc trong XML (`QCV-22`); 2 cờ hình học `QCV-23`; 9 dòng PASS theo kiểm tra cấu trúc. Đây là các cờ từ XML, chưa phải kết quả reviewer xác nhận trên ảnh. `sources.csv` cho thấy chưa có giấy phép/chấp thuận đính kèm cho **10/10 clip** (`QCD-25`).
3. IAA được tính lại từ các XML Round 2 trong bundle: **`c02`** F1 `0.679 → 0.947`, lệch polyline `7.28 px → 5.36 px`, κ `N/A → 1.000`, ID switch `0`; **`c08`** F1 `0.200 → 1.000`, lệch polyline `N/A → 0.63 px`, κ `N/A → 1.000`, ID switch `0`. Các số này còn chờ reviewer chốt nhãn, thuộc tính và bốn ca `R2-Q1`…`R2-Q4`.
4. **Quyết định tổng thể: Hold** vì thiếu chứng cứ quyền sử dụng nguồn (`QCD-25`), theo thứ tự ưu tiên của Lab. **Kết quả chất lượng nhãn riêng: Rework**, vì lỗi chính `49/60 = 81.7%` vượt ngưỡng `5%`. Không phát hành cho đến khi xử lý cả hai điều kiện.
5. Còn thiếu: giấy phép/chấp thuận cho nguồn; sửa thuộc tính trên 8 clip riêng; reviewer đối chiếu đủ 60 mẫu trên ảnh, chốt 4 ca mơ hồ và đánh giá hai cờ `QCV-23`; kiểm tra riêng tư `QCD-26`; coach duyệt guideline v1.

---

## Đối chiếu trực tiếp với `deliverables/round2_results/summary.json`

| Hạng mục | Kết quả thực tế | Ngưỡng quy định (`Lab_Day_20.html`) | Trạng thái |
|---|---:|---|---|
| Mẫu kiểm QC 2 (`qc2_sheet.csv`) | `60` dòng (8 clip riêng) | `≥ 60` | Đủ số lượng; chưa có reviewer xác nhận trên ảnh |
| Lỗi nặng (`critical`) | `0` | `0` | Đạt |
| Lỗi chính (`major` — `QCV-22` thiếu thuộc tính) | `49 / 60` (`81.7%`) | `≤ 5%` (`≤ 3/60`) | **Không đạt → Rework** |
| Cờ hình học (`QCV-23` > 10 px) | `2 / 60` (`3.3%`) | Rà keyframe | Chưa kết luận cho đến khi xem ảnh |
| Ca mơ hồ trực quan cần người chốt | `4` (`R2-Q1`…`R2-Q4`) | `0` trước Release | Cần reviewer xác nhận |
| Overlap Round 2 vs. `team-gold` (`c02` / `c08`) | `A: 1.000, B: 0.965` / `A: 1.000, B: 1.000` | Mục tiêu `≥ 0.85` | Đạt theo phép so XML; chờ reviewer xác nhận nhãn |
| QCD-25 — quyền nguồn | `10 / 10` chưa có giấy phép/chấp thuận | `0` thiếu | **Hold** |
