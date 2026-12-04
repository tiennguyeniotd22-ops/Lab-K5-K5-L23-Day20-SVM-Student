# Guideline v1 (Dự thảo chờ duyệt form) — teamA

**Ngày lập:** 2026-12-04 · **Cơ sở:** Cập nhật từ [`guideline_v0.md`](../templates/guideline_v0.md) sau kết quả IAA v0 (`c02`, `c08`) và review pre-label Task 2 (`c03`).  
> **Trạng thái phê duyệt:** Các điều chỉnh dưới đây đã gắn mã đề xuất `CR-teamA-01`…`CR-teamA-04` trong [`guideline_change_requests.csv`](guideline_change_requests.csv) nhưng **chưa nộp Google Form cho coach** theo yêu cầu hiện tại. Nhóm chỉ áp dụng chính thức v1 cho Round 2 sau khi có quyết định `Approve` từ coach.

## 1. Năm lớp nhãn chính (giữ nguyên từ v0)

Giữ nguyên 5 lớp nhãn Road v2.0 và hình học đã chốt ở v0: `lane` (polyline: `style`, `color`), `road_curb` (polyline), `crosswalk` (polygon), `traffic_light` (rectangle: `color`), `traffic_sign` (rectangle: `group` theo QCVN 41:2024). Không thêm quy tắc trái Road v2.0 hoặc QCVN 41.

> **Lưu ý cấu hình CVAT:** Project trên CVAT **không có class `drivable`** (vùng xe chạy), do đó toàn bộ ranh giới mặt đường tiếp giáp lề được gán bằng `road_curb` (polyline) thay cho `drivable`.

## 2. Quy tắc cập nhật đề xuất (v0 → v1)

| Mã đề xuất | Quy tắc đề xuất trong v1 | Bằng chứng (clip / frame) | Phạm vi ảnh hưởng |
|---|---|---|---|
| `CR-teamA-01` | **Phân biệt che một phần và che hoàn toàn:** Che 20–80% nhưng vẫn thấy `≥ 2` điểm định vị thì giữ nguyên ID và bật `occluded=1`. Che hoàn toàn `> 80%` giữ tối đa **5 frame liên tiếp**; từ frame thứ 6 bắt buộc đặt `outside=1`, nếu vật xuất hiện lại thì mở track ID mới. Không giữ track bị che hoàn toàn suốt 20 frame. | `c02` f01–f16 (`lane F1 = 0.062`); `c08` Task `#14` track 6 (`occluded` 20/20 frame) | `lane`, `traffic_light` trên `c02`, `c08` và ~8 track ở clip riêng |
| `CR-teamA-02` | **Bắt buộc phủ đủ 5 lớp khi có mặt trong cảnh:** Annotator phải rà đủ cả 5 lớp tại frame đầu, giữa và cuối clip trước khi chuyển trạng thái `completed` (chỉ bỏ qua lớp thực sự không tồn tại trong cảnh như `lane` trong hẻm `c05`). | `c08` f00–f19 (Task `#10` thiếu `road_curb`/`traffic_sign`; Task `#14` thiếu `lane`; 3 lớp `F1 = 0.000`) | Cặp overlap `c08` và toàn bộ 8 clip riêng (~15 track) |
| `CR-teamA-03` | **Chuẩn đường vẽ `road_curb` & ngưỡng tối thiểu `traffic_sign`:** (1) `road_curb` luôn vẽ dọc **chân bó vỉa** tiếp giáp mặt đường xe chạy để giữ sai lệch `≤ 5 px`; (2) `traffic_sign` chỉ gán biển QCVN 41:2024 có kích thước `≥ 16×16 px` và nhận diện được nhóm biển, loại bỏ bảng hiệu cửa hàng/chữ chèn. | `c02` f05, f16, f18 (lệch `road_curb` `7.28 px` > `5 px`); `c03` Job `#16` (`7/27` biển giả, `5` biển sót) | `road_curb` (`c02`) và `traffic_sign` (`c03`, `c04`, `c07`, ~20 track) |
| `CR-teamA-04` | **Bắt buộc điền đầy đủ thuộc tính trước khi export:** 100% track thuộc `lane`, `traffic_light`, `traffic_sign` phải chọn giá trị thuộc tính hợp lệ (`style`, `color`, `group`) trước khi xuất XML; ca quá chói/mờ không đọc được phải ghi vào `edge_cases.csv`. | `c02` (#13/#17), `c08` (#10/#14) và `56/69` track clip riêng trống thuộc tính (`κ = N/A`) | Toàn bộ 10 clip (`56` track clip riêng + `11` track overlap) |

## 3. Quy tắc giữ nguyên từ v0

- Mỗi đối tượng giữ một `track_id` duy nhất (`QCV-21`), không gộp hai vật vào một ID.
- Chỉ thay đổi thuộc tính đúng tại frame trạng thái ngoài thực tế thay đổi (`QCV-22`), tránh flicker.
- Đặt keyframe ở frame đầu, mỗi `3–5` frame và tại điểm hình học đổi mạnh; kiểm tra nội suy không nhảy `> 10 px` nếu không do chuyển động xe (`QCV-23`).

## 4. Vùng không gán (bổ sung lỗi dữ liệu loại D)

Giữ nguyên danh mục v0 (HUD/GPS, chữ giờ/tốc độ, nắp capo, vết bẩn kính, watermark, bảng hiệu cửa hàng, xe và người), đồng thời ghi nhận rõ **clip `c05` (hẻm nhỏ Hà Nội — `EC-06`, loại D)** có nhiều bảng hiệu sát mặt đường và chữ/logo chèn — loại trừ hoàn toàn khỏi `traffic_sign`.
