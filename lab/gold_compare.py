"""Compare one annotator export with team-gold and apply the lab QA decision rule."""

from __future__ import annotations

import argparse
from pathlib import Path

from .cvat_video import compare, markdown_table, read_cvat


def decide(sample_size: int, critical: int, major: int, ambiguous: int, *,
           source_missing: int = 0, source_invalid: int = 0,
           privacy_errors: int = 0, format_errors: int = 0) -> tuple[str, str]:
    if sample_size < 60:
        return "Hold", "Mẫu nhỏ hơn 60 nhãn; kiểm thêm cho đủ mẫu trước khi chốt."
    if source_missing > 0:
        return "Hold", "QCD-25 thiếu thông tin nguồn; bổ sung nguồn/giấy phép rồi kiểm tra lại."
    if source_invalid > 0:
        return "Hold", "Có nguồn không được phép; loại clip đó và thay clip hợp lệ trước khi chốt."
    if critical > 0:
        return "Rework", "Có ít nhất một lỗi nặng."
    major_rate = major / sample_size if sample_size else 0.0
    if major_rate > 0.05:
        return "Rework", f"Lỗi chính chiếm {major_rate:.1%}, vượt 5%."
    if privacy_errors > 0:
        return "Hold", "Còn ảnh chưa xử lý biển số/mặt người/toạ độ GPS theo QCD-26."
    if format_errors > 0:
        return "Hold", "Còn lỗi quy cách QCD-27; sửa và chạy kiểm tra lại."
    if ambiguous > 0:
        return "Hold", "Còn ca mơ hồ chưa được duyệt."
    return "Release", "Đạt quy tắc mẫu, lỗi chính và ca mơ hồ đã nêu."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gold", help="CVAT XML team-gold")
    parser.add_argument("annotator", help="CVAT XML của annotator cần so")
    parser.add_argument("--sample-size", type=int, default=0, help="Số nhãn được kiểm trong Phiếu QC 2")
    parser.add_argument("--critical-errors", type=int, default=0)
    parser.add_argument("--major-errors", type=int, default=0)
    parser.add_argument("--ambiguous-cases", type=int, default=0)
    parser.add_argument("--source-missing", type=int, default=0, help="QCD-25: thiếu thông tin nguồn")
    parser.add_argument("--source-invalid", type=int, default=0, help="QCD-25: nguồn không được phép, cần loại/thay clip")
    parser.add_argument("--privacy-errors", type=int, default=0, help="QCD-26: ảnh chia sẻ chưa được làm mờ/che GPS")
    parser.add_argument("--format-errors", type=int, default=0, help="QCD-27: lỗi số frame, kích thước, tên hoặc thứ tự")
    parser.add_argument("--iou", type=float, default=0.5)
    parser.add_argument("--output", default="gold_compare.md")
    args = parser.parse_args()
    gold = read_cvat(args.gold)
    annotator = read_cvat(args.annotator)
    result = compare(gold, annotator, threshold=args.iou)
    temporal = gold.annotation_mode == annotator.annotation_mode == "interpolation"
    decision, reason = decide(args.sample_size, args.critical_errors, args.major_errors, args.ambiguous_cases,
                              source_missing=args.source_missing, source_invalid=args.source_invalid,
                              privacy_errors=args.privacy_errors, format_errors=args.format_errors)
    major_rate = args.major_errors / args.sample_size if args.sample_size else 0.0
    report = f"""# So sánh team-gold và quyết định QA

**Team-gold:** `{args.gold}`  
**Annotator:** `{args.annotator}`

## So sánh nhãn với team-gold

{markdown_table(["Chỉ số", "Kết quả"], [
    ("F1 micro (IoU ≥ %.2f)" % args.iou, f'{result["overall"]["f1"]:.3f}'),
    ("Cohen's κ theo thuộc tính", ", ".join(f"{key}: {value:.3f}" for key, value in result["attribute_kappa"].items() if value is not None) or "chưa có thuộc tính khớp"),
    ("ID switch", result["id_switches"] if temporal else "N/A — shape theo frame, không có track thời gian"),
    ("Độ lệch polyline trung bình", "—" if result["mean_polyline_deviation_px"] is None else f'{result["mean_polyline_deviation_px"]:.2f} px'),
])}

## QA mẫu theo Phiếu QC 2

{markdown_table(["Số nhãn mẫu", "Lỗi nặng", "Lỗi chính", "Tỷ lệ lỗi chính", "Ca mơ hồ", "QCD-25 thiếu/không hợp lệ", "QCD-26 riêng tư", "QCD-27 quy cách"],
                [(args.sample_size, args.critical_errors, args.major_errors, f"{major_rate:.1%}", args.ambiguous_cases,
                  f"{args.source_missing}/{args.source_invalid}", args.privacy_errors, args.format_errors)])}

**Quyết định: {decision}.** {reason}

Ghi chú theo thứ tự trong lab: mẫu < 60 → kiểm thêm; QCD-25 thiếu thông tin → Hold; nguồn không được phép → loại/thay clip rồi kiểm tra lại; ≥ 1 lỗi nặng khác → Rework; lỗi chính > 5% → Rework; lỗi riêng tư/quy cách hoặc ca mơ hồ còn lại → Hold; các trường hợp còn lại → Release. Nhập số liệu từ QA sheet và `dataset_check.md`; công cụ không tự chấm mức độ lỗi.
"""
    Path(args.output).write_text(report, encoding="utf-8")
    print(f"{decision}: đã ghi báo cáo {args.output}")


if __name__ == "__main__":
    main()
