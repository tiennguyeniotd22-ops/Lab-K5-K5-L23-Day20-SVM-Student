"""Dependency-free smoke checks on tiny generated CVAT video 1.1 examples."""

from __future__ import annotations

from pathlib import Path
import tempfile

from .cvat_video import compare, read_cvat
from .gold_compare import decide
from .prelabel_acceptance import count_acceptance


def _write(path: Path, right: float, color: str, *, include_second: bool = True) -> None:
    second = ('<box frame="2" outside="0" occluded="0" keyframe="1" '
              f'xtl="{right}" ytl="10" xbr="{right + 20}" ybr="30" />' if include_second else '')
    xml = f'''<?xml version="1.0" encoding="utf-8"?>
<annotations><version>1.1</version><meta><task><size>3</size><original_size><width>100</width><height>80</height></original_size>
<labels><label><name>traffic_light</name></label></labels></task></meta>
<track id="1" label="traffic_light" source="manual">
<box frame="0" outside="0" occluded="0" keyframe="1" xtl="{right}" ytl="10" xbr="{right + 20}" ybr="30"><attribute name="color">{color}</attribute></box>
{second}</track></annotations>'''
    path.write_text(xml, encoding="utf-8")


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="day20-selftest-") as folder:
        root = Path(folder)
        first, same, edited = root / "first.xml", root / "same.xml", root / "edited.xml"
        _write(first, 10, "red")
        _write(same, 10, "red")
        _write(edited, 14, "green")
        a, b = read_cvat(first), read_cvat(same)
        assert a.frame_count == 3 and len(a.frames[1]) == 1, "keyframe interpolation"
        assert compare(a, b)["overall"]["f1"] == 1.0, "identical exports have F1 1"
        changed = count_acceptance(a, read_cvat(edited))
        assert changed["counts"]["edit"] == 1, "edited track is counted as edit"
        assert decide(60, 0, 4, 0)[0] == "Rework", "major errors above five percent"
        assert decide(60, 0, 3, 0)[0] == "Release", "five percent is allowed"
    print("Selftest OK: parser, interpolation, IAA, pre-label comparison, QA decision")


if __name__ == "__main__":
    main()
