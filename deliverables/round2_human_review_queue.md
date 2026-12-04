# Danh sách kiểm chứng & xác nhận của con người — Round 2 (teamA)

Tài liệu này phân tách minh bạch **phần AI đã hỗ trợ tự động từ ảnh/XML thực tế**, **phần con người đã xác nhận** và **các ca chưa chắc chắn cần reviewer xác nhận trực tiếp trên hình ảnh** trước khi chốt Release.

## 1. Phân tách trách nhiệm: Con người xác nhận vs. AI hỗ trợ

| Hạng mục | Trạng thái xác nhận | Chi tiết |
|---|---|---|
| Dữ liệu 10 clip (200 frame), ngoại lệ nhiều clip cùng nguồn, đổi vai Round 2, không cần coach duyệt form riêng | **Con người đã xác nhận** | Xác nhận của nhóm trưởng / điều phối lab; giữ nguyên toàn bộ dữ liệu gốc & Round 1 (`deliverables/cvat_export/`, `iaa_*_v0.*`). |
| Review Task 2 pre-label trên `c03` (Job `#16`) | **Con người đã xác nhận** | Reviewer trực tiếp sửa trên CVAT (`69` → `60` track: giữ `31`, sửa `19`, xoá `19`, bỏ sót `10`, ID switch `0`). |
| Bản Round 2 (`c02_a/b/gold.xml`, `c08_a/b/gold.xml`) và IAA v1 (`lab.finalize_round2`) | **AI hỗ trợ (chờ reviewer xác nhận)** | Đối chiếu trực tiếp 40 ảnh gốc `c02` & `c08` trong vùng riêng tư (không công khai ảnh); giữ riêng hình học từng annotator (không sao chép `team-gold` thành A và B). |
| Kiểm tra mẫu 60 nhãn QC2 trên 8 clip riêng (`deliverables/qc2_sheet.csv`) | **Lỗi phát hiện tự động (chờ reviewer xác nhận trên ảnh)** | Phát hiện tự động `49/60` (`81.7%`) lỗi chính `QCV-22` (thiếu thuộc tính bắt buộc trong XML sống của 8 clip riêng) và `2/60` (`3.3%`) lỗi nhẹ `QCV-23`. |

## 2. Bốn ca chưa chắc chắn cần Reviewer xác nhận trực tiếp trên ảnh (`--ambiguous-cases 4`)

| Mã ca | Clip / Frame | Đối tượng | Nhận định khi đối chiếu ảnh & lý do cần xác nhận | Hành động tạm trong Round 2 |
|---|---|---|---|---|
| `R2-Q1` | `c02` f00–f09 | Biển báo tròn đỏ cạnh trụ trắng bên phải & vạch qua đường mờ ở lối vào sảnh | Trong khung hình bên phải có một biển cấm tròn đỏ nhỏ gần trụ trắng và vạch sơn ngang lối rẽ vào sảnh trung tâm thương mại; cả 2 annotator Round 1 đều không gán. Cần reviewer chốt có thuộc lòng đường chính cần gán hay nằm ngoài phạm vi (lối vào nội khu). | Chưa tự thêm vào `c02` Round 2 để không suy diễn vượt phạm vi; chờ reviewer chốt. |
| `R2-Q2` | `c02` f00–f03 | Điểm kết thúc đầu xa của `road_curb` bên phải (`track 1`) | Xe ô tô đỗ bên phải che phần đầu xa của bó vỉa (`f00–f03`), khiến bản A dừng sớm hơn bản B (~14–22 px ở đoạn bị che), làm độ lệch trung bình toàn clip `c02` còn `5.36 px` (vượt nhẹ ngưỡng `5 px`). Cần reviewer xác nhận mốc kết thúc chuẩn khi bó vỉa bị xe đỗ che. | Giữ nguyên ranh giới độc lập của A/B và đặt `occluded=1` tại `f00–f04`; ghi nhận thực tế `5.36 px`. |
| `R2-Q3` | `c08` f00–f19 | Biển phụ trắng nhỏ (`track 2` Round 1, kích thước `10.5 × 4.4 px`) dưới biển P.130 | Phóng to 4× cho thấy chữ trên biển phụ hoàn toàn không đọc được ở độ phân giải 1280×720 (`10.5 × 4.4 px < 16×16 px`). Đồng thời biển `P.130` (`11.2 × 10.9 px`) nhìn rõ nhóm `biển báo cấm` nhưng nhỏ hơn ngưỡng `16×16 px`. Cần reviewer xác nhận giữ `P.130` và loại biển phụ `10.5 × 4.4 px`. | Giữ `P.130` (`biển báo cấm`) & biển chỉ dẫn làn (`18.4 × 10.5 px`, `biển chỉ dẫn`); bỏ biển phụ `10.5 × 4.4 px` theo `CR-teamA-03`. |
| `R2-Q4` | `c08` f00–f19 | Đèn giao thông phụ màu đỏ ở giữa đường (`track 6` Round 1) | Ống kính đèn đỏ nhìn thấy rõ suốt 20 frame (`color = đỏ`), phần đáy đèn bị mũ bảo hiểm xe máy che một phần (`occluded = 1`). Cần reviewer xác nhận có giữ đèn phụ này trong `team-gold` hay chỉ giữ đèn chính bên phải. | Giữ cả 2 đèn (`color = đỏ`), bật `occluded = 1` cho đèn phụ trong Round 2 & `team-gold`. |

## 3. Việc còn lại để chuyển quyết định từ `Rework` sang `Release`

1. **Điền đủ thuộc tính bắt buộc trên 8 clip riêng trong CVAT** (`56/69` track thuộc `lane`, `traffic_light`, `traffic_sign` đang để trống `""`), sau đó export lại và để reviewer kiểm tra trực tiếp trên ảnh 60 mẫu trong `qc2_sheet.csv` (mục tiêu lỗi chính `≤ 5%`, tức `≤ 3/60`).
2. **Xác nhận 4 ca `R2-Q1`…`R2-Q4`** ở bảng trên và chốt bản `team-gold` trên CVAT.
3. **Đính kèm ảnh chụp minh chứng nguồn (`QCD-25`)** và đưa đủ `frames/`, `contact_sheet.jpg`, `contact_sheets/` vào thư mục Drive nhóm (không đưa ảnh chứa PII lên GitHub công khai).
