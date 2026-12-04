# Báo cáo pre-label — teamA

**Trạng thái pre-label lịch sử:** model chạy trên 200 frame duy nhất và tạo 2.126 shape nháp; các bản sao overlap từng đưa tổng số lên 2.474 shape trên 12 task. Các số trong bảng dưới đây là trạng thái trước khi dọn annotation ngày 2026-12-04, không phải số live hiện tại. API hiện có track ở Task 2 (12), 10 (3), 11 (5), 12 (4) và 14 (2); task khác trống. Tất cả task vẫn ở mode `annotation`. Attribute pilot hiện chỉ có trên Task 12/14.

## Mô hình và bộ lọc

- Model phân đoạn chính: [`facebook/mask2former-swin-large-mapillary-vistas-semantic`](https://huggingface.co/facebook/mask2former-swin-large-mapillary-vistas-semantic), huấn luyện trên Mapillary Vistas.
- Revision: `4772b6bf101d91f2534c106dc524d906aeb3c68a`.
- SHA-256 checkpoint Mask2Former: `72721afb6894c0b1239b9259c428996d9ca0aecbebc4efb4a2deaae0403e2ea7`.
- YOLOP bổ trợ: repository HUST-VL, commit `8d8f68df318c71f01d6f813c024df646c7d1978f`; checkpoint SHA-256 `620e7495328cfc8e04807c14cbb8f8df9916953359d190cbf494b2d049f03b0c`.
- Thiết bị: NVIDIA L4 / CUDA; môi trường tách riêng tại `/opt/teamA-prelabel/venv`.
- YOLOP chỉ dùng head lane-line segmentation. Không dùng head phát hiện xe hay vùng drivable.
- Bộ lọc giữ polyline `lane` do Mask2Former đề xuất nếu ít nhất 25% điểm raster hóa cách mask lane YOLOP không quá 6 px. Không thêm shape chỉ có từ YOLOP; bốn lớp còn lại giữ nguyên từ Mask2Former.
- Không tạo thuộc tính hoặc enum Road v2.0 từ dự đoán model.

Mask2Former ban đầu tạo 2.406 shape: 1.066 lane, 681 road_curb, 22 crosswalk, 185 traffic_light và 452 traffic_sign. Sau bộ lọc, còn 786 lane; tổng cộng 2.126 shape.

## Ánh xạ lớp và hình học

| Nhãn CVAT | Class ID Mapillary | Hình học đề xuất |
|---|---:|---|
| `lane` | 24 | Skeleton mask → polyline; sau đó lọc bằng mask YOLOP |
| `road_curb` | 2 | Skeleton mask → polyline |
| `crosswalk` | 8, 23 | Component mask → polygon |
| `traffic_light` | 48 | Bounding box mask → bbox (rectangle) |
| `traffic_sign` | 49, 50 | Bounding box mask → bbox (rectangle) |

## Shape trong CVAT theo task — trước lần dọn 2026-12-04

| STT | Job/Task ID | Tên Task | Frame | lane | road_curb | crosswalk | traffic_light | traffic_sign | Tổng |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 01 | 1 | `01_teamA_c01_vutuyettrinh` | 20 | 108 | 60 | 2 | 0 | 73 | 243 |
| 02a | 2 | `02_teamA_c02_vutuyettrinh` | 20 | 46 | 130 | 0 | 2 | 34 | 212 |
| 02b | 13 | `02b_teamA_c02_luonghoangbaotran_overlap` | 20 | 46 | 130 | 0 | 2 | 34 | 212 |
| 03 | 4 | `03_teamA_c03_vutuyettrinh` | 20 | 24 | 87 | 11 | 5 | 35 | 162 |
| 04 | 5 | `04_teamA_c04_vutuyettrinh` | 20 | 99 | 70 | 9 | 77 | 160 | 415 |
| 05 | 6 | `05_teamA_c05_letrungsang` | 20 | 0 | 57 | 0 | 0 | 11 | 68 |
| 06 | 7 | `06_teamA_c06_letrungsang` | 20 | 133 | 77 | 0 | 2 | 4 | 216 |
| 07 | 8 | `07_teamA_c07_letrungsang` | 20 | 110 | 68 | 0 | 7 | 35 | 220 |
| 08a | 10 | `08_teamA_c08_letrungsang` | 20 | 0 | 48 | 0 | 46 | 42 | 136 |
| 08b | 14 | `08b_teamA_c08_nguyenanhtien_overlap` | 20 | 0 | 48 | 0 | 46 | 42 | 136 |
| 09 | 11 | `09_teamA_c09_luonghoangbaotran` | 20 | 78 | 57 | 0 | 42 | 56 | 233 |
| 10 | 12 | `10_teamA_c10_nguyenanhtien` | 20 | 188 | 27 | 0 | 4 | 2 | 221 |
| **Tổng CVAT (12 task)** |  |  | **240** | **832** | **859** | **22** | **233** | **528** | **2.474** |

Model chỉ chạy một lần trên 10 clip/200 frame. Task 13 và 14 từng là backup-copy của Task 2 và 10. Sau lần dọn, track được tạo lại ở một số task: Task 2/13 hiện có 12/0; Task 10/14 có 3/2. Vì baseline c02 không đồng nhất, không tính IAA c02 cho tới khi được coach thống nhất. Các số liệu live đều là track record trong API, dù mode task hiện báo `annotation`.

Ở trạng thái trước cleanup, XML được import ở định dạng `CVAT for images 1.1` vào các task clip gốc; hai task bản sao được tạo từ backup. Bảng trên lưu lại số liệu lịch sử đó. Trạng thái live sau cleanup được ghi ở đầu báo cáo.

## Điểm cần reviewer chú ý

- c05 có 0 lane sau lọc và 11 traffic_sign. Kiểm tra 11 box này; xóa bảng hiệu cửa hàng, chữ/logo chèn và watermark. Nếu có vạch nhìn thấy mà model bỏ sót, annotator vẽ thủ công theo Guideline v0.
- c08 có 0 lane gợi ý vì Mask2Former không tạo lane ở clip này; YOLOP-only shape không được thêm. Kiểm frame gốc và tự thêm lane nếu thấy rõ.
- c04 có 160 traffic_sign và 77 traffic_light; rà kỹ biển chỉ dẫn, bảng treo và các vùng model gom nhầm.
- c01 là ban đêm. Rà đứt đoạn/nhầm lane với mép đường; không nối qua vùng bị che.
- Các shape khác của curb, crosswalk, đèn và biển cũng phải đối chiếu từng frame. Ghi `accept`, `edit`, `delete` cho shape pre-label và ghi `missed` riêng cho đối tượng bị bỏ sót.

Đã xem preview grid của đủ 10 clip duy nhất ở mức rà soát tổng quan; việc này không thay thế rà từng shape/frame. Chưa tính tỷ lệ accept/edit/delete/missed hoặc IAA. Sau khi người gán sửa và export lại CVAT, so với XML ban đầu bằng `lab.prelabel_acceptance`; tính IAA trên đúng hai cặp overlap sau khi đủ export.

## File và giới hạn

- XML, preview grid và log inference ở server: `/home/django/data/prelabel_runs/teamA/ensemble_v2/NN_cXX/` (ví dụ `05_c05/annotations.xml`).
- Script có trong repo: `lab/prelabel_mapillary.py`, `lab/prelabel_yolop.py`, `lab/prelabel_ensemble.py`; thư viện pre-label đã pin ở `lab/prelabel-requirements.txt`.
- Checkpoint Mapillary không có `Swin layernorm.weight/bias`; đã xác nhận weight dùng identity `1.0`, bias `0.0`. Buffer `relative_position_index` được bỏ qua. Đây không phải trọng số ngẫu nhiên, nhưng mọi shape vẫn cần con người duyệt.
- Road v2.0 đầy đủ và enum chính thức chưa được đưa vào repository/CVAT. Phạm vi thuộc tính của guideline hiện gồm `lane.style`, `lane.color`, `traffic_light.color` và `traffic_sign.group`, nhưng output pre-label lịch sử không có thuộc tính; không tự suy diễn giá trị.
- c05 đã được requester xác nhận có phép chủ kênh; quyền/giấy phép c01–c04 và c06–c10 vẫn cần xác minh trước khi chia sẻ hoặc nộp.
- Job 3 và 9 cũ đã bị xóa; hai bản sao là Job/Task 13 (c02) và 14 (c08). Task 2/13 có 12/0 track; Task 10/14 có 3/2. Cần thống nhất baseline c02 và chuyển các task sang Track/Interpolation mode trước IAA.
