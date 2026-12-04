"""Run heuristic checks for video QC codes QCV-21 through QCV-24."""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
import xml.etree.ElementTree as ET

from .cvat_video import Shape, VideoAnnotations, bbox, flicker_summary, markdown_table, read_cvat


def check(data: VideoAnnotations, xml_path: str | Path) -> dict[str, list[str]]:
    findings: dict[str, list[str]] = {"QCV-21": [], "QCV-22": [], "QCV-23": [], "QCV-24": []}
    if data.annotation_mode != "interpolation":
        note = "Không áp dụng: export ở Annotation mode chứa shape theo ảnh, không có track/keyframe thời gian."
        return {code: [note] for code in findings}
    root = ET.parse(xml_path).getroot()
    duplicate = defaultdict(list)
    for track in root.findall("track"):
        tid, label = track.get("id", "?"), track.get("label", "unknown")
        for shape in list(track):
            if shape.tag in {"box", "polygon", "polyline", "points"} and shape.get("outside") != "1":
                duplicate[(shape.get("frame", "0"), tid)].append(label)
    for (frame, track_id), labels in duplicate.items():
        if len(labels) > 1:
            findings["QCV-21"].append(f"Track ID {track_id} có nhiều shape ở frame {frame}; kiểm tra có gộp hai vật thể.")

    tracks = data.tracks
    by_label: dict[str, list[tuple[str, list[Shape]]]] = defaultdict(list)
    for track_id, shapes in tracks.items():
        if shapes:
            by_label[shapes[0].label].append((track_id, shapes))
    for label, rows in by_label.items():
        for i, (id_a, a) in enumerate(rows):
            for id_b, b in rows[i + 1:]:
                gap = b[0].frame - a[-1].frame
                if 1 <= gap <= 3:
                    ba, bb = bbox(a[-1]), bbox(b[0])
                    if ba and bb:
                        ca = ((ba[0] + ba[2]) / 2, (ba[1] + ba[3]) / 2)
                        cb = ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
                        if ((ca[0] - cb[0]) ** 2 + (ca[1] - cb[1]) ** 2) ** 0.5 <= 10:
                            findings["QCV-21"].append(
                                f"Có thể đứt ID lớp {label}: track {id_a} kết thúc f{a[-1].frame}, "
                                f"track {id_b} bắt đầu f{b[0].frame}, tâm cách nhau ≤ 10 px.")

    transitions, events, suspicious = flicker_summary(data)
    if events:
        findings["QCV-22"].append(f"Có {events} chuỗi thuộc tính A→B→A ({suspicious} chuyển tiếp nghi vấn); đối chiếu video để xác nhận flicker.")
    else:
        findings["QCV-22"].append(f"Không thấy chuỗi A→B→A trong {transitions} chuyển tiếp thuộc tính; vẫn cần xem màu/nhóm trên clip.")

    for track_id, shapes in tracks.items():
        if len(shapes) < 2:
            continue
        for previous, current in zip(shapes, shapes[1:]):
            if (current.kind not in {"polyline", "polygon"} or current.frame != previous.frame + 1
                    or len(previous.points) != len(current.points)):
                continue
            displacement = max((abs(x2 - x1) ** 2 + abs(y2 - y1) ** 2) ** 0.5
                               for (x1, y1), (x2, y2) in zip(previous.points, current.points))
            if displacement > 10:
                findings["QCV-23"].append(
                    f"Track {track_id} ({current.label}) dịch chuyển điểm tối đa {displacement:.1f} px "
                    f"từ f{previous.frame} sang f{current.frame}; xem có giật hình học không.")
    if not findings["QCV-23"]:
        findings["QCV-23"].append("Không thấy bước nhảy điểm > 10 px giữa frame liền kề có đủ dữ liệu.")

    reentry = []
    for track in root.findall("track"):
        seen_outside = False
        for shape in list(track):
            if shape.tag not in {"box", "polygon", "polyline", "points"}:
                continue
            if shape.get("outside") == "1":
                seen_outside = True
            elif seen_outside:
                reentry.append(f"Track {track.get('id')} xuất hiện lại sau outside tại frame {shape.get('frame')}.")
    findings["QCV-24"].extend(reentry)
    findings["QCV-24"].append("Bắt đầu/kết thúc ở biên clip và các lần che khuất phải được reviewer xác nhận bằng video.")
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annotations", help="Một file CVAT video 1.1")
    parser.add_argument("--output", default="track_qc_report.md")
    args = parser.parse_args()
    findings = check(read_cvat(args.annotations), args.annotations)
    rows = [(code, "\n".join("- " + item for item in items)) for code, items in findings.items()]
    report = f"""# Kiểm tra track video

**File:** `{args.annotations}`

{markdown_table(["Mã QC", "Phát hiện / cần xem"], rows)}

Các phát hiện là gợi ý để review, không tự động kết luận lỗi. QCV-23 có thể gắn cờ chuyển động camera thật; QCV-21/22/24 cần đối chiếu clip và ngữ cảnh track.
"""
    Path(args.output).write_text(report, encoding="utf-8")
    print(f"Đã ghi báo cáo: {args.output}")


if __name__ == "__main__":
    main()
