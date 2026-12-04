"""Generate Round 2 QA reports from actual CVAT exports and reviewed QC2 CSV."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from .cvat_video import compare, read_cvat
from .iaa_video import render_report
from .gold_compare import decide


def require_xml(path):
    if not path.is_file():
        raise ValueError(f"Missing Round 2 XML: {path}")
    root = ET.parse(path).getroot()
    if root.findtext("version") != "1.1" or not root.findall("track"):
        raise ValueError(f"Expected CVAT for video 1.1 with tracks: {path}")
    if root.findtext("meta/task/size") != "20":
        raise ValueError(f"Expected 20 frames: {path}")
    return read_cvat(path)


def qc_counts(path):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        required = {"sample_id", "clip_id", "frame", "shape_or_track_id",
                    "severity", "result", "checked_by"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("QC2 CSV missing required columns")
        rows = list(reader)
    ids, items = set(), set()
    counts = {"critical": 0, "major": 0, "minor": 0, "pass": 0}
    clips = {"c01", "c03", "c04", "c05", "c06", "c07", "c09", "c10"}
    for row in rows:
        sid = row["sample_id"].strip()
        item = tuple(row[k].strip() for k in ("clip_id", "frame", "shape_or_track_id"))
        if not sid or sid in ids or item in items or not all(item) or item[0] not in clips:
            raise ValueError(f"Invalid or duplicate QC sample: {sid} {item}")
        reviewer = row["checked_by"].strip()
        if (not reviewer or reviewer.lower().startswith(("chờ ", "pending", "not reviewed"))
                or "chờ xác nhận" in reviewer.lower()):
            raise ValueError(f"QC sample has no reviewer confirmation: {sid}")
        ids.add(sid)
        items.add(item)
        result, severity = row["result"].strip().upper(), row["severity"].strip().lower()
        if result == "PASS" and not severity:
            counts["pass"] += 1
        elif result == "FAIL" and severity in ("critical", "major", "minor"):
            counts[severity] += 1
        else:
            raise ValueError(f"Unreviewed or invalid QC result: {sid}")
    return len(rows), counts


def metrics(res):
    dev = res["mean_polyline_deviation_px"]
    kappa = ", ".join(f"{k}: {v:.3f}" if v is not None else f"{k}: N/A"
                      for k, v in sorted(res["attribute_kappa"].items())) or "N/A"
    f = res["reference_flicker"]
    flicker = (str(f["reversal_events"]) if f.get("populated_attribute_values", 1)
               else "N/A")
    return [f'{res["overall"]["f1"]:.3f}', f"{dev:.2f} px" if dev is not None else "N/A",
            kappa, str(res["id_switches"]), flicker]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--round2", type=Path, required=True, help="Directory with six new XML exports")
    p.add_argument("--qc", type=Path, required=True, help="Manually reviewed Round 2 QC2 CSV")
    p.add_argument("--out", type=Path, default=Path("deliverables/round2_results"))
    for key in ("source-missing", "source-invalid", "privacy-errors", "format-errors", "ambiguous-cases"):
        p.add_argument("--" + key, type=int, required=True, help="Actual verified count; no implicit zero")
    args = p.parse_args()
    flags = {k: getattr(args, k) for k in ("source_missing", "source_invalid", "privacy_errors", "format_errors", "ambiguous_cases")}
    if any(v < 0 for v in flags.values()):
        p.error("QA counts must be nonnegative")
    n, counts = qc_counts(args.qc)
    root = Path(__file__).resolve().parents[1]
    old = root / "deliverables"
    results = {}
    for clip in ("c02", "c08"):
        paths = {k: args.round2 / f"{clip}_{k}.xml" for k in ("a", "b", "gold")}
        data = {k: require_xml(v) for k, v in paths.items()}
        if paths["a"].read_bytes() == paths["b"].read_bytes():
            raise ValueError(f"{clip}: A and B are identical files; provide separate annotator exports")
        baseline = json.loads((old / f"iaa_{clip}_v0.json").read_text(encoding="utf-8"))
        results[clip] = (paths, baseline,
            compare(data["a"], data["b"], threshold=0.5),
            compare(data["gold"], data["a"], threshold=0.5),
            compare(data["gold"], data["b"], threshold=0.5))
    status, reason = decide(n, counts["critical"], counts["major"], flags["ambiguous_cases"],
        source_missing=flags["source_missing"], source_invalid=flags["source_invalid"],
        privacy_errors=flags["privacy_errors"], format_errors=flags["format_errors"])
    args.out.mkdir(parents=True, exist_ok=True)
    lines = ["# IAA Round 2 — so sánh v0 → v1", "",
             "Ngưỡng 0.50; giữ nguyên baseline v0; flicker là số chuỗi nghi vấn trên file A.",
             "", "| Clip | Chỉ số | v0 | v1 |", "|---|---|---|---|"]
    gold_lines = ["# So sánh Round 2 với team-gold", "", "| Clip | A vs gold F1 | B vs gold F1 |", "|---|---:|---:|"]
    for clip, (paths, baseline, iaa, ga, gb) in results.items():
        for name, prev, new in zip(("Micro F1", "Lệch polyline", "Cohen κ", "ID switch", "Flicker"), metrics(baseline), metrics(iaa)):
            lines.append(f"| {clip} | {name} | {prev} | {new} |")
        gold_lines.append(f'| {clip} | {ga["overall"]["f1"]:.3f} | {gb["overall"]["f1"]:.3f} |')
        for name, res, a, b in (("iaa", iaa, "a", "b"), ("gold_a", ga, "gold", "a"), ("gold_b", gb, "gold", "b")):
            stem = args.out / f"{clip}_{name}_v1"
            stem.with_suffix(".json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
            stem.with_suffix(".md").write_text(render_report(str(paths[a]), str(paths[b]), res), encoding="utf-8")
    rate = counts["major"] / n if n else 0
    memo = ["# Memo quyết định QA — Round 2", "",
            "1. Nhóm teamA; Guideline v1; dữ liệu theo sources.csv, xác minh bằng hồ sơ nhóm.",
            f'2. Mẫu {n}; lỗi nặng {counts["critical"]}; lỗi chính {counts["major"]} ({rate:.1%}); lỗi nhẹ {counts["minor"]}; đạt {counts["pass"]}. QCD-25 thiếu/không hợp lệ {flags["source_missing"]}/{flags["source_invalid"]}; QCD-26 {flags["privacy_errors"]}; QCD-27 {flags["format_errors"]}.',
            "3. F1 v0 → v1: " + "; ".join(f'{clip}: {x[1]["overall"]["f1"]:.3f} → {x[2]["overall"]["f1"]:.3f}' for clip, x in results.items()) + ". Các chỉ số còn lại xem iaa_report.md.",
            f"4. Quyết định: **{status}** — {reason}",
            f'5. Rủi ro: {flags["ambiguous_cases"]} ca mơ hồ; cần đối chiếu ảnh thực tế để xác nhận flicker, track, quyền nguồn và quyền riêng tư.']
    for name, content in (("iaa_report.md", lines), ("gold_compare.md", gold_lines), ("decision.md", memo)):
        (args.out / name).write_text("\n".join(content) + "\n", encoding="utf-8")
    (args.out / "summary.json").write_text(json.dumps({"sample_size": n, "qc": counts, "major_rate": rate,
        "flags": flags, "decision": status, "reason": reason}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{status}: reports written to {args.out}; review before submitting")


if __name__ == "__main__":
    main()
