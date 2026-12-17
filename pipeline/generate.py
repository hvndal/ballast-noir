"""Minimal, resumable 3-stage graphic-novel script generator for BALLAST.

Supports any OpenAI-compatible Chat Completions endpoint via .env
(Gemini, OpenRouter, Claude proxy, OpenAI, or local Ollama).
Zero external dependencies — Python 3.10+ standard library only.
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from prompts import (
    BANNED_CLICHES,
    SYSTEM_PROMPT,
    build_bible_prompt,
    build_outline_prompt,
    build_page_prompt,
)

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "output"
PAGES_DIR = OUTPUT_DIR / "pages"
BIBLE_PATH = OUTPUT_DIR / "bible.json"
OUTLINE_PATH = OUTPUT_DIR / "outline.json"
STATE_PATH = OUTPUT_DIR / "state.json"

INITIAL_STATE = {
    "last_completed_page": 0,
    "injuries": ["chronic sleep deficit", "stiff left shoulder from old fall"],
    "ammo": 0,
    "painkillers": 2,
    "clues_uncovered": [],
    "dead_or_trapped": [],
    "active_lies": [
        "Herman's 2-year-old salvage addendum calls the tugboat sinking accidental.",
        "Maren Lind is officially listed on leave in Lisbon.",
    ],
    "deja_vu_echoes": [],
}


def load_env(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def atomic_write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def extract_json(text: str) -> dict:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        start, end = cleaned.find("{"), cleaned.rfind("}")
        if start != -1 and end > start:
            return json.loads(cleaned[start : end + 1])
        raise


def call_llm_json(user_prompt: str) -> dict:
    base_url = os.environ.get("BASE_URL", "").rstrip("/")
    api_key = os.environ.get("API_KEY", "")
    model = os.environ.get("MODEL", "")
    temperature = float(os.environ.get("TEMPERATURE", "0.75"))
    max_retries = int(os.environ.get("MAX_RETRIES", "4"))
    timeout = int(os.environ.get("REQUEST_TIMEOUT", "120"))

    if not base_url or not model or api_key in ("", "your_api_key_here"):
        raise RuntimeError(
            "Configure BASE_URL, API_KEY, and MODEL in .env before generating via API."
        )

    url = f"{base_url}/chat/completions"
    payload = {
        "model": model,
        "temperature": temperature,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    last_err = None
    for attempt in range(1, max_retries + 1):
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            content = body["choices"][0]["message"]["content"]
            return extract_json(content)
        except (urllib.error.HTTPError, urllib.error.URLError, KeyError, json.JSONDecodeError) as err:
            last_err = err
            # Some OpenAI-compatible servers reject response_format; drop it on retry.
            if isinstance(err, urllib.error.HTTPError) and err.code == 400 and "response_format" in payload:
                payload.pop("response_format", None)
            wait = min(30, 2 ** attempt)
            print(f"  [retry {attempt}/{max_retries}] {err} — waiting {wait}s...", file=sys.stderr)
            time.sleep(wait)

    raise RuntimeError(f"LLM call failed after {max_retries} attempts: {last_err}")


def slice_bible_for_page(bible: dict, level_num: int, chars_present: list[str]) -> dict:
    level_arc = next(lv for lv in bible["levels"] if lv["level"] == level_num)
    present_set = set(chars_present) | {"herman"}
    characters = [c for c in bible["characters"] if c["id"] in present_set]
    return {
        "title": bible["title"],
        "visual_motif": bible["setting"]["visual_motif"],
        "premise": bible["premise"],
        "level_arc": level_arc,
        "characters": characters,
    }


def validate_page(page_data: dict) -> list[str]:
    warnings = []
    panels = page_data.get("panels", [])
    if not (4 <= len(panels) <= 6):
        raise ValueError(f"Expected 4-6 panels, got {len(panels)}")
    interactions = [p for p in panels if p.get("interaction") is not None]
    if len(interactions) != 1:
        warnings.append(f"Expected 1 interaction panel, found {len(interactions)}")
    blob = json.dumps(page_data).lower()
    for phrase in BANNED_CLICHES:
        if phrase in blob:
            warnings.append(f"Banned cliche detected: '{phrase}'")
    for p in panels:
        box = p.get("narration_box")
        if isinstance(box, str) and len(box.split()) >= 30:
            warnings.append(f"Panel {p.get('panel_number')} narration >= 30 words ({len(box.split())})")
    return warnings


def run_stage_a() -> dict:
    if BIBLE_PATH.exists():
        print(f"[Stage A] Skipping existing {BIBLE_PATH.relative_to(ROOT)}")
        return json.loads(BIBLE_PATH.read_text(encoding="utf-8"))
    print("[Stage A] Generating Story Bible...")
    bible = call_llm_json(build_bible_prompt())
    atomic_write_json(BIBLE_PATH, bible)
    print(f"[Stage A] Saved {BIBLE_PATH.relative_to(ROOT)}")
    return bible


def run_stage_b(bible: dict) -> dict:
    if OUTLINE_PATH.exists():
        print(f"[Stage B] Skipping existing {OUTLINE_PATH.relative_to(ROOT)}")
        return json.loads(OUTLINE_PATH.read_text(encoding="utf-8"))
    print("[Stage B] Generating 55-page Beat Sheet...")
    outline = call_llm_json(build_outline_prompt(bible))
    atomic_write_json(OUTLINE_PATH, outline)
    print(f"[Stage B] Saved {OUTLINE_PATH.relative_to(ROOT)}")
    return outline


def run_stage_c(bible: dict, outline: dict, limit: int | None = None) -> None:
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else dict(INITIAL_STATE)
    prev_two_panels: list[dict] = []
    generated = 0

    for level_obj in outline["levels"]:
        level_num = level_obj["level"]
        for beat in level_obj["pages"]:
            page_num = beat["page"]
            page_path = PAGES_DIR / f"L{level_num}_P{page_num:02d}.json"

            if page_path.exists():
                existing = json.loads(page_path.read_text(encoding="utf-8"))
                prev_two_panels = existing.get("panels", [])[-2:]
                print(f"[Stage C] Skipping existing {page_path.relative_to(ROOT)}")
                continue

            if limit is not None and generated >= limit:
                print(f"[Stage C] Reached --limit {limit}; stopping cleanly.")
                return

            print(f"[Stage C] Generating L{level_num}_P{page_num:02d} (Page {beat['global_page']}/55)...")
            bible_slice = slice_bible_for_page(bible, level_num, beat.get("characters_present", []))
            page_data = call_llm_json(build_page_prompt(bible_slice, state, prev_two_panels, beat))

            warnings = validate_page(page_data)
            for w in warnings:
                print(f"  [warn] L{level_num}_P{page_num:02d}: {w}", file=sys.stderr)

            state_update = page_data.pop("state_update", None)
            atomic_write_json(page_path, page_data)

            if isinstance(state_update, dict):
                state.update(state_update)
            state["last_completed_page"] = beat["global_page"]
            atomic_write_json(STATE_PATH, state)

            prev_two_panels = page_data["panels"][-2:]
            generated += 1

    print("[Stage C] All 55 pages present on disk.")


def main() -> None:
    load_env(ROOT / ".env")
    parser = argparse.ArgumentParser(description="Resumable 3-stage script pipeline for BALLAST.")
    parser.add_argument("--stage", choices=["all", "bible", "outline", "pages"], default="all")
    parser.add_argument("--limit", type=int, default=None, help="Max new pages to generate this run.")
    args = parser.parse_args()

    bible = run_stage_a()
    if args.stage == "bible":
        return
    outline = run_stage_b(bible)
    if args.stage == "outline":
        return
    run_stage_c(bible, outline, limit=args.limit)


if __name__ == "__main__":
    main()
