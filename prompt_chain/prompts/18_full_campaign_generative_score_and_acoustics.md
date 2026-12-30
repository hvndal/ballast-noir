# BALLAST Prompt Chain — Step 18 of 20: 6-Chapter Procedural Noir Score & Spatial Acoustic Matrix (Zero WAV Bloat)

- **Phase:** Phase 7 — Full-Game Audio, Title Timeline, QA & Packaging
- **Chapter / Scope:** All Chapters (01–06) — Web Audio DSP
- **Physical Narrative Pigment:** `Acoustic Signatures Across 10:45 PM – 5:35 AM`
- **Prerequisite:** Requires Step 17 (`17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 19 (`19_title_screen_night_timeline_and_save_slots.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 18/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Expand `NoirAudioEngine.ts` so each of the 6 chapters carries a distinct musical timbre and physical room-acoustic profile across the escalating winter night while adding 0 KB of heavy audio files.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `web/src/audio/NoirAudioEngine.ts`
- `web/src/state/campaignTypes.ts`

### 3. Exact Files to Create or Modify
- `web/src/audio/NoirAudioEngine.ts (MODIFY)`
- `web/src/App.tsx (MODIFY — bind active ChapterId acoustic preset)`

### 4. Exact Implementation Specification
1. Add `setChapterAcousticProfile(chapter: ChapterId)` to `NoirAudioEngine`: `ch01` = D-minor bowed cello fifth + radiator iron ping + stairwell concrete slapback; `ch02` = Creaking moored steel hull sub-groans + 120Hz basement morgue fluorescent ballast hum; `ch03` = Lonely plucked upright-bass walking pulse muffled through rain-streaked Diner 19 glass + distant train wheel flange; `ch04` = `-18°C` industrial compressor sub-throb (`46 Hz`) + crystalline high-register brittle ice-crack chimes; `ch05` = Detuned distant hotel ballroom ghost-piano filter + hushed carpet footstep absorption + ticking suite mantel clock; `ch06` = Groaning listing ship plates + magnesium flare chemical sizzle + open grey-dawn estuary waves.
2. Add independent Master, Music, and Foley gain sliders in `SettingsModal.tsx` persisted in `localStorage`.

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
Switching chapters smoothly crossfades acoustic profiles over `900ms` with zero audio clicks, clipping, or oscillator leaks.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 18/20 COMPLETE** and stop.
````
