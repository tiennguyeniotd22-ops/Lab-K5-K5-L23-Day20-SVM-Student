# Báo cáo đánh giá pre-label — teamA

**Nhóm:** teamA · **Ngày cập nhật:** 2026-12-04  
Báo cáo này tóm tắt cấu hình mô hình, kết quả chạy thử lịch sử trên 10 clip và lần kiểm thử pre-label có track trong Task 2 trên clip riêng `c03` (giao lộ có đèn). Kết quả cho biết số track được giữ, sửa, xóa hoặc bị bỏ sót.

## 1. Mô hình và bộ lọc sử dụng

| Thành phần | Thông số chi tiết |
|---|---|
| Mô hình phân đoạn chính | [`facebook/mask2former-swin-large-mapillary-vistas-semantic`](https://huggingface.co/facebook/mask2former-swin-large-mapillary-vistas-semantic) · Revision `4772b6bf101d91f2534c106dc524d906aeb3c68a` · SHA-256 `72721afb6894c0b1239b9259c428996d9ca0aecbebc4efb4a2deaae0403e2ea7` |
| Mô hình lọc vạch làn bổ trợ | HUST-VL YOLOP (chỉ dùng head lane-line segmentation; không dùng detection xe hoặc vùng drivable) · Commit `8d8f68df318c71f01d6f813c024df646c7d1978f` · SHA-256 `620e7495328cfc8e04807c14cbb8f8df9916953359d190cbf494b2d049f03b0c` |
| Quy tắc kết hợp (ensemble) | Chỉ giữ polyline `lane` của Mask2Former nếu ≥ 25% điểm raster hóa nằm trong phạm vi `6 px` so với mask lane của YOLOP; không thêm shape chỉ có ở YOLOP; 4 lớp còn lại giữ nguyên từ Mask2Former. |
| Môi trường chạy | NVIDIA L4 / CUDA · virtualenv tách riêng tại `/opt/teamA-prelabel/venv` |
| Thuộc tính | Model không tự suy diễn thuộc tính Road v2.0 (`style`, `color`, `group`); toàn bộ thuộc tính do người gán nhập trong CVAT. |

### Ánh xạ lớp sang bộ 5 nhãn của teamA

| Nhãn CVAT | Class ID Mapillary Vistas | Hình học tạo ra |
|---|---:|---|
| `lane` | 24 | Skeleton mask → polyline (lọc qua mask YOLOP) |
| `road_curb` | 2 | Skeleton mask → polyline |
| `crosswalk` | 8, 23 | Connected component → polygon |
| `traffic_light` | 48 | Bounding box mask → rectangle |
| `traffic_sign` | 49, 50 | Bounding box mask → rectangle |

## 2. Kết quả chạy thử lịch sử trên 10 clip (200 frame)

Trước đợt dọn dữ liệu ngày 2026-12-04, Mask2Former đề xuất `2.406` shape (gồm `1.066` `lane`); sau khi lọc qua YOLOP còn `786` `lane`, tổng cộng **`2.126` shape trên 200 frame duy nhất** (`2.474` shape nếu tính cả 2 bản sao overlap thời điểm đó). XML và preview grid lịch sử được lưu trên server tại `/home/django/data/prelabel_runs/teamA/ensemble_v2/NN_cXX/`.

| Clip | Loại cảnh | Frame | `lane` | `road_curb` | `crosswalk` | `traffic_light` | `traffic_sign` | Tổng |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `c01` | Đường có vạch rõ (ban đêm) | 20 | 108 | 60 | 2 | 0 | 73 | 243 |
| `c02` | Đường không có vạch rõ | 20 | 46 | 130 | 0 | 2 | 34 | 212 |
| `c03` | Giao lộ có đèn | 20 | 24 | 87 | 11 | 5 | 35 | 162 |
| `c04` | Đoạn nhiều biển | 20 | 99 | 70 | 9 | 77 | 160 | 415 |
| `c05` | Hẻm nhỏ Hà Nội | 20 | 0 | 57 | 0 | 0 | 11 | 68 |
| `c06` | Đường có vạch rõ | 20 | 133 | 77 | 0 | 2 | 4 | 216 |
| `c07` | Đoạn nhiều biển | 20 | 110 | 68 | 0 | 7 | 35 | 220 |
| `c08` | Giao lộ có đèn | 20 | 0 | 48 | 0 | 46 | 42 | 136 |
| `c09` | Giao lộ có đèn | 20 | 78 | 57 | 0 | 42 | 56 | 233 |
| `c10` | Đường có vạch rõ | 20 | 188 | 27 | 0 | 4 | 2 | 221 |
| **Tổng (10 clip duy nhất)** | | **200** | **786** | **681** | **22** | **185** | **452** | **2.126** |

## 3. Task kiểm thử pre-label dạng track trên CVAT (Task 2 — đã triển khai)

Đáp ứng yêu cầu của Guideline v0 và Task 2 (`Lab_Day_20.html`), nhóm đã chạy lại toàn bộ pipeline **Mask2Former + YOLOP + liên kết track (`lab.shapes_to_tracks`)** trên GPU NVIDIA L4 cho clip riêng **`c03`** (20 frame, giao lộ có đèn), dựng tệp video 5 fps 1280×720 để tạo task ở chế độ **`interpolation` (Video/Track mode)** thực thụ và nhập toàn bộ track vào CVAT:

- **CVAT Task / Job:** Task `#19` (`task2_teamA_c03_prelabel_tracks`) · Job `#16` · Chế độ: **`interpolation`** · Số frame: **20** (`0–19`) · Người rà soát: `luonghoangbaotran`
- **Tổng số track đã nhập:** **69 track** (`0` shape rời), liên kết từ `162` shape ensemble (`lane`: 10, `road_curb`: 19, `crosswalk`: 8, `traffic_light`: 5, `traffic_sign`: 27)
- **Bản gốc trước rà soát (baseline):** [`deliverables/cvat_export/teamA_c03_prelabel_tracks.xml`](cvat_export/teamA_c03_prelabel_tracks.xml) (bản đầy đủ và preview grid được lưu trên server tại `/home/django/data/prelabel_runs/teamA/task2_c03_tracks/`)
- **Script tái lập trên server:** [`lab/run_prelabel_task2.sh`](../lab/run_prelabel_task2.sh)

Người rà soát đã mở Job `#16` trên CVAT, kiểm tra các track và xuất bản đã chỉnh sửa theo định dạng **CVAT for video 1.1**. Dùng lệnh dưới đây để tái tạo bảng số liệu giữ/sửa/xóa/bỏ sót:

```bash
python3 -m lab.prelabel_acceptance \
  deliverables/cvat_export/teamA_c03_prelabel_tracks.xml \
  reviewed_c03.xml \
  --output deliverables/prelabel_acceptance_c03.md
```

## 4. Kết quả giữ / sửa / xóa / bỏ sót trong Job #16

- **Clip kiểm thử:** `c03` — giao lộ có đèn (Task `#19` / Job `#16`, chế độ `interpolation`, 20 frame)
- **File so sánh:** [`teamA_c03_prelabel_tracks.xml`](cvat_export/teamA_c03_prelabel_tracks.xml) vs. [`teamA_c03_prelabel_reviewed.xml`](cvat_export/teamA_c03_prelabel_reviewed.xml)
- **Báo cáo chi tiết từng track:** [`deliverables/prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md)

| Hành động | Số track | Tỷ lệ trên 69 track pre-label | Ghi chú |
|---|---:|---:|---|
| Giữ (`accept`) | **31** | **44.9%** | Hình học và lớp đạt, giữ nguyên không cần sửa |
| Sửa (`edit`) | **19** | **27.5%** | Phải chỉnh hình vẽ, phạm vi frame hoặc bổ sung thuộc tính |
| Xóa (`delete`) | **19** | **27.5%** | Nhận nhầm bảng hiệu, vạch giả, polygon thừa hoặc đèn nhầm |
| Bỏ sót (`missed`) | **10** | *(báo riêng)* | Model bỏ sót hoàn toàn; người rà soát đã vẽ bổ sung |

- **Tổng số track sau rà soát:** `60` track (`31` giữ + `19` sửa + `10` thêm mới).
- **Số ID switch giữa pre-label và bản đã sửa:** **0** *(không có lỗi đổi ID trên các cặp track khớp; 19 track pre-label bị xóa và 10 track mới được vẽ thêm)*.

### Phân bố theo từng lớp trên `c03`

| Lớp | Giữ (`accept`) | Sửa (`edit`) | Xóa (`delete`) | Bỏ sót (`missed`) |
|---|---:|---:|---:|---:|
| `road_curb` | 13 | 5 | 1 | 1 |
| `traffic_sign` | 10 | 10 | 7 | 5 |
| `lane` | 2 | 3 | 5 | 2 |
| `crosswalk` | 4 | 0 | 4 | 1 |
| `traffic_light` | 2 | 1 | 2 | 1 |
| **Tổng** | **31** | **19** | **19** | **10** |

## 5. Điểm yếu quan sát được trên cảnh Việt Nam (3 ca bỏ sót / nhận nhầm tiêu biểu)

1. **Bỏ sót và nhận nhầm nhiều ở `traffic_sign` (`c03`, `c04`, `c05`):** Trên `c03`, model bỏ sót 5 track biển báo (nhiều nhất trong 5 lớp), cần sửa 10 track và xóa 7/27 track vì nhầm bảng hiệu cửa hàng, chữ chèn hoặc gộp các biển nhỏ. Tình trạng tương tự xuất hiện ở `c04` (160 shape) và `c05` (11 shape trong hẻm).
2. **Vạch `lane` bị đứt đoạn hoặc nhận nhầm khi xe máy che (`c03`, `c08`):** Trên `c03`, phải xóa 5/10 track `lane`, sửa 3/10 và bổ sung 2 track bị bỏ sót do vạch bị che khuất. Ở `c08`, Mask2Former bỏ sót toàn bộ vạch `lane` (không tạo shape nào).
3. **Nhận nhầm `crosswalk` và `traffic_light` ở giao lộ phức tạp (`c03`, `c01`):** Trên `c03`, phải xóa 4/8 track `crosswalk` và 2/5 track `traffic_light`, đồng thời bổ sung một track cho mỗi lớp. Ban đêm ở `c01`, ánh sáng chói cũng khiến vạch đường và bó vỉa dễ bị đứt đoạn.

## 6. Kết luận chọn pre-label cho Round 1

Nhóm chọn **Mask2Former + bộ lọc lane YOLOP + liên kết track (`lab.shapes_to_tracks`)** để tạo gợi ý ban đầu cho các đối tượng dễ tách như `road_curb` (giữ được 13/19 track, tương đương 68.4%). Tổng tỷ lệ giữ là 44.9%, giúp giảm phần phải vẽ lại từ đầu. Tuy vậy, 55.1% track phải sửa hoặc xóa (38/69), và model bỏ sót thêm 10 track. Vì vậy, người gán cần kiểm tra toàn bộ kết quả, xóa nhãn nhận nhầm, bổ sung đối tượng bị bỏ sót bằng keyframe và nội suy, rồi điền đủ thuộc tính Road v2.0.
