# BALLAST Prompt Chain — Step 07 of 20: Chapter 03 Boxcar Searchlight Stealth, Katja Memory Insert & Tactile Diner Booth Table

- **Phase:** Phase 3 — Chapter 03: The Viaduct & Diner 19 (Sodium Amber)
- **Chapter / Scope:** Chapter 03 — Stealth & Tactile Story Mechanics
- **Physical Narrative Pigment:** `Sodium Amber (#C87D20)`
- **Prerequisite:** Requires Step 06 (`06_ch03_sprites_and_sodium_amber_viaduct_diner.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 08 (`08_ch03_nadia_confrontation_and_sodium_shatter_escape.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 07/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Implement the freight-yard patrol searchlight stealth sequence (with 0.88s 35mm film-splice rewind), Herman's quiet canal-side memory of Katja, and the tactile Diner 19 booth tabletop inspection.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/engine/ThreeDioramaEngine.ts`
- `web/src/chapters/ch03_viaduct/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch03_viaduct/Ch03TactileModals.tsx (CREATE)`
- `web/src/chapters/ch03_viaduct/buildViaductDiorama.ts (MODIFY — sweeping yard lanterns)`
- `web/src/state/gameReducer.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Freight Yard Patrol Sweep (`X: 22..39m`): Two slow sweeping lantern cones rake between the parked boxcars on an 11-second rhythm; stepping into the boxcar coupling alcoves (`Z=-0.65m`) switches Herman to crisp concealed black-ink silhouette with thin `#C87D20` amber rim; getting caught triggers the `0.88s` 35mm sprocket-hole film-splice rewind back to the viaduct foot.
2. Katja Memory Beat (`X=15.5m` atop the viaduct overpass looking toward the frozen canal): Optional quiet environmental beat + tactile pocket matchbook close-up recalling Katja's canal-side room—grounded, unsentimental tenderness, zero ideological labels.
3. Diner 19 Booth Tabletop Modal (`diner_table`): Wipe condensation off the diner window, slide Nadia's salt-curled photograph of her 22-year-old brother beside a photostat of the *Helga* casualty sheet bearing **Herman's own signature**, and link them in the Pocket Ledger (`DEDUCTION CONFIRMED: DREDGED HELGA HULL PLATES`).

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
Boxcar alcoves reliably conceal Herman from sweeping beams; getting caught rewinds in 0.88s without state loss; Diner 19 tabletop comparison logs & links the *Helga* photostat cleanly.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 07/20 COMPLETE** and stop.
````
