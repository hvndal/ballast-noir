# BALLAST Prompt Chain — Step 06 of 20: Chapter 03 Sprites (`Yes or Nah?`) & Sodium-Amber Cutaway (Viaduct, Boxcars & Diner 19)

- **Phase:** Phase 3 — Chapter 03: The Viaduct & Diner 19 (Sodium Amber)
- **Chapter / Scope:** Chapter 03 — 12:05 AM – 1:25 AM
- **Physical Narrative Pigment:** `Sodium Amber (#C87D20)`
- **Prerequisite:** Requires Step 05 (`05_ch02_soren_dialogue_and_lockin_cliffhanger.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 07 (`07_ch03_boxcar_stealth_katja_memory_and_diner_table.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 06/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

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
Shift BALLAST's physical accent pigment to **Sodium Amber (`#C87D20`)**, generate/synthesize Nadia's in-person & rail-yard sprites, and construct Chapter 03's Melville-inspired cutaway diorama spanning the morgue alley chute, elevated iron viaduct stairs, freight boxcar yard, and rain-streaked Diner 19.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/engine/NoirInkPass.ts`
- `web/src/engine/chapterContract.ts`

### 3. Exact Files to Create or Modify
- `assets/cooked/ch03/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)`
- `web/src/chapters/ch03_viaduct/viaductSpline.ts (CREATE)`
- `web/src/chapters/ch03_viaduct/buildViaductDiorama.ts (CREATE)`
- `web/src/chapters/ch03_viaduct/index.ts (CREATE)`

### 4. Exact Implementation Specification
1. SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `Archival 35mm noir graphic-novel ink illustration, bold dip-pen black India ink (#070709) and razor-sharp white negative space (#FFFFFF), sparse copperplate diagonal crosshatching, Eduardo Risso and Frank Miller Sin City chiaroscuro discipline, raw hand-inked imperfect line weight, isolated cleanly on solid flat pure white #FFFFFF background.` + `--no color, blue tint, cyan, neon, magenta, watercolor gradient, soft airbrush, 3D CGI render, plastic skin, anime eyes, blurry edges, drop shadow, gray background, paper border frame, text watermark, signature.`; if `NAH`, `generate_fallback_sprites.py --chapter ch03` + save prompt to `assets/pending_ai_prompts/ch03_sprites.md`): (1) Nadia Kowalski full-body cutout (heavy knit sweater, winter coat, pencil behind ear), (2) Nadia tight noir portrait, (3) Seated booth silhouette pair behind rain-beaded diner glass, (4) Quay 4 flatbed security truck cutout; plus 4 scribbles (`scribble_ch3_brother_photo`, `scribble_ch3_helga_ledger`, `scribble_ch3_keycard`, `scribble_ch3_sodium_lamp`).
2. Configure `ch03ViaductModule` with `accentHex: '#C87D20'` (Sodium Amber highway/diner pools; all surrounding snow, gravel, boxcars, and ink remain strict silver-halide B&W).
3. Build continuous spline (`0..56m`): Morgue Alley Chute (`0..8m, Y=-1.5m -> 0m`), Iron Viaduct Stairs (`8..20m, Y=0m -> 5.4m -> 0m`, 32 instanced iron steps overlooking the rail tracks!), Idling Freight Boxcars (`20..41m, Y=0m` with 3 shadow alcoves between steel couplings), and All-Night Diner 19 (`41..56m`, warm amber window booth cutaway).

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
`?skip=1&chapter=ch03` renders pure monochrome ink + Sodium Amber `#C87D20` practical pools at `<= 28` draw calls, with climbable iron viaduct stairs and smooth camera tracking into Diner 19.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 06/20 COMPLETE** and stop.
````
