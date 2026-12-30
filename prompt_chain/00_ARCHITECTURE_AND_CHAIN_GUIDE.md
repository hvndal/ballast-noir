# BALLAST — 20-Step Closed-Ended Prompt Chain Architecture

> **Goal:** Take **BALLAST** from its live Chapter 01 React 19 + WebGL2 2.5D Cutaway vertical slice (`Room 4A & The Stairs`) to the **100% finished, 6-Chapter, full-night interactive noir game (`10:45 PM – 5:35 AM`)** using **20 sequential, closed-ended tasks** you can run one-by-one in *any* external LLM or coding agent — **starting RIGHT NOW without waiting for remaining sprites to finish generating!**

---

## 0. First Question to Ask Your External LLM (`DEFERRED_ART` | `YES` | `NAH`)

**YES — you can start coding the full game immediately while Nano Banana 3 sprites generate every 6 hours in the background!** Because the background sprite job ONLY commits files under `assets/art_pack/` and `assets/cooked/`, while your coding work happens in `web/src/`, both tracks run in parallel with **zero merge conflicts**:

- Every chapter references the exact canonical `assets/cooked/...` paths already mapped in [`assets/art_pack/prompts_001_105.json`](../assets/art_pack/prompts_001_105.json).
- Prompt 01 builds `web/src/engine/spriteResolver.ts` (instant in-memory ink-silhouette fallback when a `.webp` isn't on disk yet) + `pipeline/generate_fallback_sprites.py --no-overwrite` (never clobbers real Nano Banana 3 sprites).
- Whenever a new 6-hour sprite batch lands on `main`, just run `git pull` and the game **automatically hot-swaps** from placeholder silhouettes to real Nano Banana 3 sprites with **zero code edits**!

Paste this exact capability check into your external LLM before (or alongside) **Prompt 01**:

```text
Quick pre-flight check before we run the 20-step BALLAST prompt chain:
Sprites are generating in the background via Nano Banana 3 and landing in `assets/cooked/` on `main`.
Can you natively generate raster images right now, or should we build in DEFERRED_ART / NAH mode so sprites drop in later?

Reply in one line with one of:
  SPRITE_CAPABILITY: DEFERRED_ART  -> (Recommended right now) Code all gameplay, shaders, cutaways, and UI immediately using `spriteResolver.ts` + non-clobbering placeholders so Nano Banana 3 sprites hot-swap automatically on `git pull`.
  SPRITE_CAPABILITY: YES           -> Execute embedded pure-white #FFFFFF contact-sheet prompts only for sprites not yet in `assets/cooked/`, and cook via `python3 pipeline/cook_assets.py`.
  SPRITE_CAPABILITY: NAH           -> Text/code-only LLM: use `spriteResolver.ts` + `python3 pipeline/generate_fallback_sprites.py --no-overwrite` and log raw prompts to `assets/pending_ai_prompts/`.
```

---

## 1. Full-Game Multi-Chapter Architecture (How the 6 Chapters Interlock)

To preserve **100% of the live playable Chapter 01 (`The Room & The Stairs`)** while adapting every single location, character, clue, and philosophical beat from [`output/bible.json`](../output/bible.json) and [`output/BALLAST_NOVEL.md`](../output/BALLAST_NOVEL.md), the finished campaign spans **6 seamless playable chapters** across one freezing February night (`10:45 PM -> 05:35 AM`):

```mermaid
flowchart LR
  C1["Ch.01: Room 4A & Stairs\n10:45 PM · Oxblood #8A2222\n(BUILT & LIVE)"] --> C2["Ch.02: Berth 14 & Morgue\n11:05 PM · Deep Oxblood #7A1C1C\n(Prompts 03-05)"]
  C2 --> C3["Ch.03: Viaduct & Diner 19\n12:05 AM · Sodium Amber #C87D20\n(Prompts 06-08)"]
  C3 --> C4["Ch.04: Quay 4 Cold Storage\n01:30 AM · Ice Cyan #7CC6D6\n(Prompts 09-11)"]
  C4 --> C5["Ch.05: Harborview Grand 1104\n02:55 AM · Tungsten Brass #B58D3D\n(Prompts 12-14)"]
  C5 --> C6["Ch.06: Breakwater & MV Orla\n04:15-05:35 AM · Flare Orange #D94E1F\n(Prompts 15-17)"]
  C6 --> QA["Audio + Timeline + 30-State QA\nSteam & iOS Ship Pack\n(Prompts 18-20)"]
```

### Target Folder Architecture After Running Prompts `01`–`20`

```text
ballast-noir/
  index.html + bundle/                   # Live compiled static deploy (GitHub Pages / Steam / iOS)
  assets/
    art_pack/                            # 105-asset Nano Banana 3 pack + prompts_001_105.json + manifest.json
    cooked/                              # Chapter 01 cutouts, crosshatch RGB map & 12 scribbles
    cooked/ch02..ch06/                   # Per-chapter WebP cutouts & scribbles (hot-swapped automatically on git pull!)
    pending_ai_prompts/                  # Populated automatically if external LLM runs in NAH / DEFERRED_ART mode
  pipeline/
    cook_assets.py                       # White-paper floodfill cutout extractor + WebP cooker
    cook_batch.py                        # 105-asset Nano Banana 3 cooker targeting exact runtime cooked paths
    generate_fallback_sprites.py         # (Prompt 01) Non-clobbering procedural India-ink silhouette generator
    audit_full_game.py                   # (Prompt 20) 30-state headless WebGL2 visual & draw-call QA gate
  web/src/
    engine/
      spriteResolver.ts                  # (Prompt 01) Runtime zero-error loader: real WebP if present, instant ink silhouette if pending
      chapterContract.ts                 # (Prompt 02) Unified ChapterModule interface + CHAPTER_REGISTRY
      NoirInkPass.ts                     # Dynamic uAccentColor + uHullTiltRad + Sobel + Crosshatch + 6-band CLUT
      ThreeDioramaEngine.ts              # Shared 60fps 2.5D Cutaway renderer (<= 28 draw calls per chapter)
    state/
      campaignTypes.ts                   # (Prompt 01) Cross-chapter carry-over state, injuries, deductions
      gameReducer.ts                     # Deterministic campaign reducer + localStorage / JSON export
    chapters/
      ch01_tenement/                     # (Prompt 02) Existing 54-step Tenement wrapped as ChapterModule
      ch02_berth14/                      # (Prompts 03-05) Crane 04, MV Orla Container 40-B & Soren's Morgue
      ch03_viaduct/                      # (Prompts 06-08) Iron Viaduct, Boxcar Stealth, Katja Memory & Diner 19
      ch04_quay4/                        # (Prompts 09-11) -18C 3-Tier Freezer Catwalks, Helga Hull & Novak
      ch05_harborview/                   # (Prompts 12-14) 11F Corridor, Suite 1104 Tape Scrub, Claire & Maren
      ch06_orla/                         # (Prompts 15-17) 15-deg Listing Sinking Ship, Nadia Rescue & Dalgaard Dawn
    components/
      TitleAndTimelineModal.tsx          # (Prompt 19) Criterion Title + 10:45 PM - 05:35 AM Chapter Select
      EpilogueDossier.tsx                # (Prompt 17) Full-Night Grey Dawn Epilogue & Credits
  packaging/
    tauri.conf.example.json              # (Prompt 20) Steam Windows / Linux / Steam Deck wrapper config
    capacitor.config.example.json        # (Prompt 20) iOS App Store WKWebView wrapper config
```

---

## 2. All 20 Closed-Ended Prompts at a Glance

| Step | Prompt File | Focus | Pigment | Sprite Handling |
|---:|---|---|---|---|
| **01** | [`01_capability_handshake_and_campaign_store.md`](prompts/01_capability_handshake_and_campaign_store.md) | Core Engine + Chapter 01 Preservation | `Oxblood Red (#8A2222)` | Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`) |
| **02** | [`02_dynamic_pigment_shader_and_chapter_loader.md`](prompts/02_dynamic_pigment_shader_and_chapter_loader.md) | WebGL2 Shader & Modular Chapter Registry | `All 5 Bible Pigments (#8A2222, #C87D20, #7CC6D6, #B58D3D, #D94E1F)` | Code / Script / Shader Only |
| **03** | [`03_ch02_sprites_and_berth14_morgue_cutaway.md`](prompts/03_ch02_sprites_and_berth14_morgue_cutaway.md) | Chapter 02 — 11:05 PM – 12:00 AM | `Deep Oxblood (#7A1C1C)` | Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`) |
| **04** | [`04_ch02_tactile_forensics_and_ammonia_deduction.md`](prompts/04_ch02_tactile_forensics_and_ammonia_deduction.md) | Chapter 02 — Tactile Modals & Ledger Link | `Deep Oxblood (#7A1C1C)` | Code / Script / Shader Only |
| **05** | [`05_ch02_soren_dialogue_and_lockin_cliffhanger.md`](prompts/05_ch02_soren_dialogue_and_lockin_cliffhanger.md) | Chapter 02 — Narrative Script & Chapter Handoff | `Deep Oxblood (#7A1C1C)` | Code / Script / Shader Only |
| **06** | [`06_ch03_sprites_and_sodium_amber_viaduct_diner.md`](prompts/06_ch03_sprites_and_sodium_amber_viaduct_diner.md) | Chapter 03 — 12:05 AM – 1:25 AM | `Sodium Amber (#C87D20)` | Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`) |
| **07** | [`07_ch03_boxcar_stealth_katja_memory_and_diner_table.md`](prompts/07_ch03_boxcar_stealth_katja_memory_and_diner_table.md) | Chapter 03 — Stealth & Tactile Story Mechanics | `Sodium Amber (#C87D20)` | Code / Script / Shader Only |
| **08** | [`08_ch03_nadia_confrontation_and_sodium_shatter_escape.md`](prompts/08_ch03_nadia_confrontation_and_sodium_shatter_escape.md) | Chapter 03 — Climax & Persistent Injury Handoff | `Sodium Amber (#C87D20)` | Code / Script / Shader Only |
| **09** | [`09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway.md`](prompts/09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway.md) | Chapter 04 — 1:30 AM – 2:50 AM | `Fluorescent Ice Cyan (#7CC6D6)` | Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`) |
| **10** | [`10_ch04_helga_hull_katja_tag_and_manifest_modals.md`](prompts/10_ch04_helga_hull_katja_tag_and_manifest_modals.md) | Chapter 04 — Personal Betrayal & Forensic Discovery | `Fluorescent Ice Cyan (#7CC6D6)` | Code / Script / Shader Only |
| **11** | [`11_ch04_novak_showdown_and_ammonia_purge_escape.md`](prompts/11_ch04_novak_showdown_and_ammonia_purge_escape.md) | Chapter 04 — Climax & Escape | `Fluorescent Ice Cyan (#7CC6D6)` | Code / Script / Shader Only |
| **12** | [`12_ch05_sprites_and_harborview_grand_brass_cutaway.md`](prompts/12_ch05_sprites_and_harborview_grand_brass_cutaway.md) | Chapter 05 — 2:55 AM – 4:10 AM | `Tungsten Brass (#B58D3D)` | Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`) |
| **13** | [`13_ch05_tactile_magnetic_tape_scrub_and_immunity_file.md`](prompts/13_ch05_tactile_magnetic_tape_scrub_and_immunity_file.md) | Chapter 05 — Tactile Audio-Scrub Investigation | `Tungsten Brass (#B58D3D)` | Code / Script / Shader Only |
| **14** | [`14_ch05_claire_maren_duel_blackout_and_orla_tow_twist.md`](prompts/14_ch05_claire_maren_duel_blackout_and_orla_tow_twist.md) | Chapter 05 — Psychological Climax & Act V Setup | `Tungsten Brass (#B58D3D)` | Code / Script / Shader Only |
| **15** | [`15_ch06_sprites_and_15deg_listing_mv_orla_cutaway.md`](prompts/15_ch06_sprites_and_15deg_listing_mv_orla_cutaway.md) | Chapter 06 — 4:15 AM – 5:35 AM (Finale) | `Distress Flare Orange (#D94E1F)` | Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`) |
| **16** | [`16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig.md`](prompts/16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig.md) | Chapter 06 — Tactile Rescue & Broadcast Prep | `Distress Flare Orange (#D94E1F)` | Code / Script / Shader Only |
| **17** | [`17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings.md`](prompts/17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings.md) | Chapter 06 — Final Philosophical Choice & Epilogue | `Distress Flare Orange (#D94E1F) -> Pure Grey Dawn (#D8DCE2)` | Code / Script / Shader Only |
| **18** | [`18_full_campaign_generative_score_and_acoustics.md`](prompts/18_full_campaign_generative_score_and_acoustics.md) | All Chapters (01–06) — Web Audio DSP | `Acoustic Signatures Across 10:45 PM – 5:35 AM` | Code / Script / Shader Only |
| **19** | [`19_title_screen_night_timeline_and_save_slots.md`](prompts/19_title_screen_night_timeline_and_save_slots.md) | Frontend UX, Chapter Select & Full Gamepad Navigation | `Archival Monochrome + Per-Chapter Pigment Pip` | Code / Script / Shader Only |
| **20** | [`20_full_30_state_qa_audit_and_steam_ios_release_pack.md`](prompts/20_full_30_state_qa_audit_and_steam_ios_release_pack.md) | Final Verification, Bundle Budget & Release Readiness | `Ship Gate — All 6 Chapters Verified` | Code / Script / Shader Only |

---

## 3. How to Code the Game Right Now While Sprites Generate Every 6 Hours

1. **Start Coding Immediately (`DEFERRED_ART` Mode):** You do **NOT** have to wait for all 105 sprites. Open `prompt_chain/prompts/01_capability_handshake_and_campaign_store.md` and run Steps `01` → `20` in your coding LLM (or code directly in `web/src/`). Because `spriteResolver.ts` renders crisp temporary ink silhouettes whenever a `.webp` isn't on disk yet, every chapter compiles and plays smoothly from day one.
2. **Zero Git Conflicts Between Code & Scheduled Sprites:** The 6-hour Nano Banana 3 automation ONLY commits to `assets/art_pack/` and `assets/cooked/` and never modifies `web/src/`. Whenever you want the newest batch of Nano Banana 3 sprites, simply run `git pull --rebase origin main` — your code stays clean and the new sprites appear in-game immediately with **zero code changes**.
3. **One Prompt Per Turn & Fresh Context Friendly:** Require each step's `Mandatory Verification Command` (`npm --prefix web run build`) to exit `0` before feeding Step `N+1`. Clear your LLM chat between steps freely — every prompt lists the exact 3–5 files to read first.
