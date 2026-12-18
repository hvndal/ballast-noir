#!/usr/bin/env python3
"""
BALLAST — 60-Page Steam-Trending Level 1 Master Prompt Bible Compiler.

Compiles output/steam_bible/pages/P01..P60.json + research_metrics.json +
6 precision SVG engineering schematics into:
  1. output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.md
  2. output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.html
  3. output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf (exact 61 pages: Cover + 60 sheets)
"""

from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
BIBLE_DIR = ROOT / "output" / "steam_bible"
PAGES_DIR = BIBLE_DIR / "pages"
METRICS_PATH = BIBLE_DIR / "research_metrics.json"

OUT_MD = ROOT / "output" / "BALLAST_LEVEL1_STEAM_MASTER_PROMPT.md"
OUT_HTML = ROOT / "output" / "BALLAST_LEVEL1_STEAM_MASTER_PROMPT.html"
OUT_PDF = ROOT / "output" / "BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf"


def svg_steam_funnel() -> str:
    return """
<svg viewBox="0 0 680 155" width="100%" height="148" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="678" height="153" fill="#F6F2E9" stroke="#18181A" stroke-width="1.2"/>
  <text x="16" y="21" font-family="monospace" font-size="9.5" font-weight="700" fill="#18181A" letter-spacing="1.2">FIG 1.1 — STEAM NEXT FEST CONVERSION FUNNEL &amp; 5-ARCHITECTURE SCORE</text>
  <rect x="16" y="34" width="142" height="46" fill="#141416"/>
  <text x="87" y="53" text-anchor="middle" font-family="monospace" font-size="9" fill="#E9E4D8" font-weight="700">1. CAPSULE (231x87)</text>
  <text x="87" y="68" text-anchor="middle" font-family="serif" font-size="9" fill="#B5AFA2">B&amp;W + Oxblood Hook</text>
  <polygon points="163,57 174,51 174,63" fill="#8A2222"/>
  <rect x="179" y="34" width="142" height="46" fill="#141416"/>
  <text x="250" y="53" text-anchor="middle" font-family="monospace" font-size="9" fill="#E9E4D8" font-weight="700">2. TRAILER (0-3s)</text>
  <text x="250" y="68" text-anchor="middle" font-family="serif" font-size="9" fill="#B5AFA2">Live 3D Ink Stairs</text>
  <polygon points="326,57 337,51 337,63" fill="#8A2222"/>
  <rect x="342" y="34" width="146" height="46" fill="#141416"/>
  <text x="415" y="53" text-anchor="middle" font-family="monospace" font-size="9" fill="#E9E4D8" font-weight="700">3. DEMO (8.97 MB)</text>
  <text x="415" y="68" text-anchor="middle" font-family="serif" font-size="9" fill="#B5AFA2">20m Ch.01 Vertical Slice</text>
  <polygon points="493,57 504,51 504,63" fill="#8A2222"/>
  <rect x="509" y="34" width="154" height="46" fill="#8A2222"/>
  <text x="586" y="53" text-anchor="middle" font-family="monospace" font-size="9" fill="#F8F4EC" font-weight="700">4. WISHLIST (&gt;18%)</text>
  <text x="586" y="68" text-anchor="middle" font-family="serif" font-size="9" fill="#F0DFD8">Case Dossier CTA</text>
  <line x1="16" y1="95" x2="664" y2="95" stroke="#CCC5B6" stroke-width="1"/>
  <text x="16" y="111" font-family="monospace" font-size="8.5" fill="#18181A" font-weight="700">ARCHITECTURE SCORE:</text>
  <rect x="148" y="102" width="218" height="11" fill="#8A2222"/>
  <text x="372" y="111" font-family="monospace" font-size="8.5" fill="#8A2222" font-weight="700">94.8 — 2.5D Cutaway Ink Diorama (44 assets)</text>
  <rect x="148" y="119" width="182" height="10" fill="#2A2A2E"/>
  <text x="336" y="127" font-family="monospace" font-size="8.5" fill="#3A3A3E">79.4 — Kinetic Graphic Novel (70 assets, no stairs)</text>
  <rect x="148" y="134" width="106" height="10" fill="#8E897E"/>
  <text x="260" y="142" font-family="monospace" font-size="8.5" fill="#5A5750">46.3 — Legacy Flat 2D Strip (ceiling hit)</text>
</svg>
"""


def svg_camera_billboard() -> str:
    return """
<svg viewBox="0 0 680 155" width="100%" height="148" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="678" height="153" fill="#F6F2E9" stroke="#18181A" stroke-width="1.2"/>
  <text x="16" y="21" font-family="monospace" font-size="9.5" font-weight="700" fill="#18181A" letter-spacing="1.2">FIG 1.2 — 22 DEG TILTED CUTAWAY CAMERA &amp; HALF-BILLBOARD STAIR CONTACT</text>
  <!-- Camera -->
  <rect x="28" y="42" width="44" height="26" fill="#141416"/>
  <polygon points="72,48 86,40 86,70 72,62" fill="#141416"/>
  <text x="50" y="82" text-anchor="middle" font-family="monospace" font-size="8" fill="#18181A">34° FOV</text>
  <text x="50" y="93" text-anchor="middle" font-family="monospace" font-size="8" fill="#8A2222">PITCH -22°</text>
  <!-- Sightlines -->
  <line x1="86" y1="55" x2="430" y2="124" stroke="#8A2222" stroke-width="1.2" stroke-dasharray="5,3"/>
  <line x1="86" y1="45" x2="540" y2="62" stroke="#9C9588" stroke-width="0.9" stroke-dasharray="3,3"/>
  <line x1="86" y1="65" x2="360" y2="142" stroke="#9C9588" stroke-width="0.9" stroke-dasharray="3,3"/>
  <!-- Cutaway stairs -->
  <polyline points="260,136 300,136 300,122 335,122 335,108 370,108 370,94 405,94 405,80 465,80" fill="none" stroke="#141416" stroke-width="2.5"/>
  <line x1="465" y1="80" x2="465" y2="34" stroke="#141416" stroke-width="2"/>
  <!-- Foreground railing occlusion -->
  <line x1="275" y1="100" x2="420" y2="54" stroke="#8A2222" stroke-width="2"/>
  <text x="332" y="64" font-family="monospace" font-size="8" fill="#8A2222" font-weight="700">Z=+0.7m RAILING (OCCLUDES)</text>
  <!-- Half-billboard Herman cutout -->
  <line x1="350" y1="108" x2="360" y2="58" stroke="#141416" stroke-width="5"/>
  <circle cx="361" cy="52" r="5" fill="#141416"/>
  <text x="480" y="54" font-family="monospace" font-size="8.5" fill="#18181A" font-weight="700">HALF-BILLBOARD (-11°)</text>
  <text x="480" y="67" font-family="serif" font-size="9" fill="#3A3835">Pivot locked at boot soles</text>
  <text x="480" y="79" font-family="serif" font-size="9" fill="#3A3835">Zero floating on 0.22m risers</text>
  <text x="480" y="95" font-family="monospace" font-size="8.5" fill="#18181A" font-weight="700">REAL 3D SHADOW MAP</text>
  <text x="480" y="108" font-family="serif" font-size="9" fill="#3A3835">Cutout casts silhouette onto</text>
  <text x="480" y="120" font-family="serif" font-size="9" fill="#3A3835">treads &amp; rear plaster wall</text>
  <text x="260" y="147" font-family="monospace" font-size="8" fill="#4A4740">0.22m RISE / 0.30m TREAD (54 INSTANCED STEPS)</text>
</svg>
"""


def svg_optimization_chart(metrics: Dict[str, object]) -> str:
    t = metrics["totals"]
    return f"""
<svg viewBox="0 0 680 155" width="100%" height="148" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="678" height="153" fill="#F6F2E9" stroke="#18181A" stroke-width="1.2"/>
  <text x="16" y="21" font-family="monospace" font-size="9.5" font-weight="700" fill="#18181A" letter-spacing="1.2">FIG 2.1 — LEVEL 1 FOOTPRINT COLLAPSE (PYTHON-VERIFIED BUDGET)</text>
  <!-- Disk -->
  <text x="16" y="47" font-family="monospace" font-size="8.5" fill="#18181A" font-weight="700">DISK (NAIVE PNG/WAV)</text>
  <rect x="180" y="36" width="380" height="15" fill="#8C867B"/>
  <text x="568" y="47" font-family="monospace" font-size="9" fill="#18181A" font-weight="700">{t['naive_disk_mb']:.2f} MB</text>
  <text x="16" y="69" font-family="monospace" font-size="8.5" fill="#8A2222" font-weight="700">DISK (OPTIMIZED)</text>
  <rect x="180" y="58" width="12" height="15" fill="#8A2222"/>
  <text x="200" y="69" font-family="monospace" font-size="9" fill="#8A2222" font-weight="700">{t['optimized_disk_mb']:.2f} MB  (-{t['disk_saved_pct']}% SAVED — KTX2 + Meshopt + Opus + CLUT)</text>
  <line x1="16" y1="84" x2="664" y2="84" stroke="#CCC5B6" stroke-width="1"/>
  <!-- VRAM -->
  <text x="16" y="105" font-family="monospace" font-size="8.5" fill="#18181A" font-weight="700">GPU VRAM (NAIVE)</text>
  <rect x="180" y="94" width="380" height="15" fill="#1C1C20"/>
  <text x="568" y="105" font-family="monospace" font-size="9" fill="#18181A" font-weight="700">{t['naive_vram_mb']:.0f} MB</text>
  <text x="16" y="127" font-family="monospace" font-size="8.5" fill="#8A2222" font-weight="700">GPU VRAM (OPTIMIZED)</text>
  <rect x="180" y="116" width="14" height="15" fill="#8A2222"/>
  <text x="202" y="127" font-family="monospace" font-size="9" fill="#8A2222" font-weight="700">{t['optimized_vram_mb']:.2f} MB (-{t['vram_saved_pct']}% SAVED) | {t['target_draw_calls']} DRAW CALLS | 60-120 FPS</text>
  <text x="16" y="146" font-family="serif" font-size="9" fill="#4A4740">Downloads in &lt;4s during Steam Next Fest; runs silent at 7W TDP on Steam Deck OLED.</text>
</svg>
"""


def svg_shader_graph() -> str:
    return """
<svg viewBox="0 0 680 150" width="100%" height="142" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="678" height="148" fill="#F6F2E9" stroke="#18181A" stroke-width="1.2"/>
  <text x="16" y="20" font-family="monospace" font-size="9.5" font-weight="700" fill="#18181A" letter-spacing="1.2">FIG 2.2 — WEBGL2 UNIFIED NOIR INK + CROSSHATCH + CLUT SHADER GRAPH</text>
  <rect x="16" y="34" width="128" height="44" fill="#141416"/>
  <text x="80" y="53" text-anchor="middle" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">PASS 1: MRT</text>
  <text x="80" y="67" text-anchor="middle" font-family="serif" font-size="8.5" fill="#B5AFA2">Lum + Normal + Depth</text>
  <rect x="16" y="92" width="128" height="40" fill="#ECE6D8" stroke="#18181A"/>
  <text x="80" y="109" text-anchor="middle" font-family="monospace" font-size="8" fill="#18181A" font-weight="700">RGB HATCH (190 KB)</text>
  <text x="80" y="122" text-anchor="middle" font-family="serif" font-size="8.5" fill="#4A4740">R:45° | G:-45° | B:0/90°</text>
  <line x1="144" y1="56" x2="176" y2="56" stroke="#18181A" stroke-width="1.5"/>
  <line x1="144" y1="112" x2="176" y2="95" stroke="#18181A" stroke-width="1.5"/>
  <rect x="176" y="34" width="150" height="98" fill="#141416"/>
  <text x="251" y="53" text-anchor="middle" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">PASS 2: INK COMPOSITE</text>
  <text x="251" y="70" text-anchor="middle" font-family="serif" font-size="8.5" fill="#D4CEC0">• Sobel Normal Edge</text>
  <text x="251" y="84" text-anchor="middle" font-family="serif" font-size="8.5" fill="#D4CEC0">• Laplacian Depth Edge</text>
  <text x="251" y="98" text-anchor="middle" font-family="serif" font-size="8.5" fill="#D4CEC0">• 4-Stop Crosshatch Quant</text>
  <text x="251" y="112" text-anchor="middle" font-family="serif" font-size="8.5" fill="#D68686">• MatID Oxblood Bypass</text>
  <line x1="326" y1="82" x2="358" y2="82" stroke="#8A2222" stroke-width="1.8"/>
  <rect x="358" y="34" width="144" height="98" fill="#ECE6D8" stroke="#8A2222" stroke-width="1.4"/>
  <text x="430" y="53" text-anchor="middle" font-family="monospace" font-size="8.5" fill="#8A2222" font-weight="700">PASS 3: 6-BAND CLUT</text>
  <text x="430" y="70" text-anchor="middle" font-family="serif" font-size="8.5" fill="#18181A">1 KB Rotating Palette</text>
  <text x="430" y="84" text-anchor="middle" font-family="serif" font-size="8.5" fill="#3A3835">Sleet, Steam, Bulb Halo,</text>
  <text x="430" y="98" text-anchor="middle" font-family="serif" font-size="8.5" fill="#3A3835">Frost, Red Surge, Slush</text>
  <text x="430" y="114" text-anchor="middle" font-family="monospace" font-size="8" fill="#8A2222">+ 0.88s Film Splice</text>
  <line x1="502" y1="82" x2="530" y2="82" stroke="#18181A" stroke-width="1.5"/>
  <rect x="530" y="44" width="134" height="78" fill="#141416"/>
  <text x="597" y="68" text-anchor="middle" font-family="monospace" font-size="9" fill="#E9E4D8" font-weight="700">35MM FRAME</text>
  <text x="597" y="85" text-anchor="middle" font-family="serif" font-size="8.5" fill="#B5AFA2">Split-Tone Paper Base</text>
  <text x="597" y="99" text-anchor="middle" font-family="serif" font-size="8.5" fill="#B5AFA2">+ MSDF Sharp Text</text>
</svg>
"""


def svg_typography_matrix() -> str:
    return """
<svg viewBox="0 0 680 142" width="100%" height="134" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="678" height="140" fill="#F6F2E9" stroke="#18181A" stroke-width="1.2"/>
  <text x="16" y="20" font-family="monospace" font-size="9.5" font-weight="700" fill="#18181A" letter-spacing="1.2">FIG 3.1 — STEAM DECK VERIFIED (800P) VS DESKTOP 4K MSDF TYPE SCALE</text>
  <rect x="16" y="30" width="648" height="20" fill="#141416"/>
  <text x="26" y="43" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">DISPLAY TARGET</text>
  <text x="225" y="43" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">RES</text>
  <text x="315" y="43" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">FLOOR</text>
  <text x="395" y="43" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">DIALOGUE</text>
  <text x="485" y="43" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">TITLE</text>
  <text x="565" y="43" font-family="monospace" font-size="8.5" fill="#E9E4D8" font-weight="700">MEASURE</text>
  <!-- Rows -->
  <text x="26" y="66" font-family="serif" font-size="9.5" fill="#8A2222" font-weight="700">Steam Deck Verified (16:10)</text>
  <text x="225" y="66" font-family="monospace" font-size="9" fill="#18181A">1280x800</text>
  <text x="315" y="66" font-family="monospace" font-size="9" fill="#8A2222" font-weight="700">13px (&gt;9)</text>
  <text x="395" y="66" font-family="monospace" font-size="9" fill="#18181A">19px</text>
  <text x="485" y="66" font-family="monospace" font-size="9" fill="#18181A">34px</text>
  <text x="565" y="66" font-family="monospace" font-size="9" fill="#18181A">52 ch max</text>
  <line x1="16" y1="74" x2="664" y2="74" stroke="#D7D0C2"/>
  <text x="26" y="89" font-family="serif" font-size="9.5" fill="#18181A">Desktop Standard (1080p)</text>
  <text x="225" y="89" font-family="monospace" font-size="9" fill="#18181A">1920x1080</text>
  <text x="315" y="89" font-family="monospace" font-size="9" fill="#18181A">15px</text>
  <text x="395" y="89" font-family="monospace" font-size="9" fill="#18181A">24px</text>
  <text x="485" y="89" font-family="monospace" font-size="9" fill="#18181A">48px</text>
  <text x="565" y="89" font-family="monospace" font-size="9" fill="#18181A">56 ch max</text>
  <line x1="16" y1="97" x2="664" y2="97" stroke="#D7D0C2"/>
  <text x="26" y="112" font-family="serif" font-size="9.5" fill="#18181A">Desktop 4K HiDPI</text>
  <text x="225" y="112" font-family="monospace" font-size="9" fill="#18181A">3840x2160</text>
  <text x="315" y="112" font-family="monospace" font-size="9" fill="#18181A">30px</text>
  <text x="395" y="112" font-family="monospace" font-size="9" fill="#18181A">48px</text>
  <text x="485" y="112" font-family="monospace" font-size="9" fill="#18181A">96px</text>
  <text x="565" y="112" font-family="monospace" font-size="9" fill="#18181A">56 ch max</text>
  <line x1="16" y1="120" x2="664" y2="120" stroke="#D7D0C2"/>
  <text x="26" y="134" font-family="serif" font-size="9" fill="#4A4740">iOS Landscape Companion (844x390pt): 12px Floor | 16px Body | 46 ch max | 18.1:1 AAA Ink Contrast</text>
</svg>
"""


def svg_tenement_cutaway() -> str:
    return """
<svg viewBox="0 0 680 162" width="100%" height="154" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="678" height="160" fill="#F6F2E9" stroke="#18181A" stroke-width="1.2"/>
  <text x="16" y="19" font-family="monospace" font-size="9.5" font-weight="700" fill="#18181A" letter-spacing="1.2">FIG 4.1 — 4-STORY CUTAWAY TENEMENT XYZ ELEVATION &amp; 54-STEP CLIMBABLE STAIRWELL</text>
  <!-- Room 4A + 4F Landing -->
  <rect x="24" y="30" width="175" height="34" fill="#EAE3D3" stroke="#141416" stroke-width="2"/>
  <text x="111" y="45" text-anchor="middle" font-family="monospace" font-size="8.5" fill="#141416" font-weight="700">Z1: ROOM 4A (Y=12.0m)</text>
  <text x="111" y="57" text-anchor="middle" font-family="serif" font-size="8.5" fill="#3A3835">Mirror • Bed • Window • Desk</text>
  <rect x="199" y="30" width="104" height="34" fill="#DFD8C8" stroke="#141416" stroke-width="2"/>
  <text x="251" y="45" text-anchor="middle" font-family="monospace" font-size="8" fill="#141416" font-weight="700">Z2A: 4F LANDING</text>
  <text x="251" y="57" text-anchor="middle" font-family="serif" font-size="8.5" fill="#8A2222">Swinging Bulb • ||| Phone</text>
  <!-- Stairwell Shaft -->
  <rect x="303" y="30" width="112" height="114" fill="#141416"/>
  <text x="359" y="43" text-anchor="middle" font-family="monospace" font-size="8" fill="#E9E4D8" font-weight="700">Z2B: 4 FLIGHTS</text>
  <text x="359" y="54" text-anchor="middle" font-family="monospace" font-size="7.2" fill="#D49A9A">54 REAL STEPS</text>
  <polyline points="310,63 406,79 312,97 406,115 314,136" fill="none" stroke="#E9E4D8" stroke-width="2.2"/>
  <!-- Lower unseen apartment cutaway solid -->
  <rect x="24" y="64" width="279" height="80" fill="#1F1F23" stroke="#141416" stroke-width="1.5"/>
  <text x="163" y="102" text-anchor="middle" font-family="monospace" font-size="8.5" fill="#8C867B">CUTAWAY BUILDING MASS (FLOORS 1–3)</text>
  <text x="163" y="116" text-anchor="middle" font-family="serif" font-size="8.5" fill="#777268">Thick 2.5px Ink Cross-Section Border</text>
  <!-- Ground Vestibule -->
  <rect x="415" y="106" width="122" height="38" fill="#DFD8C8" stroke="#141416" stroke-width="2"/>
  <text x="476" y="121" text-anchor="middle" font-family="monospace" font-size="8" fill="#141416" font-weight="700">Z3A: VESTIBULE (Y=0)</text>
  <text x="476" y="135" text-anchor="middle" font-family="serif" font-size="8.5" fill="#8A2222">Pillar • Box 4A • Red Bulb</text>
  <!-- Snowbound Curb -->
  <rect x="537" y="112" width="126" height="32" fill="#E2E7EC" stroke="#141416" stroke-width="1.8"/>
  <text x="600" y="126" text-anchor="middle" font-family="monospace" font-size="8" fill="#141416" font-weight="700">Z3B: CURB (Y=-0.35m)</text>
  <text x="600" y="138" text-anchor="middle" font-family="serif" font-size="8" fill="#3A3835">Dog • Ch.6 Radio • Cranes</text>
  <!-- Distant crane -->
  <polyline points="622,112 630,48 656,56" fill="none" stroke="#141416" stroke-width="1.8"/>
  <circle cx="656" cy="56" r="3" fill="#8A2222"/>
  <text x="615" y="42" text-anchor="end" font-family="monospace" font-size="7.5" font-weight="700" fill="#8A2222">BERTH 14 BEACON</text>
</svg>
"""


PAGE_SVGS = {
    2: svg_steam_funnel,
    5: svg_camera_billboard,
    11: svg_optimization_chart,
    16: svg_shader_graph,
    22: svg_typography_matrix,
    31: svg_tenement_cutaway,
}


def load_pages() -> List[Dict[str, object]]:
    pages = []
    for i in range(1, 61):
        p = PAGES_DIR / f"P{i:02d}.json"
        if not p.exists():
            raise FileNotFoundError(f"Missing {p} — run generate_steam_bible.py first.")
        pages.append(json.loads(p.read_text(encoding="utf-8")))
    return pages


def build_markdown(pages: List[Dict[str, object]], metrics: Dict[str, object]) -> str:
    t = metrics["totals"]
    lines = [
        "# BALLAST — Level 1 Steam-Trending Master Production & Prompt Bible (60 Pages)",
        "",
        f"**Chapter:** Chapter 01 — The Room & The Stairs  |  **Architecture:** 2.5D Cutaway Ink Diorama + Kinetic Graphic-Novel Close-Ups  ",
        f"**Engineered Footprint:** `{t['optimized_disk_mb']} MB` disk (`-{t['disk_saved_pct']}%`) · `{t['optimized_vram_mb']} MB` GPU VRAM (`-{t['vram_saved_pct']}%`) · `{t['target_draw_calls']}` draw calls · `60–120 fps` (Steam Deck Verified + 4K Desktop + iOS)",
        "",
        "---",
        "",
    ]
    for pg in pages:
        lines.extend([
            f"## Page {pg['page']:02d} — {pg['title']}",
            f"*{pg['part']}*  ",
            f"**{pg['subtitle']}**",
            "",
            f"### How This Must Feel",
            f"{pg['feel_mandate']}",
            "",
            f"### Live Research & Market Precedent",
            f"{pg['research_anchor']}",
            "",
            "### Technical & Design Specification",
        ])
        for s in pg["specs"]:
            lines.append(f"- {s}")
        lines.extend([
            "",
            "### Copy-Paste Master AI / Engineering Prompt",
            "```text",
            str(pg["ai_master_prompt"]),
            "```",
            "",
            f"**Extreme Optimization Hack:** {pg['optimization_hack']}  ",
            f"**Pass / Fail Ship Gate:** {pg['pass_fail_gate']}",
            "",
            "---",
            "",
        ])
    return "\n".join(lines)


def fmt_inline(text: str) -> str:
    escaped = html.escape(text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)


def build_html(pages: List[Dict[str, object]], metrics: Dict[str, object]) -> str:
    t = metrics["totals"]
    esc = html.escape

    toc_left = []
    toc_right = []
    for pg in pages:
        item = f'<div class="toc-row"><span class="toc-num">P{pg["page"]:02d}</span><span class="toc-t">{esc(str(pg["title"]))}</span></div>'
        if pg["page"] <= 30:
            toc_left.append(item)
        else:
            toc_right.append(item)

    sheets_html = []
    for pg in pages:
        pnum = int(pg["page"])
        svg_block = ""
        if pnum in PAGE_SVGS:
            fn = PAGE_SVGS[pnum]
            svg_raw = fn(metrics) if pnum == 11 else fn()
            svg_block = f'<div class="diagram-box">{svg_raw}</div>'

        specs_li = "".join(f"<li>{fmt_inline(str(s))}</li>" for s in pg["specs"])
        compact_cls = " compact" if pnum in PAGE_SVGS else ""
        sheets_html.append(f"""
<section class="sheet{compact_cls}">
  <div class="sheet-body">
    <header class="sheet-head">
      <div class="part-tag">{esc(str(pg['part']))}</div>
      <div class="page-stamp">BALLAST · CH.01 · PAGE {pnum:02d} / 60</div>
    </header>
    <h1 class="sheet-title">{esc(str(pg['title']))}</h1>
    <p class="sheet-sub">{fmt_inline(str(pg['subtitle']))}</p>
    {svg_block}
    <div class="two-col-meta">
      <div class="feel-box">
        <div class="box-kicker">FEEL MANDATE — HOW THIS MOMENT MUST PLAY</div>
        <p>{fmt_inline(str(pg['feel_mandate']))}</p>
      </div>
      <div class="research-box">
        <div class="box-kicker">RESEARCH &amp; MARKET PRECEDENT</div>
        <p>{fmt_inline(str(pg['research_anchor']))}</p>
      </div>
    </div>
    <div class="spec-block">
      <div class="box-kicker">ARCHITECTURAL, UX &amp; TECHNICAL SPECIFICATION</div>
      <ul>{specs_li}</ul>
    </div>
    <div class="prompt-block">
      <div class="prompt-head">MASTER DIRECTIVE / COPY-PASTE AI &amp; ENGINE PROMPT</div>
      <pre>{esc(str(pg['ai_master_prompt']))}</pre>
    </div>
  </div>
  <footer class="sheet-foot">
    <div class="hack-pill"><span class="foot-lbl">OPTIMIZATION HACK:</span> {fmt_inline(str(pg['optimization_hack']))}</div>
    <div class="gate-pill"><span class="foot-lbl">SHIP GATE:</span> {fmt_inline(str(pg['pass_fail_gate']))}</div>
  </footer>
</section>
""")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>BALLAST — Level 1 Steam-Trending 60-Page Master Prompt Bible</title>
<style>
  @page {{ size: letter portrait; margin: 0; }}
  * {{ box-sizing: border-box; }}
  html, body {{
    margin: 0; padding: 0; background: #1A1A1D; color: #161618;
    font-family: Georgia, "Times New Roman", serif;
    -webkit-print-color-adjust: exact; print-color-adjust: exact;
  }}
  code {{
    font-family: "Courier New", Courier, monospace;
    font-size: 0.88em;
    background: #EAE3D3;
    border: 1px solid #D2C9B8;
    padding: 0.5px 3.5px;
    color: #121214;
  }}
  .cover {{
    width: 8.5in; height: 11in; padding: 0.52in 0.56in;
    background: #0B0B0D; color: #EFEAE0;
    page-break-after: always; break-after: page;
    display: flex; flex-direction: column; justify-content: space-between;
    position: relative; overflow: hidden;
  }}
  .cover-top {{ display: flex; justify-content: space-between; font-family: monospace; font-size: 9pt; letter-spacing: 0.14em; color: #A6A093; border-bottom: 1px solid #353330; padding-bottom: 8px; }}
  .cover-title {{ margin: 14px 0 4px; font-size: 42pt; letter-spacing: 0.22em; font-weight: 400; color: #F4EFE4; }}
  .cover-sub {{ font-size: 13.5pt; color: #D5CFC2; margin: 0 0 10px; line-height: 1.35; max-width: 6.8in; }}
  .cover-rule {{ width: 92px; height: 3px; background: #8A2222; margin: 6px 0 12px; }}
  .kpi-strip {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 12px; }}
  .kpi {{ border: 1px solid #383531; background: #141417; padding: 7px 9px; }}
  .kpi-val {{ font-family: monospace; font-size: 13pt; font-weight: 700; color: #F4EFE4; }}
  .kpi-val.red {{ color: #D44B4B; }}
  .kpi-lbl {{ font-family: monospace; font-size: 7pt; color: #9F998C; letter-spacing: 0.08em; margin-top: 2px; }}
  .toc-box {{ border: 1px solid #2D2B28; background: #111114; padding: 10px 12px; flex: 1; overflow: hidden; }}
  .toc-head {{ font-family: monospace; font-size: 8pt; letter-spacing: 0.14em; color: #D44B4B; margin-bottom: 6px; }}
  .toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
  .toc-row {{ display: flex; gap: 6px; font-size: 6.95pt; line-height: 1.48; border-bottom: 1px dotted #262523; color: #CFC9BC; }}
  .toc-num {{ font-family: monospace; color: #D44B4B; font-weight: 700; min-width: 24px; }}
  .toc-t {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .cover-foot {{ display: flex; justify-content: space-between; font-family: monospace; font-size: 7.5pt; color: #8C867B; border-top: 1px solid #353330; padding-top: 8px; margin-top: 10px; }}

  .sheet {{
    width: 8.5in; height: 11in; padding: 0.44in 0.5in 0.38in;
    background: #F4F0E6; color: #161618;
    page-break-after: always; break-after: page;
    display: flex; flex-direction: column; justify-content: space-between;
    overflow: hidden;
  }}
  .sheet:last-child {{ page-break-after: auto; break-after: auto; }}
  .sheet-body {{ display: flex; flex-direction: column; }}
  .sheet-head {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1.6px solid #161618; padding-bottom: 5px; margin-bottom: 10px; }}
  .part-tag {{ font-family: monospace; font-size: 7.8pt; letter-spacing: 0.12em; color: #8A2222; font-weight: 700; }}
  .page-stamp {{ font-family: monospace; font-size: 7.8pt; letter-spacing: 0.1em; color: #3D3B37; font-weight: 700; }}
  .sheet-title {{ margin: 0 0 4px; font-size: 17pt; line-height: 1.16; color: #0B0B0D; letter-spacing: -0.01em; }}
  .sheet-sub {{ margin: 0 0 11px; font-size: 10pt; font-style: italic; color: #4A4740; line-height: 1.32; }}
  .diagram-box {{ margin: 0 0 10px; }}
  .two-col-meta {{ display: grid; grid-template-columns: 1fr 1fr; gap: 11px; margin-bottom: 11px; }}
  .feel-box, .research-box {{ border: 1px solid #C9C1B2; background: #FAF7F0; padding: 8px 10px; }}
  .feel-box {{ border-left: 3px solid #8A2222; }}
  .research-box {{ border-left: 3px solid #18181A; }}
  .box-kicker {{ font-family: monospace; font-size: 7pt; font-weight: 700; letter-spacing: 0.1em; color: #8A2222; margin-bottom: 4px; }}
  .research-box .box-kicker, .spec-block .box-kicker {{ color: #18181A; }}
  .feel-box p, .research-box p {{ margin: 0; font-size: 8.9pt; line-height: 1.42; color: #22211F; }}
  .spec-block {{ margin-bottom: 12px; }}
  .spec-block ul {{ margin: 5px 0 0; padding-left: 16px; }}
  .spec-block li {{ font-size: 9pt; line-height: 1.44; margin-bottom: 5.5px; color: #18181A; }}
  .prompt-block {{ background: #111114; color: #ECE7DC; border: 1px solid #0B0B0D; border-left: 3.5px solid #8A2222; padding: 8px 10px; margin-bottom: 8px; }}
  .prompt-head {{ font-family: monospace; font-size: 7pt; letter-spacing: 0.12em; color: #E06868; font-weight: 700; margin-bottom: 4px; }}
  .prompt-block pre {{ margin: 0; white-space: pre-wrap; word-wrap: break-word; font-family: "Courier New", Courier, monospace; font-size: 7.75pt; line-height: 1.38; color: #EFEAE0; }}
  .sheet-foot {{ border-top: 1px solid #BDB5A6; padding-top: 6px; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; font-size: 7.9pt; line-height: 1.32; color: #2D2B28; }}
  .foot-lbl {{ font-family: monospace; font-size: 7pt; font-weight: 700; color: #8A2222; letter-spacing: 0.08em; }}
  .gate-pill .foot-lbl {{ color: #141416; }}

  /* Compact spacing on diagram-bearing sheets so everything stays strictly 1 page */
  .sheet.compact .sheet-title {{ font-size: 14.8pt; }}
  .sheet.compact .sheet-sub {{ font-size: 9pt; margin-bottom: 6px; }}
  .sheet.compact .feel-box p, .sheet.compact .research-box p {{ font-size: 8.1pt; line-height: 1.3; }}
  .sheet.compact .spec-block li {{ font-size: 8.1pt; line-height: 1.28; margin-bottom: 3px; }}
  .sheet.compact .prompt-block pre {{ font-size: 7.25pt; line-height: 1.28; }}
  .sheet.compact .sheet-foot {{ font-size: 7.4pt; padding-top: 5px; }}
</style>
</head>
<body>
<section class="cover">
  <div>
    <div class="cover-top">
      <span>BALLAST · PRODUCTION &amp; PROMPT BIBLE</span>
      <span>STEAM TRENDING OVERHAUL · CH. 01</span>
    </div>
    <h1 class="cover-title">BALLAST</h1>
    <div class="cover-rule"></div>
    <p class="cover-sub">
      <strong>Chapter 01: The Room &amp; The Stairs — 60-Page Master Production, Visual Direction &amp; Optimization Prompt Bible</strong><br/>
      2.5D Cutaway Ink Diorama (<em>Don't Starve</em> × <em>Kentucky Route Zero</em> × <em>Signalis</em>) · Real 54-Step Climbable Stairs · Steam Deck Verified · Off-the-Charts Compression &amp; Generative AI Asset Prompt Pack
    </p>
    <div class="kpi-strip">
      <div class="kpi"><div class="kpi-val red">{t['optimized_disk_mb']:.2f} MB</div><div class="kpi-lbl">TOTAL DISK (-{t['disk_saved_pct']}%)</div></div>
      <div class="kpi"><div class="kpi-val red">{t['optimized_vram_mb']:.2f} MB</div><div class="kpi-lbl">GPU VRAM (-{t['vram_saved_pct']}%)</div></div>
      <div class="kpi"><div class="kpi-val">&le; {t['max_draw_calls_gate']} CALLS</div><div class="kpi-lbl">60-120 FPS BUDGET</div></div>
      <div class="kpi"><div class="kpi-val">~44 ASSETS</div><div class="kpi-lbl">ALL 5 CHAPTERS</div></div>
    </div>
  </div>
  <div class="toc-box">
    <div class="toc-head">60-PAGE MASTER SYLLABUS — EVERY ROOM, STAIR, INTERACTION, FONT, SHADER, OPTIMIZATION &amp; AI PROMPT</div>
    <div class="toc-grid">
      <div>{''.join(toc_left)}</div>
      <div>{''.join(toc_right)}</div>
    </div>
  </div>
  <div class="cover-foot">
    <span>COMPILED BY PYTHON RESEARCH PIPELINE (0 BANNED CLICHES)</span>
    <span>JANUS FILMS 35MM NOIR · #070709 / #E9E4D8 / #8A2222</span>
  </div>
</section>
{''.join(sheets_html)}
</body>
</html>
"""


def find_chrome() -> str:
    for cand in ("google-chrome", "chromium", "chromium-browser", "/usr/bin/google-chrome", "/usr/bin/chromium"):
        found = shutil.which(cand)
        if found:
            return found
    raise RuntimeError("No Chrome/Chromium binary found for PDF compilation.")


def main() -> None:
    metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    pages = load_pages()

    md_text = build_markdown(pages, metrics)
    OUT_MD.write_text(md_text, encoding="utf-8")

    html_text = build_html(pages, metrics)
    OUT_HTML.write_text(html_text, encoding="utf-8")

    chrome = find_chrome()
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={OUT_PDF}",
        OUT_HTML.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    words = len(md_text.split())
    pdf_kb = OUT_PDF.stat().st_size / 1024.0
    print(f"Compiled Markdown: {OUT_MD} ({words:,} words)")
    print(f"Compiled HTML:     {OUT_HTML}")
    print(f"Compiled PDF:      {OUT_PDF} ({pdf_kb:,.1f} KB)")


if __name__ == "__main__":
    main()
