# BALLAST

A **2.5D Cutaway Ink-Diorama & Interactive Graphic-Novel Game** unfolding across one freezing February night in the port city of Calder (`10:45 PM – 5:35 AM`).

## Play Chapter 01 (Live on GitHub Pages)
**[Play BALLAST — Chapter 01: The Room & The Stairs](https://hvndal.github.io/ballast-noir/)**

- **Desktop / Steam Deck:** `A` / `D` / `Left Stick` (or click directly on any floor, stair flight, or curb) to walk and physically climb/descend all **54 concrete steps across 4 zigzag stair flights**, double-tap `A`/`D` / hold `Alt` / `RT` (or double-click floor) to **hurry**, hold `Shift` / `LB` to **creep**, press `C` to **crouch**, press `F` / `RB` to toggle Herman's **brass harbor flashlight**, `E` / `A` to interact, `N` / `Y` to open the Pocket Ledger, `Esc` for Accessibility & Engine Telemetry Settings.
- **Mobile / Touch:** Hold `‹` / `›` or tap floors/stairs directly (double-tap floor to hurry), use `HURRY`, `CREEP`, `CROUCH`, and `LAMP` pads, tap the oxblood Context Action pill, and drag directly inside tactile inspection panels (steam mirror wipe, Bakelite phone lift, Box 4A wax-seal tear, `.38` cylinder spin).

---

## 20-Step Closed-Ended LLM Prompt Chain (`prompt_chain/`) — Finish the Full Game

To finish the entire night of **BALLAST** (`10:45 PM – 5:35 AM`, all 6 playable chapters from Room 4A to the sinking *MV Orla* at grey dawn) using **any external LLM or coding agent** (Claude Code, Cursor, Codex/o3, Gemini, OpenRouter, or local Ollama), run the **20 sequential closed-ended prompts** in [`prompt_chain/`](prompt_chain/00_ARCHITECTURE_AND_CHAIN_GUIDE.md):

- **Master Multi-Chapter Architecture & Runner Guide:** [`prompt_chain/00_ARCHITECTURE_AND_CHAIN_GUIDE.md`](prompt_chain/00_ARCHITECTURE_AND_CHAIN_GUIDE.md)
- **All 20 Prompts in One Combined File:** [`prompt_chain/ALL_20_PROMPTS_COMBINED.md`](prompt_chain/ALL_20_PROMPTS_COMBINED.md)
- **Machine-Readable Dependency & Verification Graph:** [`prompt_chain/chain_manifest.json`](prompt_chain/chain_manifest.json)

### Step 0 — Build Right Now Without Waiting for Sprites (`DEFERRED_ART` | `YES` | `NAH`)
**Yes — you can start coding the full game immediately while essential Nano Banana 3 sprites generate in the background!** Because the scheduled sprite job ONLY commits under `assets/art_pack/` and `assets/cooked/` (never touching `web/src/`), you can code Chapters 02–06 right now using temporary ink silhouettes (`spriteResolver.ts` + `--no-overwrite`), and every time you run `git pull --rebase origin main`, newly generated Nano Banana 3 sprites **hot-swap into the game automatically with zero code edits**.

Paste this pre-flight question into your target LLM before (or alongside) **Prompt 01**:

```text
Before we start the 20-step BALLAST prompt chain, quick capability check:
Nano Banana 3 sprites are generating asynchronously in the background into `assets/cooked/`.
Can you natively generate more raster images right now, or should we build in DEFERRED_ART / NAH mode so sprites drop in later?

Reply in one line with one of:
- SPRITE_CAPABILITY: DEFERRED_ART -> (Recommended right now) Build all gameplay, shaders, cutaways, and UI immediately using `web/src/engine/spriteResolver.ts` + non-clobbering ink silhouettes mapped to canonical paths in `assets/art_pack/prompts_all.json` so real Nano Banana 3 sprites hot-swap automatically on `git pull`.
- SPRITE_CAPABILITY: YES -> Skip already-completed sprites in `assets/art_pack/manifest.json`, run the embedded pure-white #FFFFFF India-ink contact-sheet prompts for missing items, and slice via `python3 pipeline/cook_assets.py`.
- SPRITE_CAPABILITY: NAH -> Text/code-only LLM: run `python3 pipeline/generate_fallback_sprites.py --no-overwrite` + `spriteResolver.ts` and save raw prompts to `assets/pending_ai_prompts/`.
```

### The 20 Closed-Ended Prompts (Run `01` → `20` in Order)

| # | Closed-Ended Prompt File | Chapter / Engineering Scope | Narrative Pigment | Sprite Check? |
|---:|---|---|---|---|
| **01** | [`01_capability_handshake_and_campaign_store.md`](prompt_chain/prompts/01_capability_handshake_and_campaign_store.md) | Sprite Handshake (`Yes/Nah` + Fallback Generator) & 6-Chapter Campaign Store | `#8A2222` Oxblood | **Asks `YES / NAH`** |
| **02** | [`02_dynamic_pigment_shader_and_chapter_loader.md`](prompt_chain/prompts/02_dynamic_pigment_shader_and_chapter_loader.md) | Dynamic Single-Pigment GLSL Uniforms, `15°` Hull Tilt & `CHAPTER_REGISTRY` | All 5 Pigments | Code / Shader |
| **03** | [`03_ch02_sprites_and_berth14_morgue_cutaway.md`](prompt_chain/prompts/03_ch02_sprites_and_berth14_morgue_cutaway.md) | **Ch.02:** Sprites & 2.5D Cutaway (Crane 04, *MV Orla* Deck & 26-Step Morgue) | `#7A1C1C` Deep Oxblood | **Asks `YES / NAH`** |
| **04** | [`04_ch02_tactile_forensics_and_ammonia_deduction.md`](prompt_chain/prompts/04_ch02_tactile_forensics_and_ammonia_deduction.md) | **Ch.02:** Zeroed Ship Thermostat, *Helga* Brass Seal & Onshore Ammonia Link | `#7A1C1C` Deep Oxblood | Code / UI |
| **05** | [`05_ch02_soren_dialogue_and_lockin_cliffhanger.md`](prompt_chain/prompts/05_ch02_soren_dialogue_and_lockin_cliffhanger.md) | **Ch.02:** Gate Guard, Dr. Emil Soren Grave-Age Duel & Morgue Lock-In | `#7A1C1C` Deep Oxblood | Script / State |
| **06** | [`06_ch03_sprites_and_sodium_amber_viaduct_diner.md`](prompt_chain/prompts/06_ch03_sprites_and_sodium_amber_viaduct_diner.md) | **Ch.03:** Sprites & Cutaway (Morgue Chute, 32-Step Iron Viaduct & Diner 19) | `#C87D20` Sodium Amber | **Asks `YES / NAH`** |
| **07** | [`07_ch03_boxcar_stealth_katja_memory_and_diner_table.md`](prompt_chain/prompts/07_ch03_boxcar_stealth_katja_memory_and_diner_table.md) | **Ch.03:** Boxcar Lantern Stealth, Katja Canal Memory & Diner Tabletop Proof | `#C87D20` Sodium Amber | Code / UI |
| **08** | [`08_ch03_nadia_confrontation_and_sodium_shatter_escape.md`](prompt_chain/prompts/08_ch03_nadia_confrontation_and_sodium_shatter_escape.md) | **Ch.03:** Nadia Booth Confrontation, Sodium-Lamp Shatter & Quay 4 Keycard | `#C87D20` Sodium Amber | Script / Action |
| **09** | [`09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway.md`](prompt_chain/prompts/09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway.md) | **Ch.04:** Sprites & `-18°C` 3-Tier Freezer Cutaway (42 Catwalk Steps) | `#7CC6D6` Ice Cyan | **Asks `YES / NAH`** |
| **10** | [`10_ch04_helga_hull_katja_tag_and_manifest_modals.md`](prompt_chain/prompts/10_ch04_helga_hull_katja_tag_and_manifest_modals.md) | **Ch.04:** Torch-Cut *Helga* Keel, Katja's Brass Tag `#14` & Carbon Manifest | `#7CC6D6` Ice Cyan | Code / UI |
| **11** | [`11_ch04_novak_showdown_and_ammonia_purge_escape.md`](prompt_chain/prompts/11_ch04_novak_showdown_and_ammonia_purge_escape.md) | **Ch.04:** Foreman Radek Novak Duel, Remote Ammonia Purge & Brine Drain | `#7CC6D6` Ice Cyan | Script / Stealth |
| **12** | [`12_ch05_sprites_and_harborview_grand_brass_cutaway.md`](prompt_chain/prompts/12_ch05_sprites_and_harborview_grand_brass_cutaway.md) | **Ch.05:** Sprites & Mid-Century 11th-Floor Suite 1104 Cutaway | `#B58D3D` Tungsten Brass | **Asks `YES / NAH`** |
| **13** | [`13_ch05_tactile_magnetic_tape_scrub_and_immunity_file.md`](prompt_chain/prompts/13_ch05_tactile_magnetic_tape_scrub_and_immunity_file.md) | **Ch.05:** Tactile Reel-to-Reel Tape Scrubbing & Bought-Auditor Wire Proof | `#B58D3D` Tungsten Brass | Code / DSP |
| **14** | [`14_ch05_claire_maren_duel_blackout_and_orla_tow_twist.md`](prompt_chain/prompts/14_ch05_claire_maren_duel_blackout_and_orla_tow_twist.md) | **Ch.05:** Claire Vance & Maren Lind Duel, 11F Blackout Shot & Towed Ship | `#B58D3D` Tungsten Brass | Script / Climax |
| **15** | [`15_ch06_sprites_and_15deg_listing_mv_orla_cutaway.md`](prompt_chain/prompts/15_ch06_sprites_and_15deg_listing_mv_orla_cutaway.md) | **Ch.06:** Sprites & `15°` Listing 3-Deck Sinking *MV Orla* Cutaway | `#D94E1F` Flare Orange | **Asks `YES / NAH`** |
| **16** | [`16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig.md`](prompt_chain/prompts/16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig.md) | **Ch.06:** Flooded Bulkhead Handwheel Nadia Rescue & VHF Ch. 16 Console | `#D94E1F` Flare Orange | Code / UI |
| **17** | [`17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings.md`](prompt_chain/prompts/17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings.md) | **Ch.06:** Bridge-Wing Showdown with Henrik Dalgaard & `5:35 AM` Dawn Endings | `#D94E1F` → Grey Dawn | Finale / Epilogue |
| **18** | [`18_full_campaign_generative_score_and_acoustics.md`](prompt_chain/prompts/18_full_campaign_generative_score_and_acoustics.md) | 6-Chapter Procedural Noir Score & Acoustic Space Matrix (`0 KB` WAV Bloat) | All Chapters | Web Audio DSP |
| **19** | [`19_title_screen_night_timeline_and_save_slots.md`](prompt_chain/prompts/19_title_screen_night_timeline_and_save_slots.md) | Criterion Title Screen, `10:45 PM – 5:35 AM` Chapter Timeline & Save Export | All Chapters | Frontend / Deck |
| **20** | [`20_full_30_state_qa_audit_and_steam_ios_release_pack.md`](prompt_chain/prompts/20_full_30_state_qa_audit_and_steam_ios_release_pack.md) | 30-State WebGL2 Visual QA Gate (`<= 28` Draw Calls) & Steam / iOS Packaging | Ship Gate | Full QA & Deploy |

### Automated Runner — Auto-Advance Through the Chain (`pipeline/run_prompt_chain.py`)

Instead of copy-pasting manually, use the resumable runner. It loads each step's full prompt, enforces its verification gate, commits locally, and **automatically loads the next prompt** when one is done:

```bash
python3 pipeline/run_prompt_chain.py status   # Progress overview (0/20 ... 20/20)
python3 pipeline/run_prompt_chain.py next     # Print the next step's full prompt + context files
# ... do the step's coding work in the repo ...
python3 pipeline/run_prompt_chain.py done     # Verify -> local commit -> auto-loads the NEXT prompt
```

- Progress is tracked in `prompt_chain/.chain_state.json` (gitignored) — stop anytime and re-run `next` / `done` to resume from the first incomplete step.
- `done` only advances when the step's Mandatory Verification Command exits `0`; on failure nothing is committed and the state is unchanged.
- Commits are **local only** on your current branch — nothing is pushed automatically. Use `done --no-commit` to skip committing, `done --all` to stage everything, and `reset --force` to restart the chain.
- To prevent unrelated work from entering a step commit, `done` refuses to run when changes are already staged. Commit or unstage them first; explicit `done --all` remains available when you intentionally want everything committed.

---

## Included Architecture & Deliverables
- `web/` — Production **React 19 + TypeScript + Vite + Three.js WebGL2** 2.5D Cutaway Diorama (`InstancedMesh` 54-step climbable stairwell, Sobel+Laplacian ink-outline + RGB tri-angle crosshatch + 6-band Mark Ferrari CLUT post-shader, procedural bowed cello & stairwell slapback DSP audio).
- `prompt_chain/` — Complete **20-Step Closed-Ended LLM Prompt Chain** (`00_ARCHITECTURE_AND_CHAIN_GUIDE.md`, `ALL_20_PROMPTS_COMBINED.md`, `chain_manifest.json`, and `prompts/01_*.md`–`20_*.md`).
- [`assets/art_pack/`](assets/art_pack/README.md) — **Nano Banana 3 Sprite & Noir Art Pack (`60` cooked & live on `main`):** includes **all 25/25 Herman Voss core/locomotion/action sprites** (`#001`–`#010`, `#106`–`#120`), **10/10 cast cutouts** (`#011`–`#020`), **10/10 35mm portraits** (`#021`–`#030`), and **15 Ch.01–Ch.03 props** (`#031`–`#045`).
  - **Essential-Only Quota Policy (Jan 1+):** Scheduled runs are locked strictly to **`tier: "essential"`** movement & core gameplay sprites (**12 queued** in Batch 14 `#121`–`#132`, auto-stopping when complete).
  - **Deferred For Way Later (`60` non-essential assets, `#046`–`#105`):** Saved cleanly in **[`assets/art_pack/DEFERRED_BACKLOG.md`](assets/art_pack/DEFERRED_BACKLOG.md)** with full prompts preserved in [`prompts_all.json`](assets/art_pack/prompts_all.json).
- `creative_gallery/` — Organized gallery of all **49 foundational noir artworks**, master sheets, cutouts, and Pocket Ledger script scribbles.
- `assets/cooked/` — Lean WebP sprite cutouts (incl. Herman locomotion & stair poses, curb stray dog, unmarked sedan), packed 512px RGB crosshatch map, and 12 AI-generated Pocket Ledger *'script scribbles'*.
- [`output/BALLAST_LEVEL1_REACT_PROMPT.md`](output/BALLAST_LEVEL1_REACT_PROMPT.md) — React 19 + WebGL2 engineering build prompt.
- [`output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf`](output/BALLAST_LEVEL1_STEAM_MASTER_PROMPT.pdf) — 61-page Steam-Trending Level 1 Visual Direction, Optimization & AI Asset Prompt Bible.
- [`output/BALLAST_NOVEL.pdf`](output/BALLAST_NOVEL.pdf) & [`output/BALLAST_MASTER_SCRIPT.pdf`](output/BALLAST_MASTER_SCRIPT.pdf) — Complete 5-chapter literary novella (`58 pages`) and 55-page comic script (`64 pages`).
- `pipeline/` — Resumable Python asset cooker (`cook_assets.py`), 20-step prompt-chain builder (`build_prompt_chain.py`), research engines, prompt bible generators, and 16-state headless WebGL2 visual auditor (`audit_steam_level1.py`).

### Local Development
```bash
cd web
npm install
npm run dev          # HMR dev server
npm run build:pages  # Compile production React bundle to root index.html + bundle/
```
