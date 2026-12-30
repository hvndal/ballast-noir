# BALLAST Prompt Chain — Step 08 of 20: Chapter 03 Nadia Booth Confrontation, Sodium-Lamp Shatter Escape & Forearm Injury

- **Phase:** Phase 3 — Chapter 03: The Viaduct & Diner 19 (Sodium Amber)
- **Chapter / Scope:** Chapter 03 — Climax & Persistent Injury Handoff
- **Physical Narrative Pigment:** `Sodium Amber (#C87D20)`
- **Prerequisite:** Requires Step 07 (`07_ch03_boxcar_stealth_katja_memory_and_diner_table.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 09 (`09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 08/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Implement Nadia's emotional fulcrum dialogue inside Diner 19 and the tense parking-lot ambush where Herman shatters the overhead sodium lamp, takes a persistent forearm glass cut, lifts the Quay 4 freezer keycard, and escapes toward Quay 4.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `output/BALLAST_NOVEL.md`
- `web/src/chapters/ch03_viaduct/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch03_viaduct/ch03Script.ts (CREATE)`
- `web/src/chapters/ch03_viaduct/Ch03TactileModals.tsx (MODIFY — timed lamp shatter & keycard grab)`
- `web/src/App.tsx (MODIFY)`

### 4. Exact Implementation Specification
1. Author `ch03Script.ts` (`nadia_booth`, 4 turns): Burnt coffee, fluorescent hum, Nadia sliding her brother's photo across Formica and giving Herman until the `05:30 AM` federal audit before she burns his name first. Herman does not make excuses.
2. Ambush Climax (`diner_ambush`): Two Quay 4 trucks kill their engines outside the diner glass. Trigger a terse tactile action panel (`shatter_sodium_lamp`): aim/drag heavy iron wrench/thermos into the buzzing `#C87D20` exterior sodium fixture -> crisp glass-shatter Web Audio burst + sudden plunge into pure high-contrast moonlight black (`sodium light intensity -> 0`), adding `'forearm_glass_cut'` to `carry.injuries` and logging `[Quay 4 Freezer Keycard]`.
3. Transition cleanly through Chapter 03 Dossier into `ch04` (`Quay 4 Cold Storage`).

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
Completing Nadia's scene and shattering the sodium lamp dynamically darkens the exterior Diner 19 lot, persists `'forearm_glass_cut'` + `quay4_keycard` in campaign state, and unlocks `ch04`.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 08/20 COMPLETE** and stop.
````
