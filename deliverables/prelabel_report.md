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

## 4. Bảng đánh giá giữ / sửa / xoá / bỏ sót (kết quả thực tế Job #16)

- **Clip kiểm thử:** `c03` — giao lộ có đèn (Task `#19` / Job `#16`, chế độ `interpolation`, 20 frame)
- **File so sánh:** [`teamA_c03_prelabel_tracks.xml`](cvat_export/teamA_c03_prelabel_tracks.xml) vs. [`teamA_c03_prelabel_reviewed.xml`](cvat_export/teamA_c03_prelabel_reviewed.xml)
- **Báo cáo chi tiết từng track:** [`deliverables/prelabel_acceptance_c03.md`](prelabel_acceptance_c03.md)

| Hành động | Số track | Tỷ lệ trên 69 track pre-label | Ghi chú |
|---|---:|---:|---|
| Giữ (`accept`) | **32** | **46.4%** | Hình học và lớp đạt, giữ nguyên không cần sửa |
| Sửa (`edit`) | **19** | **27.5%** | Phải chỉnh hình vẽ, phạm vi frame hoặc bổ sung thuộc tính |
| Xoá (`delete`) | **18** | **26.1%** | Nhận nhầm bảng hiệu, vạch giả, polygon thừa hoặc đèn nhầm |
| Bỏ sót (`missed`) | **10** | *(báo riêng)* | Model bỏ sót hoàn toàn, người review vẽ thêm mới |

- **Tổng số track sau review:** `61` track (`32` giữ + `19` sửa + `10` thêm mới).
- **Số ID switch giữa pre-label và bản đã sửa:** **0** *(F1 khung hình giữa pre-label và bản đã sửa đạt `0.903`, nhưng chỉ tính trên các hình học khớp, không phản ánh 18 track phải xoá và 10 track bị bỏ sót)*.

### Phân bố theo từng lớp trên `c03`

| Lớp | Giữ (`accept`) | Sửa (`edit`) | Xoá (`delete`) | Bỏ sót (`missed`) |
|---|---:|---:|---:|---:|
| `road_curb` | 13 | 5 | 1 | 1 |
| `traffic_sign` | 11 | 10 | 6 | 5 |
| `lane` | 2 | 3 | 5 | 2 |
| `crosswalk` | 4 | 0 | 4 | 1 |
| `traffic_light` | 2 | 1 | 2 | 1 |
| **Tổng** | **32** | **19** | **18** | **10** |

## 5. Điểm yếu quan sát được trên cảnh Việt Nam (3 ca bỏ sót / nhận nhầm tiêu biểu)

1. **Bỏ sót và nhận nhầm nhiều ở `traffic_sign` (`c03`, `c04`, `c05`):** Trên `c03`, model bỏ sót **5** track biển báo (nhiều nhất trong 5 lớp), đồng thời phải sửa **10** và xoá **6/27** track do nhầm bảng hiệu cửa hàng, chữ chèn hoặc gom cụm biển nhỏ; tình trạng tương tự lặp lại ở `c04` (`160` shape) và `c05` (`11` shape trong hẻm).
2. **Đứt đoạn và nhận nhầm cao ở `lane` khi có xe máy che (`c03`, `c08`):** Trên `c03`, có tới **5/10** track `lane` phải xoá, **3/10** phải sửa và **2** track bị bỏ sót do vạch bị xe máy che cắt khúc; ở `c08` (giao lộ đông xe máy), Mask2Former bỏ sót hoàn toàn (`0` shape `lane`).
3. **Nhận nhầm `crosswalk` và `traffic_light` ở giao lộ phức tạp (`c03`, `c01`):** Trên `c03`, phải xoá **4/8** track `crosswalk` và **2/5** track `traffic_light` (đồng thời bổ sung `1` `crosswalk` và `1` `traffic_light` bị sót); ban đêm (`c01`) ánh sáng chói càng làm đường vạch và bó vỉa dễ đứt khúc.

## 6. Kết luận chọn pre-label cho Round 1

Nhóm chốt dùng **Mask2Former + bộ lọc lane YOLOP + liên kết track (`lab.shapes_to_tracks`)** làm gợi ý ban đầu cho các đối tượng tĩnh dễ tách như `road_curb` (tỷ lệ giữ `13/19 = 68.4%`), vì tổng tỷ lệ giữ đạt `46.4%` giúp giảm công vẽ lại từ đầu. Tuy nhiên do tỷ lệ sửa + xoá lên tới `53.6%` (`37/69` track) và bỏ sót `10` track (`traffic_sign` 5, `lane` 2), mọi track pre-label bắt buộc phải được người gán kiểm tra, xoá nhận nhầm, vẽ bổ sung bằng keyframe + nội suy và điền tay toàn bộ thuộc tính Road v2.0.
