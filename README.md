# Lab Ngày 20 — Xưởng nhãn video Road/SVM

Bộ công cụ này hỗ trợ nhóm đi qua quy trình gán nhãn video: thu thập dữ liệu hợp lệ, tạo frame, viết guideline, thử pre-label, gán độc lập, đo đồng thuận, xử lý edge case, kiểm tra mẫu và quyết định Release / Hold / Rework.

**Dữ liệu video không có sẵn trong repository.** Mỗi nhóm tự thu thập nguồn hợp lệ cho 10 clip; chỉ đưa `sources.csv`, ảnh được phép lưu trong Drive lớp và các file nộp vào thư mục Drive của nhóm. Không commit video gốc, biển số, mặt người, vị trí GPS hoặc dữ liệu cá nhân vào repository công khai.

## 1. Yêu cầu môi trường

- Python 3.10 trở lên. Các tiện ích kiểm dữ liệu/XML chỉ dùng thư viện chuẩn; riêng pipeline pre-label cần môi trường AI/GPU tách biệt theo `lab/prelabel-requirements.txt`.
- FFmpeg và ffprobe trong `PATH` (`ffmpeg -version`, `ffprobe -version`).
- CVAT của lớp, model pre-label tự chọn, Google Sheet/Form và thư mục Drive của nhóm.
- Nếu tải video Creative Commons trên mạng, có thể dùng `yt-dlp`; ghi nguồn và giấy phép vào `sources.csv` trước khi tải.

### Cài môi trường pre-label GPU

Trên máy NVIDIA có CUDA tương thích, tạo môi trường riêng. Cài đúng wheel PyTorch CUDA 12.8 trước, sau đó cài các thư viện còn lại đã pin trong repo:

```powershell
python -m venv .venv-prelabel
.\.venv-prelabel\Scripts\Activate.ps1
python -m pip install --index-url https://download.pytorch.org/whl/cu128 torch==2.10.0 torchvision==0.25.0
python -m pip install -r lab/prelabel-requirements.txt
```

Không cần cài các thư viện pre-label để chạy tiện ích kiểm dữ liệu, IAA hoặc QA XML. Server TeamA dùng môi trường tách biệt tại `/opt/teamA-prelabel/venv`.

Trên Windows, mở PowerShell ở thư mục repo. Các lệnh dưới đây dùng PowerShell; trong WSL/Linux, đổi `Copy-Item` thành `cp` và `New-Item` thành `mkdir -p`.

## 2. Dữ liệu phải chuẩn bị

Theo cập nhật của giảng viên, quy trình chung chọn 10 clip, mỗi clip là đoạn liên tục 4 giây, lấy 5 frame/giây thành 20 ảnh JPG 1280×720 (200 frame tổng). Dùng ít nhất 2 clip cho mỗi loại cảnh: giao lộ có đèn, đường có vạch rõ, hẻm/vạch mờ/không vạch và đoạn nhiều biển. Quy trình lớp dùng hai clip overlap khó nhất để hai annotator gán độc lập, thường chọn một giao lộ và một đoạn vạch mờ/bị che. Yêu cầu này là cấu hình chung; xem ngoại lệ teamA bên dưới.

Road v2.0 là nguồn taxonomy của bài. README lab liệt kê các lớp đường có thể gặp, nhưng mỗi nhóm chỉ chọn 4–5 lớp và phải theo schema/enum chính thức. Không gán phương tiện, người đi bộ/đi xe đạp hoặc thông tin cá nhân. Geometry, thuộc tính và occlusion phải theo schema lớp; không tự đoán enum.

### Cấu hình teamA hiện tại

TeamA giữ 10 clip/200 frame duy nhất và 12 Task gồm 10 task gốc + 2 bản overlap. Phủ cảnh sau khi xem frame: giao lộ có đèn c03/c08/c09; đường có vạch rõ c01/c06/c10; nhóm hẻm/vạch mờ/không vạch gồm c02 (đường dưới cầu bộ hành, không có vạch rõ) và c05 (hẻm nhỏ ở Hà Nội); đoạn nhiều biển c04/c07; c01 là cảnh ban đêm. Cả 12 Task dùng năm nhãn CVAT: lane/polyline, road_curb/polyline, crosswalk/polygon, traffic_light/bbox (rectangle), traffic_sign/bbox (rectangle); xem [Guideline v0 teamA](deliverables/guideline_v0.md). Hình học ghi trong guide là cấu hình CVAT hiện tại; enum Road v2.0 chưa được cung cấp đầy đủ và chưa được cấu hình.

CVAT hiện có 12 Task/Job: 10 task cho 10 clip và hai task overlap. ID hiện tại là 1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14. Các cặp là c02 (Task 2/13) và c08 (Task 10/14); Task 13 giao Trân, Task 14 giao Tiến. Sau lần dọn annotation ngày 2026-12-04, Task 2 còn 12 track; 11 task khác trống. Baseline c02 hiện không cân bằng (Task 13 trống), nên chưa tính IAA c02; c08 Task 10/14 đều trống. Task ở mode annotation với 20 ảnh rời; xuất CVAT for images 1.1. Phân công thành viên/ID đầy đủ ở [TEAM_ASSIGNMENT.md](TEAM_ASSIGNMENT.md).

Data Lead của teamA là Vũ Tuyết Trinh; Nguyễn Anh Tiến giữ vai Team Lead/Guideline Owner; Lương Hoàng Bảo Trân là Reviewer/QA; Lê Trung Sang và Vũ Tuyết Trinh là annotator. Xem TEAM_ASSIGNMENT.md để biết clip từng người.

### Nguồn được chấp nhận

- **Tự quay:** người quay không phải người lái; ghi người quay, ngày, địa điểm và thiết bị.
- **Camera hành trình của người quen:** cần chủ xe đồng ý cho dùng trong lớp; ghi tên viết tắt và xác nhận đồng ý.
- **Creative Commons:** trang video phải ghi CC BY hoặc giấy phép tương đương; ghi URL, kênh, giấy phép và thời điểm bắt đầu đoạn cắt. Không dùng video có Standard YouTube License hoặc nguồn đăng lại không rõ chủ.

Không đưa clip chưa có dòng nguồn hợp lệ vào CVAT. Không quay khi đang lái xe. Biển số, mặt người và GPS không được gán nhãn; mọi ảnh đưa ra khỏi Drive riêng của nhóm (slide, form, sheet chung) phải làm mờ biển số/mặt người và che GPS.

### Khung thư mục làm việc

```text
repo/
├── raw/                         # video nguồn, chỉ lưu trong vùng Drive được lớp cho phép
├── sources.csv
├── frames/
│   ├── c01/teamA_c01_001.jpg … teamA_c01_020.jpg
│   └── c02/…
├── contact_sheet.jpg            # ảnh đầu của 10 clip để xem tổng quan
├── contact_sheets/c01.jpg …     # contact sheet 20 frame của từng clip
├── cvat_export/
├── templates/
└── lab/
```

Mã nhóm chỉ dùng chữ Latin, số, `_` hoặc `-` để tên file tương thích trên các máy.

## 3. Bắt đầu Task 0 — nguồn, cắt frame, kiểm dữ liệu

Tạo thư mục làm việc và điền nguồn cho 10 clip:

```powershell
New-Item -ItemType Directory -Force raw | Out-Null
Copy-Item templates/sources.csv sources.csv
```

Mỗi người nên mang ít nhất 2 video hợp lệ hoặc 2 link CC. Trong 25 phút Task 0, nhóm gom/lọc khoảng 7 phút, chọn đoạn và cân loại cảnh khoảng 6 phút, cắt frame khoảng 7 phút, rồi điền nguồn/tạo task khoảng 5 phút. Coach kiểm gói lúc 10:05.

Sửa `sources.csv`: mỗi clip có một dòng ghi đầy đủ nguồn URL/chủ xe và giấy phép/đồng ý, kể cả khi nhiều dòng dùng chung một video. Các cột được giữ theo mẫu lớp — `clip_id`, `video_file`, `source_type`, `url_or_owner`, `licence_or_consent`, `recorded_date`, `location`, `start_time`, `scene`, `conditions`, `overlap`, `note`. `video_file` là đường dẫn tương đối từ thư mục chạy lệnh, ví dụ `raw/v01.mp4`; `start_time` dùng dạng `hh:mm:ss` và là vị trí cắt bên trong đúng tệp `video_file`. Nếu tệp cục bộ đã là clip 4 giây, đặt `00:00:00` và ghi mốc tương ứng trong video nguồn vào `note`; nếu dùng một video dài làm đầu vào cho nhiều clip, dùng cùng đường dẫn với mốc `start_time` khác nhau. `source_type` nhận `tu_quay`, `dashcam_nguoi_than`, `creative_commons` hoặc `owner_permission`. Với `owner_permission`, ghi nhận rõ sự đồng ý của chủ kênh trong `licence_or_consent` và lưu bằng chứng/chi tiết cấp quyền trong `note`. Điền cảnh thật của video, không giữ sẵn nhãn cảnh mẫu nếu không đúng. Đặt `overlap=yes` cho đúng hai clip theo cấu hình lớp có overlap. TeamA hiện đánh dấu c02 và c08 là overlap; mỗi clip có hai Task độc lập như TEAM_ASSIGNMENT.md.

Với video online, xác nhận giấy phép CC hoặc xin quyền chủ kênh và ghi nguồn trước, rồi mới tải. Ví dụ theo hướng dẫn lớp:

```powershell
yt-dlp -f "bv*[height<=1080]" -o raw/v05.mp4 "URL_VIDEO"
```

Kiểm tra một file nếu cần:

```powershell
python -m lab.make_clips probe raw/v01.mp4
```

Cắt ảnh từ các dòng `sources.csv`, tạo contact sheet tổng và contact sheet từng clip:

```powershell
python -m lab.make_clips prepare --sources sources.csv --team teamA
```

Script đọc `video_file` và `start_time`, chạy FFmpeg ở 5 fps, rộng 1280 px, lấy đúng 20 ảnh JPG và đặt tên `<team>_<clip_id>_001.jpg` … `_020.jpg`. Nó tạo một ảnh tổng quan `contact_sheet.jpg` (frame đầu của mỗi clip) và `contact_sheets/<clip_id>.jpg` (20 frame của clip). Xem ảnh để loại đoạn quá mờ, chói nắng hoặc không có phần tử đường; cập nhật nguồn/đoạn cắt trước khi tạo task CVAT.

Chạy kiểm tra tự động:

```powershell
python -m lab.check_dataset --root . --team teamA
```

Script kiểm số clip/dòng nguồn, nguồn và giấy phép cơ bản, loại cảnh, số overlap theo `--expected-overlaps` (mặc định 2), video gốc ≥720p, tên/thứ tự, số lượng và chiều rộng frame, cùng file frame trùng byte chính xác. Nó in lỗi QCD-25/QCD-27 vào `dataset_check.md`. Kiểm tra biển số/mặt người/GPS là thủ công nên báo cáo luôn nhắc reviewer kiểm QCD-26. Mốc lớp 10:05 cho phép tiếp tục với ít nhất 8 clip hợp lệ; trường hợp này chạy với `--expected-clips 8` và phải ghi ngoại lệ vào memo. Nhóm dưới 8 clip nhận dữ liệu dự phòng của coach theo quy định lớp.

Với dataset hiện hành của teamA, chạy `python -m lab.check_dataset --root . --team teamA --expected-overlaps 2`.

### Đưa frame vào CVAT

Tạo task CVAT từ từng thư mục `frames/cXX` theo thứ tự tên file. Với mỗi overlap clip, tạo task riêng cho từng annotator để họ làm độc lập; mỗi annotator làm cả hai overlap clip trước clip riêng, không trao đổi trước Task 5. Tám clip riêng được chia theo vai: nhóm 5 người có 3 annotator, mỗi người 2 clip riêng; nhóm 4 người có 2 annotator, mỗi người 3 clip riêng; Reviewer và Guideline owner quản lý clip còn lại. Dùng track và keyframe/interpolation, sau đó export CVAT for video 1.1. Đặt tên dễ nhận biết, ví dụ `teamA_c01_ann1.xml`, `teamA_c01_ann2.xml`, `teamA_c01_team-gold.xml`.

Đối với teamA hiện hành, giữ 12 job theo TEAM_ASSIGNMENT.md: 10 task cho 10 clip và 2 task bản sao cho overlap c02/c08. Mỗi cặp được giao cho hai người khác nhau. CVAT đang ở Annotation mode nên xuất CVAT for images 1.1; các chỉ số track/keyframe không áp dụng cho bộ task này.

## 4. Lịch và vai trò

| Giờ | Task | Đầu ra chính |
|---|---|---|
| 09:30–09:40 | Kickoff, chia vai, an toàn/riêng tư | Nhận vai và điều kiện dữ liệu |
| 09:40–10:05 | Task 0: chọn 10 clip, tạo 200 frame, `sources.csv`, task CVAT; coach kiểm lúc 10:05 | Nguồn, frame, contact sheet |
| 10:05–10:20 | Task 1: guideline v0, gán thử 3 frame | Guideline một trang, ít nhất 3 edge case |
| 10:20–10:35 | Task 2: pre-label trên một clip | Model, accept/edit/delete/missed |
| 10:35–11:05 | Task 3: Round 1, làm độc lập | CVAT export từng người |
| 11:05–11:20 | Task 4: IAA v0 | Chỉ số trên hai overlap clip |
| 11:20–11:30 | Nghỉ | — |
| 11:30–11:50 | Task 5: phân loại bất đồng, edge case, form, coach duyệt | Ít nhất 5 ca và 3 form |
| 11:50–12:10 | Task 6: Round 2, QA mẫu, quyết định | IAA v1, Phiếu QC 2, memo |
| 12:10–12:20 | Task 7: 5 slide | Present PDF |
| 12:20–12:50 | Present | 4 phút + 1 phút hỏi đáp mỗi suất |
| 12:50–13:00 | Nộp bài, exit ticket, retro | Bài nộp cuối |

**Vai Round 1 (quy trình chung):** Data Lead (một annotator kiêm) giữ nguồn/clip/task; annotator gán độc lập hai overlap clip trên task riêng trước clip riêng; Reviewer kiểm chéo và chuẩn bị team-gold; Guideline Owner giữ v0/v1, form và changelog. Round 2 đổi vai. Mọi thay đổi quy tắc phải qua form. Thành viên teamA và nhiệm vụ đang giao được ghi theo tên thật trong [TEAM_ASSIGNMENT.md](TEAM_ASSIGNMENT.md).

Phân công theo thành viên của nhóm trong [TEAM_ASSIGNMENT.md](TEAM_ASSIGNMENT.md).

Nếu Task 0 đến 10:05 có 8–9 clip hợp lệ, giữ 2 overlap và ghi ngoại lệ; dưới 8 thì dùng bộ dự phòng coach (điểm thu thập tối đa 3/10). Nếu trễ Task 3 quá 5 phút, giảm clip riêng, không giảm overlap hoặc bỏ Task 4/5.

## 5. Nhiệm vụ, file và cách ghi kết quả

### Guideline v0 → v1

Quy trình chung chọn 4–5 lớp chính trong Road v2.0 sau khi xem contact sheet, ghi thuộc tính theo enum chính thức và vùng không gán. TeamA đã chọn cố định năm nhãn CVAT hiện có; dùng [Guideline v0 teamA](deliverables/guideline_v0.md). Cấu hình/enum chưa có trong repo cần được xác nhận trước Round 1. [Mẫu v0](templates/guideline_v0.md) và [mẫu v1](templates/guideline_v1.md) dành cho nhóm/bản mới. Gán thử 3 frame khác nhau theo v0; ghi ít nhất 3 ca chưa rõ. Mỗi thay đổi v1 phải trỏ tới mã form đã được coach duyệt trong [changelog](templates/changelog.md).

### Pre-label

Chạy model trên một clip riêng 20 frame, ưu tiên cảnh giao lộ, import vào CVAT rồi review tối thiểu 10 shape. Gợi ý cho làn/vùng chạy: YOLOP, CLRNet/UFLD hoặc segmentation trên Mapillary Vistas/BDD; cho đèn/biển có thể dùng YOLO COCO (chỉ nhận diện `traffic light`/`stop sign`, không suy ra màu hay nhóm biển Việt Nam); SAM2/SAM3 video có thể cần GPU và không tự chọn taxonomy. Đây là gợi ý, không bắt buộc. `prelabel_acceptance` đọc CVAT image shape và video track; báo `accept`, `edit`, `delete`, `missed` theo shape/frame hoặc track tùy mode. ID switch và flicker chỉ có ý nghĩa với video track. Ghi model/phiên bản, lớp hỗ trợ, tỷ lệ theo shape/track và các chỗ model bỏ sót vào [mẫu báo cáo](templates/prelabel_report.md). Nếu chưa có enum thuộc tính Road v2.0, không suy diễn chúng từ output model.

**Trạng thái pre-label teamA:** trước lần dọn ngày 2026-12-04, pipeline Mask2Former/Mapillary Vistas + bộ lọc lane YOLOP đã tạo 2.126 shape trên 200 frame duy nhất; hai bản sao overlap từng làm tổng CVAT thành 2.474 shape. Theo yêu cầu, annotation đã được xóa khỏi 11 task; Task 2 của Trinh được giữ nguyên và hiện có 12 track. Các số pre-label trong báo cáo là trạng thái lịch sử, không phải số annotation live hiện nay. Xem [báo cáo pre-label](deliverables/prelabel_report.md); XML/preview gốc nằm trên server CVAT trong `/home/django/data/prelabel_runs/teamA/ensemble_v2/NN_cXX/`.

### IAA v0/v1 (chỉ khi có overlap độc lập)

Chỉ chạy khi có hai file gán độc lập trên cùng clip và cùng điểm xuất phát. TeamA có c02 (Task 2/13) và c08 (Task 10/14), nhưng hiện Task 2 giữ 12 track còn Task 13 trống; không tính IAA c02 cho tới khi cặp này được coach đồng bộ. Task 10/14 đều trống và có thể bắt đầu độc lập cùng baseline rỗng. Vì task ở image mode, không báo ID switch hoặc flicker theo thời gian.

Ví dụ so hai annotator trên một clip overlap:

```powershell
python -m lab.iaa_video cvat_export/teamA_cXX_ann1.xml cvat_export/teamA_cXX_ann2.xml --iou 0.5 --output iaa_cXX_v0.md --json iaa_cXX_v0.json
```

Chạy lại trên cùng clip và cùng cặp annotator sau khi sửa theo v1, đổi tên đầu ra thành `iaa_cXX_v1.md`. Tổng hợp số liệu vào [mẫu IAA](templates/iaa_report.md) và Sheet lớp. Nếu có 3 annotator trở lên, so từng cặp theo cùng quy tắc và ghi rõ cặp nào trong báo cáo.

Script ghép nhãn cùng lớp một-một bằng Hungarian assignment. Box dùng IoU hình chữ nhật; polygon dùng raster bước 4 px; polyline ghép theo dung sai 5 px. Báo cáo có F1 theo lớp, Cohen's κ của thuộc tính trên cặp đã khớp, độ lệch polyline, ID switch và chuỗi thuộc tính nghi flicker. Bất đồng về ID giữa hai annotator không đồng nghĩa ID switch theo thời gian; xem chỉ số và clip cùng nhau.

**Giới hạn:** script không xem được video. Flicker tự động chỉ gắn cờ mẫu đổi A→B→A; reviewer cần xác nhận thay đổi có thật hay không. ID switch là số lần mapping track của file chuẩn đổi giữa các frame đã khớp. Polygon IoU là ước lượng raster. Giữ ghi chú phương pháp khi trích số liệu vào present.

### Edge case, Phiếu QC 2 và quyết định

Phân loại bất đồng: A (một người sai), B (quy tắc mơ hồ), C (hình quá mờ/khó), D (lỗi dữ liệu như HUD, chói, kính bẩn hoặc frame trùng). B/C có thể dẫn đến guideline change; D ghi vào `sources.csv`/vùng không gán và không thay clip sau 10:05. Ghi ít nhất 5 ca trong [edge_cases.csv](templates/edge_cases.csv), gửi ít nhất 3 form theo [mẫu cột form](templates/guideline_change_requests.csv); cần clip+frame, quy tắc hiện hành, vấn đề, quy tắc mới và ảnh hưởng đến nhãn. Form thiếu thông tin có thể bị `Need info`; form trái Road v2.0/QCVN 41 hoặc chỉ do annotator sai sẽ bị `Reject`.

Task 6 lấy mẫu ít nhất 60 nhãn từ clip riêng, điền Phiếu QC 2 và kiểm QCD-25…27 trên toàn bộ nguồn/frame. [Mẫu qc2_sheet.csv](templates/qc2_sheet.csv) có sẵn 60 dòng trống để điền; chỉ các dòng đã thực sự kiểm mới tính là mẫu. Mã và mức lỗi có trong [qc_codes.csv](templates/qc_codes.csv). `check_tracks` hỗ trợ một phần QCV-21…24 trên một export; `check_dataset` hỗ trợ QCD-25/QCD-27; QCD-26 (làm mờ biển/mặt và che GPS trước khi chia sẻ ảnh) cần người kiểm.

| Mã | Mức | Nội dung |
|---|---|---|
| QCV-21 | Chính | Một vật giữ một ID; không gộp hai vật vào cùng ID |
| QCV-22 | Chính | Thuộc tính chỉ đổi khi ngoài thực tế đổi; không flicker |
| QCV-23 | Nhẹ | Polyline/polygon không nhảy quá 10 px giữa frame liền kề nếu không do chuyển động xe |
| QCV-24 | Chính | Track bắt đầu/kết thúc đúng lúc; vật bị che thì đánh dấu `occluded` |
| QCD-25 | Nặng | Mỗi clip có nguồn hợp lệ, giấy phép hoặc xác nhận đồng ý |
| QCD-26 | Chính | Ảnh chia sẻ đã làm mờ biển số/mặt và che GPS |
| QCD-27 | Nhẹ | 20 frame/clip, rộng 1280 px, tên/thứ tự đúng, không frame trùng |

Quyết định theo thứ tự trong tài liệu lớp: mẫu dưới 60 thì kiểm thêm; có lỗi nặng thì Rework (riêng QCD-25 thiếu thông tin nguồn → Hold; nguồn không được phép phải loại/thay clip); lỗi chính vượt 5% số nhãn kiểm → Rework; còn ca mơ hồ chưa duyệt → Hold; còn lại Release. Dùng `gold_compare` để so với team-gold và áp ngưỡng:

```powershell
python -m lab.gold_compare cvat_export/teamA_c01_team-gold.xml cvat_export/teamA_c01_ann1.xml `
  --sample-size 60 --critical-errors 0 --major-errors 2 --ambiguous-cases 0 `
  --source-missing 0 --source-invalid 0 --privacy-errors 0 --format-errors 0 `
  --output gold_compare.md
```

`major-errors` là số lỗi chính trong mẫu; ví dụ 3/60 = 5% vẫn đạt ngưỡng này, 4/60 > 5% thì Rework. Ghi quyết định và số liệu vào [memo 5 dòng](templates/decision.md). Sửa lỗi QCD-26/27 trước khi Release rồi chạy kiểm tra lại.

## 6. Các công cụ trong repository

| Lệnh/module | Dùng cho | Đầu ra |
|---|---|---|
| `lab.make_clips prepare` | Task 0 | `frames/`, `contact_sheet.jpg`, `contact_sheets/` |
| `lab.make_clips probe` | Kiểm metadata | JSON độ dài, kích thước, codec, fps, audio |
| `lab.check_dataset` | Task 0/6 | `dataset_check.md`, lỗi nguồn/quy cách và nhắc QCD-26 thủ công |
| `lab.prelabel_acceptance` | Task 2 | `prelabel_report.md` |
| `lab.iaa_video` | Task 4/6 | Markdown + JSON IAA cho một cặp export |
| `lab.check_tracks` | Task 3/6 | `track_qc_report.md`, gợi ý QCV-21…24 |
| `lab.gold_compare` | Task 6 | So annotator với gold, tính F1 và đề xuất quyết định QA |

Chạy trợ giúp của các lệnh:

```powershell
python -m lab.make_clips --help
python -m lab.check_dataset --help
python -m lab.prelabel_acceptance --help
python -m lab.iaa_video --help
python -m lab.check_tracks --help
python -m lab.gold_compare --help
```

## 7. Gói nộp

Trong thư mục Drive của nhóm, hoàn thiện:

```text
sources.csv · contact_sheet.jpg · contact_sheets/ · frames/ (10 × 20 JPG)
guideline_v0.pdf · guideline_v1.pdf · changelog.md
cvat_export/ (theo cấu hình nhóm; teamA dùng images 1.1; các export độc lập của hai cặp overlap và team-gold chưa được đưa vào repo)
iaa_report.md · prelabel_report.md · edge_cases.csv
qc2_sheet.csv · decision.md · present.pdf (5 slide)
```

Các mẫu trong `templates/` có thể sao chép và điền; không coi dòng mẫu/trống là dữ liệu đã kiểm. Không cần nộp raw video qua email hoặc commit vào repo. Present tối đa 4 phút + 1 phút hỏi đáp; ảnh phải được làm mờ.

## 8. Rubric của lab

| Tiêu chí | Điểm |
|---|---:|
| Thu thập dữ liệu đúng 10×20, đủ cảnh, nguồn/quyền riêng tư hợp lệ | 10 |
| Guideline v0 → v1, chọn lớp/vùng không gán, changelog có mã form | 10 |
| IAA đủ F1, kappa, ID switch, flicker; có v0 và v1 | 12 |

TeamA hiện có hai cặp task overlap: c02 Task 2/13 và c08 Task 10/14. Task 2 giữ 12 track, Task 13 trống; Task 10/14 đều trống. Chỉ báo IAA sau khi hai task trong cặp có baseline phù hợp và đã có export; ID switch/flicker theo thời gian không áp dụng vì task đang ở Annotation mode ảnh rời.
| Ít nhất 5 edge case và 3 form, có ít nhất 1 form duyệt | 13 |
| Mẫu ≥60, mã QC/QCD đúng, quyết định và memo phù hợp | 13 |
| Chất lượng nhãn (F1 ≤0.50: 0 điểm; ≥0.85: 13; tuyến tính ở giữa; lỗi chính ≤5% được 9) | 22 |
| Present đủ 5 slide, có số liệu và ảnh đã làm mờ | 10 |
| Exit ticket 3 câu + retro 3 câu | 10 |
| **Tổng** | **100** |

Điểm cộng present tối đa 10. Trừ 5 điểm mỗi kết luận không có số liệu (tối đa 10), và trừ 5 nếu sửa guideline mà không gửi form. Dùng dữ liệu dự phòng coach thì phần thu thập tối đa 3/10; có clip quay khi người quay đang lái xe thì loại clip và tiêu chí thu thập 0/10.

## 9. Khắc phục nhanh

- Không đủ frame: xem thời lượng nguồn và `start_time`; chạy lại `make_clips prepare`, kiểm số ảnh trong mỗi `frames/cXX`.
- Sai thứ tự: giữ mẫu tên có số 3 chữ số `_001`…`_020`; tạo lại task CVAT từ ảnh đã sắp xếp.
- `check_dataset` báo nguồn: sửa `sources.csv`; thiếu thông tin thì Hold, nguồn không hợp lệ thì loại/thay clip.
- Pre-label đẹp nhưng accept 100%: kiểm từng track; ghi rõ nơi model sai/bỏ sót, không để đồng thuận cao giả.
- Flicker/ID switch cao: dùng track và interpolation; ghi quy tắc nối track/đổi thuộc tính cụ thể.
- Kappa thấp nhưng F1 cao: box/hình học khớp nhưng thuộc tính chưa rõ; xem `color` và `style`.
- Form `Need info`: bổ sung ảnh đã làm mờ, clip/frame, quy tắc hiện hành, quy tắc đề xuất và số track bị ảnh hưởng.

## 10. Exit ticket và retro

Cuối buổi, mỗi người làm 3 câu qua form lớp: tính F1 từ số nhãn khớp, đếm flicker trong một chuỗi thuộc tính, và chọn nguồn video hợp lệ. Với teamA ở image annotation mode, không báo ID switch/flicker từ bộ Task hiện tại. Retro gồm: chỉ số nào làm nhóm bất ngờ nhất; quy tắc nào thay đổi nhiều nhất v0→v1; điều gì nhóm sẽ làm khác khi thu thập lại dữ liệu.

