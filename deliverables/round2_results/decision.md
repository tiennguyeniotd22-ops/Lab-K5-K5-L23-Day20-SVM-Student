# Memo quyết định QA — Round 2

1. Nhóm teamA; Guideline v1 là bản thử nghiệm; form chưa gửi và chưa có coach approval đính kèm.
2. QC2 có 60 dòng: 49 lỗi chính `QCV-22` (81.7%), 2 cờ hình học `QCV-23`, 9 dòng PASS theo kiểm tra cấu trúc. Chưa có reviewer xác nhận trên ảnh.
3. QCD-25 thiếu giấy phép/chấp thuận cho 10/10 clip; `privacy_errors` chưa được reviewer kiểm tra. Xem `../decision.md` và `../round2_human_review_queue.md`.
4. Quyết định tổng thể: **Hold** theo QCD-25. Chất lượng nhãn riêng: **Rework** vì lỗi chính chiếm 81.7%, vượt 5%.
5. Reviewer còn phải kiểm đủ 60 mẫu trên ảnh, xem hai cờ QCV-23, chốt 4 ca mơ hồ, rà quyền riêng tư và xác nhận nguồn.
