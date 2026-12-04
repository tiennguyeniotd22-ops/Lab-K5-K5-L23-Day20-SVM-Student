# So sánh team-gold và quyết định QA

**Team-gold:** `deliverables/cvat_export/teamA_c08_team-gold.xml`  
**Annotator:** `deliverables/cvat_export/teamA_c08_letrungsang.xml`

## So sánh nhãn với team-gold

| Chỉ số | Kết quả |
| --- | --- |
| F1 micro (IoU ≥ 0.50) | 0.500 |
| Cohen's κ theo thuộc tính | chưa có thuộc tính khớp |
| ID switch | 0 |
| Độ lệch polyline trung bình | 0.00 px |

## QA mẫu theo Phiếu QC 2

| Số nhãn mẫu | Lỗi nặng | Lỗi chính | Tỷ lệ lỗi chính | Ca mơ hồ | QCD-25 thiếu/không hợp lệ | QCD-26 riêng tư | QCD-27 quy cách |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60 | 0 | 49 | 81.7% | 4 | 0/0 | 0 | 0 |

**Quyết định: Rework.** Lỗi chính chiếm 81.7%, vượt 5%.

Ghi chú theo thứ tự trong lab: mẫu < 60 → kiểm thêm; QCD-25 thiếu thông tin → Hold; nguồn không được phép → loại/thay clip rồi kiểm tra lại; ≥ 1 lỗi nặng khác → Rework; lỗi chính > 5% → Rework; lỗi riêng tư/quy cách hoặc ca mơ hồ còn lại → Hold; các trường hợp còn lại → Release. Nhập số liệu từ QA sheet và `dataset_check.md`; công cụ không tự chấm mức độ lỗi.
