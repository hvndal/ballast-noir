# BALLAST Prompt Chain — Step 11 of 20: Chapter 04 Radek Novak Confrontation, Remote Ammonia Purge & Brine-Drain Escape

- **Phase:** Phase 4 — Chapter 04: Quay 4 Cold Storage (-18°C, Ice Cyan)
- **Chapter / Scope:** Chapter 04 — Climax & Escape
- **Physical Narrative Pigment:** `Fluorescent Ice Cyan (#7CC6D6)`
- **Prerequisite:** Requires Step 10 (`10_ch04_helga_hull_katja_tag_and_manifest_modals.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 12 (`12_ch05_sprites_and_harborview_grand_brass_cutaway.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 11/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Implement Herman's sub-zero confrontation with foreman Radek Novak, the remote ammonia purge trap triggered from uptown, and the tense brine-drain crawl escape to the Harborview Grand.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/chapters/ch04_quay4/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch04_quay4/ch04Script.ts (CREATE)`
- `web/src/chapters/ch04_quay4/buildQuay4Diorama.ts (MODIFY — dropping steel fire doors & ammonia fog)`
- `web/src/App.tsx (MODIFY)`

### 4. Exact Implementation Specification
1. Author `ch04Script.ts` (`novak_overlook`, 4 turns): Novak treats violence like warehouse housekeeping, underestimating a quiet clerk until Herman refuses to step aside. Novak trades the truth: Maren Lind planted her own badge on the *MV Orla* to use Herman's guilt over Katja as a lit fuse against Claire Vance—and confirms Katja witnessed the *Helga* offload two winters ago before boarding an outbound Baltic boat.
2. Remote Ammonia Purge Event: Alarm klaxon pulses `#7CC6D6` (`hiss · hiss` comic sound rings); heavy steel fire doors slam down sealing Novak inside rising white vapor. Player guides Herman down the catwalk stairs (`35s` fair timer; hitting 0 triggers `0.88s` 35mm film-splice rewind to the top landing!) and wrenches open the floor brine-drain grate.
3. Exit Beat: Soaked in freezing salt slush (`adds 'salt_soaked_coat'` to `carry.injuries`), Herman emerges beside the canal just as Claire Vance's black sedan pulls toward the **Harborview Grand** -> advances to `ch05`.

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
Novak dialogue, fire-door drop, 35mm splice safety net, and brine-drain escape execute at 60fps and advance cleanly to `ch05`.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 11/20 COMPLETE** and stop.
````
