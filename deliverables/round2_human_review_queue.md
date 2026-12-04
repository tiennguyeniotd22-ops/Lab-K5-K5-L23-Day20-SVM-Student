# Danh sách chờ reviewer xác nhận — Round 2 (teamA)

Tài liệu này ghi nhận bằng chứng hiện có trong bundle, kết quả kiểm cấu trúc từ XML và các bước reviewer còn phải xác nhận trực tiếp trên ảnh trước khi chốt Release. Trợ lý AI đã hỗ trợ rà hồ sơ, XML và montage ảnh ở mức sơ bộ; đây không phải xác nhận hay chữ ký của thành viên nhóm. Không có biên bản reviewer hoặc coach approval đính kèm trong bundle.

## 1. Hạng mục đã có bằng chứng và trạng thái reviewer

| Hạng mục | Trạng thái xác nhận | Chi tiết |
|---|---|---|
| 10 clip / 200 frame và nguồn | **QCD-25 chưa đạt** | `sources.csv` ghi 10 URL YouTube và yêu cầu xin phép; không có phản hồi chấp thuận/giấy phép. Clip `c05` cũng chỉ ghi đã gửi yêu cầu, chưa có chấp thuận. |
| Review Task 2 pre-label trên `c03` (Job `#16`) | **Con người đã xác nhận** | Reviewer trực tiếp sửa trên CVAT (`69` → `60` track: giữ `31`, sửa `19`, xoá `19`, bỏ sót `10`, ID switch `0`). |
| Sáu XML Round 2 (`c02_a/b/gold.xml`, `c08_a/b/gold.xml`) và IAA v1 | **Có trong bundle; reviewer chưa chốt** | `lab.finalize_round2` tính lại chỉ số từ các XML trong bundle. Sáu tệp khác nhau; reviewer cần xem ảnh, chốt team-gold và xác nhận bốn ca dưới đây. |
| Mẫu QC2 trên 8 clip riêng (`deliverables/qc2_sheet.csv`) | **Rà sơ bộ ảnh; chưa có chữ ký reviewer nhóm** | Montage các frame mẫu cho thấy 49/60 thiếu thuộc tính bắt buộc trong XML (`QCV-22`, 81.7%). Chín dòng PASS nhìn hợp lý ở ảnh thu nhỏ nhưng vẫn cần xác nhận full-size. Hai cờ `QCV-23` nằm ở `c05`; góc nhìn thay đổi nhanh khi xe tiến trong hẻm nên chưa kết luận là lỗi hình học nếu chưa xem clip. |
| QCV-22 bổ sung ở `c05` | **Nghi vấn sai lớp; cần coach/reviewer chốt** | Hai track `lane` trong các frame mẫu bám theo mép hẻm không thấy vạch sơn. Nên xác nhận đổi sang `road_curb` hay bỏ track; chưa sửa XML khi chưa có quyết định. |
| Google Form / Guideline v1 | **Chưa được duyệt** | `guideline_change_requests.csv` ghi bản nháp; form chưa gửi. Chỉ coi v1 là áp dụng thử cho phân tích trong bundle. |

## 2. Bốn ca chưa chắc chắn cần Reviewer xác nhận trực tiếp trên ảnh (`--ambiguous-cases 4`)

Các mô tả dưới đây là dấu hiệu trong hồ sơ Round 2, chưa phải quyết định cuối; reviewer cần xem ảnh gốc/clip ở kích thước đầy đủ.

| Mã ca | Clip / Frame | Đối tượng | Dấu hiệu ghi nhận; lý do cần xác nhận | Hành động tạm trong Round 2 |
|---|---|---|---|---|
| `R2-Q1` | `c02` f00–f09 | Biển báo tròn đỏ cạnh trụ trắng bên phải & vạch qua đường mờ ở lối vào sảnh | Trong khung hình bên phải có một biển cấm tròn đỏ nhỏ gần trụ trắng và vạch sơn ngang lối rẽ vào sảnh trung tâm thương mại; cả 2 annotator Round 1 đều không gán. Cần reviewer chốt có thuộc lòng đường chính cần gán hay nằm ngoài phạm vi (lối vào nội khu). | Chưa tự thêm vào `c02` Round 2 để không suy diễn vượt phạm vi; chờ reviewer chốt. |
| `R2-Q2` | `c02` f00–f03 | Điểm kết thúc đầu xa của `road_curb` bên phải (`track 1`) | Xe ô tô đỗ bên phải che phần đầu xa của bó vỉa (`f00–f03`), khiến bản A dừng sớm hơn bản B (~14–22 px ở đoạn bị che), làm độ lệch trung bình toàn clip `c02` còn `5.36 px` (vượt nhẹ ngưỡng `5 px`). Cần reviewer xác nhận mốc kết thúc chuẩn khi bó vỉa bị xe đỗ che. | Giữ nguyên ranh giới độc lập của A/B và đặt `occluded=1` tại `f00–f04`; ghi nhận thực tế `5.36 px`. |
| `R2-Q3` | `c08` f00–f19 | Biển phụ trắng nhỏ (`track 2` Round 1, kích thước `10.5 × 4.4 px`) dưới biển P.130 | Rà sơ bộ ảnh thu nhỏ cho thấy biển phụ rất nhỏ; cần reviewer xem ảnh nguồn đủ độ phân giải để quyết định có nhận diện được loại biển hay không. Mốc `16×16 px` nằm trong đề xuất `CR-teamA-03`, chưa được coach duyệt, nên không dùng kích thước đơn lẻ làm căn cứ loại nhãn. | Giữ nguyên bản trong bundle cho đến khi reviewer xác nhận khả năng nhìn thấy/nhận diện và chốt phạm vi; nếu áp dụng mốc kích thước, cần coach duyệt đề xuất trước. |
| `R2-Q4` | `c08` f00–f19 | Đèn giao thông phụ màu đỏ ở giữa đường (`track 6` Round 1) | Ống kính đèn đỏ nhìn thấy rõ suốt 20 frame (`color = đỏ`), phần đáy đèn bị mũ bảo hiểm xe máy che một phần (`occluded = 1`). Cần reviewer xác nhận có giữ đèn phụ này trong `team-gold` hay chỉ giữ đèn chính bên phải. | Giữ cả 2 đèn (`color = đỏ`), bật `occluded = 1` cho đèn phụ trong Round 2 & `team-gold`. |

## 3. Việc còn lại để gỡ `Hold` / `Rework` trước khi xét `Release`

1. **Sửa lỗi thuộc tính và nhãn lớp trên 8 clip riêng trong CVAT** (`56/69` track thuộc `lane`, `traffic_light`, `traffic_sign` đang để trống `""`). Hai track `lane` trong `c05` cần xem lại vì hình dạng theo mép hẻm không có vạch sơn rõ. Sau đó export lại và để reviewer kiểm trực tiếp 60 mẫu trong `qc2_sheet.csv` (mục tiêu lỗi chính `≤ 5%`, tức `≤ 3/60`).
2. **Xác nhận 4 ca `R2-Q1`…`R2-Q4`** ở bảng trên và chốt bản `team-gold` trên CVAT.
3. **Giải quyết QCD-25 cho cả 10 clip:** đính kèm giấy phép/chấp thuận hợp lệ hoặc thay nguồn; yêu cầu đã gửi chưa phải là đồng ý. Sau đó coach/reviewer cần xem an toàn nguồn và riêng tư (`QCD-26`) trước khi chia sẻ ảnh.
4. **Chỉ sau khi reviewer xác nhận**, cập nhật người kiểm tra và kết quả trong `qc2_sheet.csv`, chạy lại tổng hợp và ghi quyết định theo thứ tự ưu tiên của Lab. Không ghi các cờ script như xác nhận người.
