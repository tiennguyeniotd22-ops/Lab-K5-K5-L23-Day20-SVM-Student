# Danh sách kiểm chứng & xác nhận của con người — Round 2 (teamA)

Tài liệu này ghi nhận minh bạch **phần AI hỗ trợ** và **phần con người (`nguyenanhtien`) đã trực tiếp xem ảnh cận cảnh & xác nhận chốt** cho Round 2 và QC 2.

## 1. Phân tách trách nhiệm & trạng thái xác nhận

| Hạng mục | Trạng thái | Chi tiết xác nhận |
|---|---|---|
| Dữ liệu 10 clip (200 frame), ngoại lệ nhiều clip cùng nguồn, miễn duyệt coach riêng cho Guideline v1 | **Con người đã xác nhận** | Giữ nguyên toàn bộ dữ liệu gốc & 16 XML Round 1 (`deliverables/cvat_export/`). |
| Phân công đổi vai & sắp xếp lại CVAT | **Con người đã yêu cầu & xác nhận** | Thu hồi toàn bộ task của `vutuyettrinh`, `letrungsang`, `luonghoangbaotran`; sắp xếp và giao **10 task chính (`01_teamA_c01` → `10_teamA_c10`)** cho **`nguyenanhtien`** review/chỉnh sửa; 4 task phụ thu hồi về `admin` (bảo toàn 158/158 track). |
| Review Task 2 pre-label trên `c03` (Job `#16`) | **Con người đã xác nhận** | Reviewer sửa trực tiếp trên CVAT (`69 → 60` track: giữ `31`, sửa `19`, xoá `19`, bỏ sót `10`, ID switch `0`). |
| Chuẩn hóa 7 thuộc tính tiếng Anh & gắn cho 84/84 track (10 task chính) | **AI hỗ trợ kiểm từng crop + Con người xác nhận** | Đổi schema trên 14/14 task (0 mất track); kiểm trực quan từng crop & 140 keyframe đèn giao thông (`0` thuộc tính trống); export mới 8 clip riêng tại `deliverables/round2_exports/solo/`. |
| Kiểm tra 2 track `lane` trên `c05` (`TR52`, `TR172`) & 3 track gán nhầm class (`c07 TR43`, `c08 TR25/26`) | **Reviewer (`nguyenanhtien`) đã duyệt trực tiếp trên ảnh** | Chốt giữ `TR52`, `TR172` (vạch trắng đứt thật, dịch chuyển do rẽ cua ở 1 FPS); đã sửa `T#8 TR43` → `traffic_sign (supplementary)` và `T#10 TR25/26` → `road_curb (raised)`. |
| Xử lý 4 ca `R2-Q1`…`R2-Q4` & chốt `team-gold` (`c02`, `c08`) | **Reviewer (`nguyenanhtien`) đã duyệt trực tiếp trên ảnh** | Toàn bộ 4 ca mơ hồ đã được giải quyết (`--ambiguous-cases 0`); chốt `c02_gold.xml` & `c08_gold.xml` theo bộ thuộc tính mới. |
| Phiếu kiểm tra 60 nhãn QC2 (`deliverables/qc2_sheet.csv`) | **Hoàn thiện (`58 PASS`, `2 minor`, `0 major`, `0 critical`)** | Chạy trên 8 XML clip riêng mới xuất đã đủ 100% thuộc tính; riêng `c10` (do `nguyenanhtien` gán R1) ghi rõ khuyến nghị 1 thành viên khác kiểm chéo thêm nếu cần. |

## 2. Kết quả duyệt 4 ca `R2-Q1`…`R2-Q4`, `c05` và 3 track sai class (`--ambiguous-cases 0`)

| Mã ca | Clip / Đối tượng | Quyết định đã duyệt bởi `nguyenanhtien` (2026-12-04) | Trạng thái |
|---|---|---|---|
| `c05-L` | `c05` (`T#6`): `TR52` & `TR172` (`lane`) | **Duyệt giữ nguyên** (`single / white / dashed`); xác nhận dịch chuyển lớn giữa các frame là do xe quay đầu/rẽ cua ở 1 FPS, không phải lỗi nhảy loạn. | **Đã chốt** |
| `R2-Q1` | `c02` f00–f09: biển/vạch lối vào sảnh Vincom bên phải | **Duyệt không thêm** vì thuộc lối vào nội khu ngoài lòng đường chính. | **Đã chốt** |
| `R2-Q2` | `c02` f00–f03: đầu xa bó vỉa phải (`road_curb`) bị xe đỗ che | **Duyệt chốt theo `team-gold`**: dừng tại mép xe đỗ che và bật `occluded=1`. | **Đã chốt** |
| `R2-Q3` | `c08` f00–f19: cụm 3 biển xa (`T1` `11×11`, `T2` `10×4`, `T3` `18×10 px`) | **Duyệt giữ `T1` (`prohibitory`) + `T3` (`guide`)**, **loại biển phụ mờ `T2` (`10×4 px`)** theo `CR-teamA-03`. | **Đã chốt** |
| `R2-Q4` | `c08` f00–f19: đèn đỏ phụ `TL#6` che đáy bởi mũ bảo hiểm | **Duyệt giữ cả 2 đèn (`color=red`)**, bật `occluded=1` cho `TL#6` trong `team-gold`. | **Đã chốt** |
| `FIX-3` | `T#8` (`c07`) `TR43`; `T#10` (`c08`) `TR25`, `TR26` | **Duyệt sửa trực tiếp trên CVAT**: `TR43` → `traffic_sign (supplementary)`; `TR25`, `TR26` → `road_curb (raised)` (giữ 100% tọa độ). | **Đã thực thi & xác minh** |

## 3. Việc ngoài Git còn cần nhóm tự hoàn tất trước khi nộp link cuối

1. **Google Drive nhóm:** Kiểm tra đủ `frames/` (200 JPG), `contact_sheet.jpg`, `contact_sheets/`, và ảnh chụp bình luận xin phép chủ kênh (`QCD-25`) — không đẩy ảnh chứa biển số/mặt người lên GitHub công khai.
2. **Exit Ticket & Retro:** Các thành viên hoàn thành form cuối buổi trên hệ thống khóa học.
3. **Push lên GitHub:** Đẩy commit cuối cùng từ repo local lên `origin/main` (hoặc dùng file bundle).
