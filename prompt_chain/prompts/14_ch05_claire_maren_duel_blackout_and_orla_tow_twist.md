# BALLAST Prompt Chain — Step 14 of 20: Chapter 05 Suite 1104 Three-Way Duel, 11F Blackout Shot & Towed-Ship Cliffhanger

- **Phase:** Phase 5 — Chapter 05: The Harborview Grand (Tungsten Brass)
- **Chapter / Scope:** Chapter 05 — Psychological Climax & Act V Setup
- **Physical Narrative Pigment:** `Tungsten Brass (#B58D3D)`
- **Prerequisite:** Requires Step 13 (`13_ch05_tactile_magnetic_tape_scrub_and_immunity_file.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 15 (`15_ch06_sprites_and_15deg_listing_mv_orla_cutaway.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 14/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Implement the hushed three-way confrontation between Herman, Claire Vance, and Maren Lind in Suite 1104, punctuated by Dalgaard's telephone checkmate, the 11th-floor blackout gunshot, and the revelation that Nadia is trapped aboard the outward-towed MV Orla.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `output/BALLAST_NOVEL.md`
- `web/src/chapters/ch05_harborview/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch05_harborview/ch05Script.ts (CREATE)`
- `web/src/components/DialogueStage.tsx (MODIFY — add Claire & Maren live monochrome portraits)`
- `web/src/App.tsx (MODIFY)`

### 4. Exact Implementation Specification
1. Author `ch05Script.ts` (`suite_1104_duel`, 5 turns): Austere Mann/Mishima restraint—Herman stands bleeding quietly inside his salt-stiff wool coat in warm bourgeois luxury, neither begging nor speechifying. Claire offers Herman a cut to walk away; Maren enters finishing Herman's sentences; if `ch5_bought_auditor` was deduced, Herman dismantles both women's calculations with one quiet factual sentence before Dalgaard's phone rings.
2. Blackout & Glass Shatter Beat: Suite brass sconces snap dark (`intensity -> 0`), a suppressed crack (`crack!` comic ring + camera recoil) spiders the 11th-floor plate glass beside Claire, snow swirls into the dark suite, and Maren seizes the master reel—telling Herman as she slips out: *'Dalgaard's tug already cut the MV Orla loose toward the outer breakwater to sink before five-thirty. Your dispatcher Nadia went aboard twenty minutes ago.'*
3. Advance seamlessly via Chapter 05 Dossier into Finale `ch06` (`The Breakwater & MV Orla`).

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
Suite 1104 dialogue branches, blackout lighting cut, plate-glass shatter foley, and handoff into `ch06` execute with zero console or TypeScript errors.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 14/20 COMPLETE** and stop.
````
