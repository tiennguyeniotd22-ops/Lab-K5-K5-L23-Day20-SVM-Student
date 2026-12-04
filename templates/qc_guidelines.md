# Quy tắc & Quy trình Kiểm tra Chất lượng (QC) — Gán nhãn Video Đường phố Việt Nam

Tài liệu này hướng dẫn cách thực hiện kiểm tra chất lượng (QC) cho bài thực hành **Xưởng nhãn video Road/SVM** (clip 4 giây, 5 fps, 20 frame/clip, độ phân giải ngang 1280 px) trên bối cảnh đường phố Việt Nam.

---

## 1. Mục tiêu và Nguyên tắc chung

- **Mục tiêu:** Đảm bảo dữ liệu đầu vào hợp lệ về nguồn gốc/quyền riêng tư và nhãn tracking trên video đạt độ chính xác, nhất quán trước khi chốt giao nộp (`Release`).
- **Phân công kiểm tra:**
  - **Round 1:** Reviewer kiểm chéo các clip riêng, ghi nhận lỗi theo mã QC vào phiếu kiểm, **không tự ý sửa nhãn thay Annotator**. Với 2 overlap clip (`c02`, `c08`), Reviewer không xem bài làm của 2 annotator trước khi họ hoàn tất export.
  - **Round 2 (sau khi đổi vai):** Reviewer mới chịu trách nhiệm chốt `team-gold`, thực hiện kiểm mẫu **QC 2 (tối thiểu 60 nhãn)** trên các clip riêng và rà soát toàn bộ lỗi dữ liệu.
- **Nguyên tắc công cụ:** Các script tự động (`check_dataset`, `check_tracks`, `gold_compare`) chỉ đóng vai trò **gắn cờ gợi ý**. Người làm QC bắt buộc phải **mở video/frame xem trực tiếp** để xác nhận lỗi thực tế (ví dụ phân biệt rung camera với lỗi nhảy điểm).

---

## 2. Kiểm tra Dữ liệu & Quyền riêng tư (Nhóm mã `QCD`)

Thực hiện trước khi đưa ảnh lên CVAT (Task 0) và kiểm tra lại lần cuối trước khi nộp bài (Task 6).

| Mã QC | Mức độ | Nội dung kiểm tra cụ thể | Cách kiểm tra |
|---|---|---|---|
| **QCD-25** | **Nặng (Critical)** | Mỗi clip trong `sources.csv` phải có nguồn hợp lệ: `tu_quay`, `dashcam_nguoi_than` có đồng ý, hoặc video online ghi rõ Creative Commons CC BY/tương đương; đủ URL/chủ sở hữu và giấy phép/đồng ý. Việc gửi bình luận xin phép không tự chứng minh giấy phép CC; lưu ảnh chụp phản hồi/giấy phép làm minh chứng. | Chạy `python -m lab.check_dataset` + Reviewer đối chiếu `source_type`, `licence_or_consent` và minh chứng. Nếu cần ngoại lệ `owner_permission` cho video online, phải có coach xác nhận trước khi Release. |
| **QCD-26** | **Chính (Major)** | Không gán nhãn lên biển số xe, mặt người, thông tin GPS. Mọi hình ảnh đưa ra ngoài Drive riêng của nhóm (vào slide, form đề xuất, báo cáo) **bắt buộc phải làm mờ biển số/mặt người và che GPS**. | **Kiểm tra thủ công 100%** toàn bộ ảnh minh họa trước khi chia sẻ. |
| **QCD-27** | **Nhẹ (Minor)** | Đúng 20 frame/clip, chiều rộng 1280 px, đặt tên đúng thứ tự `_001.jpg` … `_020.jpg`, không có frame trùng lặp byte hoặc mờ/chói hỏng hoàn toàn. | Chạy `python -m lab.check_dataset` và xem qua `contact_sheets/`. |

---

## 3. Kiểm tra Nhãn Video & Tracking (Nhóm mã `QCV`)

Dùng `python -m lab.check_tracks <file.xml>` để rà soát nhanh các dấu hiệu bất thường, sau đó mở CVAT kiểm tra trực tiếp trên 20 frame theo 4 tiêu chí sau:

### 3.1. `QCV-21` — Tính ổn định của ID (Mức: Chính / Major)
- **Yêu cầu:** Một đối tượng vật lý giữ nguyên một `track_id` từ lúc xuất hiện đến khi rời khung hình; tuyệt đối không gộp 2 vật khác nhau vào cùng 1 ID.
- **Điểm hay sai ở đường phố VN:**
  - Tại đoạn nhiều biển báo gần nhau hoặc cột đèn đôi, annotator dễ gán nhầm ID giữa 2 biển sát nhau qua các frame.
  - Khi xe máy/ô tô chạy cắt ngang che khuất `lane` hoặc `crosswalk` trong 2–4 frame, annotator lỡ tạo track mới thay vì giữ track cũ với trạng thái `occluded`.

### 3.2. `QCV-22` — Thuộc tính theo thời gian (Mức: Chính / Major)
- **Yêu cầu:** Thuộc tính chỉ được phép thay đổi khi ngoài thực tế thay đổi; tránh hiện tượng nhấp nháy `A → B → A` (*flicker*) giữa các frame liền kề.
- **Áp dụng cho từng loại thuộc tính:**
  - `traffic_light` (`color`): Chỉ đổi khi đèn thực sự chuyển pha (`red → green → yellow`). Nếu 1 frame lẻ bị chói nắng hoặc dây điện che không nhìn rõ màu, giữ nguyên màu của frame trước đó.
  - `lane` (`style` / màu vạch): Chỉ đổi khi vạch chuyển từ nét đứt sang nét liền hoặc trắng sang vàng.
  - `traffic_sign` (`group`): Nhóm biển theo QCVN 41:2024 là thuộc tính tĩnh, giữ nguyên suốt track; phải điền giá trị hợp lệ theo guideline v0. Không bỏ thuộc tính `group`.

### 3.3. `QCV-23` — Độ mượt hình học & Nội suy keyframe (Mức: Nhẹ / Minor)
- **Yêu cầu:** Đường vẽ (`polyline`) hoặc vùng (`polygon`) không bị nhảy đột ngột **quá 10 px** giữa 2 frame liên tiếp (nếu không phải do chuyển động thật của xe quay).
- **Cách kiểm tra trên CVAT:**
  - Kiểm tra các frame trung gian được tạo từ **interpolation**: đảm bảo hai keyframe liên tiếp giữ **cùng số lượng điểm** để polyline/polygon (`road_curb`, `lane`, `crosswalk`) không bị xoắn hoặc biến dạng.
  - Với khung `box` (`traffic_light`, `traffic_sign`), hộp phải ôm sát viền vật thể, không dư quá rộng khi xe tiến lại gần.

### 3.4. `QCV-24` — Vòng đời Track & Che khuất `occluded` (Mức: Chính / Major)
- **Yêu cầu:**
  - **Bắt đầu:** Ngay tại frame đầu tiên đối tượng xuất hiện rõ trong khung hình.
  - **Kết thúc (`outside`):** Ngay khi đối tượng biến mất hoàn toàn và không còn xuất hiện trong các frame về sau. Không để sót shape hiển thị (`visible`) sau khi đã đánh dấu `outside`.
  - **Che khuất (`occluded`):** Khi bị xe cộ, cây cối che **trên 20%** diện tích/chiều dài nhưng vẫn xác định được vị trí liên tục thì giữ track và bật `occluded`. Nếu bị che khuất hoàn toàn vượt quá **5 frame liên tiếp** (1 giây) thì phải ngắt track (`outside`).

---

## 4. Điểm cần soi kỹ theo từng lớp trên Đường phố Việt Nam

1. **`road_curb` (polyline):**
   - Project không có lớp `drivable`; không tạo nhãn vùng mặt đường. Tại **hẻm nhỏ / đường không vạch**, vẽ `road_curb` dọc chân bó vỉa tiếp giáp mặt đường theo guideline hiện hành; không kéo đường sang bậc thềm hay khu vực ngoài lề.
   - Khi xe máy/ô tô che khuất đường biên, giữ đúng hình học phần nhìn thấy và dùng `occluded` theo ngưỡng của guideline.
2. **`lane` (polyline):**
   - Với đoạn vạch mờ hoặc đứt quãng tại giao lộ: đối chiếu đúng quy tắc trong `guideline_v0` (không tự ý vẽ nối suy đoán nếu vạch đã biến mất hoàn toàn trong giao lộ).
3. **`traffic_light` (box + màu):**
   - Chú ý cụm đèn mũi tên, đèn dành riêng cho xe máy hoặc đèn bị tán cây/dây điện che một phần ở ngã tư Việt Nam.
4. **`traffic_sign` (box + `group`):**
   - Kiểm tra để chắc chắn annotator **không gắn nhầm** biển quảng cáo, bảng hiệu cửa hàng, băng rôn bên đường vào lớp `traffic_sign`.
   - Biển quá nhỏ ở xa bị mờ nhòe khi resize về 1280 px thuộc *vùng không gán* thì không chấm thiếu nhãn nếu đã quy định trong guideline.
5. **`crosswalk` (polygon):**
   - Tại ngã tư đông xe máy dừng chờ đèn đỏ đè lên vạch đi bộ, kiểm tra kỹ việc giữ ID ổn định và bật/tắt `occluded` đúng ngưỡng 20%.

---

## 5. Quy trình lấy mẫu QC 2 & Chốt quyết định (Release / Hold / Rework)

### Bước 1: Lấy mẫu kiểm tra (Task 6)
- Lấy ngẫu nhiên **tối thiểu 60 nhãn** từ các clip riêng (phủ đều cả 5 lớp chính và các loại cảnh khác nhau).
- Điền kết quả từng nhãn vào file [qc2_sheet.csv](qc2_sheet.csv): ghi rõ `clip_id`, `frame`, `track_id`, `label`, `qc_code` (nếu có lỗi), `severity` (`minor`/`major`/`critical`), `result` (`pass`/`fail`) và người kiểm tra.

### Bước 2: Chạy đối chiếu Gold & Tổng hợp số liệu
- Chạy `python -m lab.gold_compare` để tính F1 so với `team-gold` và truyền số liệu lỗi thực tế từ `qc2_sheet.csv`:
  ```powershell
  python -m lab.gold_compare cvat_export/teamA_c01_team-gold.xml cvat_export/teamA_c01_ann1.xml `
    --sample-size 60 --critical-errors 0 --major-errors 0 --ambiguous-cases 0 `
    --source-missing 0 --source-invalid 0 --privacy-errors 0 --format-errors 0 `
    --output gold_compare.md
  ```

### Bước 3: Áp ngưỡng ra quyết định vào `decision.md`
Áp dụng **đúng theo thứ tự ưu tiên** sau:

1. **Chưa đủ mẫu (< 60 nhãn):** Chưa được kết luận → phải kiểm thêm cho đủ 60 nhãn.
2. **Có lỗi nặng (`Critical`):**
   - Nếu `QCD-25` thiếu thông tin nguồn → **Hold** (bổ sung thông tin nguồn).
   - Nếu `QCD-25` dùng nguồn không hợp lệ (quay khi lái xe, không có CC/đồng ý) → **Loại/thay clip**, giữ **Hold** đến khi xử lý xong.
   - Nếu có lỗi nặng khác ($\ge 1$ lỗi) → **Rework**.
3. **Lỗi chính (`Major`) vượt 5% số nhãn kiểm** (ví dụ kiểm 60 nhãn mà có $\ge 4$ lỗi `major`, tức $> 5\%$) → **Rework**.
4. **Còn lỗi riêng tư/quy cách (`QCD-26`, `QCD-27`) chưa sửa hoặc còn ca mơ hồ chưa được coach duyệt** → **Hold**.
5. **Đạt tất cả các điều kiện trên** (mẫu $\ge 60$, không có lỗi nặng, lỗi chính $\le 5\%$, đã xử lý xong `QCD-26/27` và không còn ca chờ duyệt) → **Release**.
