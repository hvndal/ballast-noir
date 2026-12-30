# BALLAST Prompt Chain — Step 15 of 20: Chapter 06 Sprites (`Yes or Nah?`) & `15°` Listing MV Orla Ship Cutaway (`#D94E1F`)

- **Phase:** Phase 6 — Chapter 06 (Finale): The Breakwater & MV Orla (Flare Orange)
- **Chapter / Scope:** Chapter 06 — 4:15 AM – 5:35 AM (Finale)
- **Physical Narrative Pigment:** `Distress Flare Orange (#D94E1F)`
- **Prerequisite:** Requires Step 14 (`14_ch05_claire_maren_duel_blackout_and_orla_tow_twist.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 16 (`16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 15/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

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
Shift physical accent pigment to **Distress Flare Orange (`#D94E1F`)**, generate/synthesize Chairman Henrik Dalgaard & finale ship assets, and construct the monumental `15°` hull-tilted 3-deck cutaway of the sinking *MV Orla* in horizontal blizzard snow.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/engine/ThreeDioramaEngine.ts`
- `web/src/engine/chapterContract.ts`

### 3. Exact Files to Create or Modify
- `assets/cooked/ch06/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)`
- `web/src/chapters/ch06_orla/orlaSpline.ts (CREATE)`
- `web/src/chapters/ch06_orla/buildOrlaDiorama.ts (CREATE)`
- `web/src/chapters/ch06_orla/index.ts (CREATE)`

### 4. Exact Implementation Specification
1. SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `Archival 35mm noir graphic-novel ink illustration, bold dip-pen black India ink (#070709) and razor-sharp white negative space (#FFFFFF), sparse copperplate diagonal crosshatching, Eduardo Risso and Frank Miller Sin City chiaroscuro discipline, raw hand-inked imperfect line weight, isolated cleanly on solid flat pure white #FFFFFF background.` + `--no color, blue tint, cyan, neon, magenta, watercolor gradient, soft airbrush, 3D CGI render, plastic skin, anime eyes, blurry edges, drop shadow, gray background, paper border frame, text watermark, signature.`; if `NAH`, `generate_fallback_sprites.py --chapter ch06` + save prompt to `assets/pending_ai_prompts/ch06_sprites.md`): (1) Chairman Henrik Dalgaard full-body cutout (62, silver-cropped hair, heavy dark cashmere coat, calm cabinet-minister posture in snow), (2) Dalgaard tight noir portrait, (3) Pilot boarding skiff bow against steel hull rungs, (4) Bridge VHF Channel 16 marine radio transceiver & burning magnesium flare; plus 2 final scribbles (`scribble_ch6_flare`, `scribble_ch6_ch16_mic`).
2. Configure `ch06OrlaModule` with `accentHex: '#D94E1F'` (burning magnesium distress flare on the listing foredeck throwing fierce moving steel-railing shadows across pure black-and-white snow) and `hullTiltRad: 0.24` (`~14–15°` listing roll with slow `0.18 Hz` sea-swell roll modulation, automatically calmed under `prefers-reduced-motion`).
3. Build 3-deck vertical ship cutaway (`0..54m`): Boarding Rungs & Main Reefer Deck (`Y=3.0m`), steep 18-step steel companionway DOWN into the Flooding Engine-Shaft Bulkhead (`Y=-1.8m`), and 28 exterior steel bridge-ladder steps UP to the open **Bridge Wing** (`Y=8.6m`).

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
`?skip=1&chapter=ch06` renders the `15°` tilted 3-deck sinking ship cutaway with fierce `#D94E1F` magnesium flare shadows, horizontal snow, climbable lower/upper ship stairs, and `<= 28` draw calls.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 15/20 COMPLETE** and stop.
````
