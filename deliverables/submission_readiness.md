# Sẵn sàng nộp — QC nhãn đã Release, còn bước bàn giao

**Cập nhật:** 2026-12-05 · **Nhóm:** teamA
**Phạm vi:** Kết quả Round 2 và các bước cần hoàn thành trước khi gửi gói nộp.

## Đã hoàn thành trong CVAT và Git

- **Dữ liệu:** 10 clip, 200 frame, đủ 4 nhóm cảnh. Ngoại lệ cắt nhiều clip từ cùng một video nguồn đã được xác nhận.
- **Guideline:** Bản v1 chuẩn hóa 7 thuộc tính tiếng Anh. Coach đã miễn riêng bước duyệt form cho Guideline v1; chi tiết nằm trong [`changelog.md`](changelog.md).
- **Round 1:** 16 XML gốc được giữ nguyên trong [`cvat_export/`](cvat_export/).
- **Pre-label Task 2:** Reviewer kiểm tra Job `#16` (`c03`): giữ 31 track, sửa 19, xóa 19, bổ sung 10; không có ID switch.
- **Round 2:** Có 6 XML overlap độc lập và 8 XML clip riêng mới trong [`round2_exports/`](round2_exports/). Cả 84/84 track của 10 task chính đã được điền thuộc tính. Reviewer đã chốt `c05`, 4 ca `R2-Q1`…`R2-Q4` và 3 track sai lớp.
- **QC2:** 60 nhãn trên 8 clip riêng: 58 đạt, 2 lỗi nhẹ `QCV-23`, không có lỗi chính hay lỗi nặng. Kết luận **Release cho chất lượng nhãn**.
- **IAA:** `c02` đạt F1 0.947; `c08` đạt F1 1.000. Chi tiết trong [`iaa_report.md`](iaa_report.md).
- **Slide:** [`present.pdf`](present.pdf) có 5 slide 16:9 và không chứa ảnh frame từ dữ liệu riêng tư.
- **GitHub:** Commit Release [`894e96f`](https://github.com/tiennguyeniotd22-ops/Lab-K5-K5-L23-Day20-SVM-Student/commit/894e96fd788a82b7d10c2af5acf0daf1016065a3) đã có trên nhánh `main`.

## Cần hoàn thành ngoài Git

1. **Drive nhóm:** Xác nhận có đủ 200 ảnh trong `frames/`, `contact_sheet.jpg`, `contact_sheets/`, bản sao `deliverables/` và minh chứng quyền nguồn QCD-25. `sources.csv` mới ghi việc gửi bình luận xin phép; repository chưa có giấy phép hoặc phản hồi chấp thuận. Việc xin phép không đồng nghĩa với việc đã được chấp thuận.
2. **Quyền riêng tư và quy cách ảnh:** Kiểm tra thủ công ảnh trên Drive; che biển số, mặt người và tọa độ GPS trước khi chia sẻ.
3. **Exit Ticket và Retro:** Các thành viên hoàn thành biểu mẫu cuối buổi.

## Cách hiểu kết luận

`python3 -m lab.finalize_round2` trả về **Release** theo QC2 và các giá trị cờ được truyền vào lệnh. Các cờ QCD bằng 0 trong `summary.json` không phải kết quả kiểm tra Drive hoặc xác nhận giấy phép. Vì vậy, gói nhãn đã đạt QC Round 2, còn trạng thái sẵn sàng nộp phụ thuộc vào các bước Drive và biểu mẫu ở trên.
