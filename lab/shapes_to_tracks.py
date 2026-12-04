"""Link per-frame CVAT image pre-label shapes into CVAT for video 1.1 <track> XML."""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path
import xml.etree.ElementTree as ET

from .cvat_video import Shape, hungarian_max, read_cvat, shape_score


DEFAULT_LABEL_ATTRS: dict[str, list[tuple[str, bool, list[str]]]] = {
    "lane": [
        ("style", False, ["đơn", "đôi"]),
        ("color", False, ["trắng", "vàng"]),
    ],
    "road_curb": [],
    "crosswalk": [],
    "traffic_light": [
        ("color", True, ["xanh", "vàng", "đỏ"]),
    ],
    "traffic_sign": [
        ("group", False, [
            "biển báo cấm",
            "biển hiệu lệnh",
            "biển báo nguy hiểm và cảnh báo",
            "biển chỉ dẫn",
            "biển phụ, biển viết bằng chữ",
        ]),
    ],
}


@dataclass
class _TrackBuilder:
    track_id: int
    label: str
    kind: str
    shapes: list[Shape] = field(default_factory=list)

    @property
    def last_frame(self) -> int:
        return self.shapes[-1].frame

    @property
    def last_shape(self) -> Shape:
        return self.shapes[-1]


def _format_points(points: tuple[tuple[float, float], ...]) -> str:
    return ";".join(f"{x:.2f},{y:.2f}" for x, y in points)


def link_shapes_to_tracks(
    input_xml: Path,
    *,
    match_threshold: float = 0.20,
    line_tolerance: float = 12.0,
    max_gap: int = 2,
    min_frames: int = 1,
) -> tuple[list[_TrackBuilder], dict]:
    data = read_cvat(input_xml)
    tracks: list[_TrackBuilder] = []
    next_id = 0

    for frame in range(data.frame_count):
        current_shapes = data.frames.get(frame, [])
        by_key: dict[tuple[str, str], list[Shape]] = {}
        for shape in current_shapes:
            by_key.setdefault((shape.label, shape.kind), []).append(shape)

        for (label, kind), shapes in sorted(by_key.items()):
            candidates = [
                tr for tr in tracks
                if tr.label == label and tr.kind == kind
                and 1 <= (frame - tr.last_frame) <= max_gap
            ]
            matched_shape_indices: set[int] = set()
            if candidates:
                scores = [
                    [shape_score(tr.last_shape, sh, line_tolerance=line_tolerance) for sh in shapes]
                    for tr in candidates
                ]
                for i, j in hungarian_max(scores):
                    if scores[i][j] >= match_threshold:
                        candidates[i].shapes.append(shapes[j])
                        matched_shape_indices.add(j)

            for idx, sh in enumerate(shapes):
                if idx not in matched_shape_indices:
                    tracks.append(_TrackBuilder(track_id=next_id, label=label, kind=kind, shapes=[sh]))
                    next_id += 1

    kept = [tr for tr in tracks if len(tr.shapes) >= max(1, min_frames)]
    for new_id, tr in enumerate(kept):
        tr.track_id = new_id

    meta = {
        "frame_count": data.frame_count,
        "width": data.width or 1280,
        "height": data.height or 720,
        "input_shapes": sum(len(v) for v in data.frames.values()),
        "output_tracks": len(kept),
    }
    return kept, meta


def write_video_xml(
    tracks: list[_TrackBuilder],
    meta: dict,
    output_xml: Path,
    *,
    task_id: int = 0,
    task_name: str = "prelabel_tracks",
) -> None:
    root = ET.Element("annotations")
    ET.SubElement(root, "version").text = "1.1"
    meta_node = ET.SubElement(root, "meta")
    task_node = ET.SubElement(meta_node, "task")
    frame_count = int(meta["frame_count"])
    for key, value in {
        "id": task_id,
        "name": task_name,
        "size": frame_count,
        "mode": "interpolation",
        "overlap": 0,
        "start_frame": 0,
        "stop_frame": max(0, frame_count - 1),
    }.items():
        ET.SubElement(task_node, key).text = str(value)

    orig = ET.SubElement(task_node, "original_size")
    ET.SubElement(orig, "width").text = str(meta["width"])
    ET.SubElement(orig, "height").text = str(meta["height"])

    labels_node = ET.SubElement(task_node, "labels")
    for label_name, attrs in DEFAULT_LABEL_ATTRS.items():
        l_node = ET.SubElement(labels_node, "label")
        ET.SubElement(l_node, "name").text = label_name
        attrs_node = ET.SubElement(l_node, "attributes")
        for attr_name, mutable, values in attrs:
            a_node = ET.SubElement(attrs_node, "attribute")
            ET.SubElement(a_node, "name").text = attr_name
            ET.SubElement(a_node, "mutable").text = str(mutable)
            ET.SubElement(a_node, "input_type").text = "select"
            ET.SubElement(a_node, "default_value").text = ""
            ET.SubElement(a_node, "values").text = "\n".join(values)

    for tr in tracks:
        tr_node = ET.SubElement(root, "track", {
            "id": str(tr.track_id),
            "label": tr.label,
            "source": "auto",
        })
        for idx, sh in enumerate(tr.shapes):
            _append_shape_node(tr_node, sh, frame=sh.frame, outside=False, keyframe=True)
            # If there is a gap before the next observation, mark outside on the missing span.
            if idx + 1 < len(tr.shapes) and tr.shapes[idx + 1].frame > sh.frame + 1:
                _append_shape_node(tr_node, sh, frame=sh.frame + 1, outside=True, keyframe=True)
        if tr.shapes and tr.shapes[-1].frame + 1 < frame_count:
            _append_shape_node(tr_node, tr.shapes[-1], frame=tr.shapes[-1].frame + 1, outside=True, keyframe=True)

    output_xml.parent.mkdir(parents=True, exist_ok=True)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(output_xml, encoding="utf-8", xml_declaration=True)


def _append_shape_node(
    parent: ET.Element,
    sh: Shape,
    *,
    frame: int,
    outside: bool,
    keyframe: bool,
) -> None:
    attrs: dict[str, str] = {
        "frame": str(frame),
        "outside": "1" if outside else "0",
        "occluded": "1" if sh.occluded else "0",
        "keyframe": "1" if keyframe else "0",
    }
    if sh.kind == "box" and len(sh.points) >= 2:
        (x1, y1), (x2, y2) = sh.points[0], sh.points[1]
        attrs.update({
            "xtl": f"{x1:.2f}",
            "ytl": f"{y1:.2f}",
            "xbr": f"{x2:.2f}",
            "ybr": f"{y2:.2f}",
        })
        node = ET.SubElement(parent, "box", attrs)
    else:
        attrs["points"] = _format_points(sh.points)
        node = ET.SubElement(parent, sh.kind, attrs)
    for k, v in sorted(sh.attributes.items()):
        a_node = ET.SubElement(node, "attribute", {"name": k})
        a_node.text = v


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_xml", type=Path, help="CVAT for images 1.1 pre-label XML")
    parser.add_argument("output_xml", type=Path, help="Đường dẫn CVAT for video 1.1 (<track>) XML đầu ra")
    parser.add_argument("--task-id", type=int, default=0)
    parser.add_argument("--task-name", default="task2_prelabel_tracks")
    parser.add_argument("--match-score", type=float, default=0.20,
                        help="Ngưỡng điểm tối thiểu để nối cùng track giữa 2 frame (mặc định 0.20)")
    parser.add_argument("--line-tolerance", type=float, default=12.0,
                        help="Dung sai px khi nối polyline giữa 2 frame liên tiếp (mặc định 12 px)")
    parser.add_argument("--max-gap", type=int, default=2,
                        help="Số frame gián đoạn tối đa vẫn nối cùng track (mặc định 2)")
    parser.add_argument("--min-frames", type=int, default=1,
                        help="Chỉ giữ track xuất hiện ít nhất N frame (mặc định 1)")
    args = parser.parse_args()

    tracks, meta = link_shapes_to_tracks(
        args.input_xml,
        match_threshold=args.match_score,
        line_tolerance=args.line_tolerance,
        max_gap=args.max_gap,
        min_frames=args.min_frames,
    )
    write_video_xml(tracks, meta, args.output_xml, task_id=args.task_id, task_name=args.task_name)
    by_label: dict[str, int] = {}
    for tr in tracks:
        by_label[tr.label] = by_label.get(tr.label, 0) + 1
    summary = ", ".join(f"{k}={v}" for k, v in sorted(by_label.items()))
    print(f"Đã ghi {args.output_xml}: {meta['input_shapes']} shape -> {meta['output_tracks']} track ({summary})")


if __name__ == "__main__":
    main()
