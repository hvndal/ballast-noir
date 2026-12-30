# BALLAST Prompt Chain — Step 10 of 20: Chapter 04 Tactile Clues (Sabotaged Helga Weld, Katja's Brass Tag & Carbon Manifest)

- **Phase:** Phase 4 — Chapter 04: Quay 4 Cold Storage (-18°C, Ice Cyan)
- **Chapter / Scope:** Chapter 04 — Personal Betrayal & Forensic Discovery
- **Physical Narrative Pigment:** `Fluorescent Ice Cyan (#7CC6D6)`
- **Prerequisite:** Requires Step 09 (`09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 11 (`11_ch04_novak_showdown_and_ammonia_purge_escape.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 10/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Build Chapter 04's three gut-punch tactile close-up discoveries—the torch-cut Helga hull plate, Katja's missing canal-room brass key tag logged as 'unclaimed ballast', and Novak's wet carbon manifest.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `output/BALLAST_NOVEL.md`
- `web/src/chapters/ch04_quay4/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch04_quay4/Ch04TactileModals.tsx (CREATE)`
- `web/src/components/PocketLedger.tsx (MODIFY)`
- `web/src/state/gameReducer.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Panel 1 (`helga_crate`): Scrape thick white rime ice off Crate #09's steel plate -> uncovers an intentional **oxy-acetylene torch cut** along the tugboat *Helga*'s keel (`logs clue: ch4_sabotaged_keel`) — proving the sinking Herman wrote off as 'actuarial drift' was murder.
2. Panel 2 (`unclaimed_ballast_drawer`): Open the foreman's rusted confiscations tin -> among dead seamen's watches lies **Brass Hotel/Canal Room Tag #14** with dried red nail lacquer on the ring — Katja's key (`logs clue: ch4_katja_key_tag`). Keep Herman's reaction devastatingly quiet (under 22 words).
3. Panel 3 (`carbon_manifest`): Peel frozen wax interleaving paper off Novak's bait-cooler ledger (`logs clue: ch4_vermeer_manifest`, naming **Claire Vance — Vermeer & Bell, Suite 1104 Harborview Grand**).
4. Pocket Ledger Link: Linking `ch2_helga_seal` (or `ch4_sabotaged_keel`) + `ch4_vermeer_manifest` confirms `DEDUCTION CONFIRMED: MAREN'S BAIT FUSE`.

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
All 3 freezer close-up interactions complete smoothly with procedural ice-scrape / paper-peel DSP audio and register clues + Ledger deduction cleanly.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 10/20 COMPLETE** and stop.
````
