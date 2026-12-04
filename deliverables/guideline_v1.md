# Guideline v1 — teamA (Áp dụng cho Round 2)

**Ngày ban hành:** 2026-12-04 · **Cơ sở:** Cập nhật từ [`guideline_v0.md`](../templates/guideline_v0.md) sau IAA v0 (`c02`, `c08`), đối chiếu trực tiếp ảnh gốc và review pre-label Task 2 (`c03`).  
**Trạng thái áp dụng:** Nhóm đã được xác nhận không cần chờ coach duyệt form riêng, có thể sử dụng nhiều clip từ cùng một video nguồn và đã đổi vai cho Round 2. Toàn bộ 4 thay đổi vẫn được lưu vết đầy đủ bằng mã `CR-teamA-01`…`CR-teamA-04` trong [`guideline_change_requests.csv`](guideline_change_requests.csv) và [`changelog.md`](changelog.md).

## 1. Năm lớp nhãn chính (giữ nguyên từ v0)

Giữ nguyên 5 lớp Road v2.0 và hình học đã chốt ở v0: `lane` (polyline: `style`, `color`), `road_curb` (polyline), `crosswalk` (polygon), `traffic_light` (rectangle: `color`), `traffic_sign` (rectangle: `group` theo QCVN 41:2024). Không thêm quy tắc trái Road v2.0 hoặc QCVN 41.

## 2. Bốn quy tắc cập nhật từ v0 sang v1

| Mã đề xuất | Quy tắc áp dụng trong v1 | Bằng chứng đối chiếu thực tế (clip / frame) | Phạm vi ảnh hưởng |
|---|---|---|---|
| `CR-teamA-01` | **Phân biệt che một phần và che hoàn toàn:** Che 20–80% nhưng vẫn định vị được `≥ 2` điểm → giữ nguyên ID và bật `occluded=1`. Che hoàn toàn `> 80%` giữ tối đa **5 frame liên tiếp**; từ frame thứ 6 bắt buộc đặt `outside=1`, nếu xuất hiện lại mở ID mới. Không để `occluded=1` tràn sang các frame đã lộ rõ. | `c02` f00–f16 (`lane F1 = 0.062`; `road_curb` phải bị che `f00–f04` nhưng bị đánh `occluded=1` cả 20 frame); `c08` đèn phụ bị che đáy bởi mũ bảo hiểm | `lane`, `road_curb`, `traffic_light` trên `c02`, `c08` và các clip riêng |
| `CR-teamA-02` | **Phân biệt rõ `road_curb` vs. `lane` và rà đủ 5 lớp trước khi hoàn tất:** Không gán nhầm bó vỉa đá ven đường (`road_curb`) thành vạch sơn làn (`lane`). Trước khi chuyển trạng thái `completed`, annotator rà đủ cả 5 lớp tại frame đầu, giữa, cuối clip. | `c08` f00–f19 (Task `#10` vẽ đúng 2 bó vỉa lệch `< 1 px` so với Task `#14` nhưng gán nhầm nhãn `lane`, đồng thời thiếu 1 đèn phụ và 2 biển báo → 3 lớp `F1 = 0.000`) | Cặp overlap `c08` và toàn bộ 8 clip riêng |
| `CR-teamA-03` | **Chuẩn đường vẽ `road_curb` & ngưỡng nhận diện `traffic_sign`:** (1) `road_curb` luôn vẽ dọc **chân bó vỉa** tiếp giáp mặt đường xe chạy để giữ sai lệch `≤ 5 px`; (2) `traffic_sign` chỉ gán biển QCVN 41:2024 nhận diện được nhóm biển (ưu tiên `≥ 16×16 px`), loại bỏ bảng hiệu cửa hàng và biển phụ quá nhỏ không đọc được chữ (ví dụ `10.5 × 4.4 px` ở `c08`). | `c02` f05, f16, f18 (lệch `road_curb` `7.28 px` > `5 px`); `c03` Job `#16` (`7/27` biển giả, `5` biển sót); `c08` biển phụ `10.5 × 4.4 px` mờ không đọc được | `road_curb` (`c02`) và `traffic_sign` (`c03`, `c04`, `c07`, `c08`) |
| `CR-teamA-04` | **Bắt buộc điền đầy đủ 100% thuộc tính trước khi export:** Mọi track thuộc `lane` (`style`, `color`), `traffic_light` (`color`), `traffic_sign` (`group`) phải chọn giá trị hợp lệ trước khi xuất XML; ca không chắc chắn ghi rõ vào danh sách review thay vì bỏ trống. | `c02` (#13/#17), `c08` (#10/#14) và `56/69` track clip riêng trống thuộc tính (`κ = N/A`, gây `49/60` lỗi `QCV-22`) | Toàn bộ 10 clip |

## 3. Quy tắc giữ nguyên từ v0

- Mỗi đối tượng giữ một `track_id` duy nhất (`QCV-21`), không gộp hai vật vào một ID.
- Chỉ thay đổi thuộc tính đúng tại frame trạng thái ngoài thực tế thay đổi (`QCV-22`), tránh flicker.
- Đặt keyframe ở frame đầu, mỗi `3–5` frame và khi hình học đổi mạnh (xe dừng hẳn tại đèn đỏ như `c08` được phép giữ keyframe đầu–cuối nếu không trôi khung); kiểm tra nội suy không nhảy `> 10 px` nếu không do chuyển động xe (`QCV-23`).

## 4. Vùng không gán & lưu ý QC

Giữ nguyên danh mục v0 (HUD/GPS, giờ/tốc độ, nắp capo, vết bẩn kính, watermark, bảng hiệu cửa hàng, xe và người), ghi nhận riêng **clip `c05` (hẻm nhỏ Hà Nội — `EC-06`, loại D)** có nhiều bảng hiệu sát mặt đường và chữ/logo chèn cần loại trừ khỏi `traffic_sign`.

## 5. Phạm vi kiểm tra chất lượng (QC)

Chi tiết checklist `QCV-21…24`, `QCD-25…27` và quy tắc lấy mẫu 60 nhãn xem tại [`templates/qc_guidelines.md`](../templates/qc_guidelines.md).
