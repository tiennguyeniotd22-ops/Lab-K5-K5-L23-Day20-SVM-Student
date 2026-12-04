"""Run YOLOP's lane-line head to make review-only lane masks for CVAT frames.

The object-detection and drivable-area heads are intentionally ignored. YOLOP was
trained on BDD100K; lane masks are candidate evidence and must be reviewed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

import cv2
import numpy as np
import torch
import torchvision
from torchvision.transforms import Compose, Normalize, ToTensor


def preview_grid(paths: list[Path], output: Path, columns: int = 5) -> None:
    tiles = []
    for path in paths:
        tile = cv2.imread(str(path), cv2.IMREAD_COLOR)
        if tile is None:
            continue
        tile = cv2.resize(tile, (320, 180))
        cv2.rectangle(tile, (0, 0), (130, 24), (0, 0, 0), -1)
        cv2.putText(tile, path.stem[:20], (5, 17), cv2.FONT_HERSHEY_SIMPLEX,
                    0.42, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(tile)
    if not tiles:
        raise ValueError(f"No preview images were written for {output}")
    rows = (len(tiles) + columns - 1) // columns
    canvas = np.zeros((rows * 180, columns * 320, 3), dtype=np.uint8)
    for index, tile in enumerate(tiles):
        y, x = divmod(index, columns)
        canvas[y * 180:(y + 1) * 180, x * 320:(x + 1) * 320] = tile
    output.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(output), canvas):
        raise OSError(f"Could not write {output}")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def run(args: argparse.Namespace) -> None:
    repository = args.model_repo.resolve()
    weights = args.weights.resolve()
    if not repository.is_dir() or not weights.is_file():
        raise FileNotFoundError("YOLOP source repository or checkpoint was not found")
    os.chdir(repository)
    sys.path.insert(0, str(repository))

    from lib.config import cfg
    from lib.dataset.DemoDataset import LoadImages
    from lib.models import get_net

    device = "cuda" if torch.cuda.is_available() and args.device != "cpu" else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    model = get_net(cfg).eval()
    checkpoint = torch.load(weights, map_location="cpu", weights_only=False)
    model.load_state_dict(checkpoint["state_dict"])
    model = model.to(device).eval()
    if device == "cuda":
        model = model.half()
        torch.backends.cudnn.benchmark = True

    transform = Compose([
        ToTensor(),
        Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    args.output_dir.mkdir(parents=True, exist_ok=True)
    task_reports = []
    for input_dir in args.input_dir:
        images = sorted(input_dir.glob("*.jpg"))
        if not images:
            raise FileNotFoundError(f"No JPG images in {input_dir}")
        task_id = input_dir.parent.name if input_dir.name == "raw" else input_dir.name
        task_out = args.output_dir / task_id
        mask_dir = task_out / "lane_masks"
        preview_dir = task_out / "preview"
        mask_dir.mkdir(parents=True, exist_ok=True)
        preview_dir.mkdir(parents=True, exist_ok=True)
        pixels = []
        previews = []
        for frame_index, input_image in enumerate(images):
            path, img, img0, _, shapes = next(iter(LoadImages(str(input_image), img_size=args.img_size)))
            tensor = transform(img).unsqueeze(0).to(device=device, dtype=dtype)
            with torch.inference_mode():
                _, _, lane_logits = model(tensor)

            height, width = tensor.shape[-2:]
            pad_w, pad_h = shapes[1][1]
            pad_w, pad_h = int(pad_w), int(pad_h)
            ratio = shapes[1][0][1]
            cropped = lane_logits[:, :, pad_h:height - pad_h, pad_w:width - pad_w]
            resized = torch.nn.functional.interpolate(
                cropped, scale_factor=int(1 / ratio), mode="bilinear"
            )
            mask = resized.argmax(1).squeeze().byte().cpu().numpy()
            if mask.shape != img0.shape[:2]:
                raise RuntimeError(
                    f"YOLOP output {mask.shape} does not match frame {img0.shape[:2]}: {path}"
                )
            binary = (mask == 1).astype(np.uint8) * 255
            mask_path = mask_dir / f"{input_image.stem}.png"
            if not cv2.imwrite(str(mask_path), binary):
                raise OSError(f"Could not write {mask_path}")
            overlay = img0.copy()
            overlay[binary > 0] = (0, 255, 0)
            preview_path = preview_dir / f"{input_image.stem}_yolop.jpg"
            if not cv2.imwrite(str(preview_path), cv2.addWeighted(img0, 0.65, overlay, 0.35, 0)):
                raise OSError(f"Could not write {preview_path}")
            pixels.append(int((binary > 0).sum()))
            previews.append(preview_path)
            print(
                f"task={task_id} {frame_index + 1}/{len(images)} {input_image.name}: "
                f"lane_pixels={pixels[-1]} ({100 * pixels[-1] / binary.size:.3f}%)",
                flush=True,
            )

        grid = task_out / "preview_grid.jpg"
        preview_grid(previews, grid)
        task_report = {
            "task_id": task_id,
            "frame_count": len(images),
            "lane_pixels_by_frame": pixels,
            "lane_pixels_total": sum(pixels),
            "frames_with_lane": sum(value > 0 for value in pixels),
            "mask_dir": str(mask_dir),
            "preview_grid": str(grid),
            "status": "YOLOP lane-head suggestions only; not human-reviewed",
        }
        (task_out / "report.json").write_text(
            json.dumps(task_report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        task_reports.append(task_report)

    report = {
        "model": "YOLOP (HUST-VL YOLOP)",
        "model_repository_commit": args.model_commit,
        "checkpoint_sha256": sha256_file(weights),
        "torch_version": torch.__version__,
        "torchvision_version": torchvision.__version__,
        "device": device,
        "input_tasks": len(task_reports),
        "frame_count": sum(item["frame_count"] for item in task_reports),
        "lane_pixels_total": sum(item["lane_pixels_total"] for item in task_reports),
        "frames_with_lane": sum(item["frames_with_lane"] for item in task_reports),
        "used_outputs": ["lane-line segmentation"],
        "ignored_outputs": ["vehicle detection", "drivable-area segmentation"],
        "tasks": task_reports,
        "status": "candidate masks only; require human review",
    }
    (args.output_dir / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Wrote {args.output_dir / 'report.json'}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", action="append", type=Path, required=True,
                        help="CVAT task raw-image directory; repeat once per task")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--model-repo", type=Path, required=True)
    parser.add_argument("--weights", type=Path, required=True)
    parser.add_argument("--model-commit", required=True)
    parser.add_argument("--img-size", type=int, default=640)
    parser.add_argument("--device", choices=("auto", "cuda", "cpu"), default="auto")
    run(parser.parse_args())


if __name__ == "__main__":
    main()
