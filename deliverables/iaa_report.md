# Báo cáo đồng thuận (IAA) — teamA

**Nhóm:** teamA · **Số frame mỗi clip:** 20 · **Ngưỡng ghép (IoU / polyline F1):** 0.50  
**Phương pháp:** So sánh từng cặp export CVAT for video 1.1 độc lập trên cùng clip bằng `python -m lab.iaa_video`.

## 1. Kết quả đồng thuận v0 (Task 4)

| Clip | Loại cảnh | Cặp annotator (Task ID) | F1 theo lớp | Micro F1 | Độ lệch polyline | Cohen's κ | ID switch | Flicker (file A) |
|---|---|---|---|---:|---:|---|---:|---|
| `c02` | Đường không có vạch rõ | Vũ Tuyết Trinh (#13) vs. Lê Trung Sang (#17) | `lane`: 0.062 · `road_curb`: 0.925 | **0.679** | **7.28 px** *(> 5 px)* | `lane.color`: N/A · `lane.style`: N/A *(chưa điền giá trị)* | **0** | N/A *(chưa điền thuộc tính)* |
| `c08` | Giao lộ có đèn | Lê Trung Sang (#10) vs. Vũ Tuyết Trinh (#14) | `lane`: 0.000 · `road_curb`: 0.000 · `traffic_light`: 0.667 · `traffic_sign`: 0.000 | **0.200** | N/A *(không có cặp polyline khớp)* | `traffic_light.color`: N/A *(chưa điền giá trị)* | **0** | N/A *(chưa điền thuộc tính)* |

> **Ghi chú quan trọng về số liệu:**
> - **Cohen's κ và Flicker:** Toàn bộ thuộc tính (`lane.style`, `lane.color`, `traffic_light.color`, `traffic_sign.group`) trong cả 4 file export Round 1 đều đang để trống (`""`). Công cụ đã được chuẩn hóa để báo `N/A (chưa điền giá trị)` thay vì tính κ giả bằng `1.000` trên chuỗi rỗng.
> - **ID switch:** Cả 4 file đều được xuất ở định dạng CVAT for video 1.1 chứa thẻ `<track>`, nên chỉ số `ID switch = 0` phản ánh không xảy ra đổi ánh xạ ID trên các cặp track đã khớp. Tuy nhiên trên `c02`, `lane` chỉ khớp 1/15–17 frame nên chưa đủ cơ sở khẳng định tính ổn định ID của lớp `lane`.

## 2. Ba điểm đồng thuận thấp nhất (đầu vào cho Task 5)

1. **`c08` — `lane` (F1 = 0.000):** Task 10 gán 2 track `lane` (40 shape), trong khi Task 14 không gán `lane` ở bất kỳ frame nào.
2. **`c08` — `road_curb` (F1 = 0.000):** Task 14 gán 2 track `road_curb` (40 shape), trong khi Task 10 không gán `road_curb`.
3. **`c08` — `traffic_sign` (F1 = 0.000):** Task 14 gán 3 track `traffic_sign` (60 shape), trong khi Task 10 không gán `traffic_sign`.

**Điểm bất đồng nghiêm trọng kế tiếp:**
- **`c02` — `lane` (F1 = 0.062):** Hai người chỉ khớp ở `f00` (`score = 0.733`). Ở `f01–f03` và `f09–f16`, hai đường vạch lệch từ `10.8 px` đến `170.4 px` (không đạt ngưỡng ghép `0.50`). Ngoài ra, Task 13 ngắt track tại `f04` và mở ID mới từ `f09`, còn Task 17 giữ liền 1 track với trạng thái `occluded` đến `f16`.
- **`c02` — độ lệch polyline `7.28 px` (vượt ngưỡng `≤ 5 px`):** Lớp `road_curb` đạt F1 `0.925` (khớp 37/40 shape), nhưng vẫn lệch trên `5 px` ở `f05` (`5.3 px`), `f16` (`5.5 px`) và `f18` (`6.6 px`).

## 3. Hành động đề xuất cho Task 5 & Round 2

- **Phân loại bất đồng trên `c08`:** Reviewer mở clip `c08` kiểm tra trực tiếp 3 lớp `lane`, `road_curb`, `traffic_sign` và đèn thứ hai (`track 6`, đang đánh dấu `occluded` cả 20 frame ở Task 14) để tách lỗi bỏ sót của người gán (loại A) khỏi chỗ quy tắc chưa rõ (loại B/C).
- **Bổ sung đầy đủ thuộc tính bắt buộc:** Trước khi chốt v1 và chạy Round 2, cả hai người phải điền đầy đủ `lane.style`, `lane.color`, `traffic_light.color`, `traffic_sign.group` theo Guideline để đo được Cohen's κ và flicker thực tế.
- **Thống nhất quy tắc nối track & vẽ `lane` / `road_curb` trên `c02`:** Ghi nhận ca khó `c02` (f01–f16) vào `edge_cases.csv` và gửi form đề xuất sửa guideline (ngưỡng che khuất, vị trí vẽ mép bó vỉa) để giảm độ lệch polyline xuống `≤ 5 px`.

## 4. Kết quả đồng thuận v1 (Task 6 — cập nhật sau Round 2)

*Đang chờ hoàn thành Task 5 (duyệt form, cập nhật Guideline v1) và Round 2 trên cùng 2 clip `c02`, `c08`.*

| Clip | Cặp annotator | F1 v0 → v1 | Độ lệch polyline v0 → v1 | Cohen's κ v0 → v1 | ID switch v0 → v1 | Flicker v0 → v1 |
|---|---|---:|---:|---|---:|---|
| `c02` | Vũ Tuyết Trinh vs. Lê Trung Sang | 0.679 → … | 7.28 px → … | N/A → … | 0 → … | N/A → … |
| `c08` | Lê Trung Sang vs. Vũ Tuyết Trinh | 0.200 → … | N/A → … | N/A → … | 0 → … | N/A → … |

## 5. Tệp nguồn và báo cáo chi tiết

- Export `c02`: `deliverables/cvat_export/teamA_c02_vutuyettrinh.xml`, `deliverables/cvat_export/teamA_c02_letrungsang.xml`
- Export `c08`: `deliverables/cvat_export/teamA_c08_letrungsang.xml`, `deliverables/cvat_export/teamA_c08_vutuyettrinh.xml`
- Chi tiết v0: `deliverables/iaa_c02_v0.md` (`iaa_c02_v0.json`), `deliverables/iaa_c08_v0.md` (`iaa_c08_v0.json`)
- **Bảng đồng thuận (Google Sheet lớp):** Chưa đồng bộ tự động; cần điền thủ công các số liệu mục 1 vào tab "Bảng đồng thuận" của lớp.
