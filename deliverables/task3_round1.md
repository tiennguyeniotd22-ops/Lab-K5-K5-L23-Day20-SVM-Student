# Báo cáo kiểm kê Round 1 — Task 3 (đủ 10 clip)

**Nhóm:** teamA · **Ngày tổng hợp:** 2026-12-04 · **Định dạng export:** CVAT for video 1.1 (`<track>`)  
Toàn bộ 10 clip (2 cặp overlap + 8 clip riêng) cùng 2 bản pre-label Task `#19` và 2 bản `team-gold` baseline đã được xuất, ẩn địa chỉ máy chủ nội bộ trong thẻ `<url>` và lưu tại [`deliverables/cvat_export/`](cvat_export/).

## 1. Hai cặp overlap độc lập (`c02`, `c08`)

| Clip | Loại cảnh | Task ID | Người gán | File XML | Track / shape |
|---|---|---:|---|---|---|
| `c02` | Đường không có vạch rõ | 13 | Vũ Tuyết Trinh | `teamA_c02_vutuyettrinh.xml` | 4 track (`lane`: 2, `road_curb`: 2) · 55 shape visible |
| `c02` | Đường không có vạch rõ | 17 | Lê Trung Sang | `teamA_c02_letrungsang.xml` | 3 track (`lane`: 1, `road_curb`: 2) · 57 shape visible |
| `c08` | Giao lộ có đèn | 10 | Lê Trung Sang | `teamA_c08_letrungsang.xml` | 3 track (`lane`: 2, `traffic_light`: 1) · 60 shape visible |
| `c08` | Giao lộ có đèn | 14 | Vũ Tuyết Trinh | `teamA_c08_vutuyettrinh.xml` | 7 track (`road_curb`: 2, `traffic_light`: 2, `traffic_sign`: 3) · 140 shape visible |

## 2. Tám clip riêng (`c01`, `c03`–`c07`, `c09`, `c10`)

| Clip | Loại cảnh | Task ID | Người gán | File XML | Track | Track-frame shape | Lớp có mặt |
|---|---|---:|---|---|---:|---:|---|
| `c01` | Đường có vạch rõ (ban đêm) | 1 | Vũ Tuyết Trinh | `teamA_c01_vutuyettrinh.xml` | 7 | 120 | `lane` (4), `traffic_sign` (3) |
| `c03` | Giao lộ có đèn | 4 | Vũ Tuyết Trinh | `teamA_c03_vutuyettrinh.xml` | 13 | 134 | `road_curb` (4), `crosswalk` (2), `traffic_sign` (6), `lane` (1) |
| `c04` | Đoạn nhiều biển | 5 | Vũ Tuyết Trinh | `teamA_c04_vutuyettrinh.xml` | 21 | 320 | `lane` (6), `traffic_sign` (8), `traffic_light` (7) |
| `c05` | Hẻm nhỏ Hà Nội | 6 | Lê Trung Sang | `teamA_c05_letrungsang.xml` | 3 | 51 | `lane` (2), `road_curb` (1) |
| `c06` | Đường có vạch rõ | 7 | Lê Trung Sang | `teamA_c06_letrungsang.xml` | 5 | 100 | `lane` (3), `road_curb` (2) |
| `c07` | Đoạn nhiều biển | 8 | Lê Trung Sang | `teamA_c07_letrungsang.xml` | 11 | 133 | `traffic_sign` (7), `road_curb` (2), `lane` (1), `traffic_light` (1) |
| `c09` | Giao lộ có đèn | 11 | Lương Hoàng Bảo Trân | `teamA_c09_luonghoangbaotran.xml` | 5 | 93 | `traffic_light` (3), `lane` (1), `traffic_sign` (1) |
| `c10` | Đường có vạch rõ | 12 | Nguyễn Anh Tiến | `teamA_c10_nguyenanhtien.xml` | 4 | 80 | `lane` (2), `road_curb` (2) |
| **Tổng (8 clip riêng)** | | | | | **69** | **1.031** | |

## 3. Phát hiện nổi bật đưa sang Task 5 & Task 6

1. **Thiếu thuộc tính bắt buộc (`QCV-22`):** Ở Round 1, `56/69` track có thuộc tính trong 8 clip riêng và toàn bộ track ở 2 cặp overlap chưa có giá trị thuộc tính. Đây là nguyên nhân chính của trạng thái **Rework ở lần kiểm QC2 ban đầu** (`49/60 = 81.7%` lỗi chính). Sau khi cập nhật thuộc tính và hoàn tất Round 2, mẫu QC2 cuối đạt **Release**; xem [`decision.md`](decision.md).
2. **Lệch phạm vi lớp ở `c08` và nối track `lane` ở `c02`:** Đã được ghi nhận thành `EC-01`…`EC-04` trong [`edge_cases.csv`](edge_cases.csv) và 4 đề xuất `CR-teamA-01`…`CR-teamA-04` trong [`guideline_change_requests.csv`](guideline_change_requests.csv).
3. **Không có lỗi đứt/gộp ID (`QCV-21 = 0`) hay tái xuất hiện sau `outside` (`QCV-24 re-entry = 0`)** trên toàn bộ 8 clip riêng khi kiểm tra bằng `lab.check_tracks`.
