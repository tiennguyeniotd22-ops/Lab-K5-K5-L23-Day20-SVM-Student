# Phân công thành viên và cấu hình CVAT — teamA

**Cập nhật:** 2026-12-04 · **Nhóm:** teamA (4 thành viên)  
Tài liệu này ghi nhận phân công vai trò Round 1, danh sách task CVAT và quy chuẩn nhãn đang vận hành. Không lưu địa chỉ máy chủ, mật khẩu hoặc token CVAT trong repository công khai.

## 1. Phân công vai trò (Round 1)

| Thành viên | Tài khoản CVAT | Vai trò | Nhiệm vụ chính |
|---|---|---|---|
| Nguyễn Anh Tiến | `nguyenanhtien` | Nhóm trưởng, Guideline Owner | Theo dõi tiến độ; quản lý Guideline v0/v1, form đề xuất thay đổi và `changelog.md`; làm việc với coach khi duyệt form; điều phối gói nộp; phụ trách clip riêng `c10`. |
| Lương Hoàng Bảo Trân | `luonghoangbaotran` | Reviewer / QA | Review tối thiểu 10 track/shape pre-label (Task 2); rà soát `QCD-25…27`, quyền riêng tư, edge case và Phiếu QC 2 (Task 6); chốt `team-gold` cho 2 overlap clip; phụ trách clip riêng `c09`. |
| Vũ Tuyết Trinh | `vutuyettrinh` | Annotator kiêm Data Lead | Quản lý `sources.csv`, minh chứng xin phép nguồn, 10 clip × 20 frame và contact sheet; gán độc lập 2 overlap clip (`c02` Task 13, `c08` Task 14) và các clip riêng `c01`, `c03`, `c04`. |
| Lê Trung Sang | `letrungsang` | Annotator | Gán độc lập 2 overlap clip (`c02` Task 17, `c08` Task 10) và các clip riêng `c05`, `c06`, `c07`; ghi nhận edge case (đặc biệt loại bảng hiệu cửa hàng và chữ chèn trên `c05`). |

*Ở Round 2 (Task 6), nhóm đổi vai (Annotator ↔ Reviewer ↔ Guideline Owner) theo đúng quy trình bài lab.*

## 2. Danh sách clip và task CVAT

Bộ dữ liệu gồm **10 clip × 20 frame = 200 ảnh** (1280×720, 5 fps, 4 giây/clip), phủ đủ 4 nhóm cảnh bắt buộc:
- **Giao lộ có đèn (3):** `c03`, `c08`, `c09`
- **Đường có vạch rõ (3):** `c01` *(ban đêm)*, `c06`, `c10`
- **Hẻm / vạch mờ / không vạch (2):** `c02` *(đường dưới cầu bộ hành, không có vạch rõ)*, `c05` *(hẻm nhỏ Hà Nội)*
- **Đoạn nhiều biển báo (2):** `c04`, `c07`

### Cặp overlap Round 1 (đã xuất CVAT for video 1.1)

| Clip | Loại cảnh | Task ID | Tên task trên CVAT | Người gán | Trạng thái Round 1 |
|---|---|---:|---|---|---|
| `c02` | Đường không có vạch rõ | 13 | `02b_teamA_c02__vutuyettrinh` | Vũ Tuyết Trinh | Đã xuất `teamA_c02_vutuyettrinh.xml` (4 track) |
| `c02` | Đường không có vạch rõ | 17 | `02c_teamA_c02_letrungsang_overlap` | Lê Trung Sang | Đã xuất `teamA_c02_letrungsang.xml` (3 track) |
| `c08` | Giao lộ có đèn | 10 | `08_teamA_c08_letrungsang` | Lê Trung Sang | Đã xuất `teamA_c08_letrungsang.xml` (3 track) |
| `c08` | Giao lộ có đèn | 14 | `08b_teamA_c08__vutuyettrinh_overlap` | Vũ Tuyết Trinh | Đã xuất `teamA_c08_vutuyettrinh.xml` (7 track) |

### 8 clip riêng

| Clip | Loại cảnh | Task ID | Tên task trên CVAT | Người phụ trách |
|---|---|---:|---|---|
| `c01` | Đường có vạch rõ (ban đêm) | 1 | `01_teamA_c01_vutuyettrinh` | Vũ Tuyết Trinh |
| `c03` | Giao lộ có đèn *(đề xuất thử pre-label Task 2)* | 4 | `03_teamA_c03_vutuyettrinh` | Vũ Tuyết Trinh |
| `c04` | Đoạn nhiều biển | 5 | `04_teamA_c04_vutuyettrinh` | Vũ Tuyết Trinh |
| `c05` | Hẻm nhỏ Hà Nội | 6 | `05_teamA_c05_letrungsang` | Lê Trung Sang |
| `c06` | Đường có vạch rõ | 7 | `06_teamA_c06_letrungsang` | Lê Trung Sang |
| `c07` | Đoạn nhiều biển | 8 | `07_teamA_c07_letrungsang` | Lê Trung Sang |
| `c09` | Giao lộ có đèn | 11 | `09_teamA_c09_luonghoangbaotran` | Lương Hoàng Bảo Trân |
| `c10` | Đường có vạch rõ | 12 | `10_teamA_c10_nguyenanhtien` | Nguyễn Anh Tiến |

*Ghi chú:*
- Task `#2` (`02_teamA_c02_vutuyettrinh`) là bản làm việc cũ của `c02`; ở Round 1 hiện hành, cặp overlap chính thức của `c02` là Task `#13` và Task `#17`.
- **Task `#19`** (`task2_teamA_c03_prelabel_tracks`, Job `#16`, chế độ **`interpolation`**, giao cho `luonghoangbaotran`) là task kiểm thử **Task 2 pre-label dạng track** cho clip `c03` (20 frame, 69 track từ Mask2Former + YOLOP + `lab.shapes_to_tracks`).

## 3. Bộ nhãn và thuộc tính trên CVAT

Cả 5 lớp nhãn đều theo hệ phân loại Road v2.0 (chi tiết quy tắc xem tại [`templates/guideline_v0.md`](templates/guideline_v0.md)):

| Nhãn | Hình học | Thuộc tính |
|---|---|---|
| `lane` | Polyline | `style` (`đơn`, `đôi`) · `color` (`trắng`, `vàng`) |
| `road_curb` | Polyline | — |
| `crosswalk` | Polygon | — |
| `traffic_light` | Rectangle (bbox) | `color` (`xanh`, `vàng`, `đỏ`) |
| `traffic_sign` | Rectangle (bbox) | `group` (5 nhóm biển theo QCVN 41:2024) |

Không gán xe máy, ô tô, người đi bộ, bảng hiệu cửa hàng, chữ/logo chèn hay thông tin cá nhân. Khi xe che phần tử đường, bật thuộc tính `occluded`.

## 4. Quy tắc phối hợp

1. **Độc lập ở Round 1:** Hai annotator hoàn thành cả 2 overlap clip (`c02`, `c08`) trên task riêng và xuất định dạng **CVAT for video 1.1** trước khi trao đổi ở Task 5.
2. **Điền đủ thuộc tính:** Mọi track có trường thuộc tính bắt buộc phải được chọn giá trị hợp lệ (không để trống) để tính Cohen's κ và kiểm tra flicker.
3. **Sửa quy tắc qua form:** Mọi thay đổi từ Guideline v0 sang v1 phải ghi vào `edge_cases.csv`, gửi Google Form và chờ coach duyệt trước khi cập nhật `changelog.md`.
4. **Quyền nguồn và quyền riêng tư:** Toàn bộ 10 clip đã ghi nhận việc xin phép chủ kênh dưới phần bình luận (like và theo dõi kênh) trong [`sources.csv`](sources.csv); lưu ảnh chụp minh chứng trong thư mục Drive của nhóm và làm mờ biển số, mặt người, che toạ độ GPS trước khi đưa ảnh vào slide hoặc form chung.
