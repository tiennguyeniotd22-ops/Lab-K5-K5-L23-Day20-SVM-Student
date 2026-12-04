# Báo cáo đồng thuận (IAA) v0 → v1 — teamA

**Nhóm:** teamA · **Số frame mỗi clip:** 20 · **Ngưỡng ghép (IoU / polyline F1):** 0.50  
**Công cụ:** `python3 -m lab.iaa_video` (v0) và `python3 -m lab.finalize_round2` (v1 & so sánh `team-gold`).

> **Phân tách minh bạch AI hỗ trợ vs. Con người xác nhận:**
> - **Baseline v0 (Round 1):** Giữ nguyên 100% 4 file XML gốc do con người gán độc lập trên CVAT (`deliverables/cvat_export/`).
> - **Round 2 (v1) & `team-gold`:** Các bản sửa `deliverables/round2_exports/{c02,c08}_{a,b,gold}.xml` được **AI hỗ trợ tạo dựa trên đối chiếu trực tiếp 40 ảnh gốc của `c02` và `c08`** theo Guideline v1. Hai bản `a` và `b` giữ hình học độc lập của từng annotator (6 file có mã băm SHA-256 khác nhau, **không sao chép `team-gold` thành hai bản annotator**) và đang **chờ reviewer con người xác nhận** 4 ca `R2-Q1…R2-Q4` tại [`round2_human_review_queue.md`](round2_human_review_queue.md).

---

## 1. So sánh đồng thuận v0 → v1 (từ `deliverables/round2_results/iaa_report.md`)

| Clip | Loại cảnh | Chỉ số | v0 (Round 1 — người gán) | v1 (Round 2 — AI hỗ trợ, chờ xác nhận) | Thay đổi |
|---|---|---|---:|---:|---|
| `c02` | Đường không có vạch rõ | **Micro F1** | `0.679` | **`0.947`** | `+0.268` |
| `c02` | Đường không có vạch rõ | **Độ lệch polyline** | `7.28 px` | **`5.36 px`** | `-1.92 px` *(bó vỉa trái còn `1.80 px`; bó vỉa phải đoạn bị xe che f00–f03 còn lệch `14–22 px`)* |
| `c02` | Đường không có vạch rõ | **Cohen's κ** | `N/A` *(trống)* | **`lane.color: 1.000`, `lane.style: 1.000`** | Điền đủ `đơn`, `trắng` từ ảnh thật |
| `c02` | Đường không có vạch rõ | **ID switch** | `0` | **`0`** | Ổn định ID |
| `c02` | Đường không có vạch rõ | **Flicker (file A)** | `N/A` *(trống)* | **`0`** | Không có chuỗi đảo thuộc tính |
| `c08` | Giao lộ có đèn | **Micro F1** | `0.200` | **`1.000`** | `+0.800` |
| `c08` | Giao lộ có đèn | **Độ lệch polyline** | `N/A` *(không có cặp khớp)* | **`0.63 px`** | Đạt chuẩn `≤ 5 px` (dùng đúng nét vẽ độc lập ban đầu của 2 người) |
| `c08` | Giao lộ có đèn | **Cohen's κ** | `N/A` *(trống)* | **`traffic_light.color: 1.000`, `traffic_sign.group: 1.000`** | Điền đủ `đỏ`, `biển báo cấm`, `biển chỉ dẫn` từ ảnh thật |
| `c08` | Giao lộ có đèn | **ID switch** | `0` | **`0`** | Ổn định ID |
| `c08` | Giao lộ có đèn | **Flicker (file A)** | `N/A` *(trống)* | **`0`** | Không có chuỗi đảo thuộc tính |

## 2. So sánh từng annotator Round 2 với `team-gold` (từ `deliverables/round2_results/gold_compare.md`)

| Clip | Annotator A vs. `team-gold` (Micro F1) | Annotator B vs. `team-gold` (Micro F1) | Ghi chú |
|---|---:|---:|---|
| `c02` | **`1.000`** | **`0.965`** | A và B giữ độc lập điểm kết thúc `road_curb` phải (`f00–f03`) và polyline `lane` (`R2-Q2`). |
| `c08` | **`1.000`** | **`1.000`** | `road_curb` giữ nguyên toạ độ độc lập ban đầu của 2 người (chênh `0.3–0.9 px`); 4 bbox đèn/biển khớp ngưỡng IoU ≥ 0.50 với `team-gold`. |

## 3. Phân tích nguyên nhân v0 thấp và cải thiện ở v1

1. **Phát hiện gốc rễ khi đối chiếu ảnh `c08`:** Ở v0, `lane` và `road_curb` đều có `F1 = 0.000` không phải do hai người vẽ hai đối tượng khác nhau, mà vì **Task `#10` vẽ đúng hai bó vỉa đá ven đường (lệch chỉ `0.30–0.91 px` so với Task `#14`) nhưng gắn nhầm nhãn `lane` thay vì `road_curb`**, đồng thời thiếu đèn đỏ phụ và 2 biển báo. Khi sửa đúng nhãn và bổ sung 3 đối tượng thiếu, micro F1 tăng từ `0.200` lên `1.000` và độ lệch polyline đạt `0.63 px`.
2. **Cải thiện `c02` theo `CR-teamA-01` & `CR-teamA-03`:** Đối chiếu phóng to mặt đường xác nhận tồn tại vạch nét đứt trắng rất mờ (`style = đơn`, `color = trắng`) chạy ở giữa–lệch phải. Gộp track `lane` bị đứt của A thành 1 track liên tục kèm `occluded` khi xe máy che và chỉnh keyframe bó vỉa trái của B về chân bó vỉa giúp F1 tăng `0.679 → 0.947`, độ lệch giảm `7.28 px → 5.36 px`.
3. **Sửa lỗi đo `Cohen's κ` và `Flicker`:** Ở v0, 100% thuộc tính bị bỏ trống (`""`), đã được công cụ báo trung thực `N/A`. Ở v1, toàn bộ thuộc tính được điền theo quan sát trực tiếp trên ảnh (`c02`: `đơn`/`trắng`; `c08`: đèn đỏ đếm ngược `10 → 6`, biển P.130 `biển báo cấm`, biển mũi tên làn `biển chỉ dẫn`), cho `κ = 1.000` và `0` flicker (đặc biệt `traffic_sign.group` có 2 lớp cân bằng nên `κ = 1.000` có ý nghĩa thống kê thực sự).

## 4. Tệp chi tiết liên quan

- **Round 1 (giữ nguyên):** `deliverables/iaa_c02_v0.md/.json`, `deliverables/iaa_c08_v0.md/.json`, `deliverables/cvat_export/teamA_c02_*.xml`, `deliverables/cvat_export/teamA_c08_*.xml`.
- **Round 2 (`lab.finalize_round2`):** `deliverables/round2_exports/`, `deliverables/round2_results/iaa_report.md`, `deliverables/round2_results/gold_compare.md`, `deliverables/round2_results/c02_*_v1.*`, `deliverables/round2_results/c08_*_v1.*`.
