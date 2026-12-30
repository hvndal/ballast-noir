#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw

REPO = Path(__file__).resolve().parents[1]
PROMPTS = REPO / "assets" / "art_pack" / "prompts_001_105.json"
PENDING = REPO / "assets" / "pending_ai_prompts"
CHAPTERS = [f"ch{i:02d}" for i in range(1, 7)]


def expand_chapter(value: str) -> set[str]:
    if value == "all":
        return set(CHAPTERS)
    result: set[str] = set()
    for part in value.split(","):
        part = part.strip()
        if "-" in part:
            start, end = part.split("-", 1)
            a = CHAPTERS.index(start)
            b = CHAPTERS.index(end)
            result.update(CHAPTERS[a : b + 1])
        elif part in CHAPTERS:
            result.add(part)
    return result


def fallback_image(item: dict, path: Path) -> Image.Image:
    kind = item.get("kind", "cutout")
    size = {
        "scene": (768, 432),
        "modal": (640, 480),
        "scribble": (512, 360),
        "portrait": (384, 384),
        "prop": (512, 512),
    }.get(kind, (384, 512))
    image = Image.new("RGBA", size, (236, 230, 216, 255))
    draw = ImageDraw.Draw(image)
    w, h = size
    ink = (7, 7, 9, 255)
    paper = (236, 230, 216, 255)
    draw.rectangle((8, 8, w - 9, h - 9), outline=ink, width=4)
    seed = int(item.get("num", 1))
    cx = w // 2 + ((seed % 5) - 2) * 5
    if kind in {"scene", "modal", "scribble"}:
        for i in range(9):
            y = int(h * (0.18 + i * 0.065))
            draw.line((w * 0.12, y, w * (0.88 - (i % 3) * 0.08), y + h * 0.12), fill=ink, width=3)
        draw.rectangle((w * 0.16, h * 0.15, w * 0.84, h * 0.72), outline=ink, width=5)
        draw.line((w * 0.16, h * 0.72, w * 0.84, h * 0.15), fill=ink, width=3)
    else:
        radius = int(min(w, h) * 0.1)
        draw.ellipse((cx - radius, int(h * 0.14), cx + radius, int(h * 0.14) + radius * 2), fill=ink)
        draw.polygon(
            [
                (cx - w * 0.18, h * 0.36),
                (cx + w * 0.18, h * 0.36),
                (cx + w * 0.24, h * 0.75),
                (cx + w * 0.08, h * 0.75),
                (cx + w * 0.13, h * 0.9),
                (cx - w * 0.02, h * 0.9),
                (cx, h * 0.69),
                (cx - w * 0.13, h * 0.9),
                (cx - w * 0.24, h * 0.9),
                (cx - w * 0.17, h * 0.72),
            ],
            fill=ink,
        )
        for i in range(8):
            y = int(h * (0.42 + i * 0.035))
            draw.line((cx - w * 0.12, y, cx + w * 0.09, y + h * 0.07), fill=paper, width=3)
    label = item.get("id", path.stem).replace("_", " ").upper()
    draw.rectangle((0, h - 46, w, h), fill=paper)
    draw.text((18, h - 34), label[:42], fill=ink)
    draw.rectangle((18, 18, 74, 25), fill=(138, 34, 34, 255))
    return image


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate non-clobbering BALLAST ink placeholders")
    parser.add_argument("--chapter", choices=[*CHAPTERS[1:], "all"], default="all")
    parser.add_argument("--no-overwrite", action="store_true", default=True)
    args = parser.parse_args()
    selected = set(CHAPTERS[1:]) if args.chapter == "all" else {args.chapter}
    items = json.loads(PROMPTS.read_text(encoding="utf-8"))
    created: list[str] = []
    skipped: list[str] = []
    pending: dict[str, list[dict]] = {chapter: [] for chapter in selected}
    for item in items:
        chapters = expand_chapter(item.get("chapter", "all"))
        for cooked in item.get("cooked_paths", []):
            target = REPO / cooked
            if not (chapters & selected):
                continue
            if target.exists():
                skipped.append(cooked)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            fallback_image(item, target).save(target, "WEBP", quality=82, method=6)
            created.append(cooked)
            for chapter in chapters & selected:
                pending[chapter].append(item)
    PENDING.mkdir(parents=True, exist_ok=True)
    for chapter, chapter_items in pending.items():
        if not chapter_items:
            continue
        unique = {item["id"]: item for item in chapter_items}
        lines = [f"# {chapter.upper()} pending sprite prompts", ""]
        for item in unique.values():
            lines.extend([f"## {item['id']}", "", item.get("prompt", item.get("title", "")), ""])
        (PENDING / f"{chapter}_sprites.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"created": len(created), "skipped_existing": len(skipped), "files": created}, indent=2))


if __name__ == "__main__":
    main()
