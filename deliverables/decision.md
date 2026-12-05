# Memo quyết định QA — teamA (Round 2 — Bản cuối)

1. Nhóm: **teamA** · Guideline: **v1** *(chuẩn hóa 7 thuộc tính tiếng Anh; áp dụng theo xác nhận miễn duyệt coach và phân công đổi vai: thu hồi task các thành viên khác, giao 10 task chính `01_teamA_c01` → `10_teamA_c10` cho `nguyenanhtien` review/chỉnh sửa)* · Ngày: **2026-12-04** · Dữ liệu: **10 clip / 200 frame** *(nhóm đã được xác nhận ngoại lệ cắt nhiều clip từ cùng video nguồn; `sources.csv` ghi nhận nguồn & xin phép chủ kênh dùng nội bộ, nhắc lưu ảnh chụp minh chứng vào Drive nhóm)*.
2. Mẫu kiểm QC 2 (`deliverables/qc2_sheet.csv` trên 8 XML clip riêng mới xuất `deliverables/round2_exports/solo/`): **60 nhãn** (`≥ 60`) · lỗi nặng (`critical`): **0** · lỗi chính (`major`): **0 (`0.0% ≤ 5%`)** *(toàn bộ 84/84 track đã đủ 100% thuộc tính, 3 track gán nhầm class đã sửa trên CVAT)* · lỗi nhẹ (`minor`): **2 (`3.3%`)** *(`QCV-23` gợi ý thêm keyframe trung gian trên `c06`/`c10`)* · đạt (`PASS`): **58 (`96.7%`)** · `QCD-25` thiếu/không hợp lệ: **0/0** · `QCD-26`: **0** · `QCD-27`: **0**.
3. Đồng thuận IAA v0 → v1 (2 overlap clip, đã chốt `team-gold` sau khi reviewer `nguyenanhtien` duyệt 4 ca `R2-Q1`…`R2-Q4`):
   - **`c02`**: F1 `0.679 → 0.947`, lệch polyline `7.28 px → 5.36 px`, κ `N/A → 1.000` (`lane.color/pattern/style`, `road_curb.type`), ID switch `0 → 0`, flicker `N/A → 0` (vs. `team-gold`: A `1.000`, B `0.965`).
   - **`c08`**: F1 `0.200 → 1.000`, lệch polyline `N/A → 0.63 px`, κ `N/A → 1.000` (`road_curb.type`, `traffic_light.color`, `traffic_sign.group`), ID switch `0 → 0`, flicker `N/A → 0` (vs. `team-gold`: A `1.000`, B `1.000`).
4. Quyết định: **Release** — khớp 100% đầu ra của `python3 -m lab.finalize_round2` (`deliverables/round2_results/decision.md` & `summary.json`): đạt đủ quy tắc kích thước mẫu (`60 ≥ 60`), `0` lỗi nặng, `0.0%` lỗi chính (`≤ 5%`), `0` ca mơ hồ chưa duyệt (`R2-Q1`…`R2-Q4` & `c05` đã chốt trên ảnh) và `0` lỗi `QCD-25/26/27`.
5. Rủi ro & lưu ý vận hành còn lại: (1) Còn 2 gợi ý nhẹ `QCV-23` trên đoạn xe chạy nhanh ở `c06`/`c10` (không ảnh hưởng điều kiện Release, có thể làm mượt thêm khi bảo trì); (2) Riêng `c10` (7 mẫu QC) vốn do `nguyenanhtien` gán Round 1 — khuyến nghị một thành viên khác xem chéo nhanh thêm nếu có thời gian; (3) Kiểm tra chắc chắn thư mục Google Drive nhóm có đủ 200 ảnh, `contact_sheet.jpg`, `contact_sheets/` và ảnh chụp minh chứng xin phép nguồn `QCD-25` trước khi nộp link cuối.

---

## Đối chiếu trực tiếp với `deliverables/round2_results/summary.json`

| Hạng mục | Kết quả thực tế | Ngưỡng quy định (`Lab_Day_20.html`) | Trạng thái |
|---|---:|---|---|
| Mẫu kiểm QC 2 (`qc2_sheet.csv`) | `60` nhãn (đủ 8 clip riêng) | `≥ 60` | **Đạt** |
| Lỗi nặng (`critical`) | `0` | `0` | **Đạt** |
| Lỗi chính (`major`) | `0 / 60` (`0.0%`) | `≤ 5%` (`≤ 3/60`) | **Đạt** *(giảm từ `81.7%` → `0.0%`)* |
| Lỗi nhẹ (`minor` — `QCV-23`) | `2 / 60` (`3.3%`) | Ghi nhận bảo trì | **Đạt** |
| Ca mơ hồ trực quan (`R2-Q1`…`R2-Q4`) | `0` *(4/4 đã duyệt)* | `0` trước Release | **Đạt** |
| `QCD-25` / `QCD-26` / `QCD-27` | `0/0` · `0` · `0` | `0` | **Đạt** *(nhắc kiểm lại file trên Drive)* |
| Overlap Round 2 vs. `team-gold` (`c02` / `c08`) | `A: 1.000, B: 0.965` / `A: 1.000, B: 1.000` | Mục tiêu `≥ 0.85` | **Đạt** |

## Ghi nhận ngoại lệ Coach & phân công đổi vai

- **Ngoại lệ đã được xác nhận:** (1) được phép lấy nhiều clip từ cùng một video nguồn (`sources.csv`); (2) miễn bước chờ coach ký duyệt form riêng cho Guideline v1.
- **Phân công đổi vai Round 2 & Review:** Toàn bộ 10 task chính (`01_teamA_c01` → `10_teamA_c10`) đã được thu hồi từ các annotator Round 1 (`vutuyettrinh`, `letrungsang`, `luonghoangbaotran`) và phân công tập trung cho **`nguyenanhtien`** review, đối chiếu ảnh và chốt cuối (4 task overlap/pre-label lưu trữ tại `admin`, bảo toàn 158/158 track).
