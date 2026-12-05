# Báo cáo QC2 tạm thời — c02 (đã được thay thế)

> Báo cáo này ghi lại một lần kiểm tra trước khi hoàn tất Round 2: 49 lỗi chính và 4 ca còn chờ duyệt. Không dùng các số liệu hoặc quyết định bên dưới làm kết quả cuối. Xem [`decision.md`](decision.md) và [`round2_results/`](round2_results/) để biết kết quả Round 2 sau cùng.

**Team-gold:** `deliverables/cvat_export/teamA_c02_team-gold.xml`  
**Annotator:** `deliverables/cvat_export/teamA_c02_letrungsang.xml`

## So sánh nhãn với team-gold

| Chỉ số | Kết quả |
| --- | --- |
| F1 micro (IoU ≥ 0.50) | 0.679 |
| Cohen's κ theo thuộc tính | chưa có thuộc tính khớp |
| ID switch | 0 |
| Độ lệch polyline trung bình | 7.28 px |

## QA mẫu theo Phiếu QC 2

| Số nhãn mẫu | Lỗi nặng | Lỗi chính | Tỷ lệ lỗi chính | Ca mơ hồ | QCD-25 thiếu/không hợp lệ | QCD-26 riêng tư | QCD-27 quy cách |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60 | 0 | 49 | 81.7% | 4 | 0/0 | 0 | 0 |

**Quyết định: Rework.** Lỗi chính chiếm 81.7%, vượt 5%.

Áp dụng các ngưỡng theo thứ tự: nếu có dưới 60 mẫu thì kiểm thêm; nếu QCD-25 thiếu minh chứng thì giữ Hold; nếu nguồn không hợp lệ thì thay clip và kiểm tra lại; từ một lỗi nặng trở lên hoặc tỷ lệ lỗi chính trên 5% thì Rework; còn lỗi riêng tư, quy cách hoặc ca mơ hồ chưa xử lý thì Hold. Chỉ kết luận Release khi các điều kiện còn lại đều đạt. Số liệu được nhập từ phiếu QC và `dataset_check.md`; công cụ không tự xác định mức độ lỗi.
