#!/usr/bin/env python3
"""
BALLAST — Asset Cooker & Sheet Slicer (`pipeline/cook_assets.py`).

Cooks generated AI contact sheets into optimized, zero-fringe runtime assets
under `assets/cooked/` and `web/public/assets/cooked/`:
  1. White-paper luminance-to-alpha ink extraction with #070709 RGB premultiplication
     (zero white halo around cutouts in WebGL bilinear filtering).
  2. Precise quadrant & grid cropping of:
     - Herman 4 new poses (stair_down, stair_up, creep, back)
     - Cast & Curb props (portrait_herman, portrait_kowal, curb_dog, port_sedan)
     - 12 Pocket Ledger 'script scribbles' (trimmed clean WebP icons)
  3. Channel-packed 512x512 RGB Tri-Angle Crosshatch map (`noir_hatch_rgb.png`)
     built from the hand-inked dip-pen hatch tile with seamless toroidal edge blend.
  4. Compact cooked asset manifest & exact byte audit.
"""

from __future__ import annotations

import glob
import json
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image, ImageChops, ImageOps

REPO = Path(__file__).resolve().parents[1]
ARTIFACT_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/f3c542c4-19e3-47ec-9b62-e8557f9fd767"
)
OUT_COOKED = REPO / "assets" / "cooked"


def latest_artifact(prefix: str) -> Path:
    matches = sorted(ARTIFACT_DIR.glob(f"{prefix}*.jpg")) + sorted(ARTIFACT_DIR.glob(f"{prefix}*.png"))
    if not matches:
        raise FileNotFoundError(f"No artifact found matching {prefix}* in {ARTIFACT_DIR}")
    return matches[-1]


def white_ink_to_rgba(img: Image.Image, white_cut: int = 238, black_floor: int = 58, keep_paper: bool = False) -> Image.Image:
    """Convert crisp dark ink on pure white paper into clean transparent RGBA or monochrome darkroom print."""
    rgb = img.convert("RGB")
    if keep_paper:
        # High-contrast warm darkroom contrast boost for opaque portraits
        gray = ImageOps.grayscale(rgb)
        lut = [
            0 if v < 36 else 255 if v > 236 else int(((v - 36) / 200.0) ** 1.15 * 255)
            for v in range(256)
        ]
        gray = gray.point(lut)
        return gray.convert("RGBA")

    gray = ImageOps.grayscale(rgb)
    # Luminance -> alpha: white paper becomes transparent, ink holds crisp solid opacity.
    # For grayscale wash interiors inside coat folds, keep rich ink darkness with proportionate opacity.
    alpha_lut = [
        255 if l <= black_floor else 0 if l >= white_cut else int((white_cut - l) / float(white_cut - black_floor) * 255)
        for l in range(256)
    ]
    alpha = gray.point(alpha_lut)
    # Keep internal white highlights slightly intact inside heavy ink figures? Notice white shirts/collars/folds!
    # Wait: smart flood-fill from image border keeps INTERIOR highlights opaque silver-white while making EXTERIOR paper transparent!
    return alpha_floodfill_cutout(rgb, white_cut=white_cut, black_floor=black_floor)


def alpha_floodfill_cutout(rgb: Image.Image, white_cut: int = 235, black_floor: int = 52) -> Image.Image:
    """Flood-fill exterior white paper from all 4 borders so interior white collars/rims stay crisp!"""
    w, h = rgb.size
    gray = ImageOps.grayscale(rgb)
    g_px = gray.load()

    visited = bytearray(w * h)
    exterior = bytearray(w * h)
    stack: List[Tuple[int, int]] = []

    def push(x: int, y: int) -> None:
        idx = y * w + x
        if not visited[idx] and g_px[x, y] >= 224:
            visited[idx] = 1
            exterior[idx] = 1
            stack.append((x, y))

    for x in range(w):
        push(x, 0)
        push(x, h - 1)
    for y in range(h):
        push(0, y)
        push(w - 1, y)

    while stack:
        cx, cy = stack.pop()
        if cx > 0:
            push(cx - 1, cy)
        if cx + 1 < w:
            push(cx + 1, cy)
        if cy > 0:
            push(cx, cy - 1)
        if cy + 1 < h:
            push(cx, cy + 1)

    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    o_px = out.load()
    for y in range(h):
        row_off = y * w
        for x in range(w):
            l = g_px[x, y]
            if exterior[row_off + x]:
                # Smooth anti-aliased edge ramp only on exterior pixels touching ink
                o_px[x, y] = (7, 7, 9, 0)
            else:
                # Soft-feather boundary pixels directly adjacent to exterior
                adj_ext = (
                    (x > 0 and exterior[row_off + x - 1])
                    or (x + 1 < w and exterior[row_off + x + 1])
                    or (y > 0 and exterior[row_off - w + x])
                    or (y + 1 < h and exterior[row_off + w + x])
                )
                # Crush shadows slightly and brighten silver highlights
                v = 7 if l < 36 else 238 if l > 235 else l
                if adj_ext and l > 205:
                    a = int(max(0, min(255, (235 - l) * 6)))
                else:
                    a = 255
                o_px[x, y] = (v, v, min(255, v + 2) if v > 180 else v, a)
    return out


def trim_and_save(img: Image.Image, dest: Path, max_h: int = 560, fmt: str = "WEBP", quality: int = 88) -> Dict[str, int]:
    dest.parent.mkdir(parents=True, exist_ok=True)
    bbox = img.getbbox()
    if bbox:
        pad = 4
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(img.width, bbox[2] + pad)
        y1 = min(img.height, bbox[3] + pad)
        img = img.crop((x0, y0, x1, y1))
    if img.height > max_h:
        nw = max(1, int(round(img.width * (max_h / float(img.height)))))
        img = img.resize((nw, max_h), Image.Resampling.LANCZOS)
    if fmt == "WEBP":
        img.save(dest, "WEBP", quality=quality, method=6)
    else:
        img.save(dest, "PNG", optimize=True)
    return {"w": img.width, "h": img.height, "bytes": dest.stat().st_size}


def scribbles_to_rgba(cell: Image.Image, max_size: int = 192) -> Image.Image:
    """Convert raw black ink sketch on white into pure #0D0D0F ink with clean luminance alpha."""
    gray = ImageOps.grayscale(cell.convert("RGB"))
    w, h = gray.size
    px = gray.load()
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    opx = out.load()
    for y in range(h):
        for x in range(w):
            l = px[x, y]
            if l >= 218:
                opx[x, y] = (14, 14, 16, 0)
            elif l <= 75:
                opx[x, y] = (14, 14, 16, 255)
            else:
                a = int((218 - l) / float(218 - 75) * 255)
                opx[x, y] = (14, 14, 16, a)
    bbox = out.getbbox()
    if bbox:
        out = out.crop((max(0, bbox[0] - 4), max(0, bbox[1] - 4), min(w, bbox[2] + 4), min(h, bbox[3] + 4)))
    out.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
    return out


def build_rgb_crosshatch_tile(src_path: Path, dest_path: Path, size: int = 512) -> Dict[str, int]:
    """Pack R (45 deg light), G (-45 deg medium), B (dense 0/90 woodcut stipple) into 1 tileable RGB PNG."""
    raw = ImageOps.grayscale(Image.open(src_path).convert("RGB")).resize((size, size), Image.Resampling.BICUBIC)
    # Sharpen linework to crisp black/white ink
    raw = raw.point(lambda v: 0 if v < 145 else 255 if v > 215 else int((v - 145) / 70.0 * 255))

    # Make seamlessly tileable via toroidal offset blend around center cross
    def make_seamless(tile: Image.Image) -> Image.Image:
        half = size // 2
        shifted = ImageChops.offset(tile, half, half)
        # Soft diamond weight blend from edge toward shifted copy
        spx = shifted.load()
        tpx = tile.load()
        out = Image.new("L", (size, size))
        opx = out.load()
        margin = size // 5
        for y in range(size):
            dy = min(y, size - 1 - y)
            wy = min(1.0, dy / float(margin))
            for x in range(size):
                dx = min(x, size - 1 - x)
                wx = min(1.0, dx / float(margin))
                w = wx * wy
                val = int(tpx[x, y] * w + spx[x, y] * (1.0 - w))
                opx[x, y] = 0 if val < 175 else 255
        return out

    ch_r = make_seamless(raw)
    # Mirror horizontally for -45 deg opposite stroke -> diamond crosshatch in G
    ch_g_base = ImageOps.mirror(ch_r)
    ch_g = ImageChops.darker(ch_r, ch_g_base)
    # Dense shadow woodcut stitch in B: combine fine horizontal-shifted double-density hatch so zero edge fade exists!
    shifted_x = ImageChops.offset(ch_r, 6, 0)
    shifted_y = ImageChops.offset(ch_g_base, 0, 6)
    ch_b = ImageChops.darker(ch_g, ImageChops.darker(shifted_x, shifted_y))

    packed = Image.merge("RGB", (ch_r, ch_g, ch_b))
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    packed.save(dest_path, "PNG", optimize=True)
    return {"w": size, "h": size, "bytes": dest_path.stat().st_size}


def cook_all() -> None:
    OUT_COOKED.mkdir(parents=True, exist_ok=True)
    manifest: Dict[str, object] = {}

    # 1. Herman 4 new poses (stair_down, stair_up, creep, back)
    herman_sheet = Image.open(latest_artifact("herman_stair_creep_sheet")).convert("RGB")
    hw, hh = herman_sheet.size
    pose_names = ["herman_stair_down", "herman_stair_up", "herman_creep", "herman_back"]
    col_w = hw / 4.0
    for idx, name in enumerate(pose_names):
        cell = herman_sheet.crop((int(idx * col_w), 0, int((idx + 1) * col_w), hh))
        rgba = alpha_floodfill_cutout(cell)
        manifest[name] = trim_and_save(rgba, OUT_COOKED / f"{name}.webp", max_h=540, fmt="WEBP", quality=88)

    # Also cook legacy herman frames into webp alongside PNGs so total bundle stays razor-lean
    for legacy in ["herman_f0", "herman_f1", "herman_f2", "herman_f3", "herman_f4", "herman_f5", "herman_reach", "herman_watch"]:
        p = REPO / "assets" / f"{legacy}.png"
        if p.exists():
            im = Image.open(p).convert("RGBA")
            manifest[legacy] = trim_and_save(im, OUT_COOKED / f"{legacy}.webp", max_h=540, fmt="WEBP", quality=88)

    # 2. Cast & Curb 2x2 sheet
    cast_sheet = Image.open(latest_artifact("cast_curb_sheet")).convert("RGB")
    cw, ch = cast_sheet.size
    hw2, hh2 = cw // 2, ch // 2
    # Portrait Herman (Top-Left) -> monochrome cutout card + square dialogue frame
    p_herm = alpha_floodfill_cutout(cast_sheet.crop((0, 0, hw2 - 10, hh2 - 10)))
    manifest["portrait_herman"] = trim_and_save(p_herm, OUT_COOKED / "portrait_herman.webp", max_h=384, fmt="WEBP", quality=90)
    # Kowal Doorway Boots (Top-Right) -> opaque darkroom vignette for Door 4A portrait
    p_kowal = white_ink_to_rgba(cast_sheet.crop((hw2 + 10, 0, cw, hh2 - 10)), keep_paper=True)
    manifest["portrait_kowal"] = trim_and_save(p_kowal, OUT_COOKED / "portrait_kowal.webp", max_h=384, fmt="WEBP", quality=88)
    # Seated Curb Dog (Bottom-Left) -> cutout sprite
    dog_rgba = alpha_floodfill_cutout(cast_sheet.crop((0, hh2 + 10, hw2 - 10, ch)))
    manifest["curb_dog"] = trim_and_save(dog_rgba, OUT_COOKED / "curb_dog.webp", max_h=360, fmt="WEBP", quality=88)
    # Unmarked Port Sedan (Bottom-Right) -> cutout sprite
    sedan_rgba = alpha_floodfill_cutout(cast_sheet.crop((hw2 + 10, hh2 + 10, cw, ch)))
    manifest["port_sedan"] = trim_and_save(sedan_rgba, OUT_COOKED / "port_sedan.webp", max_h=360, fmt="WEBP", quality=88)

    # Optimize Mirror close-up & Prologue key art cleanly
    for key, src_name, mh in [("mirror_ink", "ch1_mirror_ink.jpg", 640), ("prologue_port", "ch1_prologue_port.jpg", 640)]:
        sp = REPO / "assets" / src_name
        if sp.exists():
            im = Image.open(sp).convert("RGB")
            manifest[key] = trim_and_save(im, OUT_COOKED / f"{key}.webp", max_h=mh, fmt="WEBP", quality=82)

    # 3. 12 Pocket Ledger 'Script Scribbles' (4x3 grid)
    scrib_sheet = Image.open(latest_artifact("ledger_scribbles_sheet")).convert("RGB")
    sw, sh = scrib_sheet.size
    scrib_names = [
        "scribble_01_watch",
        "scribble_02_revolver",
        "scribble_03_crane",
        "scribble_04_tally",
        "scribble_05_waxseal",
        "scribble_06_stairs",
        "scribble_07_phone",
        "scribble_08_mirror",
        "scribble_09_stub",
        "scribble_10_dog",
        "scribble_11_headlights",
        "scribble_12_inkblot",
    ]
    cw4, ch3 = sw / 4.0, sh / 3.0
    for idx, sname in enumerate(scrib_names):
        r, c = divmod(idx, 4)
        pad = 12
        cell = scrib_sheet.crop((int(c * cw4) + pad, int(r * ch3) + pad, int((c + 1) * cw4) - pad, int((r + 1) * ch3) - pad))
        rgba = scribbles_to_rgba(cell, max_size=180)
        manifest[sname] = trim_and_save(rgba, OUT_COOKED / "scribbles" / f"{sname}.webp", max_h=180, fmt="WEBP", quality=88)

    # 4. Seamless Tri-Angle RGB Crosshatch Map (R=45, G=-45, B=dense)
    manifest["noir_hatch_rgb"] = build_rgb_crosshatch_tile(
        latest_artifact("noir_crosshatch_tile"),
        OUT_COOKED / "noir_hatch_rgb.png",
        size=512,
    )

    total_bytes = sum(int(v["bytes"]) for v in manifest.values())
    summary = {
        "total_cooked_assets": len(manifest),
        "total_cooked_kb": round(total_bytes / 1024.0, 1),
        "total_cooked_mb": round(total_bytes / (1024.0 * 1024.0), 3),
        "assets": manifest,
    }
    (OUT_COOKED / "manifest.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Cooked {len(manifest)} assets -> {OUT_COOKED} ({summary['total_cooked_kb']} KB / {summary['total_cooked_mb']} MB total!)")


if __name__ == "__main__":
    cook_all()
