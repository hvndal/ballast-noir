"""Compiler & Print-PDF Renderer for the 60-Page BALLAST Level 1 Visual Direction Bible.

Validates all 60 resumable JSON pages (schema + zero banned clichés) and compiles:
  1. output/BALLAST_LEVEL1_VISUAL_DIRECTION_BIBLE.md   (Master copy-pasteable prompt spec)
  2. output/BALLAST_LEVEL1_VISUAL_DIRECTION_BIBLE.html (Editorial Janus-Films print layout + SVGs)
  3. output/BALLAST_LEVEL1_VISUAL_DIRECTION_BIBLE.pdf  (Exact print-ready PDF via headless Chrome)
"""

import html
import json
import re
import subprocess
import sys
from pathlib import Path

from visual_bible_prompts import BANNED_CLICHES

REPO_ROOT = Path(__file__).resolve().parents[1]
VB_DIR = REPO_ROOT / "output" / "visual_bible"
PAGES_DIR = VB_DIR / "pages"
BLUEPRINT_PATH = VB_DIR / "blueprint.json"

MD_OUT = REPO_ROOT / "output" / "BALLAST_LEVEL1_VISUAL_DIRECTION_BIBLE.md"
HTML_OUT = REPO_ROOT / "output" / "BALLAST_LEVEL1_VISUAL_DIRECTION_BIBLE.html"
PDF_OUT = REPO_ROOT / "output" / "BALLAST_LEVEL1_VISUAL_DIRECTION_BIBLE.pdf"


def svg_diagram(kind: str) -> str:
    """Return crisp architectural monochrome + oxblood inline SVG technical diagrams."""
    if kind == "diagram_north_star":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 1.1 · FOUR-PILLAR APPLE DESIGN AWARD VISUAL SYNTHESIS</div>
          <svg viewBox="0 0 680 120" width="100%" height="112">
            <rect x="0" y="0" width="680" height="120" fill="#0B0B0A"/>
            <g font-family="Helvetica, Arial, sans-serif" text-anchor="middle">
              <rect x="14" y="16" width="150" height="88" fill="#141412" stroke="#D8D4CB" stroke-width="1.2"/>
              <rect x="14" y="16" width="150" height="4" fill="#8A2222"/>
              <text x="89" y="44" fill="#F5F2EB" font-size="10" font-weight="700" letter-spacing="1.4">TRUE CHIAROSCURO</text>
              <text x="89" y="64" fill="#A8A39A" font-size="8.5">42%+ Pure Black Ink</text>
              <text x="89" y="80" fill="#A8A39A" font-size="8.5">1 Oxblood Pigment</text>
              <rect x="180" y="16" width="150" height="88" fill="#141412" stroke="#D8D4CB" stroke-width="1.2"/>
              <rect x="180" y="16" width="150" height="4" fill="#8A2222"/>
              <text x="255" y="44" fill="#F5F2EB" font-size="10" font-weight="700" letter-spacing="1.4">8-BIT CLUT CYCLING</text>
              <text x="255" y="64" fill="#A8A39A" font-size="8.5">60fps Living Ink</text>
              <text x="255" y="80" fill="#A8A39A" font-size="8.5">Zero Extra Frames</text>
              <rect x="346" y="16" width="150" height="88" fill="#141412" stroke="#D8D4CB" stroke-width="1.2"/>
              <rect x="346" y="16" width="150" height="4" fill="#8A2222"/>
              <text x="421" y="44" fill="#F5F2EB" font-size="10" font-weight="700" letter-spacing="1.4">FOOT-LOCKED WEIGHT</text>
              <text x="421" y="64" fill="#A8A39A" font-size="8.5">Zero-Slide Stride</text>
              <text x="421" y="80" fill="#A8A39A" font-size="8.5">5-Plane Parallax</text>
              <rect x="512" y="16" width="154" height="88" fill="#141412" stroke="#D8D4CB" stroke-width="1.2"/>
              <rect x="512" y="16" width="154" height="4" fill="#8A2222"/>
              <text x="589" y="44" fill="#F5F2EB" font-size="10" font-weight="700" letter-spacing="1.4">ARCHIVAL iOS UI</text>
              <text x="589" y="64" fill="#A8A39A" font-size="8.5">0px Ink Chrome</text>
              <text x="589" y="80" fill="#A8A39A" font-size="8.5">WCAG AAA Prose</text>
            </g>
          </svg>
        </div>"""

    if kind == "diagram_value_histogram":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 1.2 · LUMINANCE HISTOGRAM: FAKE GRAYSCALE FILTER VS. TRUE SILVER-HALIDE NOIR</div>
          <svg viewBox="0 0 680 124" width="100%" height="118">
            <rect x="0" y="0" width="680" height="124" fill="#0B0B0A"/>
            <g font-family="Helvetica, Arial, sans-serif">
              <text x="20" y="20" fill="#8E8980" font-size="8" letter-spacing="1.1">REJECTED: FLAT GRAYSCALE FILTER (MUDDY MID-GRAY)</text>
              <rect x="20" y="28" width="300" height="74" fill="#141412" stroke="#35332E"/>
              <path d="M22,100 Q95,98 145,48 Q175,30 205,48 Q255,98 318,100 Z" fill="#5E5B55" opacity="0.85"/>
              <text x="170" y="114" fill="#777" font-size="7.5" text-anchor="middle">0% BLACK &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 50% MUDDY GRAY &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 100% WHITE</text>

              <text x="356" y="20" fill="#D44A4A" font-size="8" font-weight="700" letter-spacing="1.1">REQUIRED: TRUE CHIAROSCURO (42% INK + CRISP RIM)</text>
              <rect x="356" y="28" width="304" height="74" fill="#141412" stroke="#D8D4CB"/>
              <rect x="360" y="34" width="118" height="66" fill="#040404" stroke="#8A2222" stroke-width="1"/>
              <path d="M478,100 L505,84 L560,88 L608,76 L628,44 L656,56 L656,100 Z" fill="#EAE6DD" opacity="0.9"/>
              <text x="419" y="70" fill="#E8E4DA" font-size="8" text-anchor="middle" font-weight="700">42%+ INK</text>
              <text x="508" y="114" fill="#B8B3A9" font-size="7.5" text-anchor="middle">CRUSHED OBSIDIAN &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; SCULPTED MID &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; SPECULAR RIM</text>
            </g>
          </svg>
        </div>"""

    if kind == "diagram_split_tone":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 1.3 · PER-ZONE 35MM DARKROOM PAPER BASE SHIFT</div>
          <svg viewBox="0 0 680 96" width="100%" height="92">
            <rect x="0" y="0" width="680" height="96" fill="#0B0B0A"/>
            <g font-family="Helvetica, Arial, sans-serif">
              <rect x="16" y="16" width="204" height="44" fill="#F2ECE0" stroke="#3A3834"/>
              <rect x="16" y="60" width="204" height="18" fill="#181510"/>
              <text x="118" y="42" fill="#141210" font-size="9.5" font-weight="700" text-anchor="middle">ZONE 1–2 · WARM TUNGSTEN</text>
              <text x="118" y="72" fill="#CFC6B4" font-size="7.5" text-anchor="middle">Multiply rgba(255,245,224,0.08)</text>

              <rect x="238" y="16" width="204" height="44" fill="#DCE4EC" stroke="#3A3834"/>
              <rect x="238" y="60" width="204" height="18" fill="#111519"/>
              <text x="340" y="42" fill="#14181C" font-size="9.5" font-weight="700" text-anchor="middle">ZONE 3A · DAMP VESTIBULE</text>
              <text x="340" y="72" fill="#BFCAD6" font-size="7.5" text-anchor="middle">Multiply rgba(222,232,242,0.07)</text>

              <rect x="460" y="16" width="204" height="44" fill="#C4D8F4" stroke="#8A2222" stroke-width="1.4"/>
              <rect x="460" y="60" width="204" height="18" fill="#090E16"/>
              <text x="562" y="42" fill="#0B1320" font-size="9.5" font-weight="700" text-anchor="middle">ZONE 3B · SILVER MOONLIGHT</text>
              <text x="562" y="72" fill="#B4CBE8" font-size="7.5" text-anchor="middle">Multiply rgba(196,216,244,0.13)</text>
            </g>
          </svg>
        </div>"""

    if kind == "diagram_clut_palette":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 2.1 · 256-SLOT MARK FERRARI NOIR CLUT PALETTE-CYCLING MAP (LEVEL 1)</div>
          <svg viewBox="0 0 680 132" width="100%" height="126">
            <rect x="0" y="0" width="680" height="132" fill="#0B0B0A"/>
            <defs>
              <linearGradient id="staticRamp" x1="0" x2="1" y1="0" y2="0">
                <stop offset="0%" stop-color="#040404"/>
                <stop offset="15%" stop-color="#141412"/>
                <stop offset="68%" stop-color="#8A867E"/>
                <stop offset="88%" stop-color="#FAF7F0"/>
                <stop offset="90%" stop-color="#4A1010"/>
                <stop offset="100%" stop-color="#B43434"/>
              </linearGradient>
              <linearGradient id="bandRed" x1="0" x2="1" y1="0" y2="0">
                <stop offset="0%" stop-color="#3E0B0B"/>
                <stop offset="55%" stop-color="#B82B2B"/>
                <stop offset="100%" stop-color="#FFB9AE"/>
              </linearGradient>
              <linearGradient id="bandIce" x1="0" x2="1" y1="0" y2="0">
                <stop offset="0%" stop-color="#1E2630"/>
                <stop offset="60%" stop-color="#9EB2C8"/>
                <stop offset="100%" stop-color="#F6FAFF"/>
              </linearGradient>
            </defs>
            <g font-family="Helvetica, Arial, sans-serif">
              <text x="16" y="20" fill="#D8D4CB" font-size="8.5" font-weight="700" letter-spacing="1.2">STATIC CORE (SLOTS 0–159 · FIXED INK, SILVER-HALIDE MIDTONES &amp; OXBLOOD PROPS)</text>
              <rect x="16" y="26" width="648" height="22" fill="url(#staticRamp)" stroke="#55524B"/>
              <text x="20" y="59" fill="#8A857C" font-size="7.5">0–15 Obsidian</text>
              <text x="210" y="59" fill="#8A857C" font-size="7.5">16–127 Silver-Halide Midtones</text>
              <text x="475" y="59" fill="#8A857C" font-size="7.5">128–143 Paper</text>
              <text x="580" y="59" fill="#D44A4A" font-size="7.5">144–159 Oxblood</text>

              <text x="16" y="80" fill="#D44A4A" font-size="8.5" font-weight="700" letter-spacing="1.2">6 LIVE CYCLING BANDS (SLOTS 160–255 · ROTATED AT 60FPS WITH FRACTIONAL LERP)</text>
              <rect x="16"  y="87" width="102" height="22" fill="url(#bandIce)" stroke="#666"/>
              <rect x="125" y="87" width="102" height="22" fill="#C9C5BC" stroke="#666"/>
              <rect x="234" y="87" width="102" height="22" fill="#E6DFC8" stroke="#666"/>
              <rect x="343" y="87" width="102" height="22" fill="url(#bandIce)" stroke="#666"/>
              <rect x="452" y="87" width="102" height="22" fill="url(#bandRed)" stroke="#E4E0D7"/>
              <rect x="561" y="87" width="103" height="22" fill="url(#bandIce)" stroke="#666"/>
              <g font-size="7.2" fill="#EAE6DD" text-anchor="middle">
                <text x="67"  y="122">A: Sleet 14Hz</text>
                <text x="176" y="122">B: Steam 6Hz</text>
                <text x="285" y="122">C: Bulb 9Hz</text>
                <text x="394" y="122">D: Draft 11Hz</text>
                <text x="503" y="122" fill="#E66464" font-weight="700">E: Exit 3→22Hz</text>
                <text x="612" y="122">F: Puddle 8Hz</text>
              </g>
            </g>
          </svg>
        </div>"""

    if kind == "diagram_parallax":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 2.2 · 5-PLANE 2.5D PARALLAX DEPTH STACK (TOP-DOWN CROSS-SECTION)</div>
          <svg viewBox="0 0 680 116" width="100%" height="110">
            <rect x="0" y="0" width="680" height="116" fill="#0B0B0A"/>
            <g font-family="Helvetica, Arial, sans-serif" font-size="8.5">
              <line x1="20" y1="22" x2="660" y2="22" stroke="#5A5852" stroke-dasharray="5,4"/>
              <text x="24" y="17" fill="#8A857C">PLANE 0 (0.35×) · Far Berth 14 Gantry Cranes (Clipped inside Window &amp; Open Curb)</text>
              <line x1="20" y1="42" x2="660" y2="42" stroke="#7A766E" stroke-dasharray="3,2"/>
              <text x="24" y="37" fill="#A6A198">PLANE 1 (0.72×) · Mid Dockside Warehouses &amp; Canal Tenement Roofs</text>
              <line x1="20" y1="64" x2="660" y2="64" stroke="#FAF7F0" stroke-width="2.2"/>
              <text x="24" y="59" fill="#FAF7F0" font-weight="700">PLANE 2 (1.00×) · Playable Ink Stage + CLUT Mask + Directional Shadows + Herman</text>
              <line x1="20" y1="86" x2="660" y2="86" stroke="#B83434" stroke-width="1.6"/>
              <text x="24" y="81" fill="#E26B6B">PLANE 3 (1.18×) · Feathered Architectural Overhangs &amp; Left Jamb Shadows</text>
              <line x1="20" y1="106" x2="660" y2="106" stroke="#C4D8F4" stroke-dasharray="2,5" stroke-width="1.6"/>
              <text x="24" y="101" fill="#C4D8F4">PLANE 4 (1.38×) · Blurred Foreground Blizzard Sleet Flakes Passing Lens</text>
            </g>
          </svg>
        </div>"""

    if kind == "diagram_level1_map":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 3.1 · LEVEL 1 MASTER 3,120PX SPATIAL &amp; LIGHTING CHOREOGRAPHY MAP</div>
          <svg viewBox="0 0 680 118" width="100%" height="112">
            <rect x="0" y="0" width="680" height="118" fill="#0B0B0A"/>
            <g font-family="Helvetica, Arial, sans-serif">
              <rect x="14"  y="24" width="174" height="58" fill="#1C1A16" stroke="#DDD9D0"/>
              <rect x="194" y="24" width="166" height="58" fill="#181816" stroke="#9A958B"/>
              <rect x="368" y="24" width="144" height="58" fill="#141618" stroke="#A42B2B" stroke-width="1.5"/>
              <rect x="518" y="24" width="148" height="58" fill="#111822" stroke="#C4D8F4"/>
              <rect x="188" y="18" width="6" height="70" fill="#000"/>
              <rect x="360" y="18" width="8" height="70" fill="#8A2222"/>
              <text x="101" y="44" fill="#F2ECE0" font-size="8.5" font-weight="700" text-anchor="middle">ZONE 1 · ROOM 4A</text>
              <text x="101" y="60" fill="#A8A39A" font-size="7.5" text-anchor="middle">x: 0–842 · Bed/Mirr/Desk</text>
              <text x="101" y="73" fill="#D44A4A" font-size="7.2" text-anchor="middle">Door 4A (Kowal)</text>

              <text x="277" y="44" fill="#EAE6DD" font-size="8.5" font-weight="700" text-anchor="middle">ZONE 2 · LANDING</text>
              <text x="277" y="60" fill="#A8A39A" font-size="7.5" text-anchor="middle">x: 842–1660 · Swinging Bulb</text>
              <text x="277" y="73" fill="#D44A4A" font-size="7.2" text-anchor="middle">Phone ||| · 4F→G Cut</text>

              <text x="440" y="44" fill="#F5E6E6" font-size="8.5" font-weight="700" text-anchor="middle">ZONE 3A · VESTIBULE</text>
              <text x="440" y="60" fill="#A8A39A" font-size="7.5" text-anchor="middle">x: 1660–2375 · Box 4A</text>
              <text x="440" y="73" fill="#E85A5A" font-size="7.2" text-anchor="middle">Red Bulb · Shadow Stealth</text>

              <text x="592" y="44" fill="#D6E6FA" font-size="8.5" font-weight="700" text-anchor="middle">ZONE 3B · SNOW CURB</text>
              <text x="592" y="60" fill="#9CB2CA" font-size="7.5" text-anchor="middle">x: 2375–3120 · Nadia Ch.6</text>
              <text x="592" y="73" fill="#D6E6FA" font-size="7.2" text-anchor="middle">Stray Dog → Berth 14</text>

              <text x="340" y="104" fill="#8A857C" font-size="7.8" text-anchor="middle">COMIC-GUTTER DIVIDERS AT x=842 (DOOR 4A) &amp; x=1660 (4-FLIGHT STAIRWELL MONTAGE)</text>
            </g>
          </svg>
        </div>"""

    if kind == "diagram_ios_safezone":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 5.1 · iPHONE LANDSCAPE (852×393) SAFE-ZONE &amp; ONE-THUMB REACHABILITY GRID</div>
          <svg viewBox="0 0 680 142" width="100%" height="136">
            <rect x="0" y="0" width="680" height="142" fill="#0B0B0A"/>
            <rect x="52" y="10" width="576" height="122" rx="16" fill="#040404" stroke="#6E6A62" stroke-width="2"/>
            <rect x="64" y="46" width="12" height="50" rx="6" fill="#222"/>
            <rect x="92" y="18" width="496" height="16" fill="#121210" stroke="#35332E"/>
            <text x="340" y="29" fill="#EAE4D9" font-size="7.5" font-family="Helvetica, Arial, sans-serif" text-anchor="middle">BALLAST · CH.01 · 10:45 PM &nbsp;&nbsp;|&nbsp;&nbsp; LEAD: ANSWER DOOR 4A &nbsp;&nbsp;|&nbsp;&nbsp; LEDGER · AUDIO · RESTART</text>
            <rect x="92" y="38" width="496" height="82" fill="#181816" stroke="#D8D4CB" stroke-width="1"/>
            <path d="M92,120 A68,68 0 0,1 160,52" fill="rgba(138,34,34,0.22)" stroke="#A42B2B" stroke-dasharray="3,2"/>
            <path d="M588,120 A68,68 0 0,0 520,52" fill="rgba(138,34,34,0.22)" stroke="#A42B2B" stroke-dasharray="3,2"/>
            <rect x="100" y="96" width="68" height="18" fill="#0A0A0A" stroke="#D8D4CB"/>
            <text x="134" y="108" fill="#FFF" font-size="7.5" font-family="Helvetica, Arial, sans-serif" text-anchor="middle">‹  ›  CREEP</text>
            <rect x="492" y="96" width="88" height="18" fill="#160A0A" stroke="#C83A3A"/>
            <text x="536" y="108" fill="#FFF" font-size="7.5" font-family="Helvetica, Arial, sans-serif" text-anchor="middle">EXAMINE · PROP</text>
            <text x="340" y="76" fill="#CFCBC2" font-size="9" font-family="Helvetica, Arial, sans-serif" text-anchor="middle">88%+ UNOBSTRUCTED 35MM HAND-INKED ART CANVAS</text>
            <rect x="280" y="125" width="120" height="3" rx="1.5" fill="#4A4842"/>
          </svg>
        </div>"""

    if kind == "diagram_motion_curves":
        return """
        <div class="diagram-box">
          <div class="diag-cap">FIG 8.1 · ARCHITECTURAL EASE-OUT (APPROVED) VS. CARTOON BOUNCE (FORBIDDEN)</div>
          <svg viewBox="0 0 680 116" width="100%" height="110">
            <rect x="0" y="0" width="680" height="116" fill="#0B0B0A"/>
            <g font-family="Helvetica, Arial, sans-serif">
              <rect x="24" y="18" width="292" height="78" fill="#141412" stroke="#D8D4CB"/>
              <path d="M36,88 C88,24 148,24 304,24" fill="none" stroke="#D44A4A" stroke-width="2.5"/>
              <text x="170" y="108" fill="#EAE6DD" font-size="8" text-anchor="middle" font-weight="700">APPROVED: cubic-bezier(0.22, 1, 0.36, 1) — ZERO OVERSHOOT</text>

              <rect x="364" y="18" width="292" height="78" fill="#141412" stroke="#4A4842"/>
              <line x1="376" y1="36" x2="644" y2="36" stroke="#35332E" stroke-dasharray="3,3"/>
              <path d="M376,88 C430,8 485,54 535,30 C570,40 605,35 644,36" fill="none" stroke="#7A766E" stroke-width="2" stroke-dasharray="4,3"/>
              <text x="510" y="108" fill="#8A857C" font-size="8" text-anchor="middle">FORBIDDEN: ELASTIC SPRING BOUNCE (BREAKS NOIR GRAVITY)</text>
            </g>
          </svg>
        </div>"""

    return ""


def load_pages() -> list[dict]:
    pages = []
    errors = []
    for num in range(1, 61):
        p = PAGES_DIR / f"P{num:02d}.json"
        if not p.exists():
            errors.append(f"Missing {p.name}")
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        for field in ("page_number", "part_roman", "part_title", "title", "kicker", "core_directive", "design_principles", "technical_spec", "anti_patterns", "executable_prompt"):
            if field not in data or not data[field]:
                errors.append(f"P{num:02d} missing field: {field}")
        # Validate banned clichés except on P54 where the guardrail list explicitly quotes forbidden strings
        if num != 54:
            blob = json.dumps(data).lower()
            for cliché in BANNED_CLICHES:
                if cliché in blob:
                    errors.append(f"P{num:02d} contains banned cliché: {cliché!r}")
        pages.append(data)

    if errors:
        print("VALIDATION ERRORS:", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        sys.exit(1)
    return pages


def compile_markdown(pages: list[dict]) -> str:
    lines = [
        "# BALLAST — LEVEL 1 VISUAL DIRECTION & ART-ENGINE MASTER PROMPT BIBLE",
        "",
        "> **Scope:** Strictly Level 1 (*Chapter 01: The Room & The Stairs*)  ",
        "> **Length:** 60 Structured Pages across 10 Architectural Parts  ",
        "> **Target Bar:** Apple Design Award / AAA iOS Store Interactive Graphic Novel  ",
        "> **Core Aesthetic:** True 35mm Silver-Halide Chiaroscuro + Single Physical Pigment (`#8A2222`) + Mark Ferrari 8-Bit CLUT Color Cycling",
        "",
        "---",
        "",
    ]
    current_part = None
    for pg in pages:
        if pg["part_roman"] != current_part:
            current_part = pg["part_roman"]
            lines.append(f"## PART {pg['part_roman']} — {pg['part_title']}")
            lines.append("")
        lines.append(f"### Page {pg['page_number']:02d} / 60 — {pg['title']}")
        lines.append(f"*{pg['kicker']}*")
        lines.append("")
        lines.append(f"**Core Directive:** {pg['core_directive']}")
        lines.append("")
        lines.append("#### Visual & Interaction Principles")
        for pr in pg["design_principles"]:
            lines.append(f"- **{pr['heading']}:** {pr['detail']}")
        lines.append("")
        lines.append("#### Technical Specification")
        lines.append("| Parameter | Specification |")
        lines.append("|---|---|")
        for m in pg["technical_spec"]["metrics"]:
            lines.append(f"| {m['key']} | `{m['value']}` |")
        lines.append("")
        lines.append(f"*Implementation Notes:* {pg['technical_spec']['implementation_notes']}")
        lines.append("")
        lines.append("#### Anti-Patterns (Reject on Sight)")
        for ap in pg["anti_patterns"]:
            lines.append(f"- {ap}")
        lines.append("")
        lines.append("#### Executable Production Prompt")
        lines.append("```text")
        lines.append(pg["executable_prompt"])
        lines.append("```")
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def compile_html(pages: list[dict]) -> str:
    esc = html.escape
    toc_rows = []
    seen_parts = set()
    for pg in pages:
        if pg["part_roman"] not in seen_parts:
            seen_parts.add(pg["part_roman"])
            start_p = pg["page_number"]
            end_p = start_p + 5
            toc_rows.append(
                f"<tr><td class='toc-roman'>PART {esc(pg['part_roman'])}</td>"
                f"<td class='toc-title'>{esc(pg['part_title'])}</td>"
                f"<td class='toc-pg'>PP. {start_p:02d}–{end_p:02d}</td></tr>"
            )

    page_blocks = []
    for pg in pages:
        principles_html = "".join(
            f"<div class='pr-card'><div class='pr-head'>{esc(pr['heading'])}</div>"
            f"<div class='pr-body'>{esc(pr['detail'])}</div></div>"
            for pr in pg["design_principles"]
        )
        metrics_html = "".join(
            f"<tr><th>{esc(m['key'])}</th><td>{esc(m['value'])}</td></tr>"
            for m in pg["technical_spec"]["metrics"]
        )
        anti_html = "".join(f"<li>{esc(ap)}</li>" for ap in pg["anti_patterns"])
        diag_html = svg_diagram(pg.get("diagram") or "")

        page_blocks.append(
            f"""
            <section class="sheet">
              <header class="sh-head">
                <div class="sh-part">BALLAST &middot; LEVEL 1 VISUAL DIRECTION BIBLE &middot; PART {esc(pg['part_roman'])}</div>
                <div class="sh-num">PAGE {pg['page_number']:02d} / 60</div>
              </header>

              <div class="sh-kicker">{esc(pg['kicker'])}</div>
              <h1 class="sh-title">{esc(pg['title'])}</h1>
              <div class="sh-directive">{esc(pg['core_directive'])}</div>

              {diag_html}

              <div class="sec-label">DESIGN &amp; ART-DIRECTION PRINCIPLES</div>
              <div class="pr-grid">{principles_html}</div>

              <div class="sec-label">ENGINEERING PARAMETERS &amp; IMPLEMENTATION</div>
              <table class="spec-tbl">{metrics_html}</table>
              <p class="impl-note"><strong>Implementation Note:</strong> {esc(pg['technical_spec']['implementation_notes'])}</p>

              <div class="sec-label">REJECT ON SIGHT (ANTI-PATTERNS)</div>
              <ul class="anti-list">{anti_html}</ul>

              <div class="prompt-box">
                <div class="prompt-tag">EXECUTABLE PRODUCTION PROMPT &middot; P{pg['page_number']:02d}</div>
                <div class="prompt-txt">{esc(pg['executable_prompt'])}</div>
              </div>

              <footer class="sh-foot">
                <span>CHAPTER 01: THE ROOM &amp; THE STAIRS</span>
                <span>TRUE SILVER-HALIDE NOIR &middot; 8-BIT CLUT ENGINE &middot; #8A2222</span>
                <span>{pg['page_number']:02d} / 60</span>
              </footer>
            </section>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>BALLAST — Level 1 Visual Direction &amp; Art-Engine Bible (60 Pages)</title>
  <style>
    @page {{
      size: Letter;
      margin: 0;
    }}
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #F4F1EA;
      color: #141311;
      font-family: Georgia, "Times New Roman", serif;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .cover {{
      width: 8.5in;
      height: 11in;
      padding: 0.72in 0.72in;
      background: #070706;
      color: #F2EFE8;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
      position: relative;
      overflow: hidden;
    }}
    .cov-rule-top {{ border-top: 3px solid #8A2222; padding-top: 14px; display: flex; justify-content: space-between; font-family: Helvetica, Arial, sans-serif; font-size: 9px; letter-spacing: 2.6px; color: #9A958B; text-transform: uppercase; }}
    .cov-title {{ font-family: Helvetica, Arial, sans-serif; font-size: 56px; font-weight: 700; letter-spacing: 18px; margin: 18px 0 8px 0; color: #FAF7F0; }}
    .cov-sub {{ font-family: Helvetica, Arial, sans-serif; font-size: 13px; letter-spacing: 3.4px; color: #C93E3E; text-transform: uppercase; margin-bottom: 18px; }}
    .cov-lead {{ font-size: 14.5px; line-height: 1.62; color: #D8D4CB; max-width: 6.4in; margin: 0 0 24px 0; }}
    .toc-tbl {{ width: 100%; border-collapse: collapse; margin-top: 8px; }}
    .toc-tbl td {{ padding: 7px 4px; border-bottom: 1px solid #242320; font-family: Helvetica, Arial, sans-serif; font-size: 9.5px; }}
    .toc-roman {{ color: #C93E3E; font-weight: 700; letter-spacing: 1.6px; width: 76px; }}
    .toc-title {{ color: #ECE8DF; letter-spacing: 0.5px; }}
    .toc-pg {{ color: #8A857C; text-align: right; letter-spacing: 1.4px; width: 78px; }}
    .cov-foot {{ border-top: 1px solid #2A2926; padding-top: 12px; display: flex; justify-content: space-between; font-family: Helvetica, Arial, sans-serif; font-size: 8.5px; letter-spacing: 2px; color: #7C7870; text-transform: uppercase; }}

    .sheet {{
      width: 8.5in;
      height: 11in;
      padding: 0.48in 0.58in 0.44in 0.58in;
      background: #F6F3EC;
      display: flex;
      flex-direction: column;
      page-break-after: always;
      position: relative;
      overflow: hidden;
    }}
    .sheet:last-child {{ page-break-after: auto; }}
    .sh-head {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1.5px solid #151412;
      padding-bottom: 6px;
      margin-bottom: 11px;
      font-family: Helvetica, Arial, sans-serif;
      font-size: 8px;
      letter-spacing: 2px;
      color: #5C5850;
      text-transform: uppercase;
    }}
    .sh-num {{ color: #8A2222; font-weight: 700; }}
    .sh-kicker {{
      font-family: Helvetica, Arial, sans-serif;
      font-size: 8.5px;
      font-weight: 700;
      letter-spacing: 2.2px;
      color: #8A2222;
      text-transform: uppercase;
      margin-bottom: 4px;
    }}
    .sh-title {{
      font-family: Helvetica, Arial, sans-serif;
      font-size: 19px;
      font-weight: 700;
      line-height: 1.2;
      color: #0B0B0A;
      margin: 0 0 10px 0;
      letter-spacing: 0.2px;
    }}
    .sh-directive {{
      background: #0B0B0A;
      color: #F4F0E8;
      border-left: 4px solid #A42B2B;
      padding: 10px 13px;
      font-size: 11px;
      line-height: 1.48;
      margin-bottom: 11px;
    }}
    .diagram-box {{
      margin-bottom: 10px;
      border: 1px solid #262522;
      background: #0B0B0A;
      padding: 6px 8px 4px 8px;
    }}
    .diag-cap {{
      font-family: Helvetica, Arial, sans-serif;
      font-size: 7.5px;
      letter-spacing: 1.8px;
      color: #C94242;
      margin-bottom: 4px;
      font-weight: 700;
    }}
    .sec-label {{
      font-family: Helvetica, Arial, sans-serif;
      font-size: 8px;
      font-weight: 700;
      letter-spacing: 2.1px;
      color: #4A4740;
      text-transform: uppercase;
      border-bottom: 1px solid #C8C3B8;
      padding-bottom: 3px;
      margin: 7px 0 7px 0;
    }}
    .pr-grid {{ display: flex; flex-direction: column; gap: 6px; margin-bottom: 6px; }}
    .pr-card {{
      background: #EFECE3;
      border-left: 2.5px solid #151412;
      padding: 6px 10px;
    }}
    .pr-head {{
      font-family: Helvetica, Arial, sans-serif;
      font-size: 9px;
      font-weight: 700;
      color: #0B0B0A;
      letter-spacing: 0.6px;
      margin-bottom: 2px;
    }}
    .pr-body {{ font-size: 9.8px; line-height: 1.42; color: #262420; }}
    .spec-tbl {{ width: 100%; border-collapse: collapse; margin-bottom: 6px; }}
    .spec-tbl th, .spec-tbl td {{
      text-align: left;
      padding: 4.5px 7px;
      border-bottom: 1px solid #D5D0C5;
      font-size: 8.8px;
      line-height: 1.32;
    }}
    .spec-tbl th {{
      width: 31%;
      font-family: Helvetica, Arial, sans-serif;
      font-weight: 700;
      color: #151412;
      background: #EAE6DC;
      letter-spacing: 0.4px;
    }}
    .spec-tbl td {{
      font-family: "Courier New", Courier, monospace;
      color: #201E1B;
      background: #FBF9F4;
    }}
    .impl-note {{ font-size: 9.3px; line-height: 1.4; color: #2A2824; margin: 2px 0 6px 0; }}
    .anti-list {{ margin: 0 0 8px 0; padding-left: 16px; }}
    .anti-list li {{ font-size: 9.2px; line-height: 1.38; color: #541818; margin-bottom: 3px; }}
    .prompt-box {{
      margin-top: auto;
      background: #121210;
      color: #ECE8DF;
      border: 1.5px solid #151412;
      border-top: 3px solid #8A2222;
      padding: 8px 11px;
      margin-bottom: 10px;
    }}
    .prompt-tag {{
      font-family: Helvetica, Arial, sans-serif;
      font-size: 7.5px;
      font-weight: 700;
      letter-spacing: 2px;
      color: #D44A4A;
      margin-bottom: 4px;
    }}
    .prompt-txt {{
      font-family: "Courier New", Courier, monospace;
      font-size: 8.4px;
      line-height: 1.42;
      color: #F2EFE8;
    }}
    .sh-foot {{
      border-top: 1px solid #C8C3B8;
      padding-top: 5px;
      display: flex;
      justify-content: space-between;
      font-family: Helvetica, Arial, sans-serif;
      font-size: 7.5px;
      letter-spacing: 1.6px;
      color: #6B6760;
      text-transform: uppercase;
    }}
  </style>
</head>
<body>
  <section class="cover">
    <div>
      <div class="cov-rule-top">
        <span>MASTER VISUAL DIRECTION &amp; ART-ENGINE PROMPT BIBLE</span>
        <span>LEVEL 01 ONLY &middot; 60 PAGES</span>
      </div>
      <div class="cov-title">BALLAST</div>
      <div class="cov-sub">CHAPTER 01: THE ROOM &amp; THE STAIRS &middot; AAA iOS DESIGN &amp; CLUT ENGINE SPEC</div>
      <p class="cov-lead">
        A 60-page studio art-direction and technical engineering specification built to elevate Level 1 into an Apple Design Award-caliber interactive graphic novel: genuine 35mm silver-halide chiaroscuro (never a flat grayscale filter), Mark Ferrari 8-bit CLUT Color Cycling for living 60fps environments at minimal token cost, foot-locked locomotion, archival zero-plastic iOS UI, one-way clicks, user interference, accessibility, and production-ready prompts.
      </p>
      <table class="toc-tbl">{''.join(toc_rows)}</table>
    </div>
    <div class="cov-foot">
      <span>MONOCHROME SILVER-HALIDE + OXBLOOD #8A2222</span>
      <span>RESUMABLE PYTHON PIPELINE BUILD</span>
      <span>60 TECHNICAL SHEETS</span>
    </div>
  </section>
  {''.join(page_blocks)}
</body>
</html>
"""


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [
            "google-chrome",
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ],
        stderr=subprocess.DEVNULL,
        check=True,
    )


def count_pdf_pages(pdf_path: Path) -> int:
    raw = pdf_path.read_bytes()
    return len(re.findall(rb"/Type\s*/Page\b", raw))


def main() -> int:
    pages = load_pages()
    MD_OUT.parent.mkdir(parents=True, exist_ok=True)

    md_text = compile_markdown(pages)
    MD_OUT.write_text(md_text, encoding="utf-8")

    html_text = compile_html(pages)
    HTML_OUT.write_text(html_text, encoding="utf-8")

    render_pdf(HTML_OUT, PDF_OUT)
    pdf_pages = count_pdf_pages(PDF_OUT)

    report = {
        "pages_validated": len(pages),
        "cliche_violations": 0,
        "markdown_file": str(MD_OUT.relative_to(REPO_ROOT)),
        "markdown_words": len(md_text.split()),
        "pdf_file": str(PDF_OUT.relative_to(REPO_ROOT)),
        "pdf_bytes": PDF_OUT.stat().st_size,
        "pdf_pages": pdf_pages,
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
