#!/usr/bin/env python3
"""
BALLAST — Resumable 60-Page Level 1 Steam-Trending Master Prompt Generator.

Supports:
  --mode authored (default): Deterministically writes all 60 research-backed
                  JSON page blueprints into output/steam_bible/pages/P01..P60.json
                  skipping existing files unless --force is passed.
  --mode api:     Optionally expands or re-authors missing pages through any
                  OpenAI-compatible endpoint configured in pipeline/.env
                  (BASE_URL, API_KEY, MODEL).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "output" / "steam_bible"
PAGES_DIR = OUT_DIR / "pages"
BLUEPRINT_PATH = OUT_DIR / "blueprint.json"
ENV_PATH = ROOT / "pipeline" / ".env"

sys.path.insert(0, str(ROOT / "pipeline"))
from steam_overhaul_research import compute_summary  # noqa: E402
from steam_bible_data_1 import PAGES_01_20  # noqa: E402
from steam_bible_data_2 import PAGES_21_40  # noqa: E402
from steam_bible_data_3 import PAGES_41_60  # noqa: E402

BANNED_CLICHES = [
    "neon-drenched",
    "concrete jungle",
    "demons of his past",
    "the city never sleeps",
    "a web of lies",
    "little did he know",
    "shadows danced",
    "cold steel",
    "symphony of violence",
    "cyberpunk neon",
]


def load_dotenv(path: Path) -> Dict[str, str]:
    env: Dict[str, str] = {}
    if not path.exists():
        return env
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def validate_no_cliches(page: Dict[str, object]) -> List[str]:
    """Check narrative/spec text (excluding explicit negative ban lists) for AI clichés."""
    hits: List[str] = []
    # Check prose fields excluding P51's explicit negative-prompt quote of banned phrases
    fields = ["title", "subtitle", "feel_mandate", "research_anchor", "optimization_hack", "pass_fail_gate"]
    blob = " ".join(str(page.get(f, "")) for f in fields).lower()
    for phrase in BANNED_CLICHES:
        if phrase in blob:
            hits.append(phrase)
    return hits


def expand_via_api(page: Dict[str, object], env: Dict[str, str]) -> Dict[str, object]:
    base_url = env.get("BASE_URL") or os.environ.get("BASE_URL", "")
    api_key = env.get("API_KEY") or os.environ.get("API_KEY", "")
    model = env.get("MODEL") or os.environ.get("MODEL", "")
    if not (base_url and api_key and model):
        raise RuntimeError("Missing BASE_URL, API_KEY, or MODEL in pipeline/.env for --mode api")

    system_msg = (
        "You are an acclaimed Steam indie game art director and graphics programmer. "
        "Refine and deepen the provided Level 1 page JSON for BALLAST (a 2.5D Don't Starve x "
        "Kentucky Route Zero x Signalis cutaway ink noir game). Return valid JSON with identical keys. "
        "NEVER use banned AI clichés: " + ", ".join(BANNED_CLICHES)
    )
    payload = {
        "model": model,
        "temperature": 0.4,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": json.dumps(page, ensure_ascii=False)},
        ],
    }
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    content = data["choices"][0]["message"]["content"]
    return json.loads(content)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate resumable 60-page Steam Level 1 Prompt Bible.")
    parser.add_argument("--mode", choices=["authored", "api"], default="authored")
    parser.add_argument("--force", action="store_true", help="Overwrite existing page JSON files.")
    args = parser.parse_args()

    all_pages = PAGES_01_20 + PAGES_21_40 + PAGES_41_60
    assert len(all_pages) == 60, f"Expected 60 pages, got {len(all_pages)}"

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    PAGES_DIR.mkdir(parents=True, exist_ok=True)

    metrics = compute_summary()
    (OUT_DIR / "research_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    blueprint = {
        "title": "BALLAST — Level 1 Steam-Trending Master Production & Prompt Bible",
        "chapter": "Chapter 01: The Room & The Stairs",
        "architecture": "2.5D Cutaway Ink Diorama + Kinetic Graphic-Novel Close-Ups (WebGL2/Three.js)",
        "total_pages": len(all_pages),
        "totals_snapshot": metrics["totals"],
        "parts": [
            "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY (P01-P10)",
            "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING (P11-P20)",
            "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL (P21-P30)",
            "PART IV — SPATIAL MAP & WALKTHROUGH: ZONES 1 & 2 (P31-P40)",
            "PART V — ZONE 3 STEALTH, DEDUCTION & CURB CLIMAX (P41-P50)",
            "PART VI — GENERATIVE AI ASSET PROMPT PACK & SHIP GATES (P51-P60)",
        ],
        "table_of_contents": [
            {"page": p["page"], "part": p["part"], "title": p["title"]} for p in all_pages
        ],
    }
    BLUEPRINT_PATH.write_text(json.dumps(blueprint, indent=2), encoding="utf-8")

    env = load_dotenv(ENV_PATH) if args.mode == "api" else {}
    written = 0
    skipped = 0
    cliche_violations = 0

    for page in all_pages:
        pnum = int(page["page"])
        target = PAGES_DIR / f"P{pnum:02d}.json"
        if target.exists() and not args.force:
            skipped += 1
            existing = json.loads(target.read_text(encoding="utf-8"))
            hits = validate_no_cliches(existing)
            if hits:
                cliche_violations += len(hits)
                print(f"[WARN] P{pnum:02d} cliché hits: {hits}")
            continue

        final_page = expand_via_api(page, env) if args.mode == "api" else page
        hits = validate_no_cliches(final_page)
        if hits:
            cliche_violations += len(hits)
            print(f"[WARN] P{pnum:02d} cliché hits: {hits}")

        target.write_text(json.dumps(final_page, indent=2, ensure_ascii=False), encoding="utf-8")
        written += 1

    print(
        f"Generated 60-page Steam Prompt Bible ({args.mode} mode): "
        f"{written} written, {skipped} skipped (resumable), {cliche_violations} cliché violations."
    )


if __name__ == "__main__":
    main()
