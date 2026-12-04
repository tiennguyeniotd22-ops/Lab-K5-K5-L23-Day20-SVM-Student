# Đặc tả công cụ lab Day 20

Tài liệu này mô tả file và hành vi mong muốn của các script trong `lab/`. Quy trình lớp gốc được tóm tắt trong README repo và HTML lab mới nhất.

## Phạm vi và quy tắc chung

- Tiện ích kiểm dữ liệu/XML hỗ trợ Python 3.10+ và chỉ dùng thư viện chuẩn; `make_clips` cần FFmpeg/ffprobe hoặc tùy chọn `imageio-ffmpeg`. `prelabel_mapillary.py` cần GPU/AI packages cài riêng theo `lab/prelabel-requirements.txt`.
- Đọc CVAT XML dạng video/interpolation (`<track>`) và CVAT image/annotation (`<image>` shape); ghi rõ mode vì ID switch/flicker chỉ có nghĩa ở interpolation mode.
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
- Kiểm cột `sources.csv`, số clip, `clip_id` duy nhất, cặp (`video_file`, `start_time`) duy nhất (cùng video được dùng ở các mốc khác nhau), source_type, URL/chủ xe, license/consent, metadata video gốc 720p+, số overlap theo `--expected-overlaps` (mặc định 2), tối thiểu 2 clip trong từng loại cảnh, frame count, basename/thứ tự 001…020, JPEG, width 1280 và duplicate file byte. Cấu hình teamA hiện tại truyền `--expected-overlaps 2` cho c02/c08.
- Mã lỗi: QCD-25 cho nguồn/giấy phép; QCD-27 cho số lượng, metadata, tên/thứ tự/kích thước/duplicate. QCD-26 là kiểm tra thủ công và phải được nêu trong báo cáo.
- Nguồn không được phép phải loại/thay; thiếu thông tin nguồn giữ trạng thái Hold. Script không có khả năng xác nhận video thật sự là CC hoặc phát hiện người đang lái.

### `prelabel_acceptance.py`

- So sánh hai CVAT XML: pre-label trước review và export sau review.
- Dùng đơn vị shape/frame trong ảnh `annotation` mode; dùng track trong video `interpolation` mode. Ghép hình học theo điểm trung bình frame chung (ngưỡng mặc định 0.15).
- `accept`: hình học/lớp/thuộc tính không đổi; `edit`: shape/track còn tương ứng nhưng có thay đổi; `delete`: pre-label không còn trong bản review; `missed`: shape/track mới thêm trong bản review.
- Tỷ lệ accept/edit/delete chia cho số shape/track pre-label; missed được báo riêng.

### `prelabel_mapillary.py`

- Dùng Mask2Former semantic segmentation đã huấn luyện trên Mapillary Vistas; ánh xạ class ID 24→`lane`, 2→`road_curb`, 8/23→`crosswalk`, 48→`traffic_light`, 49/50→`traffic_sign`.
- Chuyển lane/curb mask thành skeleton polyline, crosswalk mask thành polygon, traffic-light/sign mask thành rectangle. Đây là đề xuất hình học để người gán duyệt, không phải ground truth.
- Không gán enum thuộc tính Road v2.0. Chỉ báo acceptance sau khi có export CVAT đã được con người sửa.

### `prelabel_yolop.py` and `prelabel_ensemble.py`

- Use pinned HUST-VL YOLOP only for lane-line segmentation; ignore its vehicle-detection and drivable-area heads because they are outside the teamA five-label schema.
- Store a binary lane mask per frame. The ensemble script keeps a Mapillary lane polyline only when at least 25% of its rasterized points fall within 6 px of a YOLOP lane mask; it does not import YOLOP-only shapes and leaves the other four classes unchanged.
- Record both model versions and all filter settings. The result is still a draft; human reviewers must inspect false positives and missed markings.

### `iaa_video.py`

- Nhận hai CVAT XML cho một cặp annotator trên một overlap clip; XML image-mode đo đồng thuận theo shape/frame, không báo ID switch/flicker temporal.
- Match trong cùng label, mỗi hình chỉ ghép một hình ở frame đó; box IoU chính xác, polygon raster 4 px, polyline điểm gần nhau trong dung sai 5 px; mặc định threshold 0.5.
- Báo F1 theo lớp/micro, Cohen's κ thuộc tính trên cặp khớp, polyline deviation px, ID-switch mapping, và dấu hiệu flicker A→B→A của file reference.
- Chỉ chạy khi có hai export độc lập trên cùng clip và baseline phù hợp. TeamA dùng c02 Task 2/13 và c08 Task 10/14; API hiện ghi 12/0 track ở c02, 3/2 ở c08. Cả task còn ở mode `annotation`; chưa tính IAA cho tới khi Track/Interpolation mode và baseline c02 được xử lý.

### `check_tracks.py`

- Một file CVAT XML; kiểm một phần QCV-21…24. Với Annotation/image mode, báo các kiểm tra temporal là N/A.
- QCV-21: duplicate shape cùng track/frame và một số track gần nhau có thể bị chia ID.
- QCV-22: chuỗi giá trị thuộc tính đảo A→B→A.
- QCV-23: bước nhảy điểm >10 px giữa hai frame liền nhau.
- QCV-24: phát hiện shape visible sau dấu `outside`; mọi boundary/occlusion cần reviewer xem clip.
- Gắn cờ không tự động đồng nghĩa lỗi; camera motion có thể giải thích QCV-23.

### `gold_compare.py`

- Nhận team-gold, một file annotator và số liệu thực tế từ Phiếu QC 2.
- Báo IAA với gold và áp quy tắc: mẫu <60 → Hold/kiểm thêm; QCD-25 thiếu nguồn → Hold; nguồn không phép → loại/thay clip (Hold cho tới khi sửa); lỗi nặng khác ≥1 → Rework; lỗi chính >5% → Rework; lỗi riêng tư/quy cách chưa sửa hoặc case chưa duyệt → Hold; còn lại Release.
- `critical-errors` là lỗi nặng ngoài hai tình huống QCD-25 được xử lý riêng. `major-errors` tính trên `sample-size` nhãn đã kiểm.

## CVAT/XML semantics

- Dùng `<meta><task><size>` làm số frame, `<original_size>` cho kích thước và `<track id label>` cho track.
- Expand keyframe thành frame dày; nội suy tuyến tính khi hai keyframe có cùng geometry type và số điểm; thuộc tính được giữ tới lần cập nhật tiếp theo.
- Shape types hỗ trợ: `box`, `polygon`, `polyline`, `points`.
- Nếu thiếu metadata size, ước lượng từ frame cuối có shape.
- Attributes không có ở một bên được coi là giá trị rỗng khi tính kappa.

## Source CSV columns

`clip_id,video_file,source_type,url_or_owner,licence_or_consent,recorded_date,location,start_time,scene,conditions,overlap,note`

`start_time` là offset trong tệp `video_file` mà `make_clips prepare` đọc. Nếu tệp đầu vào đã được cắt còn đúng 4 giây, dùng `00:00:00` và ghi mốc gốc của video nguồn vào `note`; nếu đầu vào là video dài thì dùng mốc cắt trong tệp đó.

`source_type` chấp nhận `tu_quay`, `dashcam_nguoi_than`, `creative_commons` hoặc `owner_permission`. Với `owner_permission`, chỉ ghi nhận khi người dùng xác nhận đã được chủ kênh cho phép; ghi chi tiết/bằng chứng cấp quyền vào `note`.

Source types: `tu_quay`, `dashcam_nguoi_than`, `creative_commons`, `owner_permission`. Scene categories: giao lộ có đèn, đường có vạch rõ, hẻm/vạch mờ/không vạch, đoạn nhiều biển; mỗi loại tối thiểu hai clip. Số overlap do cấu hình dataset chỉ định; quy trình chung mặc định hai, teamA hiện tại có hai cặp trên c02 (Task 2/13) và c08 (Task 10/14).
