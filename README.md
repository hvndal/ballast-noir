# BALLAST

A **2.5D Cutaway Ink-Diorama & Interactive Graphic-Novel Game** unfolding across one freezing February night in the port city of Calder (10:45 PM – 5:35 AM).

## Play Chapter 01 (Live on GitHub Pages)
**[Play BALLAST — Chapter 01: The Room & The Stairs](https://hvndal.github.io/ballast-noir/)**

- **Desktop / Steam Deck:** `A` / `D` / `Left Stick` (or click directly on any floor, stair flight, or curb) to walk and physically climb/descend all **54 concrete steps across 4 zigzag stair flights**, `Shift` / `LB` to creep, `E` / `A` to interact, `N` / `Y` to open the Pocket Ledger, `Esc` for Accessibility & Engine Telemetry Settings.
- **Mobile / Touch:** Hold `‹` / `›` or tap floors/stairs directly, hold `CREEP`, tap the oxblood Context Action pill, and drag directly inside tactile inspection panels (steam mirror wipe, Bakelite phone lift, Box 4A wax-seal tear, `.38` cylinder spin).

## Included Architecture & Deliverables
- `web/` — Production **React 19 + TypeScript + Vite + Three.js WebGL2** 2.5D Cutaway Diorama (`InstancedMesh` 54-step climbable stairwell, Sobel+Laplacian ink-outline + RGB tri-angle crosshatch + 6-band Mark Ferrari CLUT post-shader, procedural bowed cello & stairwell slapback DSP audio).
- `assets/cooked/` — Lean WebP sprite cutouts (incl. Herman stair poses, curb stray dog, unmarked sedan), packed 512px RGB crosshatch map, and 12 AI-generated Pocket Ledger *'script scribbles'*.
- [`output/BALLAST_LEVEL1_REACT_PROMPT.md`](output/BALLAST_LEVEL1_REACT_PROMPT.md) — React 19 + WebGL2 engineering build prompt.
- [`output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf`](output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf) — 61-page Steam-Trending Level 1 Visual Direction, Optimization & AI Asset Prompt Bible.
- [`output/BALLAST_NOVEL.pdf`](output/BALLAST_NOVEL.pdf) & [`output/BALLAST_MASTER_SCRIPT.pdf`](output/BALLAST_MASTER_SCRIPT.pdf) — Complete 5-chapter literary novella and 55-page comic script.
- `pipeline/` — Resumable Python asset cooker (`cook_assets.py`), research engines, prompt bible generators, and 16-state headless WebGL2 visual auditor (`audit_steam_level1.py`).

### Local Development
```bash
cd web
npm install
npm run dev          # HMR dev server
npm run build:pages  # Compile production React bundle to root index.html + bundle/
```
