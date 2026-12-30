# BALLAST Prompt Chain — Step 17 of 20: Chapter 06 Bridge-Wing Showdown with Henrik Dalgaard & The 5:35 AM Grey Dawn Endings

- **Phase:** Phase 6 — Chapter 06 (Finale): The Breakwater & MV Orla (Flare Orange)
- **Chapter / Scope:** Chapter 06 — Final Philosophical Choice & Epilogue
- **Physical Narrative Pigment:** `Distress Flare Orange (#D94E1F) -> Pure Grey Dawn (#D8DCE2)`
- **Prerequisite:** Requires Step 16 (`16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 18 (`18_full_campaign_generative_score_and_acoustics.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 17/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Deliver BALLAST's unforgettable 5:35 AM climax on the snow-swept bridge wing against Chairman Henrik Dalgaard and Maren Lind, culminating in Herman's irrevocable final choice and a completely still Janus Films grey-dawn wide shot + Full-Campaign Epilogue Dossier.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `output/BALLAST_NOVEL.md`
- `web/src/chapters/ch06_orla/index.ts`
- `web/src/components/CaseDossier.tsx`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch06_orla/ch06Script.ts (CREATE)`
- `web/src/components/EpilogueDossier.tsx (CREATE)`
- `web/src/App.tsx (MODIFY)`

### 4. Exact Implementation Specification
1. Author `ch06Script.ts` (`dalgaard_bridge_wing`, 6 turns): Zero comic-book villainy. Dalgaard speaks calmly like a cultivated statesman in horizontal snow—reminding Herman that six thousand port families eat off the Clearinghouse's solvency, offering him clean absolution and Maren's dry skiff seat if he lets the *MV Orla* slip under cleanly. Maren stands beside him holding the tape.
2. As the magnesium flare burns out (`#D94E1F -> 0.0` at `05:35 AM`, slowly lifting sky luminance to austere cold silver-grey dawn), present the **Irrevocable Final Choice**: `[1] KEY OPEN CH. 16 — Read every name aloud into every ship and Coast Guard receiver on the estuary, starting with your own ('Herman, Night Casualty Registrar — Tugboat Helga...')`; `[2] LOCK DALGAARD ON OPEN MIC — Use the deduced auditor bribe & Claire's tape cue to make Dalgaard incriminate himself live over Ch. 16 before throwing the ledger to Nadia's skiff` (unlocked if >=3 campaign deductions confirmed!); `[3] [HOLD SILENCE — Release the oiled ledger into black water and step onto Dalgaard's skiff, inheriting grave age at twenty-eight]`.
3. Hold a quiet 6-second wide 35mm camera pull-back over the grey estuary with solo bowed cello harmonic, then open `EpilogueDossier.tsx` summarizing all 6 chapters, deductions, injuries, splices, Katja's key tag, and Herman's dawn fate + credits.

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
All 3 distinct `05:35 AM` dawn endings play out cleanly, fade the magnesium flare into grey dawn, and render full-campaign choices accurately in `EpilogueDossier.tsx`.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 17/20 COMPLETE** and stop.
````
