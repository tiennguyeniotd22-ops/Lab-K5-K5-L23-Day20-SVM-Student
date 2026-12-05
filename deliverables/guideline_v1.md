# Guideline v1 — teamA (Áp dụng cho Round 2 & Chuẩn hóa thuộc tính cuối)

**Ngày ban hành:** 2026-12-04 · **Cơ sở:** Cập nhật từ [`guideline_v0.md`](../templates/guideline_v0.md) sau IAA v0 (`c02`, `c08`), đối chiếu ảnh gốc, rà soát pre-label Task 2 (`c03`) và được người rà soát (`nguyenanhtien`) xác nhận trên ảnh.
**Trạng thái áp dụng:** Coach xác nhận nhóm được dùng nhiều clip từ cùng một video nguồn và miễn bước duyệt form riêng cho Guideline v1. Ngoại lệ này không thay thế yêu cầu về quyền sử dụng nguồn. Ở Round 2, 10 task chính (`01_teamA_c01` → `10_teamA_c10`) được giao cho `nguyenanhtien` rà soát và chỉnh sửa; 4 task phụ được thu hồi về `admin`. Các thay đổi được ghi bằng mã `CR-teamA-01`…`CR-teamA-04` trong [`guideline_change_requests.csv`](guideline_change_requests.csv) và [`changelog.md`](changelog.md).

## 1. Năm lớp nhãn & bộ thuộc tính chuẩn hóa (CVAT Select)

| Class | Hình học | Attribute | Values | Input type | Mutable | Ghi chú chuẩn hóa |
|---|---|---|---|---|---|---|
| `lane` | `polyline` | `style` | `single`, `double` | `Select` | **No** | Vạch đơn / vạch đôi |
| `lane` | `polyline` | `color` | `white`, `yellow` | `Select` | **No** | Màu trắng / màu vàng |
| `lane` | `polyline` | `pattern` | `solid`, `dashed`, `mixed` | `Select` | **No** | Vạch liền / vạch đứt / vạch hỗn hợp |
| `road_curb` | `polyline` | `type` | `raised`, `flush`, `unknown` | `Select` | **No** | Bó vỉa nhô cao / ngang mặt đường / không xác định |
| `crosswalk` | `polygon` | `type` | `zebra`, `parallel`, `other` | `Select` | **No** | Sọc ngựa vằn / hai vạch song song / kiểu khác |
| `traffic_light` | `rectangle` | `color` | `red`, `yellow`, `green`, `off`, `unknown` | `Select` | **Yes** | Bật `Mutable=Yes` để đổi màu theo từng frame (chuyển pha/chớp vàng) |
| `traffic_sign` | `rectangle` | `group` | `prohibitory`, `warning`, `mandatory`, `guide`, `supplementary` | `Select` | **No** | 5 nhóm biển QCVN 41:2019/2024 (cấm, nguy hiểm, hiệu lệnh, chỉ dẫn, biển phụ) |

## 2. Bốn quy tắc cập nhật từ v0 sang v1

| Mã đề xuất | Quy tắc áp dụng trong v1 | Bằng chứng đối chiếu thực tế (clip / frame) | Phạm vi ảnh hưởng |
|---|---|---|---|
| `CR-teamA-01` | **Phân biệt che một phần và che hoàn toàn:** Che 20–80% nhưng định vị được `≥ 2` điểm → giữ ID và bật `occluded=1`. Che hoàn toàn `> 80%` giữ tối đa **5 frame liên tiếp**; từ frame thứ 6 đặt `outside=1`. Tắt `occluded` ngay khi lộ rõ. | `c02` f00–f16 (`lane F1 = 0.062`; bó vỉa phải bị xe đỗ che f00–f03 chốt dừng tại mép che + `occluded=1` — `R2-Q2`); `c08` đèn đỏ phụ bị che đáy bởi mũ bảo hiểm (`R2-Q4`) | `lane`, `road_curb`, `traffic_light` |
| `CR-teamA-02` | **Phân biệt rõ `road_curb` vs. `lane` và rà đủ 5 lớp trước khi hoàn tất:** Không gán nhầm bó vỉa (`road_curb`) thành vạch sơn (`lane`), và không gán nhầm biển phụ chữ (`6:00–22:00`) thành `traffic_light`. Kiểm tra đủ 5 lớp tại frame đầu, giữa, cuối. | `c08` Task `#10` (`TR25`, `TR26` vẽ trên bó vỉa nhưng gán nhầm `lane` → đã sửa sang `road_curb/raised`); `c07` Task `#8` (`TR43` biển `6:00–22:00` gán nhầm `traffic_light` → đã sửa sang `traffic_sign/supplementary`) | Toàn bộ 10 clip |
| `CR-teamA-03` | **Chuẩn đường vẽ `road_curb`, phạm vi lòng đường chính & ngưỡng `traffic_sign`:** (1) `road_curb` bám **chân bó vỉa** tiếp giáp mặt đường (`≤ 5 px`); (2) loại bỏ biển/vạch lối vào nội khu ngoài lòng đường chính (`R2-Q1` trên `c02`); (3) `traffic_sign` chỉ gán biển QCVN 41 nhận diện được nhóm (ưu tiên `≥ 16×16 px`), loại biển phụ quá nhỏ mờ không đọc được chữ (`10.5 × 4.4 px` ở `c08` — `R2-Q3`). | `c02` (độ lệch giảm `7.28 → 5.36 px`, bó vỉa trái `1.80 px`); `c03` Job `#16` (`7/27` biển giả); `c08` giữ `P.130` (`prohibitory`) + biển làn (`guide`), loại biển phụ `10.5 × 4.4 px` | `road_curb` và `traffic_sign` |
| `CR-teamA-04` | **Bắt buộc điền đầy đủ 100% bộ thuộc tính chuẩn hóa trước khi export:** Mọi track của cả 5 lớp phải có giá trị thuộc tính hợp lệ theo bảng mục 1; đèn giao thông cập nhật màu theo từng frame đổi pha/chớp (`off ↔ yellow` ở `c04`, `red → green` ở `c09`). | Đã chuẩn hóa schema & gắn đủ thuộc tính cho **84/84 track** (100%, `0` trống) trên 10 task chính CVAT và toàn bộ 6 XML overlap Round 2 (`κ = 1.000`, flicker `0`) | Toàn bộ 10 clip |

## 3. Quy tắc giữ nguyên từ v0 & lưu ý `c05`

- Mỗi đối tượng giữ một `track_id` duy nhất (`QCV-21`), không gộp hai vật vào một ID.
- Chỉ thay đổi thuộc tính đúng tại frame trạng thái thực tế thay đổi (`QCV-22`); các nhịp chớp đèn vàng (`c04`) và chuyển pha đỏ → xanh (`c09`) được xác nhận đúng thực tế video.
- Kiểm tra dịch chuyển keyframe (`QCV-23`): ở các đoạn xe quay đầu hoặc rẽ cua được ghi ở 1 FPS, vị trí vạch có thể dịch chuyển theo góc camera. Người rà soát đã xác nhận `TR52` và `TR172` trên `c05` là vạch trắng đứt thật, không phải lỗi nhảy điểm.
- Giữ nguyên vùng không gán (HUD/GPS, nắp capo, watermark, bảng hiệu cửa hàng, xe và người) và danh mục QC tại [`templates/qc_guidelines.md`](../templates/qc_guidelines.md).
