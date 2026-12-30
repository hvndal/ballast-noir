# BALLAST Prompt Chain — Step 02 of 20: Dynamic Single-Pigment Shader Uniforms & Pluggable Chapter Scene Interface

- **Phase:** Phase 1 — Multi-Chapter Core & Sprite Capability Pipeline
- **Chapter / Scope:** WebGL2 Shader & Modular Chapter Registry
- **Physical Narrative Pigment:** `All 5 Bible Pigments (#8A2222, #C87D20, #7CC6D6, #B58D3D, #D94E1F)`
- **Prerequisite:** Requires Step 01 (`01_capability_handshake_and_campaign_store.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 03 (`03_ch02_sprites_and_berth14_morgue_cutaway.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 02/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Decouple `NoirInkPass.ts` and `ThreeDioramaEngine.ts` from Chapter 01's hardcoded tenement and hardcoded oxblood red threshold so the exact same 3-pass WebGL2 Ink+Crosshatch+CLUT renderer loads any chapter `ch01..ch06` with its unique narrative accent pigment, split-tone paper temperature, and optional hull tilt.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `web/src/engine/NoirInkPass.ts`
- `web/src/engine/CutawayBuilder.ts`
- `web/src/engine/tenementLayout.ts`
- `web/src/engine/ThreeDioramaEngine.ts`

### 3. Exact Files to Create or Modify
- `web/src/engine/chapterContract.ts (CREATE)`
- `web/src/chapters/ch01_tenement/index.ts (CREATE)`
- `web/src/engine/NoirInkPass.ts (MODIFY)`
- `web/src/engine/ThreeDioramaEngine.ts (MODIFY)`

### 4. Exact Implementation Specification
1. Define `ChapterModule` in `web/src/engine/chapterContract.ts`: `{ id: ChapterId; title: string; timeWindow: string; accentHex: string; paperIndoorHex: string; paperOutdoorHex: string; hullTiltRad?: number; navMin: number; navMax: number; startDist: number; hotspots: HotspotDef[]; sampleSpline(d: number): SplineSample; buildDiorama(scene: THREE.Scene, carry: CampaignCarryOverState): ChapterSceneHandles }`.
2. Upgrade `NoirInkPass.ts` uniforms to accept `uAccentColor (vec3)`, `uPaperIndoor (vec3)`, `uPaperOutdoor (vec3)`, and detect accent-tagged meshes via pure saturated material match against `uAccentColor` (cosine/chroma match) so Oxblood (`ch01/ch02`), Sodium Amber (`ch03`), Ice Cyan (`ch04`), Tungsten Brass (`ch05`), and Distress Flare Orange (`ch06`) each isolate strictly to physical accent meshes while 98.5% of the frame remains pure silver-halide B&W ink.
3. Add `uHullTiltRad` camera roll support in `ThreeDioramaEngine.ts` (0 rad for `ch01..ch05`, `0.26 rad / 15 deg` listing ship roll + slow ocean swell in `ch06`).
4. Wrap existing `CutawayBuilder.ts` + `tenementLayout.ts` as `ch01TenementModule` in `web/src/chapters/ch01_tenement/index.ts` and register it in a central `CHAPTER_REGISTRY`.

### 5. Non-Negotiable Noir Aesthetic & Performance Guardrails
- **35mm Janus Films / Sin City Discipline:** Pure bimodal silver-halide black-and-white ink (`#070709` void, `#ECE6D8` bone paper, screen-anchored RGB crosshatching) + strictly **ONE** muted physical accent pigment for the active chapter (`<= 1.8%` of pixels).
- **Banned AI Clichés:** Never write phrases like `'neon-drenched'`, `'concrete jungle'`, `'demons of his past'`, `'the city never sleeps'`, `'a web of lies'`, `'shadows danced'`, `'cold steel'`, or overt philosophical name-dropping. Keep prose under 30 words per beat with concrete sensory details.
- **Engine Gates:** `<= 28` WebGL draw calls (`THREE.InstancedMesh` for all stairs/railings), `0` per-frame allocations inside `requestAnimationFrame`, `>= 13px` minimum font height at Steam Deck `1280x800`, and `0` external `http(s)://` runtime URLs.

### 6. Mandatory Verification Command
Run this exact command and fix any TypeScript, Vite, or Python errors before finishing:
```bash
npm --prefix web run build && python3 pipeline/audit_steam_level1.py
```

### 7. Done Gate (Stop Criteria)
All 16 existing Chapter 01 visual audit states pass (`pass: true`) through the new `CHAPTER_REGISTRY` with zero visual regressions and `<= 28` draw calls.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 02/20 COMPLETE** and stop.
````
