"""Small, dependency-free reader and metrics for CVAT video and image exports."""

from __future__ import annotations

from dataclasses import dataclass
import math
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Shape:
    frame: int
    track_id: str
    label: str
    kind: str
    points: tuple[tuple[float, float], ...]
    attributes: dict[str, str]
    occluded: bool = False
    outside: bool = False

    def at(self, frame: int, points: tuple[tuple[float, float], ...] | None = None) -> "Shape":
        return Shape(frame, self.track_id, self.label, self.kind, points or self.points,
                     dict(self.attributes), self.occluded, self.outside)


@dataclass
class VideoAnnotations:
    frames: dict[int, list[Shape]]
    frame_count: int
    width: int | None = None
    height: int | None = None
    labels: tuple[str, ...] = ()
    annotation_mode: str = "interpolation"
    has_tracks: bool = True

    @property
    def tracks(self) -> dict[str, list[Shape]]:
        result: dict[str, list[Shape]] = {}
        for shapes in self.frames.values():
            for shape in shapes:
                result.setdefault(shape.track_id, []).append(shape)
        for shapes in result.values():
            shapes.sort(key=lambda item: item.frame)
        return result


def _truth(value: str | None) -> bool:
    return value in {"1", "true", "yes"}


def _parse_points(value: str | None) -> tuple[tuple[float, float], ...]:
    if not value:
        return ()
    points = []
    for pair in value.split(";"):
        xy = pair.strip().split(",")
        if len(xy) >= 2:
            try:
                points.append((float(xy[0]), float(xy[1])))
            except ValueError:
                continue
    return tuple(points)


def _read_shape(node: ET.Element, track_id: str, label: str,
                inherited: dict[str, str]) -> Shape:
    kind = node.tag.lower()
    if kind == "box":
        values = [node.get(key) for key in ("xtl", "ytl", "xbr", "ybr")]
        try:
            x1, y1, x2, y2 = (float(value or 0) for value in values)
        except ValueError:
            x1 = y1 = x2 = y2 = 0.0
        points = ((x1, y1), (x2, y2))
    else:
        points = _parse_points(node.get("points"))
    attributes = dict(inherited)
    for child in node.findall("attribute"):
        if child.get("name"):
            attributes[child.get("name", "")] = (child.text or "").strip()
    return Shape(int(node.get("frame", "0")), track_id, label, kind, points, attributes,
                 _truth(node.get("occluded")), _truth(node.get("outside")))


def _interpolate(a: Shape, b: Shape, frame: int) -> tuple[tuple[float, float], ...] | None:
    if a.kind != b.kind or len(a.points) != len(b.points) or not a.points:
        return None
    ratio = (frame - a.frame) / (b.frame - a.frame)
    return tuple((x1 + (x2 - x1) * ratio, y1 + (y2 - y1) * ratio)
                 for (x1, y1), (x2, y2) in zip(a.points, b.points))


def read_cvat(path: str | Path, *, interpolate: bool = True) -> VideoAnnotations:
    """Read CVAT interpolation tracks or per-image shapes from an annotations XML."""
    root = ET.parse(path).getroot()
    if root.tag != "annotations":
        raise ValueError(f"{path}: expected a CVAT <annotations> document")
    meta = root.find("meta/task")
    count = int(meta.findtext("size", "0")) if meta is not None else 0
    annotation_mode = meta.findtext("mode", "").strip() if meta is not None else ""
    width = height = None
    if meta is not None:
        width_text = meta.findtext("original_size/width")
        height_text = meta.findtext("original_size/height")
        width = int(width_text) if width_text and width_text.isdigit() else None
        height = int(height_text) if height_text and height_text.isdigit() else None
    label_names = tuple(label.findtext("name", "") for label in root.findall("meta/task/labels/label"))
    image_nodes = root.findall("image")
    if image_nodes:
        annotation_mode = annotation_mode or "annotation"
        max_frame = max(int(image.get("id", "0")) for image in image_nodes)
        count = max(count, max_frame + 1)
        if width is None:
            width_text = image_nodes[0].get("width")
            width = int(width_text) if width_text and width_text.isdigit() else None
        if height is None:
            height_text = image_nodes[0].get("height")
            height = int(height_text) if height_text and height_text.isdigit() else None
        frames: dict[int, list[Shape]] = {frame: [] for frame in range(count)}
        shape_tags = {"box", "polygon", "polyline", "points"}
        for image in image_nodes:
            frame = int(image.get("id", "0"))
            for shape_index, node in enumerate(image):
                if node.tag.lower() not in shape_tags:
                    continue
                shape_id = node.get("id", str(shape_index))
                shape = _read_shape(node, f"image:{frame}:shape:{shape_id}",
                                    node.get("label", "unknown"), {})
                frames[frame].append(Shape(frame, shape.track_id, shape.label, shape.kind,
                                           shape.points, shape.attributes, shape.occluded, shape.outside))
        return VideoAnnotations(frames, count, width, height, label_names, annotation_mode, has_tracks=False)

    tracks = []
    for track_node in root.findall("track"):
        track_id = track_node.get("id", "")
        label = track_node.get("label", "unknown")
        inherited: dict[str, str] = {}
        for attr in track_node.findall("attribute"):
            if attr.get("name"):
                inherited[attr.get("name", "")] = (attr.text or "").strip()
        key_shapes = [_read_shape(child, track_id, label, inherited)
                      for child in list(track_node) if child.tag.lower() in {"box", "polygon", "polyline", "points"}]
        key_shapes.sort(key=lambda item: item.frame)
        if key_shapes:
            tracks.append(key_shapes)
            count = max(count, key_shapes[-1].frame + 1)
    if count <= 0:
        count = 0

    frames: dict[int, list[Shape]] = {frame: [] for frame in range(count)}
    for key_shapes in tracks:
        first = key_shapes[0]
        current_attributes = dict(first.attributes)
        for index, start in enumerate(key_shapes):
            current_attributes.update(start.attributes)
            stop = key_shapes[index + 1] if index + 1 < len(key_shapes) else None
            end = stop.frame if stop is not None else count - 1
            if stop is not None:
                for frame in range(start.frame + 1, min(end, count - 1)):
                    if start.outside:
                        continue
                    points = _interpolate(start, stop, frame) if interpolate else None
                    frames[frame].append(Shape(frame, start.track_id, start.label, start.kind,
                                               points or start.points, dict(current_attributes), start.occluded, False))
            if 0 <= start.frame < count and not start.outside:
                frames[start.frame].append(Shape(start.frame, start.track_id, start.label, start.kind,
                                                 start.points, dict(current_attributes), start.occluded, False))
            if stop is None and not start.outside:
                for frame in range(start.frame + 1, count):
                    frames[frame].append(Shape(frame, start.track_id, start.label, start.kind,
                                               start.points, dict(current_attributes), start.occluded, False))
    return VideoAnnotations(frames, count, width, height, label_names,
                            annotation_mode or "interpolation", has_tracks=bool(tracks))


def bbox(shape: Shape) -> tuple[float, float, float, float] | None:
    if not shape.points:
        return None
    xs = [point[0] for point in shape.points]
    ys = [point[1] for point in shape.points]
    return min(xs), min(ys), max(xs), max(ys)


def box_iou(a: Shape, b: Shape) -> float:
    ba, bb = bbox(a), bbox(b)
    if ba is None or bb is None:
        return 0.0
    left, top = max(ba[0], bb[0]), max(ba[1], bb[1])
    right, bottom = min(ba[2], bb[2]), min(ba[3], bb[3])
    intersection = max(0.0, right - left) * max(0.0, bottom - top)
    area_a = max(0.0, ba[2] - ba[0]) * max(0.0, ba[3] - ba[1])
    area_b = max(0.0, bb[2] - bb[0]) * max(0.0, bb[3] - bb[1])
    union = area_a + area_b - intersection
    return intersection / union if union else 0.0


def _point_segment_distance(p: tuple[float, float], a: tuple[float, float],
                            b: tuple[float, float]) -> float:
    dx, dy = b[0] - a[0], b[1] - a[1]
    length2 = dx * dx + dy * dy
    if not length2:
        return math.dist(p, a)
    t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / length2))
    return math.dist(p, (a[0] + t * dx, a[1] + t * dy))


def _segments(shape: Shape) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    points = list(shape.points)
    if len(points) < 2:
        return []
    result = list(zip(points, points[1:]))
    if shape.kind == "polygon" and len(points) > 2:
        result.append((points[-1], points[0]))
    return result


def _sample_line(shape: Shape, step: float = 4.0) -> list[tuple[float, float]]:
    result: list[tuple[float, float]] = []
    for start, end in _segments(shape):
        length = math.dist(start, end)
        steps = max(1, math.ceil(length / step))
        result.extend((start[0] + (end[0] - start[0]) * i / steps,
                      start[1] + (end[1] - start[1]) * i / steps) for i in range(steps + 1))
    return result


def polyline_score(a: Shape, b: Shape, tolerance: float = 5.0) -> float:
    """Symmetric fraction of sampled polyline points within a pixel tolerance."""
    pa, pb = _sample_line(a), _sample_line(b)
    if not pa or not pb:
        return 0.0
    sa, sb = _segments(a), _segments(b)
    near_a = sum(min(_point_segment_distance(point, *segment) for segment in sb) <= tolerance for point in pa)
    near_b = sum(min(_point_segment_distance(point, *segment) for segment in sa) <= tolerance for point in pb)
    precision, recall = near_a / len(pa), near_b / len(pb)
    return 2 * precision * recall / (precision + recall) if precision + recall else 0.0


def _inside(point: tuple[float, float], polygon: tuple[tuple[float, float], ...]) -> bool:
    x, y = point
    inside = False
    j = len(polygon) - 1
    for i, (xi, yi) in enumerate(polygon):
        xj, yj = polygon[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-12) + xi:
            inside = not inside
        j = i
    return inside


def polygon_iou(a: Shape, b: Shape, step: float = 4.0) -> float:
    """Raster estimate for polygon IoU; use a 4-pixel grid to handle concave shapes."""
    ba, bb = bbox(a), bbox(b)
    if not ba or not bb:
        return 0.0
    left, top = min(ba[0], bb[0]), min(ba[1], bb[1])
    right, bottom = max(ba[2], bb[2]), max(ba[3], bb[3])
    if right <= left or bottom <= top:
        return 0.0
    inside_a = inside_b = intersection = union = 0
    y = top + step / 2
    while y < bottom:
        x = left + step / 2
        while x < right:
            ina = _inside((x, y), a.points)
            inb = _inside((x, y), b.points)
            inside_a += ina
            inside_b += inb
            intersection += ina and inb
            union += ina or inb
            x += step
        y += step
    return intersection / union if union else 0.0


def shape_score(a: Shape, b: Shape, line_tolerance: float = 5.0) -> float:
    if a.kind == "box" and b.kind == "box":
        return box_iou(a, b)
    if a.kind == "polygon" and b.kind == "polygon":
        return polygon_iou(a, b)
    if a.kind in {"polyline", "points"} and b.kind in {"polyline", "points"}:
        return polyline_score(a, b, line_tolerance)
    return 0.0


def hungarian_max(scores: list[list[float]]) -> list[tuple[int, int]]:
    """Maximum-weight one-to-one assignment for a rectangular matrix."""
    if not scores or not scores[0]:
        return []
    rows, cols = len(scores), len(scores[0])
    n = max(rows, cols)
    cost = [[1.0 - (scores[i][j] if i < rows and j < cols else 0.0)
             for j in range(n)] for i in range(n)]
    u = [0.0] * (n + 1)
    v = [0.0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [float("inf")] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta, j1 = float("inf"), 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    pairs = [(p[j] - 1, j - 1) for j in range(1, n + 1) if p[j] and p[j] - 1 < rows and j - 1 < cols]
    return pairs


def match_frame(reference: list[Shape], candidate: list[Shape], threshold: float = 0.5,
                line_tolerance: float = 5.0) -> list[tuple[Shape, Shape, float]]:
    result = []
    labels = sorted({shape.label for shape in reference} | {shape.label for shape in candidate})
    for label in labels:
        left = [shape for shape in reference if shape.label == label]
        right = [shape for shape in candidate if shape.label == label]
        scores = [[shape_score(a, b, line_tolerance) for b in right] for a in left]
        for i, j in hungarian_max(scores):
            if scores[i][j] >= threshold:
                result.append((left[i], right[j], scores[i][j]))
    return result


def f1_counts(tp: int, expected: int, actual: int) -> tuple[float, float, float]:
    precision = tp / actual if actual else (1.0 if not expected else 0.0)
    recall = tp / expected if expected else (1.0 if not actual else 0.0)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1


def kappa(values: list[tuple[str, str]]) -> float | None:
    if not values or not any(a or b for a, b in values):
        return None
    observed = sum(a == b for a, b in values) / len(values)
    categories = {value for pair in values for value in pair}
    expected = sum((sum(a == category for a, _ in values) / len(values)) *
                   (sum(b == category for _, b in values) / len(values)) for category in categories)
    if math.isclose(1 - expected, 0):
        return 1.0 if math.isclose(observed, 1) else 0.0
    return (observed - expected) / (1 - expected)


def _polyline_distance(a: Shape, b: Shape) -> float:
    sa, sb = _segments(a), _segments(b)
    if not sa or not sb:
        return 0.0
    samples_a, samples_b = _sample_line(a), _sample_line(b)
    da = [min(_point_segment_distance(point, *segment) for segment in sb) for point in samples_a]
    db = [min(_point_segment_distance(point, *segment) for segment in sa) for point in samples_b]
    return (sum(da) + sum(db)) / (len(da) + len(db))


def compare(reference: VideoAnnotations, candidate: VideoAnnotations, *, threshold: float = 0.5,
            sample_every: int = 1) -> dict:
    per_label: dict[str, dict[str, int | float]] = {}
    matched_pairs: list[tuple[Shape, Shape]] = []
    polyline_distances: list[float] = []
    mappings: dict[str, str] = {}
    switches = 0
    for frame in range(0, max(reference.frame_count, candidate.frame_count), max(1, sample_every)):
        expected_shapes = reference.frames.get(frame, [])
        actual_shapes = candidate.frames.get(frame, [])
        frame_matches = match_frame(expected_shapes, actual_shapes, threshold)
        matched_pairs.extend((a, b) for a, b, _ in frame_matches)
        frame_by_label: dict[str, int] = {}
        for a, b, _score in frame_matches:
            frame_by_label[a.label] = frame_by_label.get(a.label, 0) + 1
            if a.kind == "polyline" and b.kind == "polyline":
                polyline_distances.append(_polyline_distance(a, b))
            previous = mappings.get(a.track_id)
            if previous is not None and previous != b.track_id:
                switches += 1
            mappings[a.track_id] = b.track_id
        labels = {shape.label for shape in expected_shapes} | {shape.label for shape in actual_shapes}
        for label in labels:
            row = per_label.setdefault(label, {"expected": 0, "actual": 0, "matched": 0})
            row["expected"] += sum(shape.label == label for shape in expected_shapes)
            row["actual"] += sum(shape.label == label for shape in actual_shapes)
            row["matched"] += frame_by_label.get(label, 0)
    for row in per_label.values():
        precision, recall, f1 = f1_counts(int(row["matched"]), int(row["expected"]), int(row["actual"]))
        row.update(precision=precision, recall=recall, f1=f1)
    total = {key: sum(int(row[key]) for row in per_label.values())
             for key in ("expected", "actual", "matched")}
    total.update(dict(zip(("precision", "recall", "f1"), f1_counts(total["matched"], total["expected"], total["actual"]))))
    attr_pairs: dict[str, list[tuple[str, str]]] = {}
    for a, b in matched_pairs:
        for name in sorted(set(a.attributes) | set(b.attributes)):
            attr_pairs.setdefault(f"{a.label}.{name}", []).append((a.attributes.get(name, ""), b.attributes.get(name, "")))
    kappas = {name: kappa(values) for name, values in attr_pairs.items()}
    transitions, flicker_events, flicker_transitions = flicker_summary(reference)
    populated_ref_attrs = sum(
        1 for shapes in reference.tracks.values() for shape in shapes
        for value in shape.attributes.values() if value
    )
    return {
        "frames_compared": math.ceil(max(reference.frame_count, candidate.frame_count) / max(1, sample_every)),
        "annotation_modes": (reference.annotation_mode, candidate.annotation_mode),
        "has_tracks": (reference.has_tracks, candidate.has_tracks),
        "iou_threshold": threshold,
        "overall": total,
        "per_label": per_label,
        "attribute_kappa": kappas,
        "mean_polyline_deviation_px": (sum(polyline_distances) / len(polyline_distances)) if polyline_distances else None,
        "id_switches": switches,
        "reference_flicker": {"attribute_transitions": transitions, "reversal_events": flicker_events,
                               "suspicious_transitions": flicker_transitions,
                               "populated_attribute_values": populated_ref_attrs},
    }


def flicker_summary(data: VideoAnnotations) -> tuple[int, int, int]:
    transitions = events = suspicious = 0
    for shapes in data.tracks.values():
        if not shapes:
            continue
        names = sorted({name for shape in shapes for name in shape.attributes})
        for name in names:
            values = [(shape.frame, shape.attributes.get(name, "")) for shape in shapes]
            compressed: list[tuple[int, str]] = []
            for item in values:
                if not compressed or compressed[-1][1] != item[1]:
                    compressed.append(item)
            transitions += max(0, len(compressed) - 1)
            for index in range(2, len(compressed)):
                if compressed[index - 2][1] == compressed[index][1] and compressed[index - 1][1] != compressed[index][1]:
                    events += 1
                    suspicious += 2
    return transitions, events, suspicious


def markdown_table(headers: Iterable[str], rows: Iterable[Iterable[object]]) -> str:
    header = list(headers)
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    for row in rows:
        lines.append("| " + " | ".join(str(value) for value in row) + " |")
    return "\n".join(lines)
