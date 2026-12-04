# Báo cáo đồng thuận (IAA) v0 → v1 — teamA

**Nhóm:** teamA · **Số frame mỗi clip:** 20 · **Ngưỡng ghép (IoU / polyline F1):** 0.50  
**Công cụ:** `python3 -m lab.iaa_video` (v0) và `python3 -m lab.finalize_round2` (v1 & so sánh `team-gold`).

> **Phạm vi và trạng thái:** Các chỉ số v1 được tính bằng `lab.finalize_round2` từ sáu XML có trong bundle. Sáu tệp có mã băm riêng; A/B không phải bản sao của `team-gold`. Các bản XML, bốn ca `R2-Q1…R2-Q4` và QC2 vẫn cần reviewer xác nhận trực tiếp theo [`round2_human_review_queue.md`](round2_human_review_queue.md).

---

## 1. So sánh đồng thuận v0 → v1 (từ `deliverables/round2_results/iaa_report.md`)

| Clip | Loại cảnh | Chỉ số | v0 (Round 1) | v1 (Round 2 — bundle, chờ reviewer chốt) | Thay đổi |
|---|---|---|---:|---:|---|
| `c02` | Đường không có vạch rõ | **Micro F1** | `0.679` | **`0.947`** | `+0.268` |
| `c02` | Đường không có vạch rõ | **Độ lệch polyline** | `7.28 px` | **`5.36 px`** | `-1.92 px` *(bó vỉa trái còn `1.80 px`; bó vỉa phải đoạn bị xe che f00–f03 còn lệch `14–22 px`)* |
| `c02` | Đường không có vạch rõ | **Cohen's κ** | `N/A` *(trống)* | **`lane.color: 1.000`, `lane.style: 1.000`** | XML có giá trị thuộc tính nhất quán; reviewer chưa xác nhận giá trị trên ảnh nguồn |
| `c02` | Đường không có vạch rõ | **ID switch** | `0` | **`0`** | Ổn định ID |
| `c02` | Đường không có vạch rõ | **Flicker (file A)** | `N/A` *(trống)* | **`0`** | Không có chuỗi đảo thuộc tính |
| `c08` | Giao lộ có đèn | **Micro F1** | `0.200` | **`1.000`** | `+0.800` |
| `c08` | Giao lộ có đèn | **Độ lệch polyline** | `N/A` *(không có cặp khớp)* | **`0.63 px`** | Trong ngưỡng `≤ 5 px` theo phép so XML; reviewer vẫn cần xác nhận nét trên ảnh nguồn |
| `c08` | Giao lộ có đèn | **Cohen's κ** | `N/A` *(trống)* | **`traffic_light.color: 1.000`, `traffic_sign.group: 1.000`** | XML có giá trị thuộc tính nhất quán; reviewer chưa xác nhận giá trị trên ảnh nguồn |
| `c08` | Giao lộ có đèn | **ID switch** | `0` | **`0`** | Ổn định ID |
| `c08` | Giao lộ có đèn | **Flicker (file A)** | `N/A` *(trống)* | **`0`** | Không có chuỗi đảo thuộc tính |

## 2. So sánh từng annotator Round 2 với `team-gold` (từ `deliverables/round2_results/gold_compare.md`)

| Clip | Annotator A vs. `team-gold` (Micro F1) | Annotator B vs. `team-gold` (Micro F1) | Ghi chú |
|---|---:|---:|---|
| `c02` | **`1.000`** | **`0.965`** | XML A/B khác nhau ở điểm kết thúc `road_curb` phải (`f00–f03`) và polyline `lane` (`R2-Q2`); cần reviewer xác nhận trên ảnh. |
| `c08` | **`1.000`** | **`1.000`** | Các XML đạt ngưỡng so với `team-gold`; reviewer vẫn cần xác nhận lớp, phạm vi và bbox trên ảnh nguồn. |

## 3. Phân tích nguyên nhân v0 thấp và cải thiện ở v1

1. **Khác biệt XML ở `c08`:** Bản v0 có phạm vi lớp và nhãn khác nhau; bản v1 trong bundle đạt micro F1 `1.000` khi so với `team-gold`. Phép so không xác nhận hai XML đang gán đúng cùng đối tượng; reviewer cần đối chiếu ảnh trước khi chốt.
2. **Chỉ số `c02`:** F1 tăng `0.679 → 0.947`, nhưng độ lệch polyline còn `5.36 px`, cao hơn mục tiêu `5 px`. Kiểm tra lại điểm cuối `road_curb` phải ở `f00–f03` và các đoạn lane trước khi chấp nhận v1.
3. **Diễn giải `Cohen's κ` và `Flicker`:** Ở v0, thuộc tính để trống (`""`) nên κ hiển thị `N/A`. Ở v1, XML có giá trị thuộc tính nhất quán nên κ bằng `1.000` và flicker bằng `0`; các số này chỉ đo độ khớp của giá trị lưu, không chứng minh giá trị đúng với ảnh nguồn. Reviewer cần kiểm tra màu đèn, nhóm biển và lane trên ảnh.

## 4. Tệp chi tiết liên quan

- **Round 1 (giữ nguyên):** `deliverables/iaa_c02_v0.md/.json`, `deliverables/iaa_c08_v0.md/.json`, `deliverables/cvat_export/teamA_c02_*.xml`, `deliverables/cvat_export/teamA_c08_*.xml`.
- **Round 2 (`lab.finalize_round2`):** `deliverables/round2_exports/`, `deliverables/round2_results/iaa_report.md`, `deliverables/round2_results/gold_compare.md`, `deliverables/round2_results/c02_*_v1.*`, `deliverables/round2_results/c08_*_v1.*`.
