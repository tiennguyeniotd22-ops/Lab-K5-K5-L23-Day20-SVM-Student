"""Use YOLOP lane masks to conservatively vet Mapillary lane polylines.

This does not create YOLOP-only annotations. A Mapillary lane polyline survives
only when its rasterized path is supported by the YOLOP lane-line mask. All other
classes are copied unchanged. Final CVAT shapes remain human-review suggestions.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import cv2
import numpy as np


COLORS = {
    "lane": (60, 220, 60),
    "road_curb": (0, 180, 255),
    "crosswalk": (255, 220, 0),
    "traffic_light": (40, 40, 255),
    "traffic_sign": (255, 80, 220),
}


def points_of(node: ET.Element) -> np.ndarray:
    points = []
    for pair in node.get("points", "").split(";"):
        try:
            x, y = pair.strip().split(",")[:2]
            points.append((round(float(x)), round(float(y))))
        except (ValueError, TypeError):
            continue
    return np.asarray(points, dtype=np.int32).reshape(-1, 1, 2)


def polyline_support(node: ET.Element, lane_mask: np.ndarray, tolerance_px: float) -> tuple[float, int]:
    height, width = lane_mask.shape[:2]
    points = points_of(node)
    if len(points) < 2:
        return 0.0, 0
    raster = np.zeros((height, width), dtype=np.uint8)
    cv2.polylines(raster, [points], False, 1, thickness=1, lineType=cv2.LINE_8)
    samples = raster > 0
    sample_count = int(samples.sum())
    if sample_count == 0:
        return 0.0, 0
    # For candidate pixels outside YOLOP positives, measure distance to nearest positive.
    distance = cv2.distanceTransform((lane_mask == 0).astype(np.uint8), cv2.DIST_L2, 5)
    support = float((distance[samples] <= tolerance_px).mean())
    return support, sample_count


def preview_grid(paths: list[Path], output: Path, columns: int = 5) -> None:
    tiles = []
    for path in paths:
        image = cv2.imread(str(path), cv2.IMREAD_COLOR)
        if image is None:
            continue
        tile = cv2.resize(image, (320, 180))
        cv2.rectangle(tile, (0, 0), (130, 24), (0, 0, 0), -1)
        cv2.putText(tile, path.stem[:20], (5, 17), cv2.FONT_HERSHEY_SIMPLEX,
                    0.42, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(tile)
    if not tiles:
        raise ValueError(f"No previews to compose for {output}")
    rows = (len(tiles) + columns - 1) // columns
    canvas = np.zeros((rows * 180, columns * 320, 3), dtype=np.uint8)
    for index, tile in enumerate(tiles):
        y, x = divmod(index, columns)
        canvas[y * 180:(y + 1) * 180, x * 320:(x + 1) * 320] = tile
    output.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(output), canvas):
        raise OSError(f"Could not write {output}")


def draw_xml_preview(xml_root: ET.Element, task_id: int, images_root: Path,
                     output_dir: Path) -> list[Path]:
    paths = []
    for image in xml_root.findall("image"):
        image_name = image.get("name", "")
        source = images_root / str(task_id) / "raw" / image_name
        base = cv2.imread(str(source), cv2.IMREAD_COLOR)
        if base is None:
            raise FileNotFoundError(f"Could not read source frame {source}")
        overlay = base.copy()
        for node in image:
            label = node.get("label", "")
            color = COLORS.get(label, (255, 255, 255))
            if node.tag == "box":
                x1, y1, x2, y2 = [int(round(float(node.get(key, "0"))))
                                  for key in ("xtl", "ytl", "xbr", "ybr")]
                cv2.rectangle(overlay, (x1, y1), (x2, y2), color, 2)
            elif node.tag in {"polyline", "polygon"}:
                points = points_of(node)
                if len(points) >= 2:
                    cv2.polylines(overlay, [points], node.tag == "polygon", color, 2)
        blended = cv2.addWeighted(base, 0.62, overlay, 0.38, 0)
        target = output_dir / f"{Path(image_name).stem}_ensemble.jpg"
        if not cv2.imwrite(str(target), blended):
            raise OSError(f"Could not write {target}")
        paths.append(target)
    return paths


def run(args: argparse.Namespace) -> None:
    folders = set(args.task_folder or [])
    xml_paths = sorted(args.primary_root.glob("*/annotations.xml"))
    if folders:
        xml_paths = [path for path in xml_paths if path.parent.name in folders]
    if not xml_paths:
        raise FileNotFoundError(f"No annotations.xml files found in {args.primary_root}")

    args.output_root.mkdir(parents=True, exist_ok=True)
    aggregate = {
        "primary_model": "Mask2Former/Mapillary Vistas",
        "lane_vetting_model": "YOLOP lane-line segmentation head",
        "yolop_commit": args.yolop_commit,
        "min_support_fraction": args.min_support,
        "distance_tolerance_px": args.distance_px,
        "yolop_only_shapes_added": 0,
        "tasks": [],
        "status": "draft suggestions; human review required",
    }
    for xml_path in xml_paths:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        meta = root.find("meta/task")
        task_id = int(meta.findtext("id", "0")) if meta is not None else 0
        task_name = meta.findtext("name", xml_path.parent.name) if meta is not None else xml_path.parent.name
        before = {label: 0 for label in COLORS}
        after = {label: 0 for label in COLORS}
        rejected = []
        scores = []
        for image in root.findall("image"):
            image_name = image.get("name", "")
            mask_path = args.yolop_mask_root / str(task_id) / "lane_masks" / f"{Path(image_name).stem}.png"
            lane_mask = cv2.imread(str(mask_path), cv2.IMREAD_GRAYSCALE)
            if lane_mask is None:
                raise FileNotFoundError(f"Missing YOLOP mask for task {task_id}: {mask_path}")
            height = int(image.get("height", "0"))
            width = int(image.get("width", "0"))
            if lane_mask.shape != (height, width):
                raise ValueError(f"YOLOP mask size {lane_mask.shape} != CVAT image {(height, width)}: {mask_path}")
            positive = (lane_mask > 0).astype(np.uint8)
            lane_mask = positive * 255
            distance = cv2.distanceTransform((positive == 0).astype(np.uint8), cv2.DIST_L2, 5)
            for node in list(image):
                label = node.get("label", "")
                if label in before:
                    before[label] += 1
                if label == "lane" and node.tag == "polyline":
                    points = points_of(node)
                    if len(points) < 2:
                        support, sample_count = 0.0, 0
                    else:
                        raster = np.zeros((height, width), dtype=np.uint8)
                        cv2.polylines(raster, [points], False, 1, thickness=1, lineType=cv2.LINE_8)
                        samples = raster > 0
                        sample_count = int(samples.sum())
                        support = float((distance[samples] <= args.distance_px).mean()) if sample_count else 0.0
                    scores.append(support)
                    if support < args.min_support:
                        image.remove(node)
                        rejected.append({
                            "frame": int(image.get("id", "0")),
                            "image": image_name,
                            "points": node.get("points", ""),
                            "support_fraction": round(support, 4),
                            "sample_pixels": sample_count,
                        })
                        continue
                if label in after:
                    after[label] += 1

        task_out = args.output_root / xml_path.parent.name
        if not args.report_only:
            task_out.mkdir(parents=True, exist_ok=True)
            output_xml = task_out / "annotations.xml"
            ET.indent(root, space="  ")
            tree.write(output_xml, encoding="utf-8", xml_declaration=True)
            preview_dir = task_out / "preview"
            preview_dir.mkdir(parents=True, exist_ok=True)
            previews = draw_xml_preview(root, task_id, args.images_root, preview_dir)
            preview_grid(previews, task_out / "preview_grid.jpg")

        thresholds = {}
        for threshold in (0.1, 0.2, 0.3, 0.4, 0.5):
            thresholds[str(threshold)] = sum(score >= threshold for score in scores)
        task_report = {
            "task_id": task_id,
            "task_name": task_name,
            "primary_shapes_before": before,
            "shapes_after_lane_filter": after,
            "lane_polylines_before": before["lane"],
            "lane_polylines_after": after["lane"],
            "lane_polylines_removed": before["lane"] - after["lane"],
            "lane_support_threshold_counts": thresholds,
            "mean_lane_support": round(float(np.mean(scores)), 4) if scores else 0.0,
            "median_lane_support": round(float(np.median(scores)), 4) if scores else 0.0,
            "rejected_sample": rejected[:50],
            "output_xml": None if args.report_only else str(task_out / "annotations.xml"),
            "status": "candidate labels; not human-reviewed",
        }
        aggregate["tasks"].append(task_report)
        print(
            f"{task_id} {task_name}: lane {before['lane']} -> {after['lane']}; "
            f"support bins {thresholds}",
            flush=True,
        )
    (args.output_root / "ensemble_report.json").write_text(
        json.dumps(aggregate, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Wrote {args.output_root / 'ensemble_report.json'}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary-root", type=Path, required=True,
                        help="Mask2Former per-task output root")
    parser.add_argument("--yolop-mask-root", type=Path, required=True,
                        help="YOLOP output root containing task-id/lane_masks")
    parser.add_argument("--images-root", type=Path, required=True,
                        help="CVAT volume root containing task-id/raw/*.jpg")
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--task-folder", action="append",
                        help="Limit to a primary output folder; repeat for a pilot")
    parser.add_argument("--min-support", type=float, default=0.25)
    parser.add_argument("--distance-px", type=float, default=6.0)
    parser.add_argument("--yolop-commit", required=True)
    parser.add_argument("--report-only", action="store_true")
    run(parser.parse_args())


if __name__ == "__main__":
    main()
