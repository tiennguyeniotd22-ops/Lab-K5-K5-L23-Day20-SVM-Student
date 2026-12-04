# Báo cáo đánh giá pre-label — teamA

**Nhóm:** teamA · **Ngày cập nhật:** 2026-12-04  
Báo cáo này ghi nhận cấu hình mô hình pre-label của nhóm, số liệu chạy thử lịch sử trên 10 clip và quy trình chạy task kiểm thử Task 2 trên 1 clip riêng (đề xuất `c03` — giao lộ có đèn) để tính tỷ lệ **giữ / sửa / xoá / bỏ sót**.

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

- **CVAT Task / Job:** Task `#19` (`task2_teamA_c03_prelabel_tracks`) · Job `#16` · Chế độ: **`interpolation`** · Số frame: **20** (`0–19`) · Giao cho Reviewer: `luonghoangbaotran`
- **Tổng số track đã nhập:** **69 track** (`0` shape rời), liên kết từ `162` shape ensemble (`lane`: 10, `road_curb`: 19, `crosswalk`: 8, `traffic_light`: 5, `traffic_sign`: 27)
- **File chuẩn trước review (baseline):** [`deliverables/cvat_export/teamA_c03_prelabel_tracks.xml`](cvat_export/teamA_c03_prelabel_tracks.xml) (bản đầy đủ cùng preview grid lưu trên server tại `/home/django/data/prelabel_runs/teamA/task2_c03_tracks/`)
- **Script tái lập trên server:** [`lab/run_prelabel_task2.sh`](../lab/run_prelabel_task2.sh)

Sau khi Reviewer mở Job `#16` trên CVAT, kiểm tra và sửa tối thiểu **10 track đầu tiên** rồi export định dạng **CVAT for video 1.1** thành `reviewed_c03.xml`, chạy lệnh sau để xuất bảng số liệu giữ / sửa / xoá / bỏ sót:

```bash
python3 -m lab.prelabel_acceptance \
  deliverables/cvat_export/teamA_c03_prelabel_tracks.xml \
  reviewed_c03.xml \
  --output deliverables/prelabel_acceptance_c03.md
```

## 4. Bảng đánh giá giữ / sửa / xoá / bỏ sót (điền sau khi review Task #19)

*Clip kiểm thử: `c03` (Task `#19` / Job `#16`, chế độ `interpolation`, 69 track) · Người review: Lương Hoàng Bảo Trân · Trạng thái: sẵn sàng review trên CVAT.*

| Hành động | Số lượng | Tỷ lệ trên pre-label | Ghi chú |
|---|---:|---:|---|
| Giữ (`accept`) | … | …% | Đúng lớp, hình học đạt, không cần sửa |
| Sửa (`edit`) | … | …% | Cần chỉnh hình vẽ hoặc bổ sung thuộc tính |
| Xoá (`delete`) | … | …% | Nhận nhầm bảng hiệu, bóng đèn, vạch giả |
| Bỏ sót (`missed`) | … | *(báo riêng)* | Model không nhận diện được, người gán phải vẽ thêm |

- **Số ID switch trước khi sửa:** … *(ghi N/A nếu pre-label nhập theo từng frame rời)*

## 5. Điểm yếu quan sát được trên cảnh Việt Nam (ít nhất 3 ca bỏ sót / nhận nhầm)

1. **Bỏ sót hoàn toàn vạch làn ở giao lộ đông xe máy (`c08`):** Mask2Former trả về `0` `lane` trên toàn bộ 20 frame do mật độ xe máy che phủ mặt đường lớn.
2. **Nhận nhầm bảng hiệu cửa hàng và chữ chèn thành `traffic_sign` (`c04`, `c05`):** Trên `c05` (hẻm nhỏ), model tạo `11` box `traffic_sign` dễ lẫn bảng hiệu/watermark; trên `c04` tạo `160` `traffic_sign` và `77` `traffic_light`, nhiều box bị gom cụm hoặc nhận nhầm đèn treo.
3. **Đứt đoạn vạch và nhầm mép đường vào ban đêm (`c01`):** Ánh sáng yếu và phản quang đèn xe khiến polyline `lane` và `road_curb` bị gãy khúc, thiếu ổn định giữa các frame liên tiếp.

## 6. Kết luận chọn pre-label cho Round 1

> *(Điền 2 dòng chốt sau khi có bảng số liệu mục 4)*  
> Ví dụ: Nhóm sử dụng Mask2Former + bộ lọc lane YOLOP làm gợi ý tham khảo cho phần hình học tĩnh (`road_curb`, `crosswalk`, `traffic_light`), đồng thời vẽ track thủ công bằng keyframe + nội suy đối với `lane` bị xe máy che và tự điền toàn bộ thuộc tính theo Guideline v0.
