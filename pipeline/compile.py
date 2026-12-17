"""Schema-validating compiler for BALLAST (55-page graphic novel game script).

Merges output/bible.json, output/outline.json, output/state.json, and all 55
output/pages/L{level}_P{page:02d}.json files into:
  1. output/MASTER_SCRIPT.md  — cleanly formatted human-readable graphic novel script
  2. output/game_script.json  — unified, schema-validated game payload
"""

import json
import sys
from collections import Counter
from pathlib import Path

from prompts import BANNED_CLICHES, INTERACTION_TYPES, LAYOUT_SIZES

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "output"
PAGES_DIR = OUTPUT_DIR / "pages"
BIBLE_PATH = OUTPUT_DIR / "bible.json"
OUTLINE_PATH = OUTPUT_DIR / "outline.json"
STATE_PATH = OUTPUT_DIR / "state.json"
MASTER_MD_PATH = OUTPUT_DIR / "MASTER_SCRIPT.md"
GAME_JSON_PATH = OUTPUT_DIR / "game_script.json"

REQUIRED_PANEL_KEYS = {
    "panel_number",
    "layout_size",
    "visual_direction",
    "narration_box",
    "dialogue",
    "sfx_and_haptics",
    "interaction",
}


def validate_and_load_pages(bible: dict, outline: dict) -> tuple[list[dict], list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    compiled_levels: list[dict] = []
    interaction_counts: Counter[str] = Counter()

    if len(bible.get("levels", [])) != 5:
        errors.append(f"bible.json must define 5 levels, found {len(bible.get('levels', []))}")
    if len(bible.get("characters", [])) != 7:
        errors.append(f"bible.json must define 7 characters, found {len(bible.get('characters', []))}")

    for level_meta in bible.get("levels", []):
        lv = level_meta["level"]
        outline_level = next((x for x in outline.get("levels", []) if x["level"] == lv), None)
        if not outline_level:
            errors.append(f"Missing Level {lv} in outline.json")
            continue

        pages_compiled = []
        for page_num in range(1, 12):
            page_file = PAGES_DIR / f"L{lv}_P{page_num:02d}.json"
            if not page_file.exists():
                errors.append(f"Missing page file: {page_file.relative_to(ROOT)}")
                continue

            page_data = json.loads(page_file.read_text(encoding="utf-8"))
            panels = page_data.get("panels")
            if not isinstance(panels, list) or not (4 <= len(panels) <= 6):
                errors.append(f"{page_file.name}: must contain 4-6 panels")
                continue

            interaction_panels = 0
            for idx, panel in enumerate(panels, start=1):
                missing = REQUIRED_PANEL_KEYS - set(panel.keys())
                if missing:
                    errors.append(f"{page_file.name} panel {idx}: missing keys {sorted(missing)}")
                if panel.get("layout_size") not in LAYOUT_SIZES:
                    warnings.append(f"{page_file.name} panel {idx}: non-standard layout_size '{panel.get('layout_size')}'")
                box = panel.get("narration_box")
                if box is not None:
                    if not isinstance(box, str):
                        errors.append(f"{page_file.name} panel {idx}: narration_box must be string or null")
                    elif len(box.split()) >= 30:
                        errors.append(f"{page_file.name} panel {idx}: narration_box has {len(box.split())} words (must be < 30)")
                if not isinstance(panel.get("dialogue"), list):
                    errors.append(f"{page_file.name} panel {idx}: dialogue must be a list")
                else:
                    for line in panel["dialogue"]:
                        if not isinstance(line, dict) or "speaker" not in line or "line" not in line:
                            errors.append(f"{page_file.name} panel {idx}: invalid dialogue entry")

                inter = panel.get("interaction")
                if inter is not None:
                    interaction_panels += 1
                    for req in ("type", "prompt", "outcome_flags"):
                        if req not in inter:
                            errors.append(f"{page_file.name} panel {idx}: interaction missing '{req}'")
                    itype = inter.get("type")
                    if itype not in INTERACTION_TYPES:
                        warnings.append(f"{page_file.name} panel {idx}: custom interaction type '{itype}'")
                    else:
                        interaction_counts[itype] += 1

            if interaction_panels != 1:
                errors.append(f"{page_file.name}: expected exactly 1 interaction panel, found {interaction_panels}")

            blob = json.dumps(page_data).lower()
            for phrase in BANNED_CLICHES:
                if phrase in blob:
                    errors.append(f"{page_file.name}: banned cliche found -> '{phrase}'")

            beat = next((b for b in outline_level.get("pages", []) if b["page"] == page_num), {})
            page_data["beat_summary"] = beat.get("plot_beat", "")
            pages_compiled.append(page_data)

        compiled_levels.append(
            {
                "level": lv,
                "title": level_meta["title"],
                "location": level_meta["location"],
                "time_window": level_meta["time_window"],
                "accent_color": level_meta["accent_color"],
                "accent_hex": level_meta.get("accent_hex", ""),
                "camera_grammar": level_meta.get("camera_grammar", ""),
                "pages": pages_compiled,
            }
        )

    if len(interaction_counts) < 4:
        warnings.append(f"Low interaction variety: only {len(interaction_counts)} types used")

    return compiled_levels, errors, warnings


def render_master_markdown(bible: dict, compiled_levels: list[dict], state: dict) -> str:
    lines: list[str] = []
    lines.append(f"# {bible['title']} — 55-Page Interactive Graphic Novel Script\n")
    lines.append(f"> **{bible['logline']}**\n")
    lines.append(f"- **Setting:** {bible['setting']['city']} · {bible['setting']['season_and_window']}")
    lines.append(f"- **Visual Motif:** {bible['setting']['visual_motif']}")
    lines.append(f"- **Philosophical Spine:** {', '.join(bible.get('philosophical_lens', []))}\n")

    lines.append("## Cast\n")
    for ch in bible["characters"]:
        lines.append(
            f"- **{ch['name']} ({ch['age']})** — *{ch['role'].title()} · {ch['occupation']}*. "
            f"{ch['physical_note']} **Flaw:** {ch['flaw']} **Hidden Motive:** {ch['hidden_motive']}"
        )
    lines.append("")

    for level in compiled_levels:
        lines.append("---\n")
        lines.append(f"## LEVEL {level['level']}: {level['title'].upper()}\n")
        lines.append(
            f"**Location:** {level['location']} · **Time:** {level['time_window']} · "
            f"**Accent Color:** {level['accent_color']} (`{level['accent_hex']}`)\n"
        )
        if level.get("camera_grammar"):
            lines.append(f"*35mm Camera Notes:* {level['camera_grammar']}\n")

        for page in level["pages"]:
            lines.append(
                f"### Page {page['global_page']:02d} (L{level['level']}_P{page['page']:02d}) — "
                f"{page['location']} · {page['time_of_night']}\n"
            )
            if page.get("beat_summary"):
                lines.append(f"*Beat:* {page['beat_summary']}\n")

            for panel in page["panels"]:
                lines.append(f"#### Panel {panel['panel_number']} `[{panel['layout_size']}]`")
                lines.append(f"- **Visual:** {panel['visual_direction']}")
                if panel["narration_box"]:
                    lines.append(f"- **Caption (Herman):** *\"{panel['narration_box']}\"*")
                else:
                    lines.append("- **Caption:** *(silence)*")
                if panel["dialogue"]:
                    for d in panel["dialogue"]:
                        lines.append(f"- **{d['speaker'].upper()}:** \"{d['line']}\"")
                lines.append(f"- **SFX / Haptics:** `{panel['sfx_and_haptics']}`")
                if panel["interaction"]:
                    inter = panel["interaction"]
                    flags = ", ".join(inter.get("outcome_flags", []))
                    lines.append(
                        f"- **iOS Interaction (`{inter['type']}`):** {inter['prompt']} "
                        f"*(flags: `{flags}`)*"
                    )
                lines.append("")

    if state:
        lines.append("---\n")
        lines.append("## End-of-Night Continuity Snapshot (`state.json`)\n")
        lines.append(f"- **Injuries:** {', '.join(state.get('injuries', []))}")
        lines.append(f"- **Ammo / Painkillers:** {state.get('ammo', 0)} rounds / {state.get('painkillers', 0)} pills")
        lines.append(f"- **Clues Uncovered:** {len(state.get('clues_uncovered', []))}")
        lines.append(f"- **Dead / Trapped:** {', '.join(state.get('dead_or_trapped', []))}")
        lines.append("")

    return "\n".join(lines)


def main() -> None:
    if not BIBLE_PATH.exists() or not OUTLINE_PATH.exists():
        print("Error: output/bible.json and output/outline.json are required.", file=sys.stderr)
        sys.exit(1)

    bible = json.loads(BIBLE_PATH.read_text(encoding="utf-8"))
    outline = json.loads(OUTLINE_PATH.read_text(encoding="utf-8"))
    state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}

    compiled_levels, errors, warnings = validate_and_load_pages(bible, outline)

    for w in warnings:
        print(f"[WARN] {w}", file=sys.stderr)

    if errors:
        print(f"\nCompilation failed with {len(errors)} schema error(s):", file=sys.stderr)
        for e in errors[:25]:
            print(f"  - {e}", file=sys.stderr)
        if len(errors) > 25:
            print(f"  ... and {len(errors) - 25} more.", file=sys.stderr)
        sys.exit(1)

    total_pages = sum(len(lv["pages"]) for lv in compiled_levels)
    total_panels = sum(len(p["panels"]) for lv in compiled_levels for p in lv["pages"])
    inter_dist = Counter(
        panel["interaction"]["type"]
        for lv in compiled_levels
        for p in lv["pages"]
        for panel in p["panels"]
        if panel["interaction"] is not None
    )

    game_script = {
        "schema_version": "1.0.0",
        "meta": {
            "title": bible["title"],
            "total_levels": len(compiled_levels),
            "total_pages": total_pages,
            "total_panels": total_panels,
            "interaction_distribution": dict(inter_dist),
        },
        "bible": bible,
        "final_state": state,
        "levels": compiled_levels,
    }

    GAME_JSON_PATH.write_text(json.dumps(game_script, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MASTER_MD_PATH.write_text(render_master_markdown(bible, compiled_levels, state), encoding="utf-8")

    print(f"Compiled {total_pages} pages ({total_panels} panels) across {len(compiled_levels)} levels.")
    print(f"Interaction mix: {dict(inter_dist)}")
    print(f"Wrote: {MASTER_MD_PATH.relative_to(ROOT)}")
    print(f"Wrote: {GAME_JSON_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
