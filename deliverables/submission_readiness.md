# Trạng thái sẵn sàng nộp — teamA

Đối chiếu `Lab_Day_20.html` với nội dung hiện có trong repo và máy cục bộ. Ngày rà soát: 2026-12-04.

## Đã có trong Git

- Báo cáo Task 0–7, 3 PDF (`guideline_v0.pdf`, `guideline_v1.pdf`, `present.pdf`), 16 XML CVAT đã làm sạch địa chỉ máy chủ, IAA v0, QC2 60 nhãn và memo quyết định.
- Hai clip overlap là `c02` và `c08`; số liệu v0 được ghi trong `iaa_report.md`.
- `sources.csv` đã có đủ cột theo schema của checker, timestamp nguồn thật và để trống `recorded_date` vì trang nguồn không công bố ngày quay.

## Chưa đủ điều kiện Release

1. **QCD-25 — nguồn:** `sources.csv` ghi nguồn YouTube theo `owner_permission` và phân biệt rõ yêu cầu xin phép với phản hồi chấp thuận; hiện chưa có minh chứng phản hồi trong repo. Lab chỉ nêu `tu_quay`, `dashcam_nguoi_than` có đồng ý, hoặc `creative_commons`; không tìm thấy giấy phép CC BY/tương đương. Cần coach xác nhận ngoại lệ hoặc thay nguồn bằng video hợp lệ, rồi lưu minh chứng thật.
2. **QC2 — Rework:** `49/60` lỗi chính (`81.7%`) do thuộc tính bắt buộc còn trống, vượt ngưỡng `5%`. Cần sửa nhãn, sau đó kiểm lại mẫu.
3. **Task 5/6:** 4 đề xuất `CR-teamA-01…04` chưa được coach duyệt; `guideline_v1` còn là dự thảo, Round 2 và IAA v1 đang chờ.
4. **Gói Drive:** Máy hiện có 200 JPG, `contact_sheet.jpg` và 10 contact sheet clip. Git bỏ qua các ảnh này theo `.gitignore` để không công khai video/frame có thể chứa thông tin nhận dạng. Người dùng đã chọn bỏ qua Drive/Sheet, nên các tệp chưa được đưa vào thư mục Drive nhóm. Ảnh QCD-25 cũng chưa có.

**Kết luận:** Repo có đủ PDF và phần lớn sản phẩm báo cáo để review, nhưng bộ bài chưa đủ điều kiện Release/nộp hoàn chỉnh cho đến khi xử lý QCD-25, Rework QC2 và hoàn tất các mục Round 2/Drive theo yêu cầu lớp.
