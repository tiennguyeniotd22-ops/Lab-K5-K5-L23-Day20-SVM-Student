# Round 2 — checklist reviewer (teamA)

Nguồn: `teamA_round2.bundle`, commit `fc049c00f12d5b6b047ac8fab34d48832136f90f`. Bản XML Round 2 được AI hỗ trợ và chưa được reviewer xác nhận. Nhánh này chỉ chứa checklist trích từ bundle; 6 XML và báo cáo Round 2 được gửi riêng trong ZIP, chưa có trên nhánh main.

| Mã | Clip/frame | Kiểm tra | Hành động tạm trong bundle |
|---|---|---|---|
| R2-Q1 | c02 f00–f09 | Biển cấm tròn đỏ cạnh trụ trắng và vạch sơn ngang lối vào sảnh: thuộc phạm vi gán hay ngoài đường chính? | Chưa thêm, chờ xác nhận. |
| R2-Q2 | c02 f00–f03 | Điểm kết thúc đầu xa của road_curb phải (track 1) bị ô tô che; A/B lệch khoảng 14–22 px, độ lệch trung bình 5.36 px. | Giữ A/B, occluded=1 tại f00–f04. |
| R2-Q3 | c08 f00–f19 | Biển P.130 11.2 × 10.9 px, biển phụ 10.5 × 4.4 px, biển chỉ dẫn làn 18.4 × 10.5 px: kiểm tra quy tắc 16 × 16 px và ngoại lệ. | Giữ P.130 và biển chỉ dẫn làn; bỏ biển phụ. |
| R2-Q4 | c08 f00–f19 | Đèn phụ giữa đường, track 6 Round 1: xác nhận màu đỏ, che khuất và có cần giữ track. | Giữ hai đèn; occluded=1 cho đèn phụ. |

## QC2
- Kiểm tra 60 mẫu trên 8 clip riêng c01, c03–c07, c09, c10; kết quả tự động trong bundle: 49/60 lỗi chính (81.7%), 2/60 lỗi nhẹ (3.3%).
- Rà 56/69 track được báo cáo thiếu thuộc tính bắt buộc; xác nhận trực tiếp trên ảnh.
- Chốt hai bản team-gold sau review; kiểm QCD-25–27, cập nhật QC2 và memo. Quyết định hiện tại: Rework; không tự động chuyển Release.

## File cần mở trong ZIP Round 2
`deliverables/round2_exports/c02_a.xml`, `c02_b.xml`, `c02_gold.xml`, `c08_a.xml`, `c08_b.xml`, `c08_gold.xml` và `deliverables/round2_results/`.
