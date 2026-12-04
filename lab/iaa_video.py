"""Compare two CVAT image or video exports and write an IAA Markdown report."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .cvat_video import compare, markdown_table, read_cvat


def render_report(reference_name: str, candidate_name: str, result: dict) -> str:
    reference_mode, candidate_mode = result["annotation_modes"]
    has_tracks = reference_mode == candidate_mode == "interpolation"
    overall = result["overall"]
    rows = []
    for label, values in sorted(result["per_label"].items()):
        rows.append((label, values["expected"], values["actual"], values["matched"],
                     f'{values["precision"]:.3f}', f'{values["recall"]:.3f}', f'{values["f1"]:.3f}'))
    attrs = [(name, "—" if value is None else f"{value:.3f}")
             for name, value in sorted(result["attribute_kappa"].items())]
    deviation = result["mean_polyline_deviation_px"]
    flicker = result["reference_flicker"]
    if has_tracks:
        id_switch_summary = str(result["id_switches"])
        flicker_text = (f"{flicker['reversal_events']} chuỗi nghi vấn, "
                        f"{flicker['suspicious_transitions']} chuyển tiếp")
    else:
        id_switch_summary = "N/A (shape theo frame, không có track thời gian)"
        flicker_text = "N/A (shape theo frame, không có track thời gian)"
    return f"""# Báo cáo đồng thuận IAA

**File A (chuẩn so sánh):** `{reference_name}`  
**File B:** `{candidate_name}`  
**Khung đã so:** {result['frames_compared']} · **Ngưỡng IoU/độ khớp:** {result['iou_threshold']:.2f} · **Mode:** {reference_mode} / {candidate_mode}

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

- F1 thấp ở lớp nào thì xem lại quy tắc hình học/lớp đó và các frame bất đồng.
- Kappa thấp trong khi F1 cao thường chỉ ra bất đồng về thuộc tính như `color` hoặc `group`.
- ID switch và flicker cần được kiểm tra trên clip; ghi ca khó vào `edge_cases.csv` trước khi đề xuất thay đổi guideline.

## Thông tin phương pháp

- Box dùng IoU hình chữ nhật chính xác; polygon dùng ước lượng raster bước 4 px; polyline dùng F1 khoảng cách đối xứng với dung sai 5 px.
- Mỗi frame ghép nhãn một-một bằng Hungarian assignment trong cùng lớp. Chỉ cặp đạt ngưỡng mới được tính khớp.
- Kappa tính trên thuộc tính của cặp đã khớp. Thiếu giá trị thuộc tính được tính là chuỗi rỗng.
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
