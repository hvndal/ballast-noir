# BALLAST Prompt Chain — Step 12 of 20: Chapter 05 Sprites (`Yes or Nah?`) & Mid-Century Suite 1104 Cutaway (`#B58D3D`)

- **Phase:** Phase 5 — Chapter 05: The Harborview Grand (Tungsten Brass)
- **Chapter / Scope:** Chapter 05 — 2:55 AM – 4:10 AM
- **Physical Narrative Pigment:** `Tungsten Brass (#B58D3D)`
- **Prerequisite:** Requires Step 11 (`11_ch04_novak_showdown_and_ammonia_purge_escape.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 13 (`13_ch05_tactile_magnetic_tape_scrub_and_immunity_file.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 12/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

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
Shift physical accent pigment to **Tungsten Brass (`#B58D3D`)**, generate/synthesize Claire Vance & Maren Lind assets, and construct the eerily hushed 11th-floor Harborview Grand Hotel cutaway (service elevator shaft, symmetrical corridor + stair landing, and split-level Suite 1104 above the blizzard).

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/engine/NoirInkPass.ts`
- `web/src/engine/chapterContract.ts`

### 3. Exact Files to Create or Modify
- `assets/cooked/ch05/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)`
- `web/src/chapters/ch05_harborview/harborviewSpline.ts (CREATE)`
- `web/src/chapters/ch05_harborview/buildHarborviewDiorama.ts (CREATE)`
- `web/src/chapters/ch05_harborview/index.ts (CREATE)`

### 4. Exact Implementation Specification
1. SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `Archival 35mm noir graphic-novel ink illustration, bold dip-pen black India ink (#070709) and razor-sharp white negative space (#FFFFFF), sparse copperplate diagonal crosshatching, Eduardo Risso and Frank Miller Sin City chiaroscuro discipline, raw hand-inked imperfect line weight, isolated cleanly on solid flat pure white #FFFFFF background.` + `--no color, blue tint, cyan, neon, magenta, watercolor gradient, soft airbrush, 3D CGI render, plastic skin, anime eyes, blurry edges, drop shadow, gray background, paper border frame, text watermark, signature.`; if `NAH`, `generate_fallback_sprites.py --chapter ch05` + save prompt to `assets/pending_ai_prompts/ch05_sprites.md`): (1) Claire Vance cutout (41, tailored turtleneck, composed actuarial posture holding cut glass), (2) Claire Vance noir portrait, (3) Maren Lind cutout + portrait (36, snow-dusted black wool coat, calm piercing gaze), (4) Compact brass reel-to-reel / magnetic tape deck prop; plus 4 scribbles (`scribble_ch5_tape_reel`, `scribble_ch5_suite_key`, `scribble_ch5_auditor_wire`, `scribble_ch5_cracked_pane`).
2. Configure `ch05HarborviewModule` with `accentHex: '#B58D3D'` (strictly on brass sconce globes, elevator floor-dial pointer, and magnetic tape reels).
3. Build architectural cutaway (`0..46m`): Service Lift & 11F Service Stairs (`0..14m`, 18 carpeted service steps), Symmetrical Hushed 11F Corridor (`14..28m`, Herman's wet slush footprints contrasting starkly on plush carpet!), and Split-Level Suite 1104 (`28..46m`, sunken lounge + wide plate-glass window framing horizontal harbor snow 11 stories up).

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
`?skip=1&chapter=ch05` renders the mid-century hotel cutaway with crisp Sobel ink molding, `#B58D3D` brass accents, wet carpet bootprints, and `<= 28` draw calls.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 12/20 COMPLETE** and stop.
````
