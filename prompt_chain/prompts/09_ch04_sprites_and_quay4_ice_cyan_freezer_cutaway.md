# BALLAST Prompt Chain — Step 09 of 20: Chapter 04 Sprites (`Yes or Nah?`) & Sub-Zero 3-Tier Freezer Cutaway (`#7CC6D6`)

- **Phase:** Phase 4 — Chapter 04: Quay 4 Cold Storage (-18°C, Ice Cyan)
- **Chapter / Scope:** Chapter 04 — 1:30 AM – 2:50 AM
- **Physical Narrative Pigment:** `Fluorescent Ice Cyan (#7CC6D6)`
- **Prerequisite:** Requires Step 08 (`08_ch03_nadia_confrontation_and_sodium_shatter_escape.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 10 (`10_ch04_helga_hull_katja_tag_and_manifest_modals.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 09/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Pre-Flight Check — Build Now / Drop Sprites Later (`DEFERRED_ART` | `YES` | `NAH`)
**IMPORTANT:** You do **NOT** need finished sprites to build, compile, or test the game! Sprites may be generating asynchronously in the background (pushed every 6 hours into `assets/cooked/` and `assets/art_pack/`).

Before writing or editing any files, declare your mode in **one line** at the top of your response:
> **`SPRITE_CAPABILITY: DEFERRED_ART`** *(Recommended while Nano Banana 3 sprites generate in background — build full gameplay/cutaways/UI immediately using lightweight non-clobbering ink-silhouette placeholders + `spriteResolver.ts` so real sprites hot-swap automatically on `git pull` with zero code edits!)*  
> **— OR —**  
> **`SPRITE_CAPABILITY: YES`** *(I have a native image-generation tool and want to render missing sheets right now)*  
> **— OR —**  
> **`SPRITE_CAPABILITY: NAH`** *(I am a text/code-only LLM without image tools — synthesize procedural noir ink cutouts for any missing files)*

Follow the exact closed-ended branch matching your answer:
- **NEVER overwrite existing real `.webp` sprites!** Always check whether each target file already exists under `assets/cooked/` (e.g., `assets/cooked/ch02/soren_cutout.webp`, `assets/cooked/sprites/*`, `assets/cooked/scribbles/*`, `assets/cooked/portraits/*`, `assets/cooked/modals/*`, `assets/cooked/scenes/*`). Use the real file whenever present!
- **If `DEFERRED_ART` or `NAH`:** Do **NOT** wait, stall, or break imports on missing sprites! Run `python3 pipeline/generate_fallback_sprites.py --no-overwrite` (which ONLY creates crisp black-and-white procedural India-ink silhouette placeholders for paths that do not exist yet, OR let `web/src/engine/spriteResolver.ts` render an instant canvas silhouette fallback at runtime) AND reference the exact canonical `assets/cooked/...` paths from `assets/art_pack/prompts_001_105.json` so when Nano Banana 3 sprites arrive later via `git pull`, they drop straight into the game with **ZERO code edits**.
- **If `YES`:** Skip any sprite already marked `completed` in `assets/art_pack/manifest.json`, run the verbatim pure-white `#FFFFFF` contact-sheet prompt(s) for missing items, and cook them via `python3 pipeline/cook_assets.py`.

### 1. Closed-Ended Objective
Shift physical accent pigment to **Fluorescent Ice Cyan (`#7CC6D6`)**, generate/synthesize foreman Radek Novak & sub-zero vault assets, and build the 3-tier `-18°C` industrial fish-and-freight cold-storage cutaway with 42 climbable grated steel catwalk steps and hanging frosted PVC strip curtains.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/engine/NoirInkPass.ts`
- `web/src/engine/chapterContract.ts`

### 3. Exact Files to Create or Modify
- `assets/cooked/ch04/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)`
- `web/src/chapters/ch04_quay4/quay4Spline.ts (CREATE)`
- `web/src/chapters/ch04_quay4/buildQuay4Diorama.ts (CREATE)`
- `web/src/chapters/ch04_quay4/index.ts (CREATE)`

### 4. Exact Implementation Specification
1. SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `Archival 35mm noir graphic-novel ink illustration, bold dip-pen black India ink (#070709) and razor-sharp white negative space (#FFFFFF), sparse copperplate diagonal crosshatching, Eduardo Risso and Frank Miller Sin City chiaroscuro discipline, raw hand-inked imperfect line weight, isolated cleanly on solid flat pure white #FFFFFF background.` + `--no color, blue tint, cyan, neon, magenta, watercolor gradient, soft airbrush, 3D CGI render, plastic skin, anime eyes, blurry edges, drop shadow, gray background, paper border frame, text watermark, signature.`; if `NAH`, `generate_fallback_sprites.py --chapter ch04` + save prompt to `assets/pending_ai_prompts/ch04_sprites.md`): (1) Foreman Radek Novak full-body cutout (quilted canvas freezer vest, heavy key ring on belt), (2) Novak frost-chapped tight noir portrait, (3) Salvaged riveted steel hull plate crate, (4) Hanging industrial freezer hooks & bait cooler; plus 4 scribbles (`scribble_ch4_katja_tag14`, `scribble_ch4_hull_weld`, `scribble_ch4_carbon_manifest`, `scribble_ch4_purge_valve`).
2. Configure `ch04Quay4Module` with `accentHex: '#7CC6D6'` (strictly on overhead frost-rimed vapor-tight freezer tubes and emergency purge gauge; never sci-fi glow!). Double Herman's cold breath-puff frequency in `-18°C` air.
3. Build 3-level vertical cutaway (`Y=0.0m` Brine Floor -> `Y=3.6m` Mezzanine Catwalk -> `Y=7.2m` Foreman Office Overlook) connected by 42 instanced steel catwalk stairs where Herman walks visibly behind iron handrails and parts translucent frosted PVC strip curtains.

### 5. Non-Negotiable Noir Aesthetic & Performance Guardrails
- **35mm Janus Films / Sin City Discipline:** Pure bimodal silver-halide black-and-white ink (`#070709` void, `#ECE6D8` bone paper, screen-anchored RGB crosshatching) + strictly **ONE** muted physical accent pigment for the active chapter (`<= 1.8%` of pixels).
- **Banned AI Clichés:** Never write phrases like `'neon-drenched'`, `'concrete jungle'`, `'demons of his past'`, `'the city never sleeps'`, `'a web of lies'`, `'shadows danced'`, `'cold steel'`, or overt philosophical name-dropping. Keep prose under 30 words per beat with concrete sensory details.
- **Engine Gates:** `<= 28` WebGL draw calls (`THREE.InstancedMesh` for all stairs/railings), `0` per-frame allocations inside `requestAnimationFrame`, `>= 13px` minimum font height at Steam Deck `1280x800`, and `0` external `http(s)://` runtime URLs.

### 6. Mandatory Verification Command
Run this exact command and fix any TypeScript, Vite, or Python errors before finishing:
```bash
npm --prefix web run build
```

### 7. Done Gate (Stop Criteria)
`?skip=1&chapter=ch04` renders the 3-tier cold-storage vault in crisp B&W ink + subtle `#7CC6D6` frost tubes at `<= 28` draw calls, with smooth 3-floor catwalk stair traversal.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 09/20 COMPLETE** and stop.
````
