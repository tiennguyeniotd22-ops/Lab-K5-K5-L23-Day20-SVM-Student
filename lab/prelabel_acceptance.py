"""Compare imported pre-labels with reviewed CVAT exports, per track or image shape."""

from __future__ import annotations

import argparse
from pathlib import Path

from .cvat_video import Shape, hungarian_max, markdown_table, read_cvat, shape_score


def _track_rows(data) -> dict[str, list[Shape]]:
    return data.tracks


def _similarity(a: list[Shape], b: list[Shape]) -> float:
    left = {item.frame: item for item in a}
    right = {item.frame: item for item in b}
    common = sorted(set(left) & set(right))
    if not common:
        return 0.0
    return sum(shape_score(left[frame], right[frame]) for frame in common) / len(common)


def _unchanged(a: list[Shape], b: list[Shape], tolerance: float = 0.01) -> bool:
    left = {item.frame: item for item in a}
    right = {item.frame: item for item in b}
    if set(left) != set(right):
        return False
    for frame in left:
        x, y = left[frame], right[frame]
        attrs_x = {k: v for k, v in x.attributes.items() if v}
        attrs_y = {k: v for k, v in y.attributes.items() if v}
        if x.label != y.label or x.kind != y.kind or attrs_x != attrs_y or len(x.points) != len(y.points):
            return False
        if any(abs(px - qx) > tolerance or abs(py - qy) > tolerance
               for (px, py), (qx, qy) in zip(x.points, y.points)):
            return False
    return True


def count_acceptance(before, after, threshold: float = 0.15) -> dict:
    old_tracks, new_tracks = _track_rows(before), _track_rows(after)
    old_ids, new_ids = list(old_tracks), list(new_tracks)
    pairs: list[tuple[int, int]] = []
    used_old: set[int] = set()
    used_new: set[int] = set()
    by_new = {track_id: index for index, track_id in enumerate(new_ids)}
    for old_index, track_id in enumerate(old_ids):
        if track_id in by_new and old_tracks[track_id][0].label == new_tracks[track_id][0].label:
            new_index = by_new[track_id]
            pairs.append((old_index, new_index))
            used_old.add(old_index)
            used_new.add(new_index)
    rem_old = [index for index in range(len(old_ids)) if index not in used_old]
    rem_new = [index for index in range(len(new_ids)) if index not in used_new]
    scores = [[_similarity(old_tracks[old_ids[i]], new_tracks[new_ids[j]])
               if old_tracks[old_ids[i]][0].label == new_tracks[new_ids[j]][0].label else 0.0
               for j in rem_new] for i in rem_old]
    for i, j in hungarian_max(scores):
        if scores[i][j] >= threshold:
            pairs.append((rem_old[i], rem_new[j]))
            used_old.add(rem_old[i])
            used_new.add(rem_new[j])
    counts = {"accept": 0, "edit": 0, "delete": 0, "missed": 0}
    details = []
    for old_index, new_index in pairs:
        old_id, new_id = old_ids[old_index], new_ids[new_index]
        accepted = _unchanged(old_tracks[old_id], new_tracks[new_id])
        category = "accept" if accepted else "edit"
        counts[category] += 1
        details.append((old_id, old_tracks[old_id][0].label, new_id, category,
                        len(old_tracks[old_id]), len(new_tracks[new_id])))
    for old_index, old_id in enumerate(old_ids):
        if old_index not in used_old:
            counts["delete"] += 1
            details.append((old_id, old_tracks[old_id][0].label, "—", "delete", len(old_tracks[old_id]), 0))
    for new_index, new_id in enumerate(new_ids):
        if new_index not in used_new:
            counts["missed"] += 1
            details.append(("—", new_tracks[new_id][0].label, new_id, "missed", 0, len(new_tracks[new_id])))
    denominator = sum(counts[key] for key in ("accept", "edit", "delete"))
    counts["reviewed_prelabel_tracks"] = denominator
    counts["accept_rate"] = counts["accept"] / denominator if denominator else 0.0
    counts["edit_rate"] = counts["edit"] / denominator if denominator else 0.0
    counts["delete_rate"] = counts["delete"] / denominator if denominator else 0.0
    return {"counts": counts, "details": details}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prelabel", help="CVAT XML trước khi review")
    parser.add_argument("reviewed", help="CVAT XML sau khi review")
    parser.add_argument("--match-score", type=float, default=0.15,
                        help="Điểm khớp tối thiểu để nối track khác ID; mặc định 0.15")
    parser.add_argument("--output", default="prelabel_report.md")
    args = parser.parse_args()
    before = read_cvat(args.prelabel)
    after = read_cvat(args.reviewed)
    result = count_acceptance(before, after, args.match_score)
    unit = "track" if (before.has_tracks and after.has_tracks) else "shape/frame instance"
    c = result["counts"]
    summary = [(key, c[key], f'{c[key + "_rate"]:.1%}') for key in ("accept", "edit", "delete")]
    summary_headers = ["Hành động", "Số " + unit, "Tỷ lệ trên " + unit + " pre-label"]
    details = result["details"]
    report = f"""# Báo cáo đánh giá pre-label

**Pre-label:** `{args.prelabel}`  
**Bản sau review:** `{args.reviewed}`

## Kết quả theo {unit}

{markdown_table(summary_headers, summary)}

- {unit.capitalize()} pre-label được review: **{c['reviewed_prelabel_tracks']}**.
- **Missed:** {c['missed']} {unit} mới được người gán thêm vì model bỏ sót; tỷ lệ này tính trên số phần tử mới, không chia cho tổng pre-label.
- Mode trước/sau: `{before.annotation_mode}` / `{after.annotation_mode}`. Công cụ ưu tiên cùng ID, sau đó ghép hình học bằng điểm trung bình trên frame chung. Ngưỡng ghép hiện tại: {args.match_score:.2f}.

## Chi tiết {unit}

{markdown_table(["ID trước", "Lớp", "ID sau", "Kết quả", "Frame trước", "Frame sau"], details)}

`accept` nghĩa là hình học, frame và thuộc tính giữ nguyên; `edit` nghĩa là có thay đổi. Với ID khác nhau, so sánh dựa trên độ chồng lấp hình học, vì vậy hãy kiểm tra thủ công nếu đối tượng bị vẽ lại hoàn toàn.
"""
    Path(args.output).write_text(report, encoding="utf-8")
    print(f"Đã ghi báo cáo: {args.output}")


if __name__ == "__main__":
    main()
