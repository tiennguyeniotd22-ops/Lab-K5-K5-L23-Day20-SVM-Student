# Đặc tả công cụ lab Day 20

Tài liệu này mô tả file và hành vi mong muốn của các script trong `lab/`. Quy trình lớp gốc được tóm tắt trong README repo và HTML lab mới nhất.

## Phạm vi và quy tắc chung

- Hỗ trợ Python 3.10+ và chỉ thư viện chuẩn; FFmpeg/ffprobe là dependency ngoài duy nhất.
- Nhập CVAT for video 1.1 dạng `<annotations><track>…</track></annotations>`.
- Không nhúng video hay nhãn thật của lớp trong repository.
- Mỗi clip là 4 giây, 5 fps, 20 frame; frame JPG rộng 1280 px.
- Tên frame: `<team>_<clip_id>_<NNN>.jpg`, số thứ tự từ 001 đến 020, `clip_id` như `c01`.
- Tool output là gợi ý đo/QA. Người review phải xem video để adjudicate flicker, ID, nguồn, privacy và ngữ cảnh hình học.

## Module và giao diện dòng lệnh

### `make_clips.py`

- `probe INPUT`: đọc kích thước, codec, fps, độ dài và audio bằng ffprobe.
- `prepare --sources sources.csv --team TEAM [--output-root DIR] [--fps 5] [--frames 20] [--width 1280]`: đọc `video_file`, `start_time`, cắt đúng 20 JPG qua FFmpeg, đặt vào `frames/<clip_id>/`; tạo `contact_sheets/<clip_id>.jpg` và `contact_sheet.jpg` tổng quan.
- Cột tối thiểu để cắt: `clip_id,video_file,start_time`; sources đầy đủ được kiểm riêng bởi `check_dataset`.

### `check_dataset.py`

- Mặc định mong 10 dòng nguồn/clip và 20 frame mỗi clip; cho phép coach truyền `--expected-clips 8` nếu áp dụng ngoại lệ lúc 10:05.
- Kiểm cột `sources.csv`, số clip, clip_id/video_file không trùng, source_type, URL/chủ xe, license/consent, metadata video gốc 720p+, 2 overlap clip, tối thiểu 2 clip trong từng loại cảnh, frame count, basename/thứ tự 001…020, JPEG, width 1280 và duplicate file byte.
- Mã lỗi: QCD-25 cho nguồn/giấy phép; QCD-27 cho số lượng, metadata, tên/thứ tự/kích thước/duplicate. QCD-26 là kiểm tra thủ công và phải được nêu trong báo cáo.
- Nguồn không được phép phải loại/thay; thiếu thông tin nguồn giữ trạng thái Hold. Script không có khả năng xác nhận video thật sự là CC hoặc phát hiện người đang lái.

### `prelabel_acceptance.py`

- So sánh hai CVAT XML: pre-label trước review và export sau review.
- Ghép track cùng ID trước; sau đó ghép hình học theo điểm trung bình frame chung (ngưỡng mặc định 0.15).
- `accept`: track giống frame/hình học/thuộc tính; `edit`: cùng track nhưng có thay đổi; `delete`: pre-label không còn trong bản review; `missed`: track mới thêm trong bản review.
- Tỷ lệ accept/edit/delete chia cho số track pre-label; missed được báo riêng.

### `iaa_video.py`

- Nhận hai CVAT XML cho một cặp annotator trên một overlap clip.
- Match trong cùng label, mỗi hình chỉ ghép một hình ở frame đó; box IoU chính xác, polygon raster 4 px, polyline điểm gần nhau trong dung sai 5 px; mặc định threshold 0.5.
- Báo F1 theo lớp/micro, Cohen's κ thuộc tính trên cặp khớp, polyline deviation px, ID-switch mapping, và dấu hiệu flicker A→B→A của file reference.
- Chạy riêng trên hai overlap clip và lặp lại v0/v1; nhóm ghi số liệu cả hai clip vào báo cáo lớp.

### `check_tracks.py`

- Một file CVAT XML; kiểm một phần QCV-21…24.
- QCV-21: duplicate shape cùng track/frame và một số track gần nhau có thể bị chia ID.
- QCV-22: chuỗi giá trị thuộc tính đảo A→B→A.
- QCV-23: bước nhảy điểm >10 px giữa hai frame liền nhau.
- QCV-24: phát hiện shape visible sau dấu `outside`; mọi boundary/occlusion cần reviewer xem clip.
- Gắn cờ không tự động đồng nghĩa lỗi; camera motion có thể giải thích QCV-23.

### `gold_compare.py`

- Nhận team-gold, một file annotator và số liệu thực tế từ Phiếu QC 2.
- Báo IAA với gold và áp quy tắc: mẫu <60 → Hold/kiểm thêm; QCD-25 thiếu nguồn → Hold; nguồn không phép → loại/thay clip (Hold cho tới khi sửa); lỗi nặng khác ≥1 → Rework; lỗi chính >5% → Rework; lỗi riêng tư/quy cách chưa sửa hoặc case chưa duyệt → Hold; còn lại Release.
- `critical-errors` là lỗi nặng ngoài hai tình huống QCD-25 được xử lý riêng. `major-errors` tính trên `sample-size` nhãn đã kiểm.

### `selftest.py`

Tạo XML tổng hợp tạm thời và kiểm đọc/interpolation, IAA, pre-label classification và ngưỡng QA. Chạy `python -m lab.selftest` hoặc `make selftest`.

## CVAT/XML semantics

- Dùng `<meta><task><size>` làm số frame, `<original_size>` cho kích thước và `<track id label>` cho track.
- Expand keyframe thành frame dày; nội suy tuyến tính khi hai keyframe có cùng geometry type và số điểm; thuộc tính được giữ tới lần cập nhật tiếp theo.
- Shape types hỗ trợ: `box`, `polygon`, `polyline`, `points`.
- Nếu thiếu metadata size, ước lượng từ frame cuối có shape.
- Attributes không có ở một bên được coi là giá trị rỗng khi tính kappa.

## Source CSV columns

`clip_id,video_file,source_type,url_or_owner,licence_or_consent,recorded_date,location,start_time,scene,conditions,overlap,note`

Source types: `tu_quay`, `dashcam_nguoi_than`, `creative_commons`. Scene categories: giao lộ có đèn, đường có vạch rõ, hẻm/vạch mờ/không vạch, đoạn nhiều biển; mỗi loại tối thiểu hai clip. Đánh dấu đúng hai overlap clip.
