#!/usr/bin/env python3
"""
BALLAST — Resumable One-at-a-Time Nano Banana 3 Sprite & Art Runner (`pipeline/generate_nano_banana_pack.py`).

Generates all remaining assets from `pipeline/cook_batch.py` (`001` through `105`):
  - Strictly RESUMABLE: skips any asset already present in `assets/art_pack/<batch>/<NNN>_<id>.webp`.
  - Strictly ONE AT A TIME: generates 1 image, immediately cooks both archival WebP (`assets/art_pack/`)
    and zero-fringe transparent cutout / darkroom print (`assets/cooked/`), then moves to the next.
  - Auto-checkpoints to Git every 10 completed sprites (`--push-every 10`): runs `git add`, `git commit`,
    and `git push origin main` so progress is pushed incrementally every 10 assets.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, Optional

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "pipeline"))

from cook_batch import (  # noqa: E402
    CATALOG,
    RAW_STAGING_DIR,
    cook_item,
    default_ref_for,
    full_prompt_for,
    rebuild_manifest_and_catalog,
    tier_for,
)

DEFAULT_MODEL = os.environ.get("NANO_BANANA_MODEL", "gemini-3-pro-image-preview")


def generate_single_image_gemini(
    api_key: str,
    model: str,
    prompt: str,
    aspect_ratio: str,
    ref_image_path: Optional[Path] = None,
) -> bytes:
    """Call Google Gemini Nano Banana image endpoint for a single sprite/artwork."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    parts = []
    if ref_image_path and ref_image_path.exists():
        img_bytes = ref_image_path.read_bytes()
        mime = "image/webp" if ref_image_path.suffix == ".webp" else "image/jpeg"
        parts.append({
            "inlineData": {
                "mimeType": mime,
                "data": base64.b64encode(img_bytes).decode("ascii"),
            }
        })
    parts.append({"text": prompt})

    payload: Dict[str, object] = {
        "contents": [{"parts": parts}],
        "generationConfig": {
            "responseModalities": ["IMAGE", "TEXT"],
            "imageConfig": {"aspectRatio": aspect_ratio},
        },
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace")
        # Fallback retry without imageConfig if using an older Gemini image preview model
        if exc.code == 400 and "imageConfig" in err_body:
            payload["generationConfig"] = {"responseModalities": ["IMAGE", "TEXT"]}
            req2 = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
                method="POST",
            )
            with urllib.request.urlopen(req2, timeout=120) as resp2:
                body = json.loads(resp2.read().decode("utf-8"))
        else:
            raise RuntimeError(f"HTTP {exc.code} from {model}: {err_body[:500]}") from exc

    for cand in body.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                return base64.b64decode(inline["data"])
    raise RuntimeError(f"No image returned in response for prompt: {prompt[:80]}...")


def git_checkpoint_push(first_num: int, last_num: int, count: int) -> None:
    rebuild_manifest_and_catalog()
    subprocess.run(["git", "add", "assets/art_pack", "assets/cooked"], cwd=REPO, check=True)
    status = subprocess.run(["git", "status", "--porcelain"], cwd=REPO, capture_output=True, text=True, check=True)
    if not status.stdout.strip():
        return
    msg = f"Add Nano Banana 3 Sprites & Art (#{first_num:03d}-#{last_num:03d}, +{count} assets cooked into assets/)"
    subprocess.run(["git", "commit", "-m", msg], cwd=REPO, check=True)
    subprocess.run(["git", "push", "origin", "main"], cwd=REPO, check=True)
    print(f"  [GIT PUSH OK] Committed & pushed #{first_num:03d}-#{last_num:03d} to origin/main.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Gemini Nano Banana model ID")
    parser.add_argument("--tier", choices=("essential", "deferred_later", "all"), default="essential",
                        help="Asset tier to generate (default: essential movement & core gameplay sprites only)")
    parser.add_argument("--push-every", type=int, default=10, help="Commit and push to origin/main after every N generated assets")
    parser.add_argument("--limit", type=int, default=0, help="Optional max number of new assets to generate in this run (0 = all remaining in tier)")
    parser.add_argument("--delay", type=float, default=1.5, help="Polite pause in seconds between single-image calls")
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise SystemExit(
            "Missing GEMINI_API_KEY environment variable. Set GEMINI_API_KEY to run one-at-a-time Nano Banana 3 generation."
        )

    RAW_STAGING_DIR.mkdir(parents=True, exist_ok=True)

    newly_done = 0
    chunk_start: Optional[int] = None
    chunk_last: Optional[int] = None
    chunk_count = 0

    ordered_catalog = sorted(
        CATALOG,
        key=lambda e: (int(e.get("priority", 1 if tier_for(e) == "essential" else 3)), int(e["num"])),
    )

    for entry in ordered_catalog:
        if args.tier != "all" and tier_for(entry) != args.tier:
            continue
        num = int(entry["num"])
        image_name = str(entry["image_name"])
        pack_dir = str(entry["pack_dir"])
        master_dest = REPO / "assets" / f"art_pack/{pack_dir}/{num:03d}_{image_name}.webp"
        if master_dest.exists():
            continue

        prompt = full_prompt_for(entry)
        aspect = str(entry.get("aspect", "1:1"))
        ref_rel = default_ref_for(entry)
        ref = (REPO / ref_rel) if ref_rel and (REPO / ref_rel).exists() else None

        print(f"[#{num:03d}/{len(CATALOG)} · {tier_for(entry)}] Generating {image_name} ({aspect}) one-at-a-time via {args.model}...")
        img_bytes = generate_single_image_gemini(
            api_key=api_key,
            model=args.model,
            prompt=prompt,
            aspect_ratio=aspect,
            ref_image_path=ref,
        )

        staged_file = RAW_STAGING_DIR / f"{num:03d}_{image_name}.png"
        staged_file.write_bytes(img_bytes)
        res = cook_item(entry)
        staged_file.unlink(missing_ok=True)
        print(f"  -> Cooked {res['master_path']} + {[c['path'] for c in res['cooked']]}")

        newly_done += 1
        if chunk_start is None:
            chunk_start = num
        chunk_last = num
        chunk_count += 1

        if args.push_every > 0 and chunk_count >= args.push_every:
            git_checkpoint_push(chunk_start, chunk_last, chunk_count)
            chunk_start = None
            chunk_last = None
            chunk_count = 0

        if args.limit and newly_done >= args.limit:
            break

        time.sleep(args.delay)

    if chunk_count > 0 and chunk_start is not None and chunk_last is not None:
        git_checkpoint_push(chunk_start, chunk_last, chunk_count)
    else:
        rebuild_manifest_and_catalog()

    print(f"Run complete (tier={args.tier}): +{newly_done} new Nano Banana 3 assets generated, cooked, and pushed.")


if __name__ == "__main__":
    main()
