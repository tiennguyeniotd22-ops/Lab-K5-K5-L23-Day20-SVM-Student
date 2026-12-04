"""Generate review-only CVAT image shapes from Mapillary Vistas segmentation."""

from __future__ import annotations

import argparse
from collections import deque
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import cv2
import numpy as np
import torch
import transformers
from PIL import Image
from skimage.morphology import skeletonize
from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation


MODEL_ID = "facebook/mask2former-swin-large-mapillary-vistas-semantic"
LABEL_SPECS = {
    "lane": {"model_labels": {"lane marking - general"}, "shape": "polyline", "min_area": 18},
    "road_curb": {"model_labels": {"curb"}, "shape": "polyline", "min_area": 18},
    "crosswalk": {"model_labels": {"crosswalk - plain", "lane marking - crosswalk"},
                   "shape": "polygon", "min_area": 12},
    "traffic_light": {"model_labels": {"traffic light"}, "shape": "box", "min_area": 8},
    "traffic_sign": {"model_labels": {"traffic sign (back)", "traffic sign (front)"},
                     "shape": "box", "min_area": 8},
}
COLORS = {
    "lane": (60, 220, 60),
    "road_curb": (0, 180, 255),
    "crosswalk": (255, 220, 0),
    "traffic_light": (40, 40, 255),
    "traffic_sign": (255, 80, 220),
}


def resolve_model_labels(id2label: dict) -> dict[str, list[int]]:
    resolved: dict[str, list[int]] = {}
    normalized = {str(name).strip().casefold(): int(index) for index, name in id2label.items()}
    for cvat_label, spec in LABEL_SPECS.items():
        ids = sorted(index for name, index in normalized.items() if name in spec["model_labels"])
        if not ids:
            expected = ", ".join(sorted(spec["model_labels"]))
            raise ValueError(f"Model không có class cần cho {cvat_label}: {expected}")
        resolved[cvat_label] = ids
    return resolved


def connected_components(mask: np.ndarray, minimum_area: int):
    count, components, stats, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    for index in range(1, count):
        x, y, width, height, area = stats[index]
        if area >= minimum_area:
            yield components == index, (int(x), int(y), int(width), int(height), int(area))


def longest_skeleton_path(component: np.ndarray) -> list[tuple[int, int]]:
    pixels = {tuple(point) for point in np.argwhere(skeletonize(component))}
    if len(pixels) < 2:
        return []
    neighbors: dict[tuple[int, int], list[tuple[int, int]]] = {}
    for y, x in pixels:
        adjacent = [(y + dy, x + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                    if (dy or dx) and (y + dy, x + dx) in pixels]
        neighbors[(y, x)] = adjacent
    endpoints = [point for point, adjacent in neighbors.items() if len(adjacent) == 1]
    start = min(endpoints or list(pixels))

    def farthest(origin: tuple[int, int]):
        parent = {origin: None}
        distances = {origin: 0}
        queue = deque([origin])
        while queue:
            point = queue.popleft()
            for adjacent in neighbors[point]:
                if adjacent not in parent:
                    parent[adjacent] = point
                    distances[adjacent] = distances[point] + 1
                    queue.append(adjacent)
        tips = [point for point in endpoints if point in parent] or list(parent)
        tip = max(tips, key=distances.get)
        return tip, parent

    first, _ = farthest(start)
    last, parent = farthest(first)
    path = []
    cursor = last
    while cursor is not None:
        y, x = cursor
        path.append((x, y))
        cursor = parent[cursor]
    path.reverse()
    if len(path) > 180:
        indices = np.linspace(0, len(path) - 1, 180).round().astype(int)
        path = [path[index] for index in indices]
    curve = np.asarray(path, dtype=np.int32).reshape(-1, 1, 2)
    simplified = cv2.approxPolyDP(curve, 2.0, False).reshape(-1, 2)
    return [(int(x), int(y)) for x, y in simplified]


def points_string(points: list[tuple[int, int]]) -> str:
    return ";".join(f"{x:.1f},{y:.1f}" for x, y in points)


def add_shape(image_node: ET.Element, label: str, shape_type: str, points, box=None) -> None:
    attrs = {"label": label, "source": "auto", "occluded": "0", "z_order": "0"}
    if shape_type == "box":
        x, y, width, height, _ = box
        ET.SubElement(image_node, "box", {**attrs, "xtl": str(x), "ytl": str(y),
                                           "xbr": str(x + width), "ybr": str(y + height)})
    else:
        ET.SubElement(image_node, shape_type, {**attrs, "points": points_string(points)})


def vectorize(segmentation: np.ndarray, model_labels: dict[str, list[int]], image_node: ET.Element):
    shapes: dict[str, list[dict]] = {label: [] for label in LABEL_SPECS}
    for label, spec in LABEL_SPECS.items():
        mask = np.isin(segmentation, model_labels[label])
        for component, bounds in connected_components(mask, spec["min_area"]):
            if spec["shape"] == "box":
                add_shape(image_node, label, "box", None, bounds)
                shapes[label].append({"type": "box", "bounds": bounds})
            elif spec["shape"] == "polyline":
                path = longest_skeleton_path(component)
                if len(path) >= 2 and bounds[4] >= spec["min_area"]:
                    add_shape(image_node, label, "polyline", path)
                    shapes[label].append({"type": "polyline", "points": path})
            else:
                contours, _ = cv2.findContours(component.astype(np.uint8), cv2.RETR_EXTERNAL,
                                               cv2.CHAIN_APPROX_SIMPLE)
                if not contours:
                    continue
                contour = max(contours, key=cv2.contourArea)
                polygon = cv2.approxPolyDP(contour, 1.5, True).reshape(-1, 2)
                if len(polygon) >= 3:
                    points = [(int(x), int(y)) for x, y in polygon]
                    add_shape(image_node, label, "polygon", points)
                    shapes[label].append({"type": "polygon", "points": points})
    return shapes


def draw_preview(image_path: Path, shapes: dict[str, list[dict]], output: Path) -> np.ndarray:
    source = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
    overlay = source.copy()
    for label, items in shapes.items():
        color = COLORS[label]
        for item in items:
            if item["type"] == "box":
                x, y, width, height, _ = item["bounds"]
                cv2.rectangle(overlay, (x, y), (x + width, y + height), color, 2)
            elif item["type"] == "polyline":
                cv2.polylines(overlay, [np.asarray(item["points"], dtype=np.int32)], False, color, 2)
            else:
                cv2.polylines(overlay, [np.asarray(item["points"], dtype=np.int32)], True, color, 2)
    blended = cv2.addWeighted(source, 0.62, overlay, 0.38, 0)
    output.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output), blended)
    return blended


def build_grid(previews: list[Path], output: Path, columns: int = 5) -> None:
    tiles = []
    for index, path in enumerate(previews):
        image = cv2.imread(str(path))
        tile = cv2.resize(image, (320, 180))
        cv2.rectangle(tile, (0, 0), (63, 25), (0, 0, 0), -1)
        cv2.putText(tile, path.stem, (5, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.48,
                    (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(tile)
    rows = (len(tiles) + columns - 1) // columns
    canvas = np.zeros((rows * 180, columns * 320, 3), dtype=np.uint8)
    for index, tile in enumerate(tiles):
        y, x = divmod(index, columns)
        canvas[y * 180:(y + 1) * 180, x * 320:(x + 1) * 320] = tile
    cv2.imwrite(str(output), canvas)


def run(args) -> None:
    source_images = sorted(args.input_dir.glob("*.jpg"))
    if not source_images:
        raise FileNotFoundError(f"Không có JPG trong {args.input_dir}")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    preview_dir = args.output_dir / "preview"
    device = "cuda" if torch.cuda.is_available() and args.device != "cpu" else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    processor = AutoImageProcessor.from_pretrained(args.model_dir, local_files_only=True)
    model = Mask2FormerForUniversalSegmentation.from_pretrained(
        args.model_dir, local_files_only=True, torch_dtype=dtype, use_safetensors=True
    ).to(device).eval()
    model_labels = resolve_model_labels(model.config.id2label)

    annotation_root = ET.Element("annotations")
    ET.SubElement(annotation_root, "version").text = "1.1"
    meta = ET.SubElement(annotation_root, "meta")
    task = ET.SubElement(meta, "task")
    for key, value in {"id": args.task_id, "name": args.task_name, "size": len(source_images),
                       "mode": "annotation", "overlap": 0, "start_frame": 0,
                       "stop_frame": len(source_images) - 1, "frame_filter": "step=1"}.items():
        ET.SubElement(task, key).text = str(value)
    labels_node = ET.SubElement(task, "labels")
    for label in LABEL_SPECS:
        label_node = ET.SubElement(labels_node, "label")
        ET.SubElement(label_node, "name").text = label
        ET.SubElement(label_node, "attributes")
    previews = []
    counts = {label: 0 for label in LABEL_SPECS}
    frame_counts = {label: 0 for label in LABEL_SPECS}

    for frame_index, image_path in enumerate(source_images):
        with Image.open(image_path) as source:
            image = source.convert("RGB")
        width, height = image.size
        inputs = processor(images=image, return_tensors="pt")
        inputs = {key: value.to(device) for key, value in inputs.items()}
        with torch.inference_mode():
            if device == "cuda":
                with torch.autocast(device_type="cuda", dtype=torch.float16):
                    outputs = model(**inputs)
            else:
                outputs = model(**inputs)
        segmentation = processor.post_process_semantic_segmentation(
            outputs, target_sizes=[(height, width)]
        )[0].cpu().numpy()

        image_node = ET.SubElement(annotation_root, "image", {
            "id": str(frame_index), "name": image_path.name,
            "width": str(width), "height": str(height),
        })
        frame_shapes = vectorize(segmentation, model_labels, image_node)
        for label, shapes in frame_shapes.items():
            counts[label] += len(shapes)
            frame_counts[label] += int(bool(shapes))
        preview_path = preview_dir / f"{image_path.stem}_overlay.jpg"
        draw_preview(image_path, frame_shapes, preview_path)
        previews.append(preview_path)
        print(f"{frame_index + 1}/{len(source_images)} {image_path.name}: " +
              ", ".join(f"{label}={len(shapes)}" for label, shapes in frame_shapes.items()),
              flush=True)

    xml_path = args.output_dir / "annotations.xml"
    ET.indent(annotation_root, space="  ")
    ET.ElementTree(annotation_root).write(xml_path, encoding="utf-8", xml_declaration=True)
    grid_path = args.output_dir / "preview_grid.jpg"
    build_grid(previews, grid_path)
    report = {
        "model_id": MODEL_ID,
        "model_revision": args.model_revision,
        "torch_version": torch.__version__,
        "transformers_version": transformers.__version__,
        "opencv_version": cv2.__version__,
        "device": device,
        "task_id": args.task_id,
        "task_name": args.task_name,
        "frame_count": len(source_images),
        "class_mapping": model_labels,
        "shapes_by_class": counts,
        "frames_with_predictions_by_class": frame_counts,
        "cvat_xml": str(xml_path),
        "preview_grid": str(grid_path),
        "status": "model suggestions only; not human-reviewed ground truth",
    }
    (args.output_dir / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    rows = "\n".join(f"| `{label}` | {counts[label]} | {frame_counts[label]}/{len(source_images)} |"
                      for label in LABEL_SPECS)
    report_md = f"""# Pre-label pilot — {args.task_name}

- Model: `{MODEL_ID}`
- Model revision: `{args.model_revision}`
- Runtime: PyTorch `{torch.__version__}`, Transformers `{transformers.__version__}`, OpenCV `{cv2.__version__}`
- Inference device: `{device}`
- Task: CVAT image annotation, {len(source_images)} JPG frame(s)
- Output: `annotations.xml` (CVAT image 1.1) and `preview_grid.jpg`
- Detections are unreviewed suggestions; this run does not fill optional attributes.
- Mapillary semantic regions are converted to polyline (skeleton), polygon (connected region), or rectangle (object mask bounds).

| Label | Shapes | Frames with ≥1 shape |
|---|---:|---:|
{rows}

Reviewer: inspect the preview and CVAT XML; record accept/edit/delete/missed only after a human review export is available.
"""
    (args.output_dir / "report.md").write_text(report_md, encoding="utf-8")
    print(f"Wrote {xml_path} and {grid_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True, help="Directory of sorted CVAT task JPGs")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--model-dir", type=Path, required=True)
    parser.add_argument("--model-revision", required=True)
    parser.add_argument("--task-id", type=int, required=True)
    parser.add_argument("--task-name", required=True)
    parser.add_argument("--device", choices=("auto", "cuda", "cpu"), default="auto")
    args = parser.parse_args()
    run(args)


if __name__ == "__main__":
    main()
