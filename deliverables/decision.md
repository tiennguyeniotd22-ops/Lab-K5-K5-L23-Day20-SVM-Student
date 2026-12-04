# Memo quyết định QA — teamA

Nhóm: **teamA** · Guideline: **v0** *(dự thảo v1 chờ duyệt 4 form `CR-teamA-01…04`)* · Ngày: **2026-12-04** · Dữ liệu: **10 clip / 200 frame** *(nguồn YouTube; có ghi việc xin phép qua bình luận nhưng QCD-25 chưa được coach xác nhận theo tiêu chí nguồn của lab)*

Mẫu kiểm: **60 nhãn** (`QC-001`…`QC-060` trên đủ 8 clip riêng, ≥ 60) · lỗi chính: **81.7%** (`49/60` lỗi `QCV-22` thiếu thuộc tính bắt buộc) · lỗi nhẹ: **3.3%** (`2/60` lỗi `QCV-23` lệch `> 10 px`) · `QCD-25`: **chưa đạt/đang chờ xác minh** — nguồn hiện là video online xin phép qua bình luận, trong khi lab chỉ liệt kê nguồn online có giấy phép Creative Commons; chưa có ảnh minh chứng trong repo.

Đồng thuận (2 overlap clip `c02` #13/#17, `c08` #10/#14): F1 v0 **`0.679`** (`c02`) / **`0.200`** (`c08`) → *(chờ Round 2 đo v1)* · Cohen's κ **N/A** *(thuộc tính trống)* · độ lệch polyline `c02`: **`7.28 px`** · ID switch **`0` / `0`**

Quyết định hiện tại: **Hold theo QCD-25** đến khi coach xác nhận ngoại lệ nguồn hoặc nhóm thay bằng nguồn hợp lệ và lưu minh chứng. Sau khi xử lý nguồn, vẫn phải **Rework nhãn** vì tỷ lệ lỗi chính **`81.7%` (`49/60`)** vượt ngưỡng `5%`; 4 đề xuất `CR-teamA-01…04` cũng còn chờ coach duyệt trước Round 2.

Rủi ro còn lại: (1) nguồn YouTube không được ghi rõ CC BY/tương đương; ngoại lệ owner permission chưa được lab nêu và cần coach xác nhận; (2) thiếu ảnh minh chứng QCD-25; (3) cặp overlap `c08` có micro F1 `0.200`; (4) độ lệch polyline `c02` (`7.28 px`) vượt ngưỡng `≤ 5 px`.

---

## Bảng đối chiếu quy tắc và tệp bằng chứng

| Hạng mục kiểm tra | Số liệu thực tế | Ngưỡng quy định (`Lab_Day_20.html`) | Kết luận |
|---|---:|---|---|
| Kích thước mẫu QC 2 (`deliverables/qc2_sheet.csv`) | `60` nhãn (8 clip riêng) | `≥ 60` nhãn | Đạt mẫu |
| QCD-25 nguồn | Video online xin phép qua bình luận; chưa có ảnh minh chứng và chưa thấy giấy phép CC | Nguồn hợp lệ và đủ giấy phép/đồng ý | **Hold — chờ coach xác nhận hoặc thay nguồn** |
| Lỗi chính (`major` — `QCV-22` thiếu thuộc tính) | `49 / 60` (`81.7%`) | `≤ 5%` (`≤ 3/60`) | **Không đạt → Rework** |
| Lỗi nhẹ (`minor` — `QCV-23` > 10 px) | `2 / 60` (`3.3%`) | Rà keyframe | Cần sửa |
| Ca mơ hồ / đề xuất chờ coach duyệt | `4` (`CR-teamA-01…04`) | `0` trước Release | **Hold / Chờ duyệt** |
| F1 vs. `team-gold` baseline (`gold_compare_c02.md` / `c08`) | `0.679` (`c02`), `0.500` (`c08`) | Mục tiêu `≥ 0.85` | Cần cải thiện ở Round 2 |

**Kế hoạch xử lý trước Release:** (1) Xin coach xác nhận nguồn có thể dùng hoặc thay bằng nguồn đúng nhóm được phép; lưu bằng chứng thật cho QCD-25; (2) gửi 4 đề xuất và chỉ ban hành v1 sau khi coach duyệt; (3) Rework thuộc tính bắt buộc và hai clip overlap `c02`, `c08`; (4) chạy lại Round 2, IAA v1, QC2 và đối chiếu `team-gold` trước Release.
