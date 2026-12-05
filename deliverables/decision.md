# Quyết định QA Round 2 — Release chất lượng nhãn

**Ngày rà soát:** 2026-12-05 · **Nhóm:** teamA · **Dữ liệu:** 10 clip, 200 frame
**Phạm vi quyết định:** Mẫu chất lượng nhãn QC2 và IAA Round 2. Kết luận **Release** dưới đây chỉ áp dụng cho chất lượng nhãn; không xác nhận quyền sử dụng nguồn hoặc việc hoàn tất các bước bàn giao ngoài Git.

## Kết quả QC2 và IAA

- **QC2:** Kiểm tra 60 nhãn trên 8 clip riêng: 58 đạt, 2 lỗi nhẹ `QCV-23`, không có lỗi chính hay lỗi nặng. Tỷ lệ lỗi chính là 0%.
- **c02:** Micro F1 tăng từ 0.679 lên 0.947; độ lệch polyline giảm từ 7.28 px xuống 5.36 px; Cohen's κ ở Round 2 là 1.000; ID switch và flicker đều bằng 0. So với team-gold, A đạt 1.000 và B đạt 0.965.
- **c08:** Micro F1 tăng từ 0.200 lên 1.000; độ lệch polyline Round 2 là 0.63 px; Cohen's κ là 1.000; ID switch và flicker đều bằng 0. Cả A và B đạt 1.000 so với team-gold.
- Reviewer `nguyenanhtien` đã chốt 4 ca `R2-Q1`…`R2-Q4`, hai track `TR52`/`TR172` trên `c05` và 3 track sai lớp trên CVAT.

## Giới hạn và việc còn lại

`python3 -m lab.finalize_round2` trả về **Release** theo số liệu QC2 và các cờ được truyền vào lệnh. Các giá trị QCD-25/26/27 bằng 0 trong `summary.json` là dữ liệu đầu vào của lần chạy; công cụ không kiểm tra quyền nguồn, không mở Drive và không xem thủ công các ảnh nằm ngoài Git.

- **QCD-25 — quyền nguồn:** `sources.csv` có URL và ghi nhận đã gửi bình luận xin phép cho 10 clip, nhưng không có giấy phép hoặc phản hồi chấp thuận trong repository. Cần kiểm tra minh chứng trên Drive nhóm; việc gửi bình luận, thích hoặc theo dõi kênh không tự chứng minh quyền sử dụng.
- **QCD-26/27 — ảnh ngoài Git:** Repository không chứa video gốc hay bộ 200 ảnh. Cần xác nhận trên Drive rằng có đủ `frames/`, `contact_sheet.jpg`, `contact_sheets/`, ảnh đã che dữ liệu cá nhân và ảnh minh chứng nguồn. Việc repository không có dữ liệu cá nhân không thay thế bước kiểm tra ảnh trên Drive.
- **Exit Ticket/Retro:** Các thành viên cần hoàn thành biểu mẫu cuối buổi.
- **GitHub:** Commit Release [`894e96f`](https://github.com/tiennguyeniotd22-ops/Lab-K5-K5-L23-Day20-SVM-Student/commit/894e96fd788a82b7d10c2af5acf0daf1016065a3) đã có trên nhánh `main`.
- **QC2 còn ghi nhận:** Hai gợi ý nhẹ `QCV-23` ở `c06`/`c10` không làm thay đổi kết luận QC nhãn. Có thể nhờ thành viên khác kiểm tra chéo 7 mẫu `c10`, vì người rà soát hiện tại đã gán clip này ở Round 1.

## Tóm tắt trạng thái

| Hạng mục | Kết quả | Trạng thái |
|---|---|---|
| QC2 — 60 nhãn | 58 đạt, 2 lỗi nhẹ, 0 lỗi chính, 0 lỗi nặng | **Release chất lượng nhãn** |
| IAA Round 2 | `c02`: F1 0.947; `c08`: F1 1.000 | **Đạt** |
| QCD-25 — quyền nguồn | Có ghi nhận gửi yêu cầu; chưa có bằng chứng chấp thuận trong repository | **Chờ xác nhận trên Drive** |
| QCD-26/27 — ảnh Drive | Bộ ảnh không nằm trong Git | **Chờ kiểm tra Drive** |
| Exit Ticket/Retro | Chưa được ghi nhận trong repository | **Chờ hoàn thành** |
| GitHub `main` | Commit `894e96f` đã được đẩy | **Hoàn tất** |

## Ngoại lệ coach và phân công Round 2

- Nhóm được xác nhận có thể cắt nhiều clip từ cùng một video nguồn và được miễn bước duyệt coach riêng cho Guideline v1. Ngoại lệ này không thay thế giấy phép hoặc chấp thuận của chủ nguồn.
- Toàn bộ 10 task chính (`01_teamA_c01` → `10_teamA_c10`) được giao cho `nguyenanhtien` rà soát và chỉnh sửa; 4 task overlap/pre-label được thu hồi về `admin`, giữ nguyên 158/158 track.
