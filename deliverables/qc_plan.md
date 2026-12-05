# Kế hoạch kiểm tra chất lượng (QC) — teamA

Tài liệu này mô tả mã lỗi, cách lấy mẫu Phiếu QC 2 và quy tắc quyết định **Release / Hold / Rework** theo mục **6–7** của hướng dẫn bài lab (`Lab_Day_20.html`). Chỉ ghi kết quả đã kiểm tra trực tiếp trên nhãn và hình ảnh vào `qc2_sheet.csv` và `decision.md`.

**Giới hạn của công cụ:** `lab.finalize_round2` nhận các cờ QCD qua tham số dòng lệnh; công cụ không tự kiểm tra giấy phép nguồn, Drive hay ảnh ngoài Git. Ghi rõ trong memo nếu người rà soát chưa xác nhận các cờ này.

## 1. Bảng mã lỗi video và dữ liệu

Ngoài các mã `QC1-01…QC1-12` (Day 11) và `QC2-13…QC2-20` (Day 20), áp dụng 7 mã mở rộng sau:

| Mã | Nhóm | Nội dung kiểm tra | Mức lỗi | Công cụ / cách kiểm |
|---|---|---|---|---|
| `QCV-21` | ID | Một vật giữ một ID suốt clip; không gộp hai vật vào cùng ID | Chính (`major`) | `lab.check_tracks` + xem clip |
| `QCV-22` | Thuộc tính | Thuộc tính ổn định, chỉ đổi khi ngoài thực tế đổi; không flicker | Chính (`major`) | `lab.check_tracks` (gắn cờ A→B→A) + đối chiếu clip |
| `QCV-23` | Hình vẽ | Polyline/polygon không giật quá `10 px` giữa 2 frame liền nhau nếu không do xe di chuyển | Nhẹ (`minor`) | `lab.check_tracks` + rà keyframe/nội suy |
| `QCV-24` | Vòng đời track | Track bắt đầu/kết thúc đúng lúc; vật bị che đánh dấu `occluded` | Chính (`major`) | Xem frame xuất hiện, che khuất và `outside` |
| `QCD-25` | Nguồn | Mỗi clip có dòng `sources.csv` với nguồn và giấy phép/đồng ý hợp lệ | Nặng (`critical`) | `lab.check_dataset` + rà minh chứng nguồn |
| `QCD-26` | Quyền riêng tư | Ảnh đưa ra ngoài nhóm (slide, form, bảng chung) đã làm mờ biển số, mặt người và che tọa độ GPS | Chính (`major`) | Kiểm tra thủ công 100% ảnh chia sẻ |
| `QCD-27` | Quy cách | Đủ 20 ảnh JPG/clip, rộng `1280 px`, tên/thứ tự đúng, không trùng frame | Nhẹ (`minor`) | `lab.check_dataset` + xem contact sheet |

*Lưu ý:* Script chỉ gợi ý các điểm cần kiểm tra. Người rà soát phải xem clip hoặc ảnh trực tiếp trước khi xác nhận lỗi. Việc gửi bình luận xin phép không thay thế giấy phép hoặc phản hồi chấp thuận nguồn.

## 2. Cách lấy mẫu Phiếu QC 2 (Task 6)

- Sử dụng mẫu [`templates/qc2_sheet.csv`](../templates/qc2_sheet.csv) với đủ 10 cột; chỉ tính các dòng đã thực sự kiểm tra.
- **Kích thước mẫu tối thiểu:** **60 nhãn** lấy từ **8 clip riêng** (`c01`, `c03`–`c07`, `c09`, `c10`), phân bổ khoảng 7 nhãn/clip (`56` nhãn) cộng thêm 4 nhãn từ 4 clip khác nhau để đủ 60.
- Trải đều các lớp (`lane`, `road_curb`, `crosswalk`, `traffic_light`, `traffic_sign`), đầu/giữa/cuối track và cả cảnh dễ lẫn cảnh khó (như `c01` ban đêm, `c05` hẻm nhỏ, `c04` nhiều biển).
- Người rà soát không tự chấm clip mình vừa gán; cần ghi `PASS`/`FAIL`, mã lỗi và ghi chú trước khi sửa nhãn.
- Kiểm tra riêng `QCD-25…27` trên toàn bộ `sources.csv`, thư mục `frames/` và các ảnh đưa vào slide/form.

## 3. Quy tắc quyết định QA (xét đúng theo thứ tự)

| Thứ tự | Điều kiện | Quyết định |
|---:|---|---|
| 1 | Mẫu kiểm `< 60` nhãn | **Hold** — kiểm thêm cho đủ 60 nhãn |
| 2 | Có từ `1` lỗi nặng (`critical`) trở lên *(riêng `QCD-25` do thiếu thông tin/minh chứng nguồn → **Hold**; nguồn không hợp lệ → loại/thay clip)* | **Rework** *(hoặc **Hold** nếu thiếu thông tin nguồn)* |
| 3 | Tỷ lệ lỗi chính (`major`) `> 5%` số nhãn đã kiểm *(ví dụ: 3/60 = 5,0% đạt; 4/60 = 6,7% vượt ngưỡng)* | **Rework** |
| 4 | Còn ca mơ hồ chưa được người rà soát/coach chốt theo quy trình, hoặc còn lỗi riêng tư (`QCD-26`) / quy cách (`QCD-27`) chưa sửa | **Hold** |
| 5 | Đạt toàn bộ điều kiện trên | **Release** |

## 4. Các lệnh kiểm tra nhanh

```bash
# Kiểm tra nguồn và quy cách bộ ảnh (chạy ở thư mục có raw/, frames/, contact_sheet.jpg)
python3 -m lab.check_dataset --root . --team teamA --expected-overlaps 2

# Kiểm tra gợi ý QCV-21…24 cho một file CVAT for video 1.1
python3 -m lab.check_tracks deliverables/cvat_export/teamA_c02_vutuyettrinh.xml --output track_qc_c02.md

# Đo đồng thuận IAA trên cặp overlap
python3 -m lab.iaa_video \
  deliverables/cvat_export/teamA_c02_vutuyettrinh.xml \
  deliverables/cvat_export/teamA_c02_letrungsang.xml \
  --iou 0.5 --output deliverables/iaa_c02_v0.md --json deliverables/iaa_c02_v0.json

# So với team-gold và gợi ý quyết định QA (chỉ nhập số liệu thực tế từ QC2)
python3 -m lab.gold_compare team_gold.xml annotator.xml \
  --sample-size 60 --critical-errors 0 --major-errors 2 --ambiguous-cases 0 \
  --source-missing 0 --source-invalid 0 --privacy-errors 0 --format-errors 0 \
  --output gold_compare.md
```
