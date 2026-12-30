# BALLAST Prompt Chain — Step 03 of 20: Chapter 02 Sprites (`Yes or Nah?`) & 2.5D Cutaway (Crane 04, MV Orla & Basement Morgue)

- **Phase:** Phase 2 — Chapter 02: Berth 14, MV Orla & Basement Morgue
- **Chapter / Scope:** Chapter 02 — 11:05 PM – 12:00 AM
- **Physical Narrative Pigment:** `Deep Oxblood (#7A1C1C)`
- **Prerequisite:** Requires Step 02 (`02_dynamic_pigment_shader_and_chapter_loader.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 04 (`04_ch02_tactile_forensics_and_ammonia_deduction.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 03/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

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
Generate or procedurally synthesize Chapter 02's character/prop cutouts & ledger scribbles, and build the continuous 2.5D cutaway stage connecting Berth 14 Quay (Crane 04 coal steps vs. weigh gate), the moored reefer MV Orla's deck (Container 40-B), and a 26-step concrete stair descent into Dr. Emil Soren's municipal basement morgue.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `output/BALLAST_NOVEL.md`
- `web/src/engine/chapterContract.ts`
- `pipeline/cook_assets.py`

### 3. Exact Files to Create or Modify
- `assets/cooked/ch02/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)`
- `web/src/chapters/ch02_berth14/berth14Spline.ts (CREATE)`
- `web/src/chapters/ch02_berth14/buildBerth14Diorama.ts (CREATE)`
- `web/src/chapters/ch02_berth14/index.ts (CREATE)`

### 4. Exact Implementation Specification
1. SPRITE PROMPT (if `YES`, generate 2x2 sheet on `#FFFFFF` with `Archival 35mm noir graphic-novel ink illustration, bold dip-pen black India ink (#070709) and razor-sharp white negative space (#FFFFFF), sparse copperplate diagonal crosshatching, Eduardo Risso and Frank Miller Sin City chiaroscuro discipline, raw hand-inked imperfect line weight, isolated cleanly on solid flat pure white #FFFFFF background.` + `--no color, blue tint, cyan, neon, magenta, watercolor gradient, soft airbrush, 3D CGI render, plastic skin, anime eyes, blurry edges, drop shadow, gray background, paper border frame, text watermark, signature.`; if `NAH`, run `generate_fallback_sprites.py --chapter ch02` + save prompt to `assets/pending_ai_prompts/ch02_sprites.md`): (1) Dr. Emil Soren (64, stooped coroner in lab apron, tired eyes), (2) Soren shoulder-up monochrome portrait, (3) Seated frozen men silhouette inside corrugated container 40-B, (4) Harbor ambulance / gurney silhouette; plus 4 scribbles (`scribble_ch2_thermostat`, `scribble_ch2_helga_seal`, `scribble_ch2_maren_badge`, `scribble_ch2_ammonia`).
2. Build `berth14Spline.ts` (`0.0m -> 52.0m`): Zone A (`0..18m`, `Y=2.4m`) Berth 14 Quay Apron (spawning at secluded Crane 04 coal steps `d=3.5m` if `carry.berth14Route === 'coal_steps'`, else perimeter guard booth `d=0.8m`); Zone B (`18..31m`, `Y=4.2m`) climbable 12-step serrated aluminum gangway up onto *MV Orla* forward deck & open Container 40-B; Zone C (`31..52m`, `Y=2.4m -> -4.2m`) 26 instanced concrete basement steps descending into Dr. Soren's tiled autopsy morgue.
3. Keep total Chapter 02 draw calls `<= 28` using `THREE.InstancedMesh` for gangway/morgue stairs, dock bollards, and container ribs; pulse Crane 04's single `#7A1C1C` oxblood beacon overhead.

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
Booting `?skip=1&chapter=ch02` renders the complete 3-tier Berth 14 / MV Orla / Basement Morgue cutaway at 60fps; Herman climbs up the ship gangway and down the 26 morgue stairs with zero teleport fades.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 03/20 COMPLETE** and stop.
````
