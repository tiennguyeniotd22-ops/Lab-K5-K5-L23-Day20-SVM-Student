"""Prepare 4-second clips as ordered 20-frame JPG sequences for CVAT."""

from __future__ import annotations

import argparse
import csv
import json
from math import ceil
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unicodedata


def _run(command: list[str]) -> str:
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True, encoding="utf-8")
    except FileNotFoundError as exc:
        raise RuntimeError(f"Không tìm thấy {command[0]}; cài FFmpeg và thêm vào PATH.") from exc
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(exc.stderr.strip() or f"Lệnh thất bại: {' '.join(command)}") from exc
    return result.stdout


def _ffmpeg_binary() -> str:
    executable = shutil.which("ffmpeg")
    if executable:
        return executable
    try:
        import imageio_ffmpeg
    except ImportError as exc:
        raise RuntimeError("Không tìm thấy ffmpeg; cài FFmpeg và thêm vào PATH.") from exc
    return imageio_ffmpeg.get_ffmpeg_exe()


def probe(input_path: str | Path) -> dict:
    source = Path(input_path)
    ffprobe = shutil.which("ffprobe")
    if ffprobe:
        payload = json.loads(_run([ffprobe, "-v", "error", "-show_format", "-show_streams",
                                   "-of", "json", str(source)]))
        video = next((stream for stream in payload.get("streams", []) if stream.get("codec_type") == "video"), None)
        if video is None:
            raise ValueError(f"Không tìm thấy video stream trong {source}")
        return {"file": str(source), "duration_seconds": float(payload.get("format", {}).get("duration", 0)),
                "width": video.get("width"), "height": video.get("height"),
                "frame_rate": video.get("avg_frame_rate"), "codec": video.get("codec_name"),
                "audio_present": any(stream.get("codec_type") == "audio" for stream in payload.get("streams", []))}

    try:
        import imageio_ffmpeg
    except ImportError as exc:
        raise RuntimeError("Không tìm thấy ffprobe; cài FFmpeg (ffprobe) và thêm vào PATH.") from exc
    frames = imageio_ffmpeg.read_frames(str(source), pix_fmt="rgb24")
    try:
        metadata = next(frames)
    except StopIteration as exc:
        raise ValueError(f"Không tìm thấy video stream trong {source}") from exc
    finally:
        frames.close()
    width, height = metadata.get("source_size", metadata.get("size", (None, None)))
    return {"file": str(source), "duration_seconds": float(metadata.get("duration") or 0),
            "width": width, "height": height, "frame_rate": metadata.get("fps"),
            "codec": metadata.get("codec"), "audio_present": bool(metadata.get("audio_codec"))}


def cut_frames(source: str | Path, destination: str | Path, start: str,
               fps: int = 5, frame_count: int = 20, width: int = 1280) -> list[Path]:
    target = Path(destination)
    target.mkdir(parents=True, exist_ok=True)
    pattern = target / "%03d.jpg"
    _run([_ffmpeg_binary(), "-hide_banner", "-y", "-ss", start, "-i", str(source), "-vf",
          f"fps={fps},scale={width}:-2", "-frames:v", str(frame_count), "-q:v", "2", str(pattern)])
    return sorted(target.glob("*.jpg"))


def _clip_sheet(sequence: str, output: Path, width: int = 320) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    _run([_ffmpeg_binary(), "-hide_banner", "-y", "-framerate", "5", "-start_number", "1",
          "-i", sequence, "-vf", f"scale={width}:-2,tile=5x4", "-frames:v", "1", str(output)])


def _overview(first_frames: list[Path], output: Path, width: int = 320, columns: int = 5) -> None:
    if not first_frames:
        raise ValueError("Không có frame để tạo contact sheet.")
    output.parent.mkdir(parents=True, exist_ok=True)
    inputs: list[str] = []
    for frame in first_frames:
        inputs.extend(["-i", str(frame)])
    rows = ceil(len(first_frames) / columns)
    filters = [f"[{index}:v]scale={width}:{width * 9 // 16}[v{index}]" for index in range(len(first_frames))]
    layout = "|".join(f"{(index % columns) * width}_{(index // columns) * (width * 9 // 16)}"
                      for index in range(len(first_frames)))
    streams = "".join(f"[v{index}]" for index in range(len(first_frames)))
    filters.append(f"{streams}xstack=inputs={len(first_frames)}:layout={layout}:fill=black[out]")
    _run([_ffmpeg_binary(), "-hide_banner", "-y", *inputs, "-filter_complex", ";".join(filters),
          "-map", "[out]", "-frames:v", "1", str(output)])


def prepare(sources_csv: str | Path, *, team: str, output_root: str | Path = ".",
            fps: int = 5, frame_count: int = 20, width: int = 1280) -> list[Path]:
    if not re.fullmatch(r"[A-Za-z0-9_-]+", team):
        raise ValueError("Tên nhóm chỉ dùng chữ Latin, số, dấu gạch ngang hoặc gạch dưới.")
    required = {"clip_id", "video_file", "start_time", "source_type", "url_or_owner", "licence_or_consent"}
    with Path(sources_csv).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = sorted(required - set(reader.fieldnames or []))
        if missing:
            raise ValueError("sources.csv thiếu cột: " + ", ".join(missing))
        rows = list(reader)
    if not rows:
        raise ValueError("sources.csv chưa có dòng video.")
    source_starts = [
        (row.get("video_file", "").strip().casefold(), row.get("start_time", "").strip())
        for row in rows
    ]
    if len(set(source_starts)) != len(rows):
        raise ValueError("Trùng video_file và start_time; các clip từ cùng video phải có mốc bắt đầu khác nhau.")
    clip_ids = [row.get("clip_id", "").strip() for row in rows]
    if len(set(clip_ids)) != len(clip_ids) or any(not re.fullmatch(r"c\d{2}", clip_id) for clip_id in clip_ids):
        raise ValueError("clip_id phải là duy nhất và theo mẫu c01, c02, …")
    root = Path(output_root)
    first_frames: list[Path] = []
    sheets: list[Path] = []
    for row in rows:
        clip_id = row["clip_id"].strip()
        if not re.fullmatch(r"c\d{2}", clip_id):
            raise ValueError(f"clip_id `{clip_id}` không đúng mẫu c01, c02, …")
        source_type = row["source_type"].strip().lower()
        owner = row["url_or_owner"].strip()
        licence = "".join(character for character in unicodedata.normalize("NFKD", row["licence_or_consent"].strip().lower())
                           if not unicodedata.combining(character)).replace("đ", "d")
        if not owner or not licence:
            raise ValueError(f"{clip_id}: điền URL/chủ xe và giấy phép/đồng ý trước khi cắt hoặc đưa vào CVAT.")
        if source_type not in {"tu_quay", "dashcam_nguoi_than", "creative_commons", "owner_permission"}:
            raise ValueError(f"{clip_id}: source_type phải là tu_quay, dashcam_nguoi_than, creative_commons hoặc owner_permission.")
        if source_type == "tu_quay" and "tu quay" not in licence:
            raise ValueError(f"{clip_id}: ghi rõ `nhóm tự quay` trong licence_or_consent.")
        if source_type == "dashcam_nguoi_than" and "dong y" not in licence:
            raise ValueError(f"{clip_id}: ghi rõ chủ xe `đồng ý dùng nội bộ` trong licence_or_consent.")
        if source_type == "creative_commons" and not any(mark in licence for mark in ("cc by", "cc0", "creative commons attribution")):
            raise ValueError(f"{clip_id}: chỉ dùng Creative Commons CC BY hoặc giấy phép tương đương; ghi license cụ thể.")
        if source_type == "owner_permission":
            pending_markers = (
                "pending", "not confirmed", "not verified", "not recorded",
                "chua xac nhan", "chua xac minh", "chua duoc xac nhan",
            )
            confirmed_markers = (
                "permission confirmed", "permission granted", "permission received",
            )
            if any(marker in licence for marker in pending_markers) or not any(
                marker in licence for marker in confirmed_markers
            ):
                raise ValueError(
                    f"{clip_id}: xác nhận đã có phép của chủ kênh trong licence_or_consent trước khi cắt."
                )
        source = Path(row["video_file"].strip())
        if not source.is_file():
            raise ValueError(f"Không tìm thấy video {source} (clip {clip_id}). Tải video trước rồi chạy lại.")
        start = row["start_time"].strip()
        if not start:
            raise ValueError(f"Clip {clip_id} chưa có start_time trong sources.csv.")
        clip_dir = root / "frames" / clip_id
        prefix = f"{team}_{clip_id}_"
        # Cut into a temporary sequence to preserve the lab's team/clip naming convention.
        temporary = root / "frames" / ".tmp" / clip_id
        temporary.mkdir(parents=True, exist_ok=True)
        for stale in temporary.glob("*.jpg"):
            stale.unlink()
        generated = cut_frames(source, temporary, start, fps, frame_count, width)
        if len(generated) != frame_count:
            raise RuntimeError(f"{clip_id}: ffmpeg tạo {len(generated)} frame, cần đúng {frame_count}.")
        clip_dir.mkdir(parents=True, exist_ok=True)
        for old in clip_dir.glob("*.jpg"):
            old.unlink()
        renamed: list[Path] = []
        for index, frame in enumerate(generated, 1):
            destination = clip_dir / f"{prefix}{index:03d}.jpg"
            frame.replace(destination)
            renamed.append(destination)
        sheet_path = root / "contact_sheets" / f"{clip_id}.jpg"
        _clip_sheet(str(clip_dir / f"{prefix}%03d.jpg"), sheet_path)
        first_frames.append(renamed[0])
        sheets.append(sheet_path)
        print(f"{clip_id}: {len(renamed)} frame → {clip_dir}")
    _overview(first_frames, root / "contact_sheet.jpg")
    temporary_root = root / "frames" / ".tmp"
    if temporary_root.exists():
        directories = sorted((path for path in temporary_root.rglob("*") if path.is_dir()),
                             key=lambda path: len(path.parts), reverse=True)
        for directory in directories:
            if not any(directory.iterdir()):
                directory.rmdir()
        if not any(temporary_root.iterdir()):
            temporary_root.rmdir()
    print(f"Contact sheet tổng: {root / 'contact_sheet.jpg'}")
    print(f"Contact sheet từng clip: {root / 'contact_sheets'}")
    return sheets


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p_probe = commands.add_parser("probe", help="Đọc metadata video bằng ffprobe")
    p_probe.add_argument("input")
    p_probe.add_argument("--output", help="Lưu metadata JSON")
    p_prepare = commands.add_parser("prepare", help="Đọc sources.csv, cắt ảnh và tạo contact sheet")
    p_prepare.add_argument("--sources", default="sources.csv")
    p_prepare.add_argument("--team", required=True, help="Mã nhóm dùng trong tên file, ví dụ teamA")
    p_prepare.add_argument("--output-root", default=".")
    p_prepare.add_argument("--fps", type=int, default=5)
    p_prepare.add_argument("--frames", type=int, default=20)
    p_prepare.add_argument("--width", type=int, default=1280)
    args = parser.parse_args()
    try:
        if args.command == "probe":
            rendered = json.dumps(probe(args.input), ensure_ascii=False, indent=2)
            if args.output:
                Path(args.output).write_text(rendered, encoding="utf-8")
                print(f"Đã ghi metadata: {args.output}")
            else:
                print(rendered)
        else:
            prepare(args.sources, team=args.team, output_root=args.output_root,
                    fps=args.fps, frame_count=args.frames, width=args.width)
    except (RuntimeError, ValueError) as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
