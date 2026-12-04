# Báo cáo kiểm kê Round 1 — Task 3

**Nhóm:** teamA · **Ngày tổng hợp:** 2026-12-04 · **Định dạng export:** CVAT for video 1.1 (`<track>`)

## 1. Danh mục file export hiện có

Bốn bản gán độc lập của hai overlap clip (`c02`, `c08`) đã được xuất từ CVAT và lưu tại `deliverables/cvat_export/` (đã ẩn địa chỉ máy chủ nội bộ trong thẻ `<url>` trước khi đưa vào kho mã nguồn):

| Clip | Loại cảnh | Task ID | Tên task trên CVAT | Người gán | File XML | Track / shape theo lớp |
|---|---|---:|---|---|---|---|
| `c02` | Đường không có vạch rõ | 13 | `02b_teamA_c02__vutuyettrinh` | Vũ Tuyết Trinh | `teamA_c02_vutuyettrinh.xml` | `lane`: 2 track (15 shape visible; 1 `outside` ở f04) · `road_curb`: 2 track (40 shape) · **Tổng:** 4 track |
| `c02` | Đường không có vạch rõ | 17 | `02c_teamA_c02_letrungsang_overlap` | Lê Trung Sang | `teamA_c02_letrungsang.xml` | `lane`: 1 track (17 shape visible; 1 `outside` ở f17) · `road_curb`: 2 track (40 shape) · **Tổng:** 3 track |
| `c08` | Giao lộ có đèn | 10 | `08_teamA_c08_letrungsang` | Lê Trung Sang | `teamA_c08_letrungsang.xml` | `lane`: 2 track (40 shape) · `traffic_light`: 1 track (20 shape) · **Tổng:** 3 track |
| `c08` | Giao lộ có đèn | 14 | `08b_teamA_c08__vutuyettrinh_overlap` | Vũ Tuyết Trinh | `teamA_c08_vutuyettrinh.xml` | `road_curb`: 2 track (40 shape) · `traffic_light`: 2 track (40 shape) · `traffic_sign`: 3 track (60 shape) · **Tổng:** 7 track |

*Lưu ý kỹ thuật:* Cả 4 file đều chứa đối tượng `<track>` có `keyframe`, `occluded` và `outside` theo chuẩn CVAT for video 1.1. Thẻ `<meta><task><mode>` hiển thị `annotation` do task CVAT được tạo từ chuỗi 20 ảnh JPG rời thay vì tệp `.mp4`.

## 2. Phát hiện cần ưu tiên xử lý trước Task 5

1. **Chưa điền giá trị thuộc tính trên cả 4 file export:** Các trường `lane.style`, `lane.color`, `traffic_light.color` và `traffic_sign.group` đều đang để trống (`""`) trong toàn bộ track. Vì vậy chưa thể tính Cohen's κ và chưa đánh giá được flicker thuộc tính.
2. **Khác phạm vi lớp hoàn toàn trên clip `c08`:** Task 10 chỉ gán `lane` và `traffic_light`, trong khi Task 14 chỉ gán `road_curb`, `traffic_light` và `traffic_sign`. Cần reviewer đối chiếu trực tiếp clip `c08` với Guideline v0 để xác định lỗi sót lớp (loại A) hay bất đồng về phạm vi gán (loại B).
3. **Khác cách xử lý track `lane` khi bị che trên clip `c02`:** Task 13 tách thành 2 track (`id=2` ở f00–f03, `outside` ở f04, mở `id=3` từ f09–f19), trong khi Task 17 giữ liền 1 track (`id=2` ở f00–f16 với 8 frame đánh dấu `occluded=1`, `outside` ở f17).
4. **Cần kiểm tra giật hình học (`QCV-23`) và số keyframe:**
   - Trên `c02`, `lab.check_tracks` gắn cờ bước nhảy điểm `> 10 px` giữa các frame liền kề trên `road_curb` và `lane` ở Task 17 (tối đa tới `71.4 px` ở `track 1` f01→f02) — cần đối chiếu video để phân biệt chuyển động xe với lỗi đặt keyframe.
   - Trên `c08`, các track `traffic_light` (Task 10 `id=0`, Task 14 `id=0` và `id=6`) và 2 track `traffic_sign` (Task 14 `id=1`, `id=2`) chỉ có 1 keyframe ở `f00`, cần kiểm tra có bị trôi khung khi xe di chuyển hay không.
5. **Chưa có bản export của 8 clip riêng (`c01`, `c03`–`c07`, `c09`, `c10`) và `team-gold`:** Cần hoàn thiện gán độc lập các clip riêng và chốt `team-gold` sau Task 5 để phục vụ kiểm tra mẫu QC2 ở Task 6.
