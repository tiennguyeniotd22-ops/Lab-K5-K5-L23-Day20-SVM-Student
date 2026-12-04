# Phân công nhiệm vụ — nhóm 4 người

Phân công này dùng các vai trong ảnh nhóm gửi: **Nguyễn Anh Tiến (lead), Bảo Trân (review), bạn và Lê Trung Sang (annotator)**. Theo lab, nhóm 4 người cần hai annotator, một Reviewer, một Guideline owner; một annotator kiêm Data Lead. Vai Data Lead dưới đây giao cho bạn để đủ phần chuẩn bị dữ liệu.

## Vai trò chính

| Thành viên | Vai trò | Trách nhiệm chính |
|---|---|---|
| **Nguyễn Anh Tiến** | Nhóm trưởng + Guideline owner | Chốt tiến độ; chủ trì guideline v0/v1; quản lý form đề xuất, coach decisions và changelog; tổng hợp kết luận, điều phối nộp bài. |
| **Bảo Trân** | Reviewer / QA | Kiểm chéo clip được giao; ghi mã QC; hỗ trợ adjudicate overlap thành team-gold; điều phối mẫu QC2 ≥60 nhãn và rà QCD-25…27. |
| **Bạn** | Annotator 1 + Data Lead | Cùng annotator với Sang; gom/chuẩn hóa `sources.csv`; chạy FFmpeg tạo frame/contact sheet; tạo task CVAT; lưu nguồn và export đúng tên. |
| **Lê Trung Sang** | Annotator 2 | Mang nguồn video hợp lệ; gán độc lập trên overlap và clip riêng; ghi edge case, thay đổi pre-label và hỗ trợ tổng hợp chỉ số. |

Data Lead vẫn là một trong hai annotator. Nếu bạn không tiện chạy lệnh FFmpeg, Sang có thể thao tác cắt frame; bạn giữ đầu mối `sources.csv` và kiểm lại kết quả cùng Trân.

## Chia clip dự kiến

Mỗi người mang ít nhất 2 video hoặc link CC hợp lệ. Nhóm chọn 10 video khác nhau, đủ tối thiểu 2 clip cho mỗi loại cảnh. Chọn `c01` và `c02` làm hai overlap clip khó nhất (ít nhất một giao lộ có đèn và một đoạn hẻm/vạch mờ). Đổi mã clip nếu thứ tự chọn thực tế khác.

| Clip | Phụ trách chính | Ghi chú |
|---|---|---|
| `c01`, `c02` | Bạn + Sang | Cả hai cùng gán độc lập từng clip; không trao đổi trước Task 5. Reviewer không xem lựa chọn của hai annotator trước khi họ export. |
| `c03`–`c05` | Bạn | Ba clip riêng; export CVAT từng clip. |
| `c06`–`c08` | Sang | Ba clip riêng; export CVAT từng clip. |
| `c09` | Bảo Trân | Một clip riêng; đồng thời giữ vai Reviewer cho các clip người khác. |
| `c10` | Nguyễn Anh Tiến | Một clip riêng; đồng thời giữ vai Guideline owner. |

Đây là phân bổ theo yêu cầu nhóm 4 người: hai annotator làm mỗi người 3 clip riêng; Reviewer và Guideline owner quản lý một clip riêng mỗi người. Trên hai overlap clip, mỗi annotator cần có task CVAT độc lập và một file export riêng.

## Việc theo từng mốc

### Trước buổi học

- **Cả nhóm:** mang video/link; không quay khi đang lái xe; chỉ dùng nguồn có quyền sử dụng; không đưa video gốc hoặc ảnh lộ thông tin cá nhân lên repo công khai.
- **Bạn (Data Lead):** tạo thư mục Drive, chuẩn bị `sources.csv`, thống nhất mã `team`, kiểm tra FFmpeg/ffprobe và nhận video gốc vào thư mục Drive được lớp cho phép.
- **Bảo Trân:** rà nhanh cột nguồn, giấy phép/đồng ý, khu vực và tính riêng tư; báo clip nào chưa đủ điều kiện để không tạo task CVAT.
- **Anh Tiến:** thống nhất 4 loại cảnh cần phủ và tiêu chí chọn hai overlap clip; mở sẵn guideline Road v2.0 và mẫu v0.
- **Sang:** kiểm video mang theo (ngang, từ 720p, thấy mặt đường) và ghi chú đoạn có hẻm, vạch mờ, đèn hoặc nhiều biển.

### Task 0 · 09:40–10:05 — dữ liệu

1. Mỗi người đưa video/link và thông tin nguồn cho bạn; ghi đủ 10 dòng trong `sources.csv`.
2. **Bạn** chạy `python -m lab.make_clips prepare --sources sources.csv --team teamA`, tạo 20 JPG/clip, contact sheet tổng và contact sheet từng clip.
3. **Sang** cùng bạn xem contact sheet, ghi `scene`, `conditions`, `start_time`, `overlap` và các vùng không dùng.
4. **Bảo Trân** kiểm giấy phép/đồng ý, đủ loại cảnh và quyền riêng tư; **Anh Tiến** chốt hai overlap clip và báo coach.
5. Chạy `python -m lab.check_dataset --root . --team teamA`; hoàn tất kiểm trước mốc 10:05. Chỉ tạo task CVAT cho clip có nguồn hợp lệ.

### Task 1–2 · guideline và pre-label

- **Anh Tiến:** chủ trì chọn 4–5 lớp chính; viết guideline v0 một trang, quy tắc ID/occluded/lifecycle/attribute/keyframe và vùng không gán; giữ danh sách câu hỏi chưa rõ.
- **Bạn + Sang:** mỗi người gán thử một frame khác nhau theo v0; ghi ít nhất 3 ca chưa rõ.
- **Bạn:** phối hợp chọn model chạy trên một clip riêng; import pre-label vào CVAT và chạy `prelabel_acceptance` sau khi có bản đã review.
- **Sang:** cùng Reviewer kiểm 10 track đầu, ghi accept/edit/delete/missed, ID switch ban đầu và 3 chỗ model bỏ sót.
- **Bảo Trân:** giữ bảng số liệu pre-label và kiểm tra kết quả có track/frame làm căn cứ.

### Task 3–4 · Round 1 và IAA v0

- **Bạn + Sang:** làm cả `c01` và `c02` độc lập trước, sau đó lần lượt làm ba clip riêng được giao. Không xem export của nhau trước Task 5. Dùng keyframe/interpolation; export CVAT video 1.1 theo tên `teamA_cXX_annY.xml`.
- **Bảo Trân:** kiểm chéo `c09` và hỗ trợ kiểm `c03`–`c08`; ghi lỗi theo mã QC mà không sửa nhãn thay người gán.
- **Anh Tiến:** theo dõi tiến độ `c10`, giữ guideline v0 và tổng hợp ba điểm bất đồng thấp nhất.
- **Bạn:** chạy `iaa_video` cho cặp export của bạn/Sang trên từng overlap clip, ở v0; lưu báo cáo và JSON nếu cần.
- **Bảo Trân:** ghi F1, kappa, polyline px, ID switch, flicker vào Sheet; chọn 3 chỗ đồng thuận thấp nhất cùng Anh Tiến.

### Task 5 · edge case, form và duyệt

- **Bạn + Sang:** hoàn thiện `edge_cases.csv` với ít nhất 5 ca, có clip/frame, lựa chọn của từng annotator và phân loại A/B/C/D.
- **Bảo Trân:** kiểm bằng chứng đã che biển số/mặt/GPS; phân biệt lỗi cá nhân, quy tắc mơ hồ, hình khó và lỗi dữ liệu.
- **Anh Tiến:** gửi ít nhất 3 form qua Google Form; theo dõi `Approve / Reject / Need info`; không tự sửa guideline trước quyết định của coach.
- **Anh Tiến:** sau duyệt, cập nhật guideline v1 và mỗi dòng changelog phải ghi mã form.

### Task 6 · Round 2, đổi vai và QA

| Thành viên | Vai Round 2 | Việc làm |
|---|---|---|
| Nguyễn Anh Tiến | Annotator trên track bị ảnh hưởng | Sửa một phần track overlap theo guideline v1 đã duyệt. |
| Bảo Trân | Annotator trên overlap còn lại | Sửa độc lập track bị ảnh hưởng; bàn giao export cho người adjudicate. |
| Bạn | Reviewer / Data QA | Chốt team-gold cùng Bảo Trân; lấy/ghi mẫu QC2 ≥60 nhãn từ clip riêng; chạy so sánh gold và kiểm QCD-25…27. |
| Lê Trung Sang | Guideline owner | Kiểm guideline v1/changelog khớp form được duyệt; ghi lại phiên bản và phạm vi track cần sửa. |

Sau khi đổi vai, hai annotator cũ không tự chấm bản của mình. Reviewer mới xem các bản độc lập, chốt team-gold; chạy IAA v1 trên đúng hai overlap clip và so với v0. Bảo Trân hỗ trợ bạn rà lại quyết định QA và số liệu lỗi.

### Task 7 · slide và nộp bài

- **Anh Tiến:** kể câu chuyện 4 phút, chốt quyết định Release/Hold/Rework và đầu mối nộp.
- **Bảo Trân:** xác nhận số liệu QC2, team-gold, tỷ lệ lỗi chính và lý do quyết định.
- **Bạn:** cung cấp số liệu nguồn/pre-label, hoàn thiện `sources.csv`/contact sheet và xác nhận ảnh chia sẻ đã làm mờ.
- **Sang:** ghép khuôn 5 slide, đưa vào hai edge case tiêu biểu và mã form/coach decision.
- **Cả nhóm:** kiểm đủ file trong thư mục Drive; không commit raw video, frame riêng tư hay export có thông tin cá nhân vào GitHub.

## Quy tắc phối hợp

- Mỗi video chỉ dùng khi `sources.csv` có nguồn/giấy phép hoặc đồng ý; clip không hợp lệ không đưa vào CVAT.
- Hai annotator không trao đổi cách gán overlap trước Task 5.
- Mọi đề xuất sửa quy tắc đi qua form; chỉ áp dụng thay đổi đã được coach duyệt.
- Ghi số liệu cụ thể; giữ chung tên clip, ID export, phiên bản guideline và mã form.
- Nếu nhóm trễ Round 1, giảm clip riêng; không bỏ hai overlap clip hoặc Task 4/5.

