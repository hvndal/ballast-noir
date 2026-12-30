# BALLAST Prompt Chain — Step 19 of 20: Criterion-Style Title Screen, 6-Chapter Night Timeline (10:45 PM – 5:35 AM) & Save Slots

- **Phase:** Phase 7 — Full-Game Audio, Title Timeline, QA & Packaging
- **Chapter / Scope:** Frontend UX, Chapter Select & Full Gamepad Navigation
- **Physical Narrative Pigment:** `Archival Monochrome + Per-Chapter Pigment Pip`
- **Prerequisite:** Requires Step 18 (`18_full_campaign_generative_score_and_acoustics.md`) completed and passing build.
- **Next Handoff:** Proceed to Step 20 (`20_full_30_state_qa_audit_and_steam_ios_release_pack.md`) ONLY after the Done Gate below passes.

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 19/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Build an austere Janus Films / Criterion Collection main title screen, an interactive 6-Chapter Night Timeline (`10:45 PM -> 05:35 AM`) showing each chapter's single accent pigment and completion stamps, and 100% gamepad/keyboard/touch menu accessibility.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `web/src/components/PrologueCurtain.tsx`
- `web/src/components/HudBar.tsx`
- `web/src/state/campaignTypes.ts`
- `web/src/styles/noir.css`

### 3. Exact Files to Create or Modify
- `web/src/components/TitleAndTimelineModal.tsx (CREATE)`
- `web/src/components/HudBar.tsx (MODIFY — add CHAPTERS timeline button)`
- `web/src/styles/noir.css (MODIFY)`
- `web/src/App.tsx (MODIFY)`

### 4. Exact Implementation Specification
1. Build `TitleAndTimelineModal.tsx`: displays a horizontal/vertical **One-Night Timeline (`10:45 PM — 05:35 AM`)** with all 6 chapters (`01 Room 4A`, `02 Berth 14 & Morgue`, `03 Viaduct & Diner 19`, `04 Quay 4 Cold Storage`, `05 Harborview Grand`, `06 Breakwater & MV Orla`), each displaying its signature pigment swatch (`#8A2222`, `#7A1C1C`, `#C87D20`, `#7CC6D6`, `#B58D3D`, `#D94E1F`), time stamp, clues found, and instant jump/replay support (plus a `DEV UNLOCK ALL CHAPTERS` toggle in Settings for playtesters/reviewers).
2. Add JSON Save Export / Import buttons so Steam Deck, desktop browser, and iOS players can back up or transfer their night's ledger.
3. Ensure every button meets Valve's Steam Deck Verified `>= 13px` text floor at `1280x800` and supports D-Pad / Tab focus rings.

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
Players can launch a New Night, Resume current chapter, or jump directly to any of the 6 chapters from the Night Timeline via mouse, touch, keyboard, or gamepad.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 19/20 COMPLETE** and stop.
````
