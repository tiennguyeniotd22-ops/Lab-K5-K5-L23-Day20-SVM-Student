# Báo cáo đồng thuận (IAA) v0 → v1 — teamA

**Nhóm:** teamA · **Số frame mỗi clip:** 20 · **Ngưỡng ghép (IoU / polyline F1):** 0.50  
**Công cụ:** `python3 -m lab.iaa_video` (v0) và `python3 -m lab.finalize_round2` (v1 & so sánh `team-gold`).

> **Phân tách minh bạch AI hỗ trợ vs. Con người xác nhận:**
> - **Baseline v0 (Round 1):** Giữ nguyên 100% 16 file XML gốc trong `deliverables/cvat_export/` (không ghi đè).
> - **Round 2 (v1) & `team-gold`:** 6 file độc lập `deliverables/round2_exports/{c02,c08}_{a,b,gold}.xml` (6 mã băm SHA-256 khác nhau, **không sao chép `team-gold` thành hai bản annotator**) được AI hỗ trợ đối chiếu trên 40 ảnh gốc, đồng bộ bộ thuộc tính tiếng Anh mới và **đã được reviewer (`nguyenanhtien`) duyệt trực tiếp trên ảnh cận cảnh cho toàn bộ 4 ca `R2-Q1…R2-Q4`** ([`round2_human_review_queue.md`](round2_human_review_queue.md)).

---

## 1. So sánh đồng thuận v0 → v1 (từ `deliverables/round2_results/iaa_report.md`)

| Clip | Loại cảnh | Chỉ số | v0 (Round 1) | v1 (Round 2 — đã chốt `team-gold`) | Thay đổi |
|---|---|---|---:|---:|---|
| `c02` | Đường không có vạch rõ | **Micro F1** | `0.679` | **`0.947`** | `+0.268` |
| `c02` | Đường không có vạch rõ | **Độ lệch polyline** | `7.28 px` | **`5.36 px`** | `-1.92 px` *(bó vỉa trái còn `1.80 px`; bó vỉa phải f00–f03 bị xe đỗ che giữ ranh giới độc lập A/B)* |
| `c02` | Đường không có vạch rõ | **Cohen's κ** | `lane.color: N/A`, `lane.style: N/A` | **`lane.color: 1.000`, `lane.pattern: 1.000`, `lane.style: 1.000`, `road_curb.type: 1.000`** | Điền đủ 100% thuộc tính chuẩn hóa (`single`, `white`, `dashed`, `raised`) |
| `c02` | Đường không có vạch rõ | **ID switch** | `0` | **`0`** | Ổn định ID |
| `c02` | Đường không có vạch rõ | **Flicker (file A)** | `N/A` | **`0`** | Không có chuỗi đảo thuộc tính |
| `c08` | Giao lộ có đèn | **Micro F1** | `0.200` | **`1.000`** | `+0.800` |
| `c08` | Giao lộ có đèn | **Độ lệch polyline** | `N/A` | **`0.63 px`** | Đạt chuẩn `≤ 5 px` (giữ nét vẽ độc lập ban đầu của A và B) |
| `c08` | Giao lộ có đèn | **Cohen's κ** | `traffic_light.color: N/A` | **`road_curb.type: 1.000`, `traffic_light.color: 1.000`, `traffic_sign.group: 1.000`** | Điền đủ 100% thuộc tính chuẩn hóa (`raised`, `red`, `prohibitory`, `guide`) |
| `c08` | Giao lộ có đèn | **ID switch** | `0` | **`0`** | Ổn định ID |
| `c08` | Giao lộ có đèn | **Flicker (file A)** | `N/A` | **`0`** | Không có chuỗi đảo thuộc tính |

## 2. So sánh từng annotator Round 2 với `team-gold` (từ `deliverables/round2_results/gold_compare.md`)

| Clip | Annotator A vs. `team-gold` (Micro F1) | Annotator B vs. `team-gold` (Micro F1) | Ghi chú |
|---|---:|---:|---|
| `c02` | **`1.000`** | **`0.965`** | A và B giữ độc lập điểm kết thúc `road_curb` phải (`f00–f03`, đã chốt `R2-Q2`) và polyline `lane`. |
| `c08` | **`1.000`** | **`1.000`** | `road_curb` giữ nguyên toạ độ độc lập ban đầu của 2 người (chênh `0.3–0.9 px`); 4 bbox đèn/biển khớp `team-gold` (`R2-Q3`, `R2-Q4` đã duyệt). |

## 3. Phân tích nguyên nhân v0 thấp và cải thiện ở v1

1. **Khắc phục nhầm lớp gốc rễ ở `c08` (`CR-teamA-02`):** Ở v0, Task `#10` vẽ đúng hai bó vỉa đá (lệch chỉ `0.30–0.91 px` so với Task `#14`) nhưng gắn nhầm nhãn `lane` thay vì `road_curb` và thiếu đèn đỏ phụ + 2 biển báo (`F1 = 0.200`). Sau khi sửa đúng lớp (bao gồm sửa trực tiếp `TR25`, `TR26` trên CVAT) và bổ sung đối tượng sót theo `team-gold`, micro F1 tăng lên `1.000` và độ lệch polyline đạt `0.63 px`.
2. **Cải thiện `c02` theo `CR-teamA-01` & `CR-teamA-03`:** Gộp track `lane` (`single / white / dashed`) bị đứt đoạn, xử lý đúng `occluded` tại đoạn bị che và chỉnh polyline bó vỉa trái về chân bó vỉa giúp F1 tăng `0.679 → 0.947`, độ lệch giảm `7.28 px → 5.36 px`.
3. **Hoàn thiện thuộc tính & đo chính xác `Cohen's κ`, `Flicker` (`CR-teamA-04`):** Chuyển toàn bộ sang bộ 7 thuộc tính tiếng Anh chuẩn hóa và điền 100% từ ảnh thật, đưa `κ` từ `N/A` lên `1.000` trên tất cả thuộc tính và `0` flicker.

## 4. Tệp chi tiết liên quan

- **Round 1 (giữ nguyên):** `deliverables/iaa_c02_v0.md/.json`, `deliverables/iaa_c08_v0.md/.json`, `deliverables/cvat_export/`.
- **Round 2 (`lab.finalize_round2`):** `deliverables/round2_exports/` (6 XML overlap + `solo/` 8 XML clip riêng mới xuất), `deliverables/round2_results/`.
