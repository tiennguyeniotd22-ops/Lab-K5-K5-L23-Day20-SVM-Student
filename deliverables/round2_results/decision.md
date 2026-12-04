# Memo quyết định QA — Round 2

1. Nhóm teamA; Guideline v1; dữ liệu theo sources.csv, xác minh bằng hồ sơ nhóm.
2. Mẫu 60; lỗi nặng 0; lỗi chính 49 (81.7%); lỗi nhẹ 2; đạt 9. QCD-25 thiếu/không hợp lệ 0/0; QCD-26 0; QCD-27 0.
3. F1 v0 → v1: c02: 0.679 → 0.947; c08: 0.200 → 1.000. Các chỉ số còn lại xem iaa_report.md.
4. Quyết định: **Rework** — Lỗi chính chiếm 81.7%, vượt 5%.
5. Rủi ro: 4 ca mơ hồ; cần đối chiếu ảnh thực tế để xác nhận flicker, track, quyền nguồn và quyền riêng tư.
