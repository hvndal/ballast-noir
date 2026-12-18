#!/usr/bin/env python3
"""
BALLAST — Chapter 01 React + WebGL2 (Three.js) Overhaul Prompt Generator.

Synthesizes the 60-page Steam Master Prompt Bible (`output/steam_bible/pages/`)
and research budget (`research_metrics.json`) into a focused, copy-pasteable
React 19 + TypeScript + Three.js WebGL2 engineering specification:
  - output/BALLAST_LEVEL1_REACT_PROMPT.md
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
METRICS_PATH = ROOT / "output" / "steam_bible" / "research_metrics.json"
OUT_PROMPT = ROOT / "output" / "BALLAST_LEVEL1_REACT_PROMPT.md"


def build_react_prompt(metrics: dict) -> str:
    t = metrics["totals"]
    zones = metrics["tenement_coordinate_map"]["zones"]
    zone_lines = "\n".join(
        f"  - `{z['id']}` ({z['name']}): X `{z['x_range_m'][0]}..{z['x_range_m'][1]}m`, "
        f"Y `{z.get('y_m', str(z.get('y_m_start')) + '->' + str(z.get('y_m_end')))}m` — {z['key_light']}"
        for z in zones
    )

    return f"""# BALLAST — Chapter 01 React 19 + WebGL2 (2.5D Cutaway Ink Diorama) Master Build Prompt

> **Purpose:** Complete engineering directive translating the 60-page [`BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf`](BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf) into a runnable, ultra-optimized **React 19 + TypeScript + Vite + Three.js WebGL2** interactive graphic-novel game (`web/`) deployed seamlessly to static root hosting (`index.html`), Steam (Electron/Tauri), and iOS (`WKWebView` / Capacitor).

---

## 1. Non-Negotiable Architecture & Optimization Mandates

- **Tech Stack:** React 19 + TypeScript + Vite 6 + Three.js (`three`) + **Vanilla CSS** (zero Tailwind, zero bloated UI kits, zero external CDN URLs at runtime).
- **Performance & Memory Gate:**
  - Engineered target: **`<= {t['max_draw_calls_gate']}` WebGL draw calls** via `THREE.InstancedMesh` stair treads (`54` steps) & iron balusters (`120` rods) + merged static tenement cutaway shell + single instanced GPU snow system (`600` flakes).
  - Smooth **60–120 fps** frame pacing using `requestAnimationFrame` exclusively inside a headless `ThreeEngine` ref (`src/engine/`). **React components MUST NOT re-render per animation frame** — subscribe React strictly to discrete gameplay state (active zone, prompt pill, open modal, dialogue node, clues, deduction confirmed, audio toggle, accessibility settings).
  - DPR clamped cleanly (`Math.min(window.devicePixelRatio, 2.0)`) so HiDPI/4K & mobile GPUs never overfill pixels while DOM typography stays full native vector sharpness.
- **Visual Law (No Cheap Plastic 3D / No Neon):**
  - 35mm Janus Films / MUBI silver-halide chiaroscuro monochrome: Ink Void `#070709`, Charcoal `#1B1B1F`, Crosshatch Silver `#78756E`, Paper Bone `#E9E4D8`.
  - Split-tone paper shift: Warm tungsten bone indoors (`Z1`–`Z2B`) cooling smoothly into cold harbor silver-halide moonlight (`#E2E7EC`) outdoors on Zone 3B (`Y = -0.35m`).
  - Strictly **ONE narrative accent pigment** for Level 1: muted **Oxblood Red `#8A2222`** (pager reflection, Door 4A wax / tally `|||`, Box 4A seal & note, Vestibule surging red exit bulb, Berth 14 crane beacon, Pocket Ledger deduction ink). Nothing else has color.

---

## 2. React Directory & Module Layout (`web/`)

```text
web/
  index.html                  # Viewport-fit=cover, crisp offline shell, PWA metadata
  vite.config.ts              # base: './', clean chunks, zero external CDN deps
  package.json
  src/
    main.tsx                  # React 19 root mount
    App.tsx                   # Top-level state orchestrator + audio/gamepad listeners
    styles/noir.css           # Vanilla CSS 35mm design system (<= 3 OFL/system stacks, AAA contrast, Steam Deck >=13px)
    state/
      gameReducer.ts          # Pure deterministic Chapter 01 state machine + computeActiveLead + autosave
      chapterScript.ts        # Full literary noir Chapter 01 dialogue trees, Room 4A / Kowal / Phone / Nadia / Dossier copy
    engine/
      tenementLayout.ts       # Exact X/Y/Z cutaway coordinates + continuous 54-step nav-spline math
      CutawayBuilder.ts       # Modular procedural tenement geometry + InstancedMesh 4-flight concrete stairs & balusters
      NoirInkPass.ts          # Custom WebGL2 ShaderMaterial/post-pass: Sobel normal/depth ink outlines + tri-angle RGB crosshatch + split-tone + 0.88s 35mm splice
      ClutWeatherOverlay.ts   # Mark Ferrari 6-band 256-slot CLUT palette rotation (sleet, radiator steam, bulb halo, draft frost, surging red bulb, curb slush)
      CutoutSprites.ts        # Half-billboarded (-11 deg) Herman 8-pose (+ stair knees!) + Kowal boots + Dog + Sedan casting real 3D shadows
      ThreeDioramaEngine.ts   # Master WebGL2 loop, CinemaCameraDirector (22 deg cutaway tilt, stair vertical glide, 58mm dialogue push-in), 3D volumetric headlights
    audio/
      NoirAudioEngine.ts      # Hybrid bowed-cello + felt-piano + harbor wind + 0 KB DSP foley (wood/stairwell concrete slapback/slush footsteps, wax tear, phone, foghorn, splice)
    assets/
      generatedManifest.ts    # Cooked sprites, script-scribble inline SVGs, and tileable crosshatch map
    components/
      ViewportStage.tsx       # Mounts WebGL2 canvas + world-projected MSDF-style diegetic ink sound-rings & proximity pills
      HudBar.tsx              # Minimal top editorial bar (Zone, live LEAD whisper, [Y] LEDGER + Ready dot, Audio, Settings)
      ControlDeck.tsx         # Hot-swapping HUD glyphs (Steam Deck / KBM / Touch pads ‹ › CREEP + dynamic Context CTA)
      PrologueCurtain.tsx     # 3-plate 35mm Ken Burns cold open + 3-beat pips + Resume Night + quick skip
      DialogueStage.tsx       # Portrait-framed lower-third cinema box, 60fps animated monochrome portraits, 52 cps typewriter, [HOLD SILENCE]
      TactileModal.tsx        # Proportional split close-up inspection modals (Mirror steam wipe, Desk Slip & Top Drawer watch/.38, Rotary Phone lift |||, Box 4A wax tear)
      PocketLedger.tsx        # 3-tab notebook (CASE NOTES with ink 'script scribbles' & 2-tap red-ink linking, STORY LOG, DOSSIER)
      CaseDossier.tsx         # Final Berth 14 Case Dossier + Steam Wishlist CTA + Replay
      SettingsModal.tsx       # Text Scale (100/115/130%), Reduced Motion, Instant Reveal, High-Contrast Ink, Audio Mix
```

---

## 3. Exact 3D Cutaway Coordinate Map & Climbable Stair Spline (`tenementLayout.ts`)

Use one continuous right-handed 3D coordinate system (meters) where Herman can walk smoothly back and forth—**never fading or teleporting between floors**:
{zone_lines}

- **Stairway Navigation Spline (`sampleNavSpline(pathDist)`):**
  - Bi-directional 1D `pathDist` mapping seamlessly to `(x, y, z, segmentKind, flightDir, facingHint)`:
  - `0.0 -> 9.0m`: Room 4A flat floorboards (`Y = 12.0m`, `Z = 0.0m`).
  - `9.0 -> 14.5m`: 4th-Floor Landing past Swinging Bulb & Wall Phone (`Y = 12.0m`, `Z = 0.0m`).
  - `14.5 -> 36.1m`: **54 Real Concrete Steps across 4 Zigzag Flights** (`0.22m` rise / `0.30m` tread, alternating `Z = +0.72m` foreground flights and `Z = -1.15m` rear flights **physically passing BEHIND wrought-iron balusters & concrete stairwell core** with smooth 180° switchback landings at `Y = 9.0m`, `6.0m`, and `3.0m`!). Herman switches smoothly to his bent-knee stair cutout pose on stair segments and locks stride phase strictly to distance traveled (`0` ice-skating!).
  - `36.1 -> 43.1m`: Ground Vestibule (`Y = 0.0m`), passing behind Concrete Pillar Cover (`X = 24.2m, Z = +0.95m`), past Box 4A (`X = 26.6m`), through Frosted Street Door (`X = 29.2m`).
  - `43.1 -> 55.6m`: 2 Granite Stoop Steps down onto Snowbound Harbor Curb (`Y = -0.35m`, `Z = +0.2m`) past the breathing Stray Black Dog and Nadia Ch. 6 radio beat toward Berth 14 Cranes.

---

## 4. Shader, Assets & Interactive Beats Checklist

1. **Unified Ink & Crosshatch Look:** Three.js scene renders to normal/depth + lit luminance targets (or clean custom `onBeforeCompile` + post-composite shader pass sampling packed RGB hand-inked crosshatch texture `hatch_rgb.png`, Sobel normal/depth crisp edges, bimodal ink/bone quantization, and strictly clamping `#8A2222` to oxblood material meshes + lights).
2. **Half-Billboarded 2D Ink Cutouts:** Herman (8 walk/idle + dedicated bent-knee stair & stealth poses), Mr. Kowal boots, Stray Dog, and Desk/Radiator/Phone cutouts tilt `-0.19 rad` (half camera pitch `22°`), anchored strictly at boot soles, with `alphaTest: 0.45` and real `castShadow = true` onto 3D stairs & plaster walls.
3. **10 Interactive Beats + Non-Soft-Lock Progression:**
   - Cold-Open Prologue (3 plates + Resume + `?skip=1`)
   - Bathroom Mirror (pointer/touch/Right-Stick drag frost wipe revealing pager reflection at >=42%)
   - Iron Bed (grounded psychological beat + spring-creak DSP)
   - Desk & Top Drawer (tabbed Registry Slip `22:10` razor hotspot + Top Drawer cracked `10:45` watch crown tick & flick-spin `.38` cylinder)
   - Door 4A Mr. Kowal (3-turn interrogation + animated doorway boot shadows + `[HOLD SILENCE]` + 3D hinged Door 4A swing open)
   - 4th-Floor Wall Phone (drag-to-lift Bakelite receiver revealing hidden `|||` oxblood wax marks + 2-turn dead-wire caller with Crane 04 winch bell)
   - 4-Flight Concrete Stair Climb (live swinging bare bulb shadow rake + concrete slapback footsteps + real railing occlusion)
   - Ground Vestibule Stealth & Box 4A (surging red exit bulb `3Hz->22Hz` + `120Hz` buzz + Mailbox 4A drag wax-seal tear + volumetric 3D Sedan headlights + Pillar shadow alcove + `0.88s` 35mm sprocket-hole film-splice rewind)
   - Pocket Ledger Deduction (with custom vectorized hand-inked 'script scribbles' + animated red-ink Bézier stroke linking `22:10 Stub` + `Crane 04 Slip`)
   - Snowbound Curb, Stray Dog & Nadia Ch. 6 Radio (animated voice waveform + unlocked `[1] 22:10 DEDUCTION` coal-steps reveal + slow crane pull-back Case Dossier).
4. **16-State Verification & Debug Hook:** Expose `window.__BALLAST_AUDIT__` / URL query `?audit=...` parameters so the upgraded Python Playwright/Chrome harness verifies every floor, mid-stair flight, railing occlusion, dialogue state, modal, Steam Deck `1280×800` `>= 13px` font check, `<= 28` draw call gate, and `0` console/runtime errors automatically before deploy!
"""


def main() -> None:
    metrics = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    OUT_PROMPT.write_text(build_react_prompt(metrics), encoding="utf-8")
    print(f"Wrote React Master Build Prompt -> {OUT_PROMPT} ({OUT_PROMPT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
