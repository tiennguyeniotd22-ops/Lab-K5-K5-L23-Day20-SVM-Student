# Đặc tả kỹ thuật bộ công cụ `lab/` — Lab Ngày 20

Tài liệu này mô tả giao diện dòng lệnh và hành vi chuẩn của các script trong `lab/`, phục vụ quy trình gán nhãn video Road/SVM theo hướng dẫn `Lab_Day_20.html`.

## Quy tắc chung

- Các tiện ích kiểm dữ liệu và xử lý CVAT XML chạy bằng Python 3.10+ với thư viện chuẩn; `make_clips` cần `ffmpeg` và `ffprobe`; pipeline pre-label (`prelabel_mapillary.py`, `prelabel_yolop.py`, `prelabel_ensemble.py`) chạy trên môi trường GPU tách riêng theo `lab/prelabel-requirements.txt`.
- Bộ đọc XML (`lab/cvat_video.py`) hỗ trợ cả CVAT for video 1.1 (`<track>`) lẫn CVAT for images 1.1 (`<image>`). Cờ `has_tracks` xác định dựa trên việc file có chứa thẻ `<track>` hay không (do CVAT vẫn đặt `<meta><task><mode>annotation</mode>` khi task được tạo từ chuỗi ảnh JPG).
- Chỉ số `Cohen's κ` trả về `None` (hiển thị `N/A`) nếu toàn bộ giá trị thuộc tính của cặp khớp đều rỗng `""`, tránh báo `κ = 1.000` giả.
- Không lưu video gốc, ảnh chứa dữ liệu cá nhân, địa chỉ máy chủ hay token xác thực vào repository công khai.

## Danh mục module

- **`make_clips.py`**: `probe <video>` kiểm metadata; `prepare --sources sources.csv --team <team>` cắt 20 ảnh JPG rộng `1280 px` (5 fps, 4 giây) vào `frames/<clip_id>/` và tạo `contact_sheet.jpg`, `contact_sheets/<clip_id>.jpg`.
- **`check_dataset.py`**: Kiểm cấu trúc `sources.csv`, nhóm cảnh (mỗi nhóm ≥ 2 clip), số overlap, metadata video ≥ 720p, số lượng/tên/thứ tự/kích thước và trùng byte của ảnh (`QCD-25`, `QCD-27`), đồng thời nhắc kiểm thủ công quyền riêng tư (`QCD-26`). Hỗ trợ `source_type`: `tu_quay`, `dashcam_nguoi_than`, `creative_commons`, `owner_permission`.
- **`prelabel_mapillary.py`, `prelabel_yolop.py`, `prelabel_ensemble.py`, `run_prelabel_task2.sh`**: Chạy Mask2Former (Mapillary Vistas) ánh xạ sang 5 nhãn CVAT, lọc `lane` bằng head lane-line của YOLOP (≥ 25% điểm trong `6 px`), không suy diễn thuộc tính Road v2.0. Script `run_prelabel_task2.sh` chạy trọn gói cho 1 clip riêng (mặc định `c03`) trên server GPU.
- **`prelabel_acceptance.py`**: So sánh XML pre-label trước và sau khi con người rà soát; tính `accept`, `edit`, `delete`, `missed` theo `track` (nếu có `<track>`) hoặc theo từng `shape/frame instance`.
- **`iaa_video.py`**: So sánh 2 bản export độc lập trên cùng overlap clip (Hungarian assignment trong cùng lớp, IoU box chính xác, polygon raster `4 px`, polyline dung sai `5 px`, ngưỡng mặc định `0.50`). Báo F1 theo lớp/micro, độ lệch polyline trung bình, Cohen's κ, ID switch và flicker (trên file A).
- **`check_tracks.py`**: Kiểm tra gợi ý `QCV-21…24` trên file CVAT for video 1.1 (`<track>`). Các cờ chỉ gợi ý điểm cần rà soát, không tự kết luận lỗi.
- **`gold_compare.py`**: So sánh nhãn annotator với `team-gold` và áp quy tắc quyết định Release / Hold / Rework theo số liệu thực tế từ Phiếu QC 2.
