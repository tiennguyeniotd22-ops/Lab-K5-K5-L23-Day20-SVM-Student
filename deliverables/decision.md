# Memo quyết định QA — teamA

Nhóm: **teamA** · Guideline: **v0** *(dự thảo v1 chờ duyệt 4 form `CR-teamA-01…04`)* · Ngày: **2026-12-04** · Dữ liệu: **10 clip / 200 frame** *(nguồn YouTube đã xin phép chủ kênh qua bình luận, like và theo dõi kênh để dùng nội bộ)*

Mẫu kiểm: **60 nhãn** (`QC-001`…`QC-060` trên đủ 8 clip riêng, ≥ 60) · lỗi nặng: **0** · lỗi chính: **81.7%** (`49/60` lỗi `QCV-22` thiếu thuộc tính bắt buộc) · lỗi nhẹ: **3.3%** (`2/60` lỗi `QCV-23` lệch `> 10 px`) · lỗi dữ liệu (`QCD-25…27`): **0** lỗi tự động *(cần đính kèm ảnh chụp bình luận xin phép nguồn cho `QCD-25` và rà thủ công `QCD-26` khi xuất ảnh)*

Đồng thuận (2 overlap clip `c02` #13/#17, `c08` #10/#14): F1 v0 **`0.679`** (`c02`) / **`0.200`** (`c08`) → *(chờ Round 2 đo v1)* · Cohen's κ **N/A** *(thuộc tính trống)* · độ lệch polyline `c02`: **`7.28 px`** · ID switch **`0` / `0`**

Quyết định: **Rework** — lý do: tỷ lệ lỗi chính trong mẫu QC 2 đạt **`81.7%` (`49/60`)**, vượt ngưỡng `5%` (toàn bộ do bỏ trống thuộc tính bắt buộc `lane.style`, `lane.color`, `traffic_light.color`, `traffic_sign.group`), đồng thời còn **4 đề xuất `CR-teamA-01…04`** chờ coach duyệt trước khi chạy Round 2.

Rủi ro còn lại: (1) 8/10 clip cắt từ cùng 1 video YouTube nguồn cần xác nhận ngoại lệ của coach và lưu ảnh chụp bình luận xin phép nguồn vào Drive; (2) cặp overlap `c08` bị lệch hoàn toàn phạm vi lớp (`F1 = 0.200`); (3) độ lệch polyline `c02` (`7.28 px`) vẫn vượt ngưỡng `≤ 5 px`.

---

## Bảng đối chiếu quy tắc và tệp bằng chứng

| Hạng mục kiểm tra | Số liệu thực tế | Ngưỡng quy định (`Lab_Day_20.html`) | Kết luận |
|---|---:|---|---|
| Kích thước mẫu QC 2 (`deliverables/qc2_sheet.csv`) | `60` nhãn (8 clip riêng) | `≥ 60` nhãn | Đạt mẫu |
| Lỗi nặng (`critical`) | `0` | `0` | Đạt |
| Lỗi chính (`major` — `QCV-22` thiếu thuộc tính) | `49 / 60` (`81.7%`) | `≤ 5%` (`≤ 3/60`) | **Không đạt → Rework** |
| Lỗi nhẹ (`minor` — `QCV-23` > 10 px) | `2 / 60` (`3.3%`) | Rà keyframe | Cần sửa |
| Ca mơ hồ / đề xuất chờ coach duyệt | `4` (`CR-teamA-01…04`) | `0` trước Release | **Hold / Chờ duyệt** |
| F1 vs. `team-gold` baseline (`gold_compare_c02.md` / `c08`) | `0.679` (`c02`), `0.500` (`c08`) | Mục tiêu `≥ 0.85` | Cần cải thiện ở Round 2 |

**Kế hoạch Rework (Round 2):** (1) Chốt 4 form với coach → ban hành v1 chính thức; (2) Điền đầy đủ 100% thuộc tính bắt buộc trên toàn bộ 10 clip; (3) Đổi vai gán lại `c02` và `c08` đủ 5 lớp để kéo `F1 ≥ 0.85` và độ lệch polyline `≤ 5 px`; (4) Chấm lại Phiếu QC 2 đủ 60 nhãn và chạy lại `lab.gold_compare` trước khi Release.
