# BALLAST Prompt Chain — Step 01 of 20: Sprite-Later Architecture (`DEFERRED_ART` / `Yes` / `Nah`) & Multi-Chapter Campaign Store

- **Phase:** Phase 1 — Multi-Chapter Core & Sprite Capability Pipeline
- **Chapter / Scope:** Core Engine + Chapter 01 Preservation
- **Physical Narrative Pigment:** `Oxblood Red (#8A2222)`
- **Prerequisite:** None — this is Step 01 (start from current `main` branch commit).
- **Next Handoff:** Proceed to Step 02 (`02_dynamic_pigment_shader_and_chapter_loader.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 01/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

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
Make BALLAST 100% buildable and playable RIGHT NOW without waiting for remaining sprites: add a runtime sprite/texture fallback resolver (`web/src/engine/spriteResolver.ts`) plus a non-clobbering Python Pillow placeholder generator (`pipeline/generate_fallback_sprites.py --no-overwrite`) mapped to the exact canonical `assets/cooked/` paths in `assets/art_pack/prompts_001_105.json`, and refactor `web/src/state/` to support the full 6-Chapter night (`10:45 PM -> 05:35 AM`) while keeping Chapter 01 100% playable and backward-compatible.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `assets/art_pack/manifest.json`
- `assets/art_pack/prompts_001_105.json`
- `web/src/state/gameReducer.ts`
- `web/src/App.tsx`

### 3. Exact Files to Create or Modify
- `pipeline/generate_fallback_sprites.py (CREATE)`
- `web/src/engine/spriteResolver.ts (CREATE)`
- `assets/pending_ai_prompts/README.md (CREATE)`
- `web/src/state/campaignTypes.ts (CREATE)`
- `web/src/state/gameReducer.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Declare your Pre-Flight Mode (`SPRITE_CAPABILITY: DEFERRED_ART`, `YES`, or `NAH`) and record it in `assets/pending_ai_prompts/README.md`.
2. Create `web/src/engine/spriteResolver.ts` exporting `loadSpriteTextureWithFallback(url: string, label: string, accentHex?: string): THREE.Texture` and `useSafeImageSrc(url: string, label: string)` so ANY sprite, portrait, scribble, or modal plate referenced by Chapters 02–06 loads the real Nano Banana 3 `.webp` immediately if present in `assets/cooked/`, OR gracefully synthesizes a crisp, stylized in-memory black-and-white India-ink silhouette/card placeholder on an offscreen `<canvas>` if that `.webp` hasn't been generated yet (zero console errors, zero broken `<img>` icons, zero white boxes, automatic live upgrade on `git pull`!).
3. Create `pipeline/generate_fallback_sprites.py` using Python `PIL` (`Image`, `ImageDraw`) that accepts `--chapter ch02|ch03|ch04|ch05|ch06|all` and `--no-overwrite` (default ON!) so it NEVER overwrites real Nano Banana 3 `.webp` files already in `assets/cooked/`, only generating lightweight procedural `#070709` + `#ECE6D8` transparent silhouettes for still-missing canonical paths listed in `assets/art_pack/prompts_001_105.json`.
4. Create `web/src/state/campaignTypes.ts` defining `ChapterId = 'ch01' | 'ch02' | 'ch03' | 'ch04' | 'ch05' | 'ch06'`, chapter metadata (title, time window `10:45 PM`..`05:35 AM`, single accent hex), and `CampaignCarryOverState` (`berth14Route`, `kowalStance`, `injuries: string[]`, `allClues: ClueItem[]`, `confirmedDeductions: string[]`, `totalSplices: number`, `moralLedgerScore: number`).
5. Extend `GameState` in `web/src/state/gameReducer.ts` with `currentChapter: ChapterId` (default `'ch01'`, overridable via URL `?chapter=ch02`), `unlockedChapters: ChapterId[]`, and `ADVANCE_TO_CHAPTER` action that carries over persistent flags cleanly in `localStorage` (`ballast_campaign_v3`).

### 5. Non-Negotiable Noir Aesthetic & Performance Guardrails
- **35mm Janus Films / Sin City Discipline:** Pure bimodal silver-halide black-and-white ink (`#070709` void, `#ECE6D8` bone paper, screen-anchored RGB crosshatching) + strictly **ONE** muted physical accent pigment for the active chapter (`<= 1.8%` of pixels).
- **Banned AI Clichés:** Never write phrases like `'neon-drenched'`, `'concrete jungle'`, `'demons of his past'`, `'the city never sleeps'`, `'a web of lies'`, `'shadows danced'`, `'cold steel'`, or overt philosophical name-dropping. Keep prose under 30 words per beat with concrete sensory details.
- **Engine Gates:** `<= 28` WebGL draw calls (`THREE.InstancedMesh` for all stairs/railings), `0` per-frame allocations inside `requestAnimationFrame`, `>= 13px` minimum font height at Steam Deck `1280x800`, and `0` external `http(s)://` runtime URLs.

### 6. Mandatory Verification Command
Run this exact command and fix any TypeScript, Vite, or Python errors before finishing:
```bash
python3 pipeline/generate_fallback_sprites.py --chapter ch02 --no-overwrite && npm --prefix web run build
```

### 7. Done Gate (Stop Criteria)
`generate_fallback_sprites.py --no-overwrite` exits 0 without touching existing Nano Banana 3 `.webp` files; `spriteResolver.ts` prevents broken images/textures for any not-yet-generated asset; `npm --prefix web run build` succeeds with 0 TypeScript errors; loading `?skip=1` still boots Chapter 01 Room 4A identically.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 01/20 COMPLETE** and stop.
````
