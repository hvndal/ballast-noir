# BALLAST Prompt Chain — Step 05 of 20: Chapter 02 Dialogue (Turnstile Guard, Dr. Soren Grave-Age Duel & Morgue Lock-In)

- **Phase:** Phase 2 — Chapter 02: Berth 14, MV Orla & Basement Morgue
- **Chapter / Scope:** Chapter 02 — Narrative Script & Chapter Handoff
- **Physical Narrative Pigment:** `Deep Oxblood (#7A1C1C)`
- **Prerequisite:** Requires Step 04 (`04_ch02_tactile_forensics_and_ammonia_deduction.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 06 (`06_ch03_sprites_and_sodium_amber_viaduct_diner.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 05/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Author Chapter 02's complete zero-cliché dialogue trees and wire the end-of-chapter lock-in cliffhanger that hands Herman seamlessly into Chapter 03 (`The Viaduct & Diner 19`).

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `output/BALLAST_NOVEL.md`
- `web/src/state/chapterScript.ts`
- `web/src/components/DialogueStage.tsx`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch02_berth14/ch02Script.ts (CREATE)`
- `web/src/components/DialogueStage.tsx (MODIFY — add Dr. Soren & Guard monochrome live portraits)`
- `web/src/App.tsx (MODIFY — wire ch02 hotspots, dialogue & Chapter 02 Dossier transition)`

### 4. Exact Implementation Specification
1. Scene 1 (`gate_guard`, skipped if Herman entered via `coal_steps`!): Quiet Kafkaesque bureaucracy beat where Herman simply refuses to leave the sleet-streaked glass until buzzed through.
2. Scene 2 (`soren_morgue`, 4 turns): Clinical, chilling exchange with 64-year-old Dr. Emil Soren under buzzing basement tubes. Keep narration/lines sparse and concrete (boiler metaphors, yellowed cuffs, zero melodrama). Include `[HOLD SILENCE]` options and an exclusive `[ONSHORE AMMONIA DEDUCTION]` branch forcing Soren to admit Chairman Dalgaard pre-bought the death certificates.
3. Scene 3 (`morgue_lockin` cliffhanger): Soren backs out to 'fetch ledger carbon', slams and bolts the steel morgue door (`clang!` sound ring + camera micro-recoil) as heavy Port Security boots clatter down the alley steps; Nadia breaks in on Ch. 6 radio: *'Herman, Maren Lind's badge just swiped an active gate at Quay 4. Get out through the coal chute—meet me at Diner 19.'*
4. Present Chapter 02 Dossier summary card with `[CONTINUE TO CHAPTER 03 — THE VIADUCT & DINER 19]`.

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
Chapter 02 plays start-to-finish across both `coal_steps` and `lighted_quay` openings with 0 soft-locks and advances cleanly into `ch03`.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 05/20 COMPLETE** and stop.
````
