"""Check the 10-clip image package and sources.csv for QCD-25/QCD-27 issues."""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

from .cvat_video import markdown_table
from .make_clips import probe


SOURCE_COLUMNS = {
    "clip_id", "video_file", "source_type", "url_or_owner", "licence_or_consent",
    "recorded_date", "location", "start_time", "scene", "conditions", "overlap", "note",
}
SOURCE_TYPES = {"tu_quay", "dashcam_nguoi_than", "creative_commons", "owner_permission"}
SCENE_GROUPS = {
    "giao lộ có đèn": ("giao lo co den", "giao lo den", "den giao thong"),
    "đường có vạch rõ": ("vach ro", "duong co vach", "lanes clear"),
    "hẻm / vạch mờ / không vạch": ("hem", "vach mo", "khong vach", "no lane marking"),
    "đoạn nhiều biển": ("nhieu bien", "many signs"),
}


def _plain(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value.lower())
    ascii_text = "".join(char for char in normalized if not unicodedata.combining(char)).replace("đ", "d")
    return re.sub(r"[_-]+", " ", ascii_text)


def _jpg_size(path: Path) -> tuple[int, int] | None:
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    index = 2
    sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    while index < len(data):
        while index < len(data) and data[index] != 0xFF:
            index += 1
        while index < len(data) and data[index] == 0xFF:
            index += 1
        if index >= len(data):
            break
        marker = data[index]
        index += 1
        if marker in {0xD8, 0xD9} or 0xD0 <= marker <= 0xD7:
            continue
        if index + 2 > len(data):
            break
        length = int.from_bytes(data[index:index + 2], "big")
        if length < 2 or index + length > len(data):
            break
        if marker in sof and length >= 7:
            height = int.from_bytes(data[index + 3:index + 5], "big")
            width = int.from_bytes(data[index + 5:index + 7], "big")
            return width, height
        index += length
    return None


def check_dataset(root: str | Path = ".", *, team: str, expected_clips: int = 10,
                  expected_frames: int = 20, expected_overlaps: int = 2) -> dict:
    root = Path(root)
    findings: list[tuple[str, str, str]] = []
    sources_path = root / "sources.csv"
    if not sources_path.is_file():
        return {"errors": [("QCD-25", "sources.csv", "Không tìm thấy sources.csv.")], "warnings": [],
                "clip_count": 0, "frame_count": 0, "overlap_count": 0, "source_rows": []}
    with sources_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing_columns = sorted(SOURCE_COLUMNS - columns)
        for column in missing_columns:
            findings.append(("QCD-25", "sources.csv", f"Thiếu cột bắt buộc `{column}`."))
        rows = list(reader)
    if len(rows) != expected_clips:
        findings.append(("QCD-27", "sources.csv", f"Có {len(rows)} dòng clip; yêu cầu {expected_clips}."))
    clip_ids = [row.get("clip_id", "").strip() for row in rows]
    if len(set(clip_ids)) != len(clip_ids):
        findings.append(("QCD-27", "sources.csv", "clip_id bị trùng."))
    source_starts = [
        (row.get("video_file", "").strip().casefold(), row.get("start_time", "").strip())
        for row in rows
    ]
    if len(set(source_starts)) != len(rows):
        findings.append(("QCD-27", "sources.csv", "Trùng video_file và start_time; các clip từ cùng video cần mốc bắt đầu khác nhau."))

    scene_counts = {group: 0 for group in SCENE_GROUPS}
    overlap_count = 0
    for row in rows:
        clip_id = row.get("clip_id", "").strip()
        source_type = row.get("source_type", "").strip().lower()
        owner = row.get("url_or_owner", "").strip()
        licence = row.get("licence_or_consent", "").strip()
        scene = _plain(row.get("scene", ""))
        if not clip_id:
            findings.append(("QCD-27", "sources.csv", "Có dòng thiếu clip_id."))
            continue
        if not re.fullmatch(r"c\d{2}", clip_id):
            findings.append(("QCD-27", clip_id, "clip_id không theo mẫu c01, c02, …; không thể kiểm đúng thư mục frames."))
            continue
        if source_type not in SOURCE_TYPES:
            findings.append(("QCD-25", clip_id, f"source_type `{source_type or '(trống)'}` không hợp lệ."))
        if not owner:
            findings.append(("QCD-25", clip_id, "Thiếu URL video hoặc tên viết tắt người quay/chủ xe."))
        if source_type in {"creative_commons", "owner_permission"} and owner and not owner.lower().startswith(("http://", "https://")):
            findings.append(("QCD-25", clip_id, "Nguồn video online cần URL trang video để kiểm tra giấy phép/đồng ý."))
        if not row.get("start_time", "").strip():
            findings.append(("QCD-27", clip_id, "Thiếu start_time trong video gốc."))
        if not row.get("location", "").strip():
            findings.append(("QCD-25", clip_id, "Thiếu địa điểm quay hoặc khu vực video được ghi."))
        if not licence:
            findings.append(("QCD-25", clip_id, "Thiếu giấy phép hoặc xác nhận đồng ý."))
        elif source_type == "creative_commons" and not any(mark in _plain(licence) for mark in ("cc by", "cc0", "creative commons attribution")):
            findings.append(("QCD-25", clip_id, "Giấy phép online chưa ghi rõ Creative Commons CC BY hoặc giấy phép tương đương."))
        elif source_type == "dashcam_nguoi_than" and "dong y" not in _plain(licence):
            findings.append(("QCD-25", clip_id, "Nguồn camera hành trình người quen cần ghi rõ chủ xe đồng ý dùng nội bộ."))
        elif source_type == "owner_permission":
            normalized_licence = _plain(licence)
            permission_pending = any(marker in normalized_licence for marker in (
                "pending", "not confirmed", "not verified", "not recorded",
                "chua xac nhan", "chua xac minh", "chua duoc xac nhan",
                "chua co minh chung phan hoi chap thuan",
            ))
            permission_confirmed = any(marker in normalized_licence for marker in (
                "permission confirmed", "permission granted", "permission received",
                "chu kenh dong y", "da xac nhan", "dong y dung noi bo",
            ))
            if permission_pending or not permission_confirmed:
                findings.append(("QCD-25", clip_id,
                                 "Quyền chủ kênh chưa được ghi nhận rõ trong `licence_or_consent`; cần xác minh và lưu minh chứng trước khi nộp."))
        elif source_type == "tu_quay" and "tu quay" not in _plain(licence):
            findings.append(("QCD-25", clip_id, "Nguồn tự quay cần ghi rõ nhóm tự quay."))
        video_value = row.get("video_file", "").strip()
        video = Path(video_value)
        if video_value and not video.is_absolute():
            video = root / video
        if not video_value or not video.is_file():
            findings.append(("QCD-25", clip_id, f"Không tìm thấy video gốc `{video_value or '(trống)'}`."))
        else:
            try:
                info = probe(video)
                if int(info.get("height") or 0) < 720:
                    findings.append(("QCD-27", clip_id, f"Video gốc chỉ cao {info.get('height')} px; yêu cầu từ 720p."))
            except (RuntimeError, ValueError) as exc:
                findings.append(("QCD-27", clip_id, f"Không đọc được metadata video bằng ffprobe: {exc}"))
        for group, tokens in SCENE_GROUPS.items():
            if any(token in scene for token in tokens):
                scene_counts[group] += 1
        if row.get("overlap", "").strip().lower() == "yes":
            overlap_count += 1

        frame_dir = root / "frames" / clip_id
        expected_names = {f"{team}_{clip_id}_{index:03d}.jpg" for index in range(1, expected_frames + 1)}
        actual_files = sorted(path for path in frame_dir.glob("*") if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg", ".png"})
        actual_names = {path.name for path in actual_files}
        if len(actual_files) != expected_frames:
            findings.append(("QCD-27", clip_id, f"Có {len(actual_files)} ảnh; cần đúng {expected_frames}."))
        if actual_names != expected_names:
            missing = len(expected_names - actual_names)
            extra = len(actual_names - expected_names)
            findings.append(("QCD-27", clip_id, f"Tên/thứ tự ảnh không đúng `{team}_{clip_id}_001.jpg` … `{team}_{clip_id}_{expected_frames:03d}.jpg` (thiếu {missing}, thừa/sai tên {extra})."))
        seen_hashes: dict[str, str] = {}
        for image in actual_files:
            size = _jpg_size(image) if image.suffix.lower() in {".jpg", ".jpeg"} else None
            if size is None:
                findings.append(("QCD-27", str(image.relative_to(root)), "File không phải JPEG đọc được."))
            elif size[0] != 1280:
                findings.append(("QCD-27", str(image.relative_to(root)), f"Rộng {size[0]} px; yêu cầu 1280 px."))
            digest = hashlib.sha256(image.read_bytes()).hexdigest()
            if digest in seen_hashes:
                findings.append(("QCD-27", clip_id, f"Frame trùng byte: {seen_hashes[digest]} và {image.name}."))
            else:
                seen_hashes[digest] = image.name

    for group, count in scene_counts.items():
        if count < 2:
            findings.append(("QCD-27", "scene", f"Nhóm cảnh `{group}` có {count} clip; yêu cầu ít nhất 2."))
    if overlap_count != expected_overlaps:
        findings.append(("QCD-27", "overlap", f"Có {overlap_count} overlap clip; cấu hình yêu cầu {expected_overlaps}."))
    if not (root / "contact_sheet.jpg").is_file():
        findings.append(("QCD-27", "contact_sheet.jpg", "Thiếu contact sheet tổng quan cần nộp."))
    errors = [(code, item, message) for code, item, message in findings]
    warnings = [("QCD-26", "review thủ công", "Kiểm tra ảnh dùng ngoài thư mục nhóm: làm mờ biển số/mặt người và che toạ độ GPS. Script không nhận diện được thông tin cá nhân trong ảnh.")]
    frame_total = sum(len(list((root / "frames" / clip_id).glob("*.jpg"))) for clip_id in clip_ids if clip_id)
    return {"errors": errors, "warnings": warnings, "clip_count": len(rows), "frame_count": frame_total,
            "overlap_count": overlap_count, "scene_counts": scene_counts, "source_rows": rows}


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Thư mục nhóm có sources.csv, raw/ và frames/")
    parser.add_argument("--team", required=True, help="Mã nhóm trong tên frame, ví dụ teamA")
    parser.add_argument("--expected-clips", type=int, default=10)
    parser.add_argument("--expected-frames", type=int, default=20)
    parser.add_argument("--expected-overlaps", type=int, default=2,
                        help="Số clip overlap theo cấu hình dự án; mặc định 2 theo quy trình lớp.")
    parser.add_argument("--output", default="dataset_check.md")
    args = parser.parse_args()
    result = check_dataset(args.root, team=args.team, expected_clips=args.expected_clips,
                           expected_frames=args.expected_frames, expected_overlaps=args.expected_overlaps)
    rows = [(code, item, message) for code, item, message in result["errors"]]
    warning_rows = [(code, item, message) for code, item, message in result["warnings"]]
    scene_rows = [(group, count, "đạt" if count >= 2 else "thiếu") for group, count in result.get("scene_counts", {}).items()]
    report = f"""# Kiểm tra nguồn và gói frame

**Clip:** {result['clip_count']} / {args.expected_clips} · **Ảnh JPG:** {result['frame_count']} · **Overlap:** {result['overlap_count']} / {args.expected_overlaps} · **Lỗi tự động:** {len(rows)}

## Loại cảnh

{markdown_table(["Nhóm cảnh", "Số clip", "Kết quả"], scene_rows)}

## QCD-25 / QCD-27

{markdown_table(["Mã", "Clip/tệp", "Phát hiện"], rows) if rows else "Không thấy lỗi nguồn hoặc quy cách trong các kiểm tra tự động."}

## QCD-26 và kiểm tra thủ công

{markdown_table(["Mã", "Mục", "Việc cần làm"], warning_rows)}

Script kiểm tên, số lượng, kích thước và trùng file byte chính xác. Coach/reviewer vẫn phải xem tính hợp lệ của nguồn, an toàn lúc quay, biển số/mặt người/toạ độ GPS và nội dung thực tế của clip. Nguồn không được phép phải loại và thay clip; thiếu thông tin nguồn thì giữ trạng thái Hold đến khi bổ sung.
"""
    Path(args.output).write_text(report, encoding="utf-8")
    print(f"Đã ghi báo cáo: {args.output}")
    print(f"Clip {result['clip_count']}; ảnh {result['frame_count']}; lỗi tự động {len(rows)}")
    if rows:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
