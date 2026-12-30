# BALLAST Prompt Chain — Step 20 of 20: 30-State Full-Campaign WebGL2 Visual QA Gate & Steam / iOS Release Packaging

- **Phase:** Phase 7 — Full-Game Audio, Title Timeline, QA & Packaging
- **Chapter / Scope:** Final Verification, Bundle Budget & Release Readiness
- **Physical Narrative Pigment:** `Ship Gate — All 6 Chapters Verified`
- **Prerequisite:** Requires Step 19 (`19_title_screen_night_timeline_and_save_slots.md`) completed and passing build.
- **Next Handoff:** Final Step — Full 6-Chapter game complete and release-verified!

---

## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)

````markdown
You are executing **Closed-Ended Task 20/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).

Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.

### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)
You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.

### 1. Closed-Ended Objective
Build the comprehensive 30-state headless WebGL2 visual & performance auditor across all 6 chapters, verify strict draw-call/size/legibility budgets, sync the production bundle to root `index.html` + `bundle/`, and prepare lightweight Tauri (Steam Windows/Linux/Steam Deck) & Capacitor (iOS) configs.

### 2. Read ONLY These Context Files First (Token Economy Rule)
- `pipeline/audit_steam_level1.py`
- `web/package.json`
- `README.md`
- `ITERATION_LOG.json`

### 3. Exact Files to Create or Modify
- `pipeline/audit_full_game.py (CREATE)`
- `packaging/tauri.conf.example.json (CREATE)`
- `packaging/capacitor.config.example.json (CREATE)`
- `ITERATION_LOG.json (MODIFY)`

### 4. Exact Implementation Specification
1. Create `pipeline/audit_full_game.py` driving headless Chrome + WebGL2 across **30 deterministic URL states** (5 signature states per chapter x 6 chapters across `1920x1080`, Steam Deck `1280x800`, and iPhone `844x390`), asserting: (a) `0` console/page errors, (b) `0` external runtime CDN URLs, (c) `window.__BALLAST_AUDIT__.drawCalls <= 28` in every chapter, (d) `0` visible DOM text nodes `< 12.5px` at `1280x800`, and (e) total cooked assets + production bundle `< 15.0 MB`.
2. Visually inspect rendered snapshots (or run automated histogram checks verifying bimodal dark-ink chiaroscuro + single chapter accent isolation) and fix any lighting/clipping defects.
3. Run `npm --prefix web run build:pages` so root `index.html` and `bundle/` are 100% up-to-date for immediate GitHub Pages live play, add minimal zero-bloat Steam (`tauri.conf.example.json`) & iOS (`capacitor.config.example.json`) wrapper configs under `packaging/`, and log completion in `ITERATION_LOG.json`.

### 5. Non-Negotiable Noir Aesthetic & Performance Guardrails
- **35mm Janus Films / Sin City Discipline:** Pure bimodal silver-halide black-and-white ink (`#070709` void, `#ECE6D8` bone paper, screen-anchored RGB crosshatching) + strictly **ONE** muted physical accent pigment for the active chapter (`<= 1.8%` of pixels).
- **Banned AI Clichés:** Never write phrases like `'neon-drenched'`, `'concrete jungle'`, `'demons of his past'`, `'the city never sleeps'`, `'a web of lies'`, `'shadows danced'`, `'cold steel'`, or overt philosophical name-dropping. Keep prose under 30 words per beat with concrete sensory details.
- **Engine Gates:** `<= 28` WebGL draw calls (`THREE.InstancedMesh` for all stairs/railings), `0` per-frame allocations inside `requestAnimationFrame`, `>= 13px` minimum font height at Steam Deck `1280x800`, and `0` external `http(s)://` runtime URLs.

### 6. Mandatory Verification Command
Run this exact command and fix any TypeScript, Vite, or Python errors before finishing:
```bash
npm --prefix web run build:pages && python3 pipeline/audit_full_game.py
```

### 7. Done Gate (Stop Criteria)
`audit_full_game.py` outputs `"pass": true` across all 30 states (`6` chapters, `< 15 MB` total, `<= 28` draw calls, `0` external URLs) and root `index.html` serves the complete finished BALLAST game.

When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step 20/20 COMPLETE** and stop.
````
