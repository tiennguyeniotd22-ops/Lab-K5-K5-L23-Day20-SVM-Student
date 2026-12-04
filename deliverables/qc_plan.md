# Kế hoạch QC chung — Day 20

Tài liệu này mô tả quy trình chung của lớp; không phải báo cáo kết quả QC teamA. TeamA hiện có 12 task CVAT ở Annotation mode trên 200 frame duy nhất, với hai cặp overlap: c02 Task 2/13 và c08 Task 10/14. Trạng thái thật, phân công và ngoại lệ nằm trong [TEAM_ASSIGNMENT.md](../TEAM_ASSIGNMENT.md), [Guideline v0 teamA](guideline_v0.md), [báo cáo pre-label](prelabel_report.md) và [README deliverables](README.md). Không dùng checklist track/IAA dưới đây để suy ra kết quả teamA.

Ngưỡng và mã lỗi chung theo README, `templates/qc_codes.csv`, `templates/decision.md` và `lab/gold_compare.py`. Chỉ ghi số liệu/coach approval sau khi có bằng chứng thực tế.

## 1. Checklist và mã lỗi
| Mã | Mức | Kiểm tra | Cách kiểm/xử lý |
|---|---|---|---|
| QCV-21 | major | Một vật một ID, không gộp hai vật | check_tracks + xem clip; xác nhận đứt/gộp ID rồi sửa. |
| QCV-22 | major | Thuộc tính ổn định, không flicker giả | check_tracks gắn cờ A→B→A; xem biến đổi thật trước khi sửa. |
| QCV-23 | minor | Polyline/polygon không nhảy >10 px nếu không do camera | check_tracks + xem frame liền kề; sửa keyframe/nội suy nếu lệch thật. |
| QCV-24 | major | Vòng đời track đúng, occluded đúng | Xem frame xuất hiện/biến mất/che khuất và outside; không tự coi re-entry là lỗi. |
| QCD-25 | critical | Nguồn/quyền sử dụng từng clip hợp lệ | check_dataset + xác minh giấy phép/đồng ý thật; thiếu nguồn Hold, không phép loại/thay. |
| QCD-26 | major | Ảnh chia sẻ làm mờ biển số, mặt người và che GPS | Kiểm thủ công toàn bộ ảnh chia sẻ; sửa trước Release. |
| QCD-27 | minor | 20 JPG/clip, rộng 1280 px, tên/thứ tự đúng, không trùng frame | check_dataset + xem contact sheet; sửa và kiểm lại. |

Kiểm thêm theo guideline: đúng lớp, hình học, đủ nhãn, không trùng nhãn, không gán ngoài phạm vi. Ghi sai khác cụ thể vào notes/edge_cases; không tự đặt mã QC hoặc mức lỗi ngoài bảng chính thức, hỏi coach nếu cần. Cờ script không phải lỗi đã xác nhận.

## 2. Trình tự QC
1. Task 0: kiểm toàn bộ nguồn và frame; 10 video khác nhau, 20 frame/clip, 4 loại cảnh mỗi loại ≥2, đúng 2 overlap. Video ngang ≥720p, không tua nhanh/rung mạnh/tai nạn/logo che >10%; không quay khi lái xe. Không tạo task nếu nguồn chưa hợp lệ. Mốc 10:05: 8–9 clip ghi ngoại lệ, dưới 8 dùng dự phòng coach theo README; không giảm overlap.
2. Task 1: thử 3 frame, ghi ≥3 điểm chưa rõ, khóa v0. Task 2: quy trình chung chạy pre-label 1 clip riêng; review ≥10 đơn vị nhãn (shape/frame trong image mode hoặc track trong video mode), ghi accept/edit/delete/missed. Chỉ tính ID switch khi export có track thời gian; ghi chỗ bỏ sót khi có bằng chứng.
3. Task 3–4: 2 annotator gán độc lập cả 2 overlap clip trước clip riêng; lưu export v0 bất biến, chạy IAA từng clip, không xem nhãn của nhau trước Task 5.
4. Task 5: ghi ≥5 edge case thật; A = người gán sai, B = quy tắc mơ hồ, C = ảnh khó, D = lỗi dữ liệu. Gửi ≥3 form có bằng chứng, cần ≥1 form được coach duyệt theo rubric. Chỉ cập nhật v1/changelog bằng form được duyệt. Không tự tạo phê duyệt.
5. Task 6: đổi vai, sửa theo v1; đo lại IAA trên đúng hai overlap và cùng cặp annotator để so sánh (phối hợp coach nếu đổi người); tạo team-gold riêng sau adjudication, không dùng gold thay thế nhãn độc lập. QC2 lấy ≥60 nhãn từ clip riêng; rà QCD-25..27 toàn bộ nguồn/frame và ảnh chia sẻ.

## 3. Lấy mẫu QC2
- Dùng templates/qc2_sheet.csv, giữ nguyên 10 cột. Đơn vị đề xuất: một nhãn tại một frame, khóa clip_id + frame + track_id (ghi nhất quán frame CVAT bắt đầu 0, tên ảnh bắt đầu 001).
- Với 8 clip riêng, lấy 7 nhãn/clip (=56), thêm 4 nhãn từ 4 clip khác nhau để đủ 60; trải đều các lớp, đầu/giữa/cuối track, ưu tiên cả cảnh khó và cảnh bình thường. Nếu clip thiếu nhãn, lấy bổ sung ở clip khác và ghi lại phân bổ. Có thể chọn ngẫu nhiên phân tầng với seed cố định, tránh chỉ lấy nhãn đẹp hoặc lặp cùng một track quá nhiều.
- Reviewer kiểm hình ảnh và frame lân cận, ghi PASS/FAIL, mã lỗi, severity, notes, checked_by; ghi đủ mọi phát hiện trong notes và thống nhất cách đếm với coach. Đề xuất mỗi nhãn kiểm đếm một lần theo mức lỗi cao nhất để không tăng giả mẫu; báo thêm số lỗi theo mã. Các dòng trống không tính vào mẫu. QCD ghi riêng theo clip/ảnh, không nhân số lỗi nguồn vào mẫu nhãn.
- Không sửa trước khi ghi nhận lỗi; lưu QC trước/sau riêng và kiểm lại các nhãn đã sửa. Không tự chấm phần nhãn mình vừa gán; đổi reviewer hoặc kiểm chéo.

## 4. Quyết định QA (thứ tự của gold_compare)
| Điều kiện | Quyết định |
|---|---|
| Mẫu <60 | Hold, kiểm thêm |
| Thiếu thông tin nguồn | Hold |
| Nguồn không được phép | Hold, loại/thay theo quy định coach và kiểm lại |
| Có lỗi nặng khác | Rework |
| Lỗi chính / số nhãn kiểm >5% | Rework |
| Còn lỗi riêng tư/quy cách hoặc ca chưa duyệt | Hold, sửa/xác nhận |
| Các điều kiện còn lại đều đạt | Release |

Ví dụ minh họa ngưỡng (không phải số liệu nhóm): 3/60 = 5% đạt ngưỡng major; 4/60 = 6,67% vượt ngưỡng. Không Release nếu còn điều kiện Hold/Rework khác. F1 chất lượng ≥0,85 đạt tối đa phần F1 rubric, không thay thế điều kiện QA. Memo ghi số liệu thực tế, IAA v0→v1, quyết định, lý do và rủi ro.

## 5. Lệnh PowerShell (chạy ở thư mục repo)
Thay teamA bằng mã thực, tên XML bằng file thực; output để vùng làm việc riêng. Chưa chạy trên dữ liệu thật.
```powershell
python --version
ffmpeg -version
ffprobe -version
python -m lab.make_clips --help
python -m lab.check_dataset --help
python -m lab.check_tracks --help
python -m lab.prelabel_acceptance --help
python -m lab.iaa_video --help
python -m lab.gold_compare --help
# Sau khi sources.csv hợp lệ và video đã sẵn sàng:
python -m lab.make_clips prepare --sources sources.csv --team teamA
python -m lab.check_dataset --root . --team teamA
# Sau khi có export XML thật:
python -m lab.check_tracks cvat_export/teamA_c03_ann1.xml --output track_qc_c03.md
python -m lab.iaa_video cvat_export/teamA_c01_ann1.xml cvat_export/teamA_c01_ann2.xml --iou 0.5 --output iaa_c01_v0.md --json iaa_c01_v0.json
```
Lặp IAA c02 và v1, lưu output riêng; so F1, kappa, polyline px, ID switch, flicker. Dùng gold_compare với số mẫu/lỗi lấy từ QC2 thật, không chạy với số giả để nộp.

## 6. Việc làm ngay khi chưa có data
- Chuẩn bị thư mục Drive riêng và mẫu sources.csv; để trống các trường chưa xác minh, không giữ scene mẫu như dữ liệu thật. Thống nhất mã nhóm, phân công 2 overlap và 8 clip riêng.
- Kiểm Python/FFmpeg/CVAT; chuẩn bị cấu hình 4–5 lớp và thuộc tính theo Road v2.0/schema lớp, chưa tạo task thật nếu thiếu nguồn; chuẩn bị model pre-label phù hợp lớp và phương án dự phòng.
- Sao chép mẫu QC2, edge_cases, guideline_change_requests, changelog, IAA, prelabel_report, decision và present_outline vào Drive nhóm; để trống kết quả.
- Chuẩn bị Google Form thay đổi guideline và 5 slide khung; chưa ghi số liệu, ảnh, quyết định hay coach approval.
- Khi có contact sheet: xác nhận lớp, pilot 3 frame, chọn overlap, rồi thực hiện Task 2–7.

Không commit raw, ảnh riêng tư, export chứa thông tin cá nhân, nguồn có GPS/PII hoặc token. Gói nộp cuối theo deliverables/README.md trên Drive.
