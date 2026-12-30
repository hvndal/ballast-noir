# BALLAST Prompt Chain — Step 16 of 20: Chapter 06 Flooded Engine-Shaft Nadia Rescue & VHF Channel 16 Transmitter Rig

- **Phase:** Phase 6 — Chapter 06 (Finale): The Breakwater & MV Orla (Flare Orange)
- **Chapter / Scope:** Chapter 06 — Tactile Rescue & Broadcast Prep
- **Physical Narrative Pigment:** `Distress Flare Orange (#D94E1F)`
- **Prerequisite:** Requires Step 15 (`15_ch06_sprites_and_15deg_listing_mv_orla_cutaway.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 17 (`17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 16/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Implement the physical handwheel bulkhead rescue freeing Nadia from the rising black estuary water below decks and the bridge-house VHF Channel 16 emergency transmitter tuning modal.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `output/bible.json`
- `web/src/components/TactileModal.tsx`
- `web/src/chapters/ch06_orla/index.ts`

### 3. Exact Files to Create or Modify
- `web/src/chapters/ch06_orla/Ch06TactileModals.tsx (CREATE)`
- `web/src/audio/NoirAudioEngine.ts (MODIFY — add iron wheel groan & hull groan DSP)`
- `web/src/state/gameReducer.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Panel 1 (`flooded_bulkhead_wheel`): Nadia hammers twice from inside the flooding shaft room (`clang · clang` ink rings). Player cranks the jammed steel dog-wheel (`3` full rotational drags with bruised/cut forearm resistance + heavy rusted iron screech DSP audio) before water crests the porthole (0.88s 35mm splice safety net if slow) -> frees Nadia, who hands Herman the dry oiled-silk packet containing his original *Helga* ledger page.
2. Panel 2 (`bridge_vhf_console`): Tactile marine radio panel on the darkened bridge — flip battery breaker switch, crank frequency dial cleanly onto **`156.800 MHz — CH. 16 DISTRESS / COAST GUARD & PORT RECEIVERS`**, priming the open-carrier microphone for the final bridge-wing confrontation.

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
Cranking open the flooded bulkhead frees Nadia cleanly and tuning `156.800 MHz` primes `vhfCh16Armed` for the final confrontation on the bridge wing.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 16/20 COMPLETE** and stop.
````
