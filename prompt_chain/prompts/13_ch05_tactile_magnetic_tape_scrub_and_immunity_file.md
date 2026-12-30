# BALLAST Prompt Chain — Step 13 of 20: Chapter 05 Tactile Magnetic Tape Scrubbing & Federal Auditor Bribe Ledger

- **Phase:** Phase 5 — Chapter 05: The Harborview Grand (Tungsten Brass)
- **Chapter / Scope:** Chapter 05 — Tactile Audio-Scrub Investigation
- **Physical Narrative Pigment:** `Tungsten Brass (#B58D3D)`
- **Prerequisite:** Requires Step 12 (`12_ch05_sprites_and_harborview_grand_brass_cutaway.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 14 (`14_ch05_claire_maren_duel_blackout_and_orla_tow_twist.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 13/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Build Chapter 05's signature tactile reel-to-reel tape scrubbing modal—letting the player physically rock the brass tape reels back and forth to decode Dalgaard's purge order and Maren's betrayal.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/components/TactileModal.tsx`
- `web/src/chapters/ch05_harborview/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch05_harborview/Ch05TactileModals.tsx (CREATE)`
- `web/src/audio/NoirAudioEngine.ts (MODIFY — add procedural tape-transport varispeed scrub audio)`
- `web/src/components/PocketLedger.tsx (MODIFY)`

### 4. Exact Implementation Specification
1. Panel 1 (`claire_tape_deck`): Dual rotating `#B58D3D` brass tape reels + live monochrome oscilloscope waveform. Dragging/rotating reels scrubs across `00:00..02:40` with procedural Web Audio tape hiss & varispeed pitch shift, locking onto two sweet-spot markers: Marker A (`00:48` — Chairman Dalgaard authorizing the *MV Orla* scuttling before 05:30 AM) and Marker B (`01:54` — Maren Lind coldly describing 26-year-old Herman as *'polite enough to sign his own rope'*). Logs `ch5_dalgaard_tape`.
2. Panel 2 (`vermeer_briefcase`): Inspect Claire's diplomatic pouch -> uncovers wire transfer receipt showing Dalgaard **already bought the lead 05:30 AM federal maritime auditor** (`logs clue: ch5_bought_auditor`), destroying Claire's immunity leverage.
3. Pocket Ledger Master Link: Linking `ch5_dalgaard_tape` + `ch5_bought_auditor` confirms `DEDUCTION CONFIRMED: NO OFFICIAL RESCUE AT 05:30`.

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
Scrubbing both tape markers works smoothly on mouse, touch, and gamepad stick, triggers varispeed tape audio, and unlocks the devastating auditor truth against Claire & Maren.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 13/20 COMPLETE** and stop.
````
