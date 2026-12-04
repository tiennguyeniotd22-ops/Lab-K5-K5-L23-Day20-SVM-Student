"""Compare two CVAT image or video exports and write an IAA Markdown report."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .cvat_video import compare, markdown_table, read_cvat


def render_report(reference_name: str, candidate_name: str, result: dict) -> str:
    reference_mode, candidate_mode = result["annotation_modes"]
    has_tracks = all(result.get("has_tracks", (reference_mode == "interpolation", candidate_mode == "interpolation")))
    overall = result["overall"]
    rows = []
    for label, values in sorted(result["per_label"].items()):
        rows.append((label, values["expected"], values["actual"], values["matched"],
                     f'{values["precision"]:.3f}', f'{values["recall"]:.3f}', f'{values["f1"]:.3f}'))
    attrs = [(name, "N/A (chưa điền giá trị)" if value is None else f"{value:.3f}")
             for name, value in sorted(result["attribute_kappa"].items())]
    deviation = result["mean_polyline_deviation_px"]
    flicker = result["reference_flicker"]
    if has_tracks:
        id_switch_summary = str(result["id_switches"])
        if flicker.get("populated_attribute_values", 1) == 0:
            flicker_text = "N/A (chưa điền giá trị thuộc tính trên file A)"
        else:
            flicker_text = (f"{flicker['reversal_events']} chuỗi nghi vấn, "
                            f"{flicker['suspicious_transitions']} chuyển tiếp")
        mode_note = (f"Export CVAT video 1.1 (`<track>`); metadata task ghi `{reference_mode}` / `{candidate_mode}` "
                     "(CVAT đặt `annotation` khi tạo task từ ảnh JPG).")
    else:
        id_switch_summary = "N/A (export dạng ảnh rời, không có track thời gian)"
        flicker_text = "N/A (export dạng ảnh rời, không có track thời gian)"
        mode_note = f"Mode metadata: `{reference_mode}` / `{candidate_mode}`."
    return f"""# Báo cáo đồng thuận IAA

**File A (chuẩn so sánh):** `{reference_name}`  
**File B:** `{candidate_name}`  
**Khung đã so:** {result['frames_compared']} · **Ngưỡng IoU/độ khớp:** {result['iou_threshold']:.2f}  
**Định dạng:** {mode_note}

## F1 theo lớp

{markdown_table(["Lớp", "Box/shape A", "Box/shape B", "Khớp", "Precision", "Recall", "F1"], rows)}

**Tổng micro:** {overall['matched']} khớp trên {overall['expected']} nhãn A và {overall['actual']} nhãn B · Precision {overall['precision']:.3f} · Recall {overall['recall']:.3f} · **F1 {overall['f1']:.3f}**.

## Thuộc tính và tracking

{markdown_table(["Thuộc tính", "Cohen's κ"], attrs) if attrs else "Không có thuộc tính chung để tính kappa."}

- Độ lệch polyline trung bình đối xứng: {f'{deviation:.2f} px' if deviation is not None else 'không có cặp polyline khớp'}.
- ID switch giữa A và B: **{id_switch_summary}**.
- Flicker trên file A: {flicker_text}.

> Flicker chỉ được gắn cờ khi thuộc tính đổi rồi quay lại giá trị cũ ở chuỗi kế tiếp. Công cụ không xem video nên không thể xác nhận thay đổi đó là thật; reviewer cần đối chiếu hình ảnh.

## Diễn giải và hành động

- Lớp có F1 thấp cần xem lại quy tắc hình học/phạm vi lớp và đối chiếu các frame bất đồng.
- Kappa hiển thị `N/A (chưa điền giá trị)` nghĩa là cả hai bên đều để trống thuộc tính trên các cặp khớp; cần bổ sung thuộc tính theo guideline trước khi tính lại.
- ID switch và flicker cần được xác nhận trực tiếp trên clip; ghi ca khó vào `edge_cases.csv` trước khi gửi form đề xuất sửa guideline.

## Thông tin phương pháp

- Box dùng IoU hình chữ nhật chính xác; polygon dùng ước lượng raster bước 4 px; polyline dùng F1 khoảng cách đối xứng với dung sai 5 px.
- Mỗi frame ghép nhãn một-một bằng Hungarian assignment trong cùng lớp. Chỉ cặp đạt ngưỡng mới được tính khớp.
- Kappa chỉ tính trên cặp khớp khi có ít nhất một giá trị thuộc tính không rỗng.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", help="CVAT XML làm chuẩn so sánh (ví dụ annotator A)")
    parser.add_argument("candidate", help="CVAT XML cần so sánh (ví dụ annotator B)")
    parser.add_argument("--iou", type=float, default=0.5, help="Ngưỡng ghép box/polygon; mặc định 0.5")
    parser.add_argument("--every", type=int, default=1, help="Chỉ lấy mỗi N frame; mặc định lấy tất cả")
    parser.add_argument("--output", default="iaa_report.md", help="Đường dẫn Markdown đầu ra")
    parser.add_argument("--json", dest="json_output", help="Đường dẫn JSON số liệu (tùy chọn)")
    args = parser.parse_args()
    result = compare(read_cvat(args.reference), read_cvat(args.candidate), threshold=args.iou,
                     sample_every=max(1, args.every))
    Path(args.output).write_text(render_report(args.reference, args.candidate, result), encoding="utf-8")
    if args.json_output:
        Path(args.json_output).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Đã ghi báo cáo: {args.output}")


if __name__ == "__main__":
    main()
