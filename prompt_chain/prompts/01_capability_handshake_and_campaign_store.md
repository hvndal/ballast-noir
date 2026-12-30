# BALLAST Prompt Chain — Step 01 of 20: LLM Sprite Capability Handshake (`Yes or Nah?`) & Multi-Chapter Campaign Store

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

### Pre-Flight Check — Can You Generate Sprites or Nah?
Before writing or editing any files, check your available tools and answer this exact question in **one line** at the top of your response:
> **`SPRITE_CAPABILITY: YES`** *(I have a native image-generation tool and can render PNG/JPG sprite sheets directly)*  
> **— OR —**  
> **`SPRITE_CAPABILITY: NAH`** *(I am a text/code-only LLM without direct raster image generation)*

Follow the exact closed-ended branch matching your answer:
- **If `YES`:** Run the verbatim pure-white `#FFFFFF` contact-sheet prompt(s) in this task, save the raw sheet(s), and run `python3 pipeline/cook_assets.py` to slice zero-fringe WebP cutouts into `assets/cooked/`.
- **If `NAH`:** Do **NOT** stop, apologize, or reference missing files! Run `python3 pipeline/generate_fallback_sprites.py` to deterministically synthesize crisp high-contrast black-and-white India-ink procedural cutouts & SVG/WebP ledger scribbles into the exact target paths under `assets/cooked/`, **AND** save the verbatim raw image prompts into `assets/pending_ai_prompts/` so human/AI art can hot-swap later with zero code edits.

### 1. Closed-Ended Objective
Establish the external LLM's sprite-generation capability (`YES` vs `NAH`), build the deterministic Python Pillow fallback cutout/scribble synthesizer (`pipeline/generate_fallback_sprites.py`) so text-only LLMs never stall on missing sprites, and refactor `web/src/state/` to support a 6-Chapter full-night campaign (`10:45 PM -> 05:35 AM`) while keeping Chapter 01 100% playable and backward-compatible.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/state/gameReducer.ts`
- `web/src/App.tsx`
- `pipeline/cook_assets.py`

### 3. Exact Files to Create or Modify
- `pipeline/generate_fallback_sprites.py (CREATE)`
- `assets/pending_ai_prompts/README.md (CREATE)`
- `web/src/state/campaignTypes.ts (CREATE)`
- `web/src/state/gameReducer.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Answer the Pre-Flight Check (`SPRITE_CAPABILITY: YES` or `NAH`) and record the mode in `assets/pending_ai_prompts/README.md`.
2. Create `pipeline/generate_fallback_sprites.py` using Python `PIL` (`Image`, `ImageDraw`) that accepts `--chapter ch02|ch03|ch04|ch05|ch06|all` and synthesizes crisp, zero-fringe `#070709` + `#ECE6D8` transparent `.webp` character silhouette cutouts (with stark white coat-lapel/collar rim highlights) and `180x180` dip-pen `.webp` notebook scribbles whenever real AI sheets are not yet present.
3. Create `web/src/state/campaignTypes.ts` defining `ChapterId = 'ch01' | 'ch02' | 'ch03' | 'ch04' | 'ch05' | 'ch06'`, chapter metadata (title, time window `10:45 PM`..`05:35 AM`, single accent hex), and `CampaignCarryOverState` (`berth14Route`, `kowalStance`, `injuries: string[]`, `allClues: ClueItem[]`, `confirmedDeductions: string[]`, `totalSplices: number`, `moralLedgerScore: number`).
4. Extend `GameState` in `web/src/state/gameReducer.ts` with `currentChapter: ChapterId` (default `'ch01'`, overridable via URL `?chapter=ch02`), `unlockedChapters: ChapterId[]`, and `ADVANCE_TO_CHAPTER` action that carries over persistent flags cleanly in `localStorage` (`ballast_campaign_v3`).

### 5. Non-Negotiable Noir Aesthetic & Performance Guardrails
- **35mm Janus Films / Sin City Discipline:** Pure bimodal silver-halide black-and-white ink (`#070709` void, `#ECE6D8` bone paper, screen-anchored RGB crosshatching) + strictly **ONE** muted physical accent pigment for the active chapter (`<= 1.8%` of pixels).
- **Banned AI Clichés:** Never write phrases like `'neon-drenched'`, `'concrete jungle'`, `'demons of his past'`, `'the city never sleeps'`, `'a web of lies'`, `'shadows danced'`, `'cold steel'`, or overt philosophical name-dropping. Keep prose under 30 words per beat with concrete sensory details.
- **Engine Gates:** `<= 28` WebGL draw calls (`THREE.InstancedMesh` for all stairs/railings), `0` per-frame allocations inside `requestAnimationFrame`, `>= 13px` minimum font height at Steam Deck `1280x800`, and `0` external `http(s)://` runtime URLs.

### 6. Mandatory Verification Command
Run this exact command and fix any TypeScript, Vite, or Python errors before finishing:
```bash
python3 pipeline/generate_fallback_sprites.py --chapter ch02 && npm --prefix web run build
```

### 7. Done Gate (Stop Criteria)
`generate_fallback_sprites.py` exits 0 and emits valid WebP cutouts; `npm --prefix web run build` succeeds with 0 TypeScript errors; loading `?skip=1` still boots Chapter 01 Room 4A identically.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 01/20 COMPLETE** and stop.
````
