# Memo quyết định QA

Nhóm: … · Guideline: … · Ngày: … · Dữ liệu: … clip / … frame

**Quyền nguồn:** Ghi giấy phép hoặc phản hồi chấp thuận đã kiểm tra, nơi lưu minh chứng và các mục còn chờ. Việc gửi yêu cầu xin phép không đồng nghĩa với việc đã được chấp thuận.

Mẫu kiểm: … nhãn (≥ 60) · lỗi nặng: … · lỗi chính: …% · lỗi nhẹ: … · lỗi dữ liệu (`QCD-25…27`): …

Đồng thuận (2 overlap clip `c02`, `c08`): F1 `0.679` / `0.200` → … · Cohen's κ N/A → … · ID switch `0` / `0` → …

Quyết định QC nhãn: **Release / Hold / Rework** — lý do: …

Trạng thái sẵn sàng nộp: … *(tách riêng quyền nguồn, quyền riêng tư, Drive và biểu mẫu cuối buổi khỏi kết quả QC nhãn).*

Rủi ro còn lại: …

---

## Quy tắc quyết định (xét đúng theo thứ tự trong `Lab_Day_20.html`)

1. Mẫu kiểm `< 60` nhãn → kiểm thêm cho đủ.
2. Có từ `1` lỗi nặng trở lên → **Rework** *(riêng `QCD-25` do thiếu thông tin/minh chứng nguồn → **Hold**; nguồn không hợp lệ → loại/thay clip rồi kiểm lại)*.
3. Lỗi chính vượt `5%` số nhãn đã kiểm → **Rework**.
4. Còn ca chưa rõ đang chờ coach duyệt (hoặc còn lỗi `QCD-26`/`QCD-27` chưa sửa) → **Hold**.
5. Đạt toàn bộ điều kiện trên → **Release**.
