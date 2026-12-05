# Lab Ngày 20 — Xưởng nhãn video Road/SVM (teamA)

Repository này chứa bộ công cụ, biểu mẫu, hướng dẫn gán nhãn và các sản phẩm báo cáo của **nhóm teamA** cho buổi thực hành **Lab Ngày 20: Xưởng nhãn video Road/SVM** (AI20K K5 · L2–L3), bám sát quy trình và tiêu chí chấm điểm trong tài liệu hướng dẫn bài lab (`Lab_Day_20.html`).

> **Dữ liệu và quyền riêng tư:** Không đưa video gốc (`raw/`), ảnh có biển số, mặt người hoặc tọa độ GPS (`frames/`), địa chỉ máy chủ, mật khẩu hay token CVAT lên repository công khai. Ảnh không nằm trong Git; cần kiểm tra riêng nội dung trên Drive nhóm.

---

## 1. Môi trường và cài đặt

- **Python 3.10+:** Toàn bộ tiện ích kiểm dữ liệu, đo đồng thuận IAA, kiểm track và so sánh gold chỉ dùng thư viện chuẩn Python.
- **FFmpeg & ffprobe:** Có trong `PATH` (`ffmpeg -version`, `ffprobe -version`) để cắt frame và kiểm tra metadata video.
- **Môi trường pre-label GPU (tách riêng):** Trên máy/server NVIDIA có CUDA, cài PyTorch CUDA 12.8 rồi cài danh sách thư viện đã cố định phiên bản trong [`lab/prelabel-requirements.txt`](lab/prelabel-requirements.txt):

```bash
python -m venv .venv-prelabel
source .venv-prelabel/bin/activate   # PowerShell: .\.venv-prelabel\Scripts\Activate.ps1
python -m pip install --index-url https://download.pytorch.org/whl/cu128 torch==2.10.0 torchvision==0.25.0
python -m pip install -r lab/prelabel-requirements.txt
```

Trên server GPU của teamA, môi trường pre-label đã được cài sẵn tại `/opt/teamA-prelabel/venv`.

---

## 2. Dữ liệu và cấu hình nhóm teamA

Theo hướng dẫn bài lab, bộ dữ liệu gồm **10 clip × 20 frame = 200 ảnh JPG** (mỗi clip là đoạn liên tục 4 giây ở 5 fps, ảnh rộng `1280 px`), phủ đủ 4 nhóm cảnh bắt buộc:

- **Giao lộ có đèn (3):** `c03`, `c08`, `c09`
- **Đường có vạch rõ (3):** `c01` *(ban đêm)*, `c06`, `c10`
- **Hẻm / vạch mờ / không vạch (2):** `c02` *(đường dưới cầu bộ hành, không có vạch rõ)*, `c05` *(hẻm nhỏ Hà Nội)*
- **Đoạn nhiều biển báo (2):** `c04`, `c07`

Hai **overlap clip** được chọn là **`c02`** (đường không có vạch rõ) và **`c08`** (giao lộ có đèn).
- **Nguồn dữ liệu:** [`sources.csv`](sources.csv) ghi nhận 10 clip YouTube và việc đã gửi bình luận xin phép chủ kênh. Tệp hiện không có giấy phép hoặc phản hồi chấp thuận; cần kiểm tra minh chứng trên Drive nhóm trước khi chia sẻ hoặc nộp.
- **Phân công thành viên & Task CVAT:** Chi tiết vai trò 4 thành viên (đã đổi vai cho Round 2), danh sách 10 clip và cặp overlap (`c02`: Task 13/17; `c08`: Task 10/14) được cập nhật tại [`TEAM_ASSIGNMENT.md`](TEAM_ASSIGNMENT.md).
- **Bộ 5 lớp nhãn (theo Road v2.0):** `lane` (polyline), `road_curb` (polyline), `crosswalk` (polygon), `traffic_light` (rectangle), `traffic_sign` (rectangle). Không gán xe, người, bảng hiệu cửa hàng hay chữ chèn. Chi tiết xem tại [`templates/guideline_v0.md`](templates/guideline_v0.md) và [`deliverables/guideline_v1.md`](deliverables/guideline_v1.md).

---

## 3. Quy trình thực hiện (Task 0 → Task 7)

| Bước | Nội dung chính | Sản phẩm / tệp liên quan |
|---|---|---|
| **Task 0** | Chuẩn hóa 10 clip × 20 frame, điền `sources.csv`, tạo contact sheet và task CVAT | [`sources.csv`](sources.csv), `lab.make_clips`, `lab.check_dataset` |
| **Task 1** | Xem contact sheet, viết Guideline v0 (1 trang), gán thử 3 frame | [`templates/guideline_v0.md`](templates/guideline_v0.md), [`deliverables/guideline_v0.pdf`](deliverables/guideline_v0.pdf) |
| **Task 2** | Chạy pre-label dạng track trên clip riêng `c03` (Task `#19` / Job `#16`), rà soát và tính số track giữ/sửa/xóa/bỏ sót | [`lab/run_prelabel_task2.sh`](lab/run_prelabel_task2.sh), [`deliverables/prelabel_report.md`](deliverables/prelabel_report.md) |
| **Task 3** | Round 1: gán độc lập 2 overlap clip trước rồi 8 clip riêng, xuất **CVAT for video 1.1** (giữ nguyên baseline) | [`deliverables/task3_round1.md`](deliverables/task3_round1.md), [`deliverables/cvat_export/`](deliverables/cvat_export/) |
| **Task 4** | Đo đồng thuận v0 (F1, độ lệch vạch, Cohen's κ, ID switch, flicker), chọn 3 điểm thấp nhất | [`deliverables/iaa_report.md`](deliverables/iaa_report.md), `lab.iaa_video` |
| **Task 5** | Phân loại bất đồng (A–D), ghi 7 edge case, lập 4 mã `CR-teamA-01…04`, áp dụng Guideline v1 + changelog | [`deliverables/edge_cases.csv`](deliverables/edge_cases.csv), [`deliverables/guideline_v1.pdf`](deliverables/guideline_v1.pdf), [`deliverables/changelog.md`](deliverables/changelog.md) |
| **Task 6** | Hoàn tất Round 2: xuất 8 XML clip riêng mới (`round2_exports/solo/`), chuẩn hóa 7 thuộc tính tiếng Anh, người rà soát `nguyenanhtien` chốt `c05` và 4 ca `R2-Q1…Q4`, sửa 3 track sai lớp; QC nhãn đạt **Release** | [`deliverables/round2_exports/`](deliverables/round2_exports/), [`deliverables/round2_results/`](deliverables/round2_results/), [`deliverables/qc2_sheet.csv`](deliverables/qc2_sheet.csv), [`deliverables/decision.md`](deliverables/decision.md), [`deliverables/round2_human_review_queue.md`](deliverables/round2_human_review_queue.md) |
| **Task 7** | Hoàn thiện khuôn present 5 slide (`present.pdf`), rà soát sẵn sàng nộp (`submission_readiness.md`), Exit ticket & Retro | [`deliverables/present.pdf`](deliverables/present.pdf), [`deliverables/submission_readiness.md`](deliverables/submission_readiness.md) |

> **Trạng thái hiện tại (2026-12-05):** QC Round 2 kết luận **Release cho chất lượng nhãn**. Kết quả này không xác nhận quyền sử dụng nguồn hoặc việc đã kiểm tra nội dung Drive. Commit Release [`894e96f`](https://github.com/tiennguyeniotd22-ops/Lab-K5-K5-L23-Day20-SVM-Student/commit/894e96fd788a82b7d10c2af5acf0daf1016065a3) đã có trên nhánh `main`. Cần xác nhận minh chứng QCD-25 trên Drive nhóm và hoàn thành Exit Ticket/Retro trước khi chốt gói nộp.

---

## 4. Bộ công cụ trong `lab/`

| Lệnh / script | Dùng cho | Chức năng chính |
|---|---|---|
| `python -m lab.make_clips probe <video>` | Task 0 | Đọc độ dài, độ phân giải, codec, fps của video nguồn |
| `python -m lab.make_clips prepare --sources sources.csv --team teamA` | Task 0 | Cắt 20 ảnh JPG rộng `1280 px` cho từng clip và tạo contact sheet |
| `python -m lab.check_dataset --root . --team teamA --expected-overlaps 2` | Task 0, 6 | Kiểm tra số clip/frame, nhóm cảnh, `sources.csv` (`QCD-25`, `QCD-27`) và nhắc kiểm thủ công `QCD-26` |
| `bash lab/run_prelabel_task2.sh` | Task 2 | Chạy ensemble Mask2Former + YOLOP + `shapes_to_tracks` trên 1 clip riêng (`c03`) trên server GPU |
| `python -m lab.prelabel_acceptance <prelabel.xml> <reviewed.xml>` | Task 2 | Đếm số lượng và tỷ lệ `accept / edit / delete / missed` |
| `python -m lab.iaa_video <annA.xml> <annB.xml> --iou 0.5` | Task 4, 6 | Tính F1 theo lớp/micro, độ lệch polyline, Cohen's κ (không tính κ giả trên thuộc tính rỗng), ID switch và flicker |
| `python -m lab.check_tracks <clip.xml>` | Task 3, 6 | Kiểm tra gợi ý các mã `QCV-21…24` trên file CVAT for video 1.1 |
| `python -m lab.gold_compare <gold.xml> <ann.xml> ...` | Task 6 | So với `team-gold` và áp quy tắc gợi ý Release / Hold / Rework |
| `python -m lab.finalize_round2 --round2 deliverables/round2_exports --qc deliverables/qc2_sheet.csv ...` | Task 6 | Tổng hợp IAA v0 → v1, so sánh từng annotator với `team-gold` và sinh memo quyết định Round 2 |

---

## 5. Gói nộp và thang điểm (100 điểm)

Chi tiết danh mục thư mục nộp trên Drive xem tại [`deliverables/README.md`](deliverables/README.md).

| Tiêu chí | Yêu cầu chính | Điểm |
|---|---|---:|
| Thu thập dữ liệu | 10 clip × 20 frame đúng quy cách, đủ 4 loại cảnh, `sources.csv` hợp lệ, đảm bảo an toàn & quyền riêng tư | 10 |
| Guideline v0 → v1 | v0 một trang (lý do chọn lớp, 5 quy tắc, vùng không gán); v1 kèm `changelog.md` có mã form duyệt | 10 |
| Đo đồng thuận (IAA) | Đủ F1, độ lệch vạch, Cohen's κ, ID switch, flicker cho cả v0 và v1; giải thích được số liệu | 12 |
| Edge case và form | ≥ 5 ca có bằng chứng (phân loại A–D); ≥ 3 form đúng mẫu, có ≥ 1 form được coach duyệt | 13 |
| Kiểm tra và quyết định | Mẫu QC2 ≥ 60 nhãn, ghi đúng mã `QCV`/`QCD`, quyết định khớp quy tắc, memo đủ 5 dòng | 13 |
| Chất lượng nhãn | F1 so với `team-gold` (13 điểm: ≤ 0.50 được 0; ≥ 0.85 được 13) + lỗi chính ≤ 5% (9 điểm) | 22 |
| Slide present | Đủ 5 slide (4 phút trình bày + 1 phút hỏi đáp), có số liệu cụ thể, ảnh đã làm mờ biển số/mặt người | 10 |
| Exit ticket + Retro | 3 câu Exit ticket (7 điểm) + 3 câu Retro (3 điểm) | 10 |
| **Tổng (chưa kể điểm cộng present tối đa +10)** | | **100** |

*Lưu ý tránh bị trừ điểm:* Mọi kết luận phải đi kèm số liệu cụ thể (trừ 5 điểm/kết luận thiếu số liệu, tối đa −10); không sửa quy tắc mà không gửi form (trừ 5 điểm); làm mờ biển số, mặt người và che tọa độ GPS trên mọi ảnh đưa ra ngoài thư mục nhóm.
