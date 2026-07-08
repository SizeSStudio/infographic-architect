#!/usr/bin/env python3
"""Lightweight SVG infographic QA.

Flags common presentation risks: text near canvas edges, dense text counts,
oversized labels, small-card text overflow, connector lines crossing labels, and
missing semantic groups. It is intentionally conservative; manual screenshot
review remains required.
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


SVG_NS_RE = re.compile(r"^\{.*\}")
PATH_TOKEN_RE = re.compile(r"[AaCcHhLlMmQqSsTtVvZz]|-?\d+(?:\.\d+)?")
PATH_ARG_COUNTS = {
    "A": 7,
    "C": 6,
    "H": 1,
    "L": 2,
    "M": 2,
    "Q": 4,
    "S": 4,
    "T": 2,
    "V": 1,
    "Z": 0,
}


def strip_ns(tag: str) -> str:
    return SVG_NS_RE.sub("", tag)


def parse_num(value: str | None) -> float | None:
    if value is None:
        return None
    match = re.match(r"-?\d+(?:\.\d+)?", value.strip())
    return float(match.group(0)) if match else None


def is_number_token(token: str) -> bool:
    return bool(re.fullmatch(r"-?\d+(?:\.\d+)?", token))


def estimate_text_bbox(el: ET.Element) -> tuple[float, float, float, float, str] | None:
    text = "".join(el.itertext()).strip()
    x = parse_num(el.attrib.get("x"))
    y = parse_num(el.attrib.get("y"))
    size = parse_num(el.attrib.get("font-size")) or 16
    if x is None or y is None or not text:
        return None

    cjk_count = len(re.findall(r"[\u3000-\u9fff\uff00-\uffef]", text))
    other_count = max(len(text) - cjk_count, 0)
    approx_width = cjk_count * size * 0.92 + other_count * size * 0.56
    anchor = el.attrib.get("text-anchor")
    if anchor == "middle":
        text_left = x - approx_width / 2
        text_right = x + approx_width / 2
    elif anchor == "end":
        text_left = x - approx_width
        text_right = x
    else:
        text_left = x
        text_right = x + approx_width

    text_top = y - size * 0.9
    text_bottom = y + size * 0.25
    return (text_left, text_top, text_right, text_bottom, text)


def parse_simple_path_segments(d: str) -> list[tuple[float, float, float, float]]:
    """Extract horizontal/vertical line segments from simple SVG path commands."""
    tokens = PATH_TOKEN_RE.findall(d)
    segments: list[tuple[float, float, float, float]] = []
    i = 0
    cmd: str | None = None
    x: float | None = None
    y: float | None = None

    while i < len(tokens):
        token = tokens[i]
        if not is_number_token(token):
            cmd = token
            i += 1
            if cmd.upper() == "Z":
                continue

        if cmd is None:
            break

        upper = cmd.upper()
        arg_count = PATH_ARG_COUNTS.get(upper)
        if arg_count is None or i + arg_count > len(tokens):
            break
        args = tokens[i : i + arg_count]
        if any(not is_number_token(arg) for arg in args):
            continue
        values = [float(arg) for arg in args]
        relative = cmd.islower()

        if upper == "M":
            nx = (x or 0) + values[0] if relative else values[0]
            ny = (y or 0) + values[1] if relative else values[1]
            x, y = nx, ny
            cmd = "l" if relative else "L"
        elif upper == "H" and x is not None and y is not None:
            nx = x + values[0] if relative else values[0]
            if abs(nx - x) > 1:
                segments.append((x, y, nx, y))
            x = nx
        elif upper == "V" and x is not None and y is not None:
            ny = y + values[0] if relative else values[0]
            if abs(ny - y) > 1:
                segments.append((x, y, x, ny))
            y = ny
        elif upper == "L" and x is not None and y is not None:
            nx = x + values[0] if relative else values[0]
            ny = y + values[1] if relative else values[1]
            if abs(nx - x) < 1 or abs(ny - y) < 1:
                segments.append((x, y, nx, ny))
            x, y = nx, ny
        elif upper in {"C", "S", "Q", "T", "A"}:
            end_x, end_y = values[-2], values[-1]
            x = (x or 0) + end_x if relative else end_x
            y = (y or 0) + end_y if relative else end_y

        i += arg_count

    return segments


def segment_intersects_text(
    segment: tuple[float, float, float, float],
    bbox: tuple[float, float, float, float, str],
) -> bool:
    x1, y1, x2, y2 = segment
    left, top, right, bottom, _ = bbox
    pad = 2
    if abs(y1 - y2) < 1:
        sx1, sx2 = sorted((x1, x2))
        overlap = min(sx2, right + pad) - max(sx1, left - pad)
        return top - pad <= y1 <= bottom + pad and overlap >= 10
    if abs(x1 - x2) < 1:
        sy1, sy2 = sorted((y1, y2))
        overlap = min(sy2, bottom + pad) - max(sy1, top - pad)
        return left - pad <= x1 <= right + pad and overlap >= 8
    return False


def has_ancestor(
    el: ET.Element,
    parent_map: dict[ET.Element, ET.Element],
    tag_name: str,
) -> bool:
    parent = parent_map.get(el)
    while parent is not None:
        if strip_ns(parent.tag) == tag_name:
            return True
        parent = parent_map.get(parent)
    return False


def iter_svg_files(path: Path) -> list[Path]:
    if path.is_dir():
        return sorted(path.glob("*.svg"))
    return [path] if path.suffix.lower() == ".svg" else []


def lint_file(path: Path) -> list[str]:
    warnings: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except Exception as exc:
        return [f"ERROR parse failed: {exc}"]

    view_box = root.attrib.get("viewBox", "")
    parts = [parse_num(p) for p in view_box.split()]
    if len(parts) == 4 and all(p is not None for p in parts):
        _, _, width, height = parts  # type: ignore[misc]
    else:
        width, height = 1280.0, 720.0
        warnings.append("WARN missing or nonstandard viewBox; assumed 1280x720")

    groups = [el for el in root.iter() if strip_ns(el.tag) == "g" and el.attrib.get("id")]
    if len(groups) < 3:
        warnings.append("WARN fewer than 3 semantic <g id> groups")

    parent_map = {child: parent for parent in root.iter() for child in parent}
    path_nodes = [
        el
        for el in root.iter()
        if strip_ns(el.tag) == "path" and not has_ancestor(el, parent_map, "defs")
    ]
    for idx, path_el in enumerate(path_nodes, start=1):
        if "stroke" in path_el.attrib and "fill" not in path_el.attrib:
            warnings.append(f"WARN stroked path without fill=none #{idx}")

    text_nodes = [el for el in root.iter() if strip_ns(el.tag) == "text"]
    text_bboxes = [bbox for el in text_nodes if (bbox := estimate_text_bbox(el))]
    rects = []
    for rect in root.iter():
        if strip_ns(rect.tag) != "rect":
            continue
        rx = parse_num(rect.attrib.get("x")) or 0
        ry = parse_num(rect.attrib.get("y")) or 0
        rw = parse_num(rect.attrib.get("width"))
        rh = parse_num(rect.attrib.get("height"))
        if rw and rh and rw > 24 and rh > 16:
            rects.append((rx, ry, rw, rh))

    if len(text_nodes) > 80:
        warnings.append(f"WARN high text node count: {len(text_nodes)}")

    for path_idx, path_el in enumerate(path_nodes, start=1):
        if "stroke" not in path_el.attrib:
            continue
        d = path_el.attrib.get("d")
        if not d:
            continue
        for segment in parse_simple_path_segments(d):
            if abs(segment[0] - segment[2]) < 1 and abs(segment[1] - segment[3]) < 1:
                continue
            for bbox in text_bboxes:
                if segment_intersects_text(segment, bbox):
                    warnings.append(
                        f"WARN connector may cross text path #{path_idx}: {bbox[4][:30]}"
                    )
                    break

    for idx, el in enumerate(text_nodes, start=1):
        text = "".join(el.itertext()).strip()
        x = parse_num(el.attrib.get("x"))
        y = parse_num(el.attrib.get("y"))
        size = parse_num(el.attrib.get("font-size")) or 16
        if x is None or y is None:
            continue
        cjk_count = len(re.findall(r"[\u3000-\u9fff\uff00-\uffef]", text))
        other_count = max(len(text) - cjk_count, 0)
        approx_width = cjk_count * size * 0.92 + other_count * size * 0.56
        anchor = el.attrib.get("text-anchor")
        if anchor == "middle":
            text_left = x - approx_width / 2
            text_right = x + approx_width / 2
        elif anchor == "end":
            text_left = x - approx_width
            text_right = x
        else:
            text_left = x
            text_right = x + approx_width

        if x < 36 or y < 28 or y > height - 12:
            warnings.append(f"WARN text near canvas edge #{idx}: {text[:30]}")
        if text_right > width - 24:
            warnings.append(f"WARN possible right overflow #{idx}: {text[:30]}")
        if size < 11:
            warnings.append(f"WARN small text below 11px #{idx}: {text[:30]}")
        if len(text) > 34 and size >= 14:
            warnings.append(f"WARN long label may need line split #{idx}: {text[:34]}")

        containing_rects = [
            rect
            for rect in rects
            if rect[0] - 2 <= x <= rect[0] + rect[2] + 2
            and rect[1] <= y <= rect[1] + rect[3] + size * 0.4
        ]
        if containing_rects:
            rx, ry, rw, rh = min(containing_rects, key=lambda rect: rect[2] * rect[3])
            if rw > 360:
                continue
            pad = 8 if rw < 180 or rh < 44 else 12
            if text_left < rx + pad or text_right > rx + rw - pad:
                warnings.append(
                    f"WARN text may overflow containing rect #{idx}: {text[:34]}"
                )

    return warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: svg_infographic_lint.py <svg-or-directory>", file=sys.stderr)
        return 2
    files = iter_svg_files(Path(sys.argv[1]))
    if not files:
        print("No SVG files found", file=sys.stderr)
        return 2

    errors = 0
    for file in files:
        warnings = lint_file(file)
        print(f"{file.name}: {'OK' if not warnings else str(len(warnings)) + ' warning(s)'}")
        for warning in warnings:
            print(f"  {warning}")
        errors += sum(1 for warning in warnings if warning.startswith("ERROR"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
