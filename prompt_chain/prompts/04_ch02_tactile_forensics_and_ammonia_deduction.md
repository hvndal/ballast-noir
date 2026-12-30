# BALLAST Prompt Chain — Step 04 of 20: Chapter 02 Tactile Forensics (Spider-Cracked Thermostat, Helga Seal & Ammonia Deduction)

- **Phase:** Phase 2 — Chapter 02: Berth 14, MV Orla & Basement Morgue
- **Chapter / Scope:** Chapter 02 — Tactile Modals & Ledger Link
- **Physical Narrative Pigment:** `Deep Oxblood (#7A1C1C)`
- **Prerequisite:** Requires Step 03 (`03_ch02_sprites_and_berth14_morgue_cutaway.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 05 (`05_ch02_soren_dialogue_and_lockin_cliffhanger.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 04/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Implement Chapter 02's three tactile graphic-novel inspection panels and the reactive Pocket Ledger contradiction proving the MV Orla victims froze onshore inside a port ammonia vault rather than at sea.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `web/src/components/TactileModal.tsx`
- `web/src/components/PocketLedger.tsx`
- `web/src/chapters/ch02_berth14/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch02_berth14/Ch02TactileModals.tsx (CREATE)`
- `web/src/components/PocketLedger.tsx (MODIFY)`
- `web/src/state/gameReducer.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Panel 1 (`orla_thermostat`): Drag bare fingers across the frost-dusted spider-cracked refrigeration dial on Container 40-B -> reveals the red indicator needle flat on `0` and stone-cold dead copper coils (`logs clue: ch2_zero_thermostat`).
2. Panel 2 (`dying_clerk_effects`): Inspect the young casualty clerk's coat pocket -> tactile turn-over of two physical objects: Compliance Head **Maren Lind's magnetic port badge** (stained in oxblood) and a tarnished brass customs seal stamped **`TUG HELGA — CALDER`** (`logs clue: ch2_helga_seal`).
3. Panel 3 (`morgue_autopsy_tray`): Drag loupe across Dr. Soren's pre-signed hypothermia certificate vs. chemical lung-frost slide -> uncovers caustic **anhydrous ammonia burns** (`logs clue: ch2_ammonia_burns`).
4. Add Chapter 02 Pocket Ledger deduction pair: linking `ch2_zero_thermostat` + `ch2_ammonia_burns` stamps `DEDUCTION CONFIRMED: ONSHORE FREEZER PURGE` in oxblood ink and unlocks the hard confrontation branch with Dr. Soren.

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
All 3 Chapter 02 tactile panels work smoothly via mouse, touch, and gamepad; linking the two clues in Pocket Ledger triggers pen-scratch audio and persists `ch2_ammonia_deduced`.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 04/20 COMPLETE** and stop.
````
