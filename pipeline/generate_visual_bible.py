"""Minimal, strictly resumable 60-page Visual Direction Bible generator for BALLAST Level 1.

Supports two execution modes:
  - --mode authored (default): Materializes the complete 60-page handcrafted Level 1
    AAA Visual Direction & CLUT Art-Engine Bible atomically to disk.
  - --mode api: Calls any OpenAI-compatible Chat Completions endpoint configured in .env
    (Gemini, OpenRouter, Claude proxy, OpenAI, or local Ollama) page-by-page.

Resumability:
  Every stage and every page is written atomically to:
    output/visual_bible/blueprint.json
    output/visual_bible/pages/P01.json ... P60.json
  Re-running skips existing valid files and picks up right where it left off.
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

from visual_bible_data_1 import PAGES_01_30
from visual_bible_data_2 import PAGES_31_60
from visual_bible_prompts import (
    BANNED_CLICHES,
    PARTS,
    VISUAL_DIRECTOR_SYSTEM_PROMPT,
    build_page_api_prompt,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
OUT_ROOT = REPO_ROOT / "output" / "visual_bible"
PAGES_DIR = OUT_ROOT / "pages"
BLUEPRINT_PATH = OUT_ROOT / "blueprint.json"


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
    temperature = float(os.environ.get("TEMPERATURE", "0.7"))
    max_retries = int(os.environ.get("MAX_RETRIES", "4"))

    if not base_url or not model:
        raise RuntimeError("Missing BASE_URL or MODEL in .env for --mode api")

    url = f"{base_url}/chat/completions"
    payload = json.dumps(
        {
            "model": model,
            "temperature": temperature,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": VISUAL_DIRECTOR_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        }
    ).encode("utf-8")

    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    last_err = None
    for attempt in range(1, max_retries + 1):
        try:
            req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            content = body["choices"][0]["message"]["content"]
            return extract_json(content)
        except (urllib.error.URLError, urllib.error.HTTPError, KeyError, json.JSONDecodeError) as exc:
            last_err = exc
            wait_s = min(20, 2 ** attempt)
            print(f"  [retry {attempt}/{max_retries}] {exc} — sleeping {wait_s}s", file=sys.stderr)
            time.sleep(wait_s)
    raise RuntimeError(f"API call failed after {max_retries} attempts: {last_err}")


def build_blueprint() -> dict:
    total_pages = sum(len(p["pages"]) for p in PARTS)
    return {
        "project": "BALLAST",
        "scope": "Level 1 — Chapter 01: The Room & The Stairs (Visual Direction & Art-Engine Bible)",
        "total_parts": len(PARTS),
        "total_pages": total_pages,
        "banned_cliches": BANNED_CLICHES,
        "parts": [
            {
                "part": p["part"],
                "roman": p["roman"],
                "title": p["title"],
                "focus": p["focus"],
                "pages": [
                    {"page_number": num, "title": title, "diagram": diag}
                    for num, title, diag in p["pages"]
                ],
            }
            for p in PARTS
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Resumable 60-page Visual Direction Bible generator.")
    parser.add_argument("--mode", choices=["authored", "api"], default="authored")
    parser.add_argument("--force", action="store_true", help="Overwrite existing page JSON files.")
    args = parser.parse_args()

    load_env(REPO_ROOT / "pipeline" / ".env")
    load_env(REPO_ROOT.parent.parent / ".env")

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    PAGES_DIR.mkdir(parents=True, exist_ok=True)

    # Stage A — Master Blueprint
    if args.force or not BLUEPRINT_PATH.exists():
        atomic_write_json(BLUEPRINT_PATH, build_blueprint())
        print(f"[Stage A] Wrote master blueprint -> {BLUEPRINT_PATH.relative_to(REPO_ROOT)}")
    else:
        print(f"[Stage A] Skipping existing blueprint -> {BLUEPRINT_PATH.relative_to(REPO_ROOT)}")

    authored_all = {**PAGES_01_30, **PAGES_31_60}
    generated = 0
    skipped = 0

    # Stage B — Page-by-Page Resumable Loop (60 pages)
    for part in PARTS:
        for page_num, page_title, diagram_id in part["pages"]:
            out_path = PAGES_DIR / f"P{page_num:02d}.json"
            if not args.force and out_path.exists():
                skipped += 1
                continue

            if args.mode == "authored":
                if page_num not in authored_all:
                    raise KeyError(f"Missing authored specification for Page {page_num:02d}")
                raw = authored_all[page_num]
                page_obj = {
                    "page_number": page_num,
                    "part_number": part["part"],
                    "part_roman": part["roman"],
                    "part_title": part["title"],
                    "title": page_title,
                    "diagram": diagram_id,
                    **raw,
                }
            else:
                prompt = build_page_api_prompt(part, page_num, page_title)
                page_obj = call_llm_json(prompt)
                page_obj["page_number"] = page_num
                page_obj["part_number"] = part["part"]
                page_obj["part_roman"] = part["roman"]
                page_obj["part_title"] = part["title"]
                page_obj["title"] = page_title
                page_obj["diagram"] = diagram_id

            atomic_write_json(out_path, page_obj)
            generated += 1

    print(f"[Stage B] Complete: {generated} generated, {skipped} skipped (resumed). Total: 60 pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
