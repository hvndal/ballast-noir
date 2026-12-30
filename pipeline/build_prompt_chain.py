#!/usr/bin/env python3
"""
BALLAST — 20-Step Closed-Ended LLM Prompt Chain Builder (`pipeline/build_prompt_chain.py`).

Generates the complete multi-chapter architecture blueprint and 20 sequential,
closed-ended, self-verifying prompts in `prompt_chain/` so any external LLM
(whether multimodal with image generation OR text/code-only) can finish all
chapters of BALLAST from start to 5:35 AM dawn without style drift or broken builds.

Outputs:
  - prompt_chain/00_ARCHITECTURE_AND_CHAIN_GUIDE.md
  - prompt_chain/chain_manifest.json
  - prompt_chain/prompts/01_*.md .. 20_*.md
  - prompt_chain/ALL_20_PROMPTS_COMBINED.md
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

REPO = Path(__file__).resolve().parents[1]
CHAIN_DIR = REPO / "prompt_chain"
PROMPTS_DIR = CHAIN_DIR / "prompts"

STYLE_LOCK_PREFIX = (
    "Archival 35mm noir graphic-novel ink illustration, bold dip-pen black India ink (#070709) "
    "and razor-sharp white negative space (#FFFFFF), sparse copperplate diagonal crosshatching, "
    "Eduardo Risso and Frank Miller Sin City chiaroscuro discipline, raw hand-inked imperfect "
    "line weight, isolated cleanly on solid flat pure white #FFFFFF background."
)

NEGATIVE_BAN_LIST = (
    "--no color, blue tint, cyan, neon, magenta, watercolor gradient, soft airbrush, 3D CGI render, "
    "plastic skin, anime eyes, blurry edges, drop shadow, gray background, paper border frame, "
    "text watermark, signature."
)

SPRITE_CAPABILITY_BLOCK = """### Pre-Flight Check — Build Now / Drop Sprites Later (`DEFERRED_ART` | `YES` | `NAH`)
**IMPORTANT:** You do **NOT** need finished sprites to build, compile, or test the game! Sprites may be generating asynchronously in the background (pushed every 6 hours into `assets/cooked/` and `assets/art_pack/`).

Before writing or editing any files, declare your mode in **one line** at the top of your response:
> **`SPRITE_CAPABILITY: DEFERRED_ART`** *(Recommended while Nano Banana 3 sprites generate in background — build full gameplay/cutaways/UI immediately using lightweight non-clobbering ink-silhouette placeholders + `spriteResolver.ts` so real sprites hot-swap automatically on `git pull` with zero code edits!)*  
> **— OR —**  
> **`SPRITE_CAPABILITY: YES`** *(I have a native image-generation tool and want to render missing sheets right now)*  
> **— OR —**  
> **`SPRITE_CAPABILITY: NAH`** *(I am a text/code-only LLM without image tools — synthesize procedural noir ink cutouts for any missing files)*

Follow the exact closed-ended branch matching your answer:
- **NEVER overwrite existing real `.webp` sprites!** Always check whether each target file already exists under `assets/cooked/` (e.g., `assets/cooked/ch02/soren_cutout.webp`, `assets/cooked/sprites/*`, `assets/cooked/scribbles/*`, `assets/cooked/portraits/*`, `assets/cooked/modals/*`, `assets/cooked/scenes/*`). Use the real file whenever present!
- **If `DEFERRED_ART` or `NAH`:** Do **NOT** wait, stall, or break imports on missing sprites! Run `python3 pipeline/generate_fallback_sprites.py --no-overwrite` (which ONLY creates crisp black-and-white procedural India-ink silhouette placeholders for paths that do not exist yet, OR let `web/src/engine/spriteResolver.ts` render an instant canvas silhouette fallback at runtime) AND reference the exact canonical `assets/cooked/...` paths from `assets/art_pack/prompts_001_105.json` so when Nano Banana 3 sprites arrive later via `git pull`, they drop straight into the game with **ZERO code edits**.
- **If `YES`:** Skip any sprite already marked `completed` in `assets/art_pack/manifest.json`, run the verbatim pure-white `#FFFFFF` contact-sheet prompt(s) for missing items, and cook them via `python3 pipeline/cook_assets.py`."""


PROMPTS: List[Dict[str, object]] = [
    {
        "step": 1,
        "slug": "01_capability_handshake_and_campaign_store",
        "phase": "Phase 1 — Multi-Chapter Core & Sprite Capability Pipeline",
        "title": "Sprite-Later Architecture (`DEFERRED_ART` / `Yes` / `Nah`) & Multi-Chapter Campaign Store",
        "chapter_focus": "Core Engine + Chapter 01 Preservation",
        "accent": "Oxblood Red (#8A2222)",
        "asks_sprite_question": True,
        "objective": (
            "Make BALLAST 100% buildable and playable RIGHT NOW without waiting for remaining sprites: add a "
            "runtime sprite/texture fallback resolver (`web/src/engine/spriteResolver.ts`) plus a non-clobbering "
            "Python Pillow placeholder generator (`pipeline/generate_fallback_sprites.py --no-overwrite`) mapped to "
            "the exact canonical `assets/cooked/` paths in `assets/art_pack/prompts_001_105.json`, and refactor "
            "`web/src/state/` to support the full 6-Chapter night (`10:45 PM -> 05:35 AM`) while keeping Chapter 01 "
            "100% playable and backward-compatible."
        ),
        "read_first": [
            "output/bible.json",
            "assets/art_pack/manifest.json",
            "assets/art_pack/prompts_001_105.json",
            "web/src/state/gameReducer.ts",
            "web/src/App.tsx",
        ],
        "files_to_touch": [
            "pipeline/generate_fallback_sprites.py (CREATE)",
            "web/src/engine/spriteResolver.ts (CREATE)",
            "assets/pending_ai_prompts/README.md (CREATE)",
            "web/src/state/campaignTypes.ts (CREATE)",
            "web/src/state/gameReducer.ts (MODIFY)",
        ],
        "spec": [
            "Declare your Pre-Flight Mode (`SPRITE_CAPABILITY: DEFERRED_ART`, `YES`, or `NAH`) and record it in `assets/pending_ai_prompts/README.md`.",
            "Create `web/src/engine/spriteResolver.ts` exporting `loadSpriteTextureWithFallback(url: string, label: string, accentHex?: string): THREE.Texture` and `useSafeImageSrc(url: string, label: string)` so ANY sprite, portrait, scribble, or modal plate referenced by Chapters 02–06 loads the real Nano Banana 3 `.webp` immediately if present in `assets/cooked/`, OR gracefully synthesizes a crisp, stylized in-memory black-and-white India-ink silhouette/card placeholder on an offscreen `<canvas>` if that `.webp` hasn't been generated yet (zero console errors, zero broken `<img>` icons, zero white boxes, automatic live upgrade on `git pull`!).",
            "Create `pipeline/generate_fallback_sprites.py` using Python `PIL` (`Image`, `ImageDraw`) that accepts `--chapter ch02|ch03|ch04|ch05|ch06|all` and `--no-overwrite` (default ON!) so it NEVER overwrites real Nano Banana 3 `.webp` files already in `assets/cooked/`, only generating lightweight procedural `#070709` + `#ECE6D8` transparent silhouettes for still-missing canonical paths listed in `assets/art_pack/prompts_001_105.json`.",
            "Create `web/src/state/campaignTypes.ts` defining `ChapterId = 'ch01' | 'ch02' | 'ch03' | 'ch04' | 'ch05' | 'ch06'`, chapter metadata (title, time window `10:45 PM`..`05:35 AM`, single accent hex), and `CampaignCarryOverState` (`berth14Route`, `kowalStance`, `injuries: string[]`, `allClues: ClueItem[]`, `confirmedDeductions: string[]`, `totalSplices: number`, `moralLedgerScore: number`).",
            "Extend `GameState` in `web/src/state/gameReducer.ts` with `currentChapter: ChapterId` (default `'ch01'`, overridable via URL `?chapter=ch02`), `unlockedChapters: ChapterId[]`, and `ADVANCE_TO_CHAPTER` action that carries over persistent flags cleanly in `localStorage` (`ballast_campaign_v3`).",
        ],
        "verification": "python3 pipeline/generate_fallback_sprites.py --chapter ch02 --no-overwrite && npm --prefix web run build",
        "done_gate": (
            "`generate_fallback_sprites.py --no-overwrite` exits 0 without touching existing Nano Banana 3 `.webp` files; "
            "`spriteResolver.ts` prevents broken images/textures for any not-yet-generated asset; `npm --prefix web run build` "
            "succeeds with 0 TypeScript errors; loading `?skip=1` still boots Chapter 01 Room 4A identically."
        ),
    },
    {
        "step": 2,
        "slug": "02_dynamic_pigment_shader_and_chapter_loader",
        "phase": "Phase 1 — Multi-Chapter Core & Sprite Capability Pipeline",
        "title": "Dynamic Single-Pigment Shader Uniforms & Pluggable Chapter Scene Interface",
        "chapter_focus": "WebGL2 Shader & Modular Chapter Registry",
        "accent": "All 5 Bible Pigments (#8A2222, #C87D20, #7CC6D6, #B58D3D, #D94E1F)",
        "asks_sprite_question": False,
        "objective": (
            "Decouple `NoirInkPass.ts` and `ThreeDioramaEngine.ts` from Chapter 01's hardcoded tenement and hardcoded "
            "oxblood red threshold so the exact same 3-pass WebGL2 Ink+Crosshatch+CLUT renderer loads any chapter "
            "`ch01..ch06` with its unique narrative accent pigment, split-tone paper temperature, and optional hull tilt."
        ),
        "read_first": [
            "web/src/engine/NoirInkPass.ts",
            "web/src/engine/CutawayBuilder.ts",
            "web/src/engine/tenementLayout.ts",
            "web/src/engine/ThreeDioramaEngine.ts",
        ],
        "files_to_touch": [
            "web/src/engine/chapterContract.ts (CREATE)",
            "web/src/chapters/ch01_tenement/index.ts (CREATE)",
            "web/src/engine/NoirInkPass.ts (MODIFY)",
            "web/src/engine/ThreeDioramaEngine.ts (MODIFY)",
        ],
        "spec": [
            "Define `ChapterModule` in `web/src/engine/chapterContract.ts`: `{ id: ChapterId; title: string; timeWindow: string; accentHex: string; paperIndoorHex: string; paperOutdoorHex: string; hullTiltRad?: number; navMin: number; navMax: number; startDist: number; hotspots: HotspotDef[]; sampleSpline(d: number): SplineSample; buildDiorama(scene: THREE.Scene, carry: CampaignCarryOverState): ChapterSceneHandles }`.",
            "Upgrade `NoirInkPass.ts` uniforms to accept `uAccentColor (vec3)`, `uPaperIndoor (vec3)`, `uPaperOutdoor (vec3)`, and detect accent-tagged meshes via pure saturated material match against `uAccentColor` (cosine/chroma match) so Oxblood (`ch01/ch02`), Sodium Amber (`ch03`), Ice Cyan (`ch04`), Tungsten Brass (`ch05`), and Distress Flare Orange (`ch06`) each isolate strictly to physical accent meshes while 98.5% of the frame remains pure silver-halide B&W ink.",
            "Add `uHullTiltRad` camera roll support in `ThreeDioramaEngine.ts` (0 rad for `ch01..ch05`, `0.26 rad / 15 deg` listing ship roll + slow ocean swell in `ch06`).",
            "Wrap existing `CutawayBuilder.ts` + `tenementLayout.ts` as `ch01TenementModule` in `web/src/chapters/ch01_tenement/index.ts` and register it in a central `CHAPTER_REGISTRY`.",
        ],
        "verification": "npm --prefix web run build && python3 pipeline/audit_steam_level1.py",
        "done_gate": (
            "All 16 existing Chapter 01 visual audit states pass (`pass: true`) through the new `CHAPTER_REGISTRY` "
            "with zero visual regressions and `<= 28` draw calls."
        ),
    },
    {
        "step": 3,
        "slug": "03_ch02_sprites_and_berth14_morgue_cutaway",
        "phase": "Phase 2 — Chapter 02: Berth 14, MV Orla & Basement Morgue",
        "title": "Chapter 02 Sprites (`Yes or Nah?`) & 2.5D Cutaway (Crane 04, MV Orla & Basement Morgue)",
        "chapter_focus": "Chapter 02 — 11:05 PM – 12:00 AM",
        "accent": "Deep Oxblood (#7A1C1C)",
        "asks_sprite_question": True,
        "objective": (
            "Generate or procedurally synthesize Chapter 02's character/prop cutouts & ledger scribbles, and build "
            "the continuous 2.5D cutaway stage connecting Berth 14 Quay (Crane 04 coal steps vs. weigh gate), the "
            "moored reefer MV Orla's deck (Container 40-B), and a 26-step concrete stair descent into Dr. Emil Soren's "
            "municipal basement morgue."
        ),
        "read_first": [
            "output/bible.json",
            "output/BALLAST_NOVEL.md",
            "web/src/engine/chapterContract.ts",
            "pipeline/cook_assets.py",
        ],
        "files_to_touch": [
            "assets/cooked/ch02/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)",
            "web/src/chapters/ch02_berth14/berth14Spline.ts (CREATE)",
            "web/src/chapters/ch02_berth14/buildBerth14Diorama.ts (CREATE)",
            "web/src/chapters/ch02_berth14/index.ts (CREATE)",
        ],
        "spec": [
            f"SPRITE PROMPT (if `YES`, generate 2x2 sheet on `#FFFFFF` with `{STYLE_LOCK_PREFIX}` + `{NEGATIVE_BAN_LIST}`; if `NAH`, run `generate_fallback_sprites.py --chapter ch02` + save prompt to `assets/pending_ai_prompts/ch02_sprites.md`): (1) Dr. Emil Soren (64, stooped coroner in lab apron, tired eyes), (2) Soren shoulder-up monochrome portrait, (3) Seated frozen men silhouette inside corrugated container 40-B, (4) Harbor ambulance / gurney silhouette; plus 4 scribbles (`scribble_ch2_thermostat`, `scribble_ch2_helga_seal`, `scribble_ch2_maren_badge`, `scribble_ch2_ammonia`).",
            "Build `berth14Spline.ts` (`0.0m -> 52.0m`): Zone A (`0..18m`, `Y=2.4m`) Berth 14 Quay Apron (spawning at secluded Crane 04 coal steps `d=3.5m` if `carry.berth14Route === 'coal_steps'`, else perimeter guard booth `d=0.8m`); Zone B (`18..31m`, `Y=4.2m`) climbable 12-step serrated aluminum gangway up onto *MV Orla* forward deck & open Container 40-B; Zone C (`31..52m`, `Y=2.4m -> -4.2m`) 26 instanced concrete basement steps descending into Dr. Soren's tiled autopsy morgue.",
            "Keep total Chapter 02 draw calls `<= 28` using `THREE.InstancedMesh` for gangway/morgue stairs, dock bollards, and container ribs; pulse Crane 04's single `#7A1C1C` oxblood beacon overhead.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Booting `?skip=1&chapter=ch02` renders the complete 3-tier Berth 14 / MV Orla / Basement Morgue cutaway "
            "at 60fps; Herman climbs up the ship gangway and down the 26 morgue stairs with zero teleport fades."
        ),
    },
    {
        "step": 4,
        "slug": "04_ch02_tactile_forensics_and_ammonia_deduction",
        "phase": "Phase 2 — Chapter 02: Berth 14, MV Orla & Basement Morgue",
        "title": "Chapter 02 Tactile Forensics (Spider-Cracked Thermostat, Helga Seal & Ammonia Deduction)",
        "chapter_focus": "Chapter 02 — Tactile Modals & Ledger Link",
        "accent": "Deep Oxblood (#7A1C1C)",
        "asks_sprite_question": False,
        "objective": (
            "Implement Chapter 02's three tactile graphic-novel inspection panels and the reactive Pocket Ledger "
            "contradiction proving the MV Orla victims froze onshore inside a port ammonia vault rather than at sea."
        ),
        "read_first": [
            "web/src/components/TactileModal.tsx",
            "web/src/components/PocketLedger.tsx",
            "web/src/chapters/ch02_berth14/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch02_berth14/Ch02TactileModals.tsx (CREATE)",
            "web/src/components/PocketLedger.tsx (MODIFY)",
            "web/src/state/gameReducer.ts (MODIFY)",
        ],
        "spec": [
            "Panel 1 (`orla_thermostat`): Drag bare fingers across the frost-dusted spider-cracked refrigeration dial on Container 40-B -> reveals the red indicator needle flat on `0` and stone-cold dead copper coils (`logs clue: ch2_zero_thermostat`).",
            "Panel 2 (`dying_clerk_effects`): Inspect the young casualty clerk's coat pocket -> tactile turn-over of two physical objects: Compliance Head **Maren Lind's magnetic port badge** (stained in oxblood) and a tarnished brass customs seal stamped **`TUG HELGA — CALDER`** (`logs clue: ch2_helga_seal`).",
            "Panel 3 (`morgue_autopsy_tray`): Drag loupe across Dr. Soren's pre-signed hypothermia certificate vs. chemical lung-frost slide -> uncovers caustic **anhydrous ammonia burns** (`logs clue: ch2_ammonia_burns`).",
            "Add Chapter 02 Pocket Ledger deduction pair: linking `ch2_zero_thermostat` + `ch2_ammonia_burns` stamps `DEDUCTION CONFIRMED: ONSHORE FREEZER PURGE` in oxblood ink and unlocks the hard confrontation branch with Dr. Soren.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "All 3 Chapter 02 tactile panels work smoothly via mouse, touch, and gamepad; linking the two clues "
            "in Pocket Ledger triggers pen-scratch audio and persists `ch2_ammonia_deduced`."
        ),
    },
    {
        "step": 5,
        "slug": "05_ch02_soren_dialogue_and_lockin_cliffhanger",
        "phase": "Phase 2 — Chapter 02: Berth 14, MV Orla & Basement Morgue",
        "title": "Chapter 02 Dialogue (Turnstile Guard, Dr. Soren Grave-Age Duel & Morgue Lock-In)",
        "chapter_focus": "Chapter 02 — Narrative Script & Chapter Handoff",
        "accent": "Deep Oxblood (#7A1C1C)",
        "asks_sprite_question": False,
        "objective": (
            "Author Chapter 02's complete zero-cliché dialogue trees and wire the end-of-chapter lock-in cliffhanger "
            "that hands Herman seamlessly into Chapter 03 (`The Viaduct & Diner 19`)."
        ),
        "read_first": [
            "output/bible.json",
            "output/BALLAST_NOVEL.md",
            "web/src/state/chapterScript.ts",
            "web/src/components/DialogueStage.tsx",
        ],
        "files_to_touch": [
            "web/src/chapters/ch02_berth14/ch02Script.ts (CREATE)",
            "web/src/components/DialogueStage.tsx (MODIFY — add Dr. Soren & Guard monochrome live portraits)",
            "web/src/App.tsx (MODIFY — wire ch02 hotspots, dialogue & Chapter 02 Dossier transition)",
        ],
        "spec": [
            "Scene 1 (`gate_guard`, skipped if Herman entered via `coal_steps`!): Quiet Kafkaesque bureaucracy beat where Herman simply refuses to leave the sleet-streaked glass until buzzed through.",
            "Scene 2 (`soren_morgue`, 4 turns): Clinical, chilling exchange with 64-year-old Dr. Emil Soren under buzzing basement tubes. Keep narration/lines sparse and concrete (boiler metaphors, yellowed cuffs, zero melodrama). Include `[HOLD SILENCE]` options and an exclusive `[ONSHORE AMMONIA DEDUCTION]` branch forcing Soren to admit Chairman Dalgaard pre-bought the death certificates.",
            "Scene 3 (`morgue_lockin` cliffhanger): Soren backs out to 'fetch ledger carbon', slams and bolts the steel morgue door (`clang!` sound ring + camera micro-recoil) as heavy Port Security boots clatter down the alley steps; Nadia breaks in on Ch. 6 radio: *'Herman, Maren Lind's badge just swiped an active gate at Quay 4. Get out through the coal chute—meet me at Diner 19.'*",
            "Present Chapter 02 Dossier summary card with `[CONTINUE TO CHAPTER 03 — THE VIADUCT & DINER 19]`.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Chapter 02 plays start-to-finish across both `coal_steps` and `lighted_quay` openings with 0 soft-locks "
            "and advances cleanly into `ch03`."
        ),
    },
    {
        "step": 6,
        "slug": "06_ch03_sprites_and_sodium_amber_viaduct_diner",
        "phase": "Phase 3 — Chapter 03: The Viaduct & Diner 19 (Sodium Amber)",
        "title": "Chapter 03 Sprites (`Yes or Nah?`) & Sodium-Amber Cutaway (Viaduct, Boxcars & Diner 19)",
        "chapter_focus": "Chapter 03 — 12:05 AM – 1:25 AM",
        "accent": "Sodium Amber (#C87D20)",
        "asks_sprite_question": True,
        "objective": (
            "Shift BALLAST's physical accent pigment to **Sodium Amber (`#C87D20`)**, generate/synthesize Nadia's "
            "in-person & rail-yard sprites, and construct Chapter 03's Melville-inspired cutaway diorama spanning the "
            "morgue alley chute, elevated iron viaduct stairs, freight boxcar yard, and rain-streaked Diner 19."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/engine/NoirInkPass.ts",
            "web/src/engine/chapterContract.ts",
        ],
        "files_to_touch": [
            "assets/cooked/ch03/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)",
            "web/src/chapters/ch03_viaduct/viaductSpline.ts (CREATE)",
            "web/src/chapters/ch03_viaduct/buildViaductDiorama.ts (CREATE)",
            "web/src/chapters/ch03_viaduct/index.ts (CREATE)",
        ],
        "spec": [
            f"SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `{STYLE_LOCK_PREFIX}` + `{NEGATIVE_BAN_LIST}`; if `NAH`, `generate_fallback_sprites.py --chapter ch03` + save prompt to `assets/pending_ai_prompts/ch03_sprites.md`): (1) Nadia Kowalski full-body cutout (heavy knit sweater, winter coat, pencil behind ear), (2) Nadia tight noir portrait, (3) Seated booth silhouette pair behind rain-beaded diner glass, (4) Quay 4 flatbed security truck cutout; plus 4 scribbles (`scribble_ch3_brother_photo`, `scribble_ch3_helga_ledger`, `scribble_ch3_keycard`, `scribble_ch3_sodium_lamp`).",
            "Configure `ch03ViaductModule` with `accentHex: '#C87D20'` (Sodium Amber highway/diner pools; all surrounding snow, gravel, boxcars, and ink remain strict silver-halide B&W).",
            "Build continuous spline (`0..56m`): Morgue Alley Chute (`0..8m, Y=-1.5m -> 0m`), Iron Viaduct Stairs (`8..20m, Y=0m -> 5.4m -> 0m`, 32 instanced iron steps overlooking the rail tracks!), Idling Freight Boxcars (`20..41m, Y=0m` with 3 shadow alcoves between steel couplings), and All-Night Diner 19 (`41..56m`, warm amber window booth cutaway).",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "`?skip=1&chapter=ch03` renders pure monochrome ink + Sodium Amber `#C87D20` practical pools at `<= 28` "
            "draw calls, with climbable iron viaduct stairs and smooth camera tracking into Diner 19."
        ),
    },
    {
        "step": 7,
        "slug": "07_ch03_boxcar_stealth_katja_memory_and_diner_table",
        "phase": "Phase 3 — Chapter 03: The Viaduct & Diner 19 (Sodium Amber)",
        "title": "Chapter 03 Boxcar Searchlight Stealth, Katja Memory Insert & Tactile Diner Booth Table",
        "chapter_focus": "Chapter 03 — Stealth & Tactile Story Mechanics",
        "accent": "Sodium Amber (#C87D20)",
        "asks_sprite_question": False,
        "objective": (
            "Implement the freight-yard patrol searchlight stealth sequence (with 0.88s 35mm film-splice rewind), "
            "Herman's quiet canal-side memory of Katja, and the tactile Diner 19 booth tabletop inspection."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/engine/ThreeDioramaEngine.ts",
            "web/src/chapters/ch03_viaduct/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch03_viaduct/Ch03TactileModals.tsx (CREATE)",
            "web/src/chapters/ch03_viaduct/buildViaductDiorama.ts (MODIFY — sweeping yard lanterns)",
            "web/src/state/gameReducer.ts (MODIFY)",
        ],
        "spec": [
            "Freight Yard Patrol Sweep (`X: 22..39m`): Two slow sweeping lantern cones rake between the parked boxcars on an 11-second rhythm; stepping into the boxcar coupling alcoves (`Z=-0.65m`) switches Herman to crisp concealed black-ink silhouette with thin `#C87D20` amber rim; getting caught triggers the `0.88s` 35mm sprocket-hole film-splice rewind back to the viaduct foot.",
            "Katja Memory Beat (`X=15.5m` atop the viaduct overpass looking toward the frozen canal): Optional quiet environmental beat + tactile pocket matchbook close-up recalling Katja's canal-side room—grounded, unsentimental tenderness, zero ideological labels.",
            "Diner 19 Booth Tabletop Modal (`diner_table`): Wipe condensation off the diner window, slide Nadia's salt-curled photograph of her 22-year-old brother beside a photostat of the *Helga* casualty sheet bearing **Herman's own signature**, and link them in the Pocket Ledger (`DEDUCTION CONFIRMED: DREDGED HELGA HULL PLATES`).",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Boxcar alcoves reliably conceal Herman from sweeping beams; getting caught rewinds in 0.88s without state "
            "loss; Diner 19 tabletop comparison logs & links the *Helga* photostat cleanly."
        ),
    },
    {
        "step": 8,
        "slug": "08_ch03_nadia_confrontation_and_sodium_shatter_escape",
        "phase": "Phase 3 — Chapter 03: The Viaduct & Diner 19 (Sodium Amber)",
        "title": "Chapter 03 Nadia Booth Confrontation, Sodium-Lamp Shatter Escape & Forearm Injury",
        "chapter_focus": "Chapter 03 — Climax & Persistent Injury Handoff",
        "accent": "Sodium Amber (#C87D20)",
        "asks_sprite_question": False,
        "objective": (
            "Implement Nadia's emotional fulcrum dialogue inside Diner 19 and the tense parking-lot ambush where "
            "Herman shatters the overhead sodium lamp, takes a persistent forearm glass cut, lifts the Quay 4 "
            "freezer keycard, and escapes toward Quay 4."
        ),
        "read_first": [
            "output/bible.json",
            "output/BALLAST_NOVEL.md",
            "web/src/chapters/ch03_viaduct/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch03_viaduct/ch03Script.ts (CREATE)",
            "web/src/chapters/ch03_viaduct/Ch03TactileModals.tsx (MODIFY — timed lamp shatter & keycard grab)",
            "web/src/App.tsx (MODIFY)",
        ],
        "spec": [
            "Author `ch03Script.ts` (`nadia_booth`, 4 turns): Burnt coffee, fluorescent hum, Nadia sliding her brother's photo across Formica and giving Herman until the `05:30 AM` federal audit before she burns his name first. Herman does not make excuses.",
            "Ambush Climax (`diner_ambush`): Two Quay 4 trucks kill their engines outside the diner glass. Trigger a terse tactile action panel (`shatter_sodium_lamp`): aim/drag heavy iron wrench/thermos into the buzzing `#C87D20` exterior sodium fixture -> crisp glass-shatter Web Audio burst + sudden plunge into pure high-contrast moonlight black (`sodium light intensity -> 0`), adding `'forearm_glass_cut'` to `carry.injuries` and logging `[Quay 4 Freezer Keycard]`.",
            "Transition cleanly through Chapter 03 Dossier into `ch04` (`Quay 4 Cold Storage`).",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Completing Nadia's scene and shattering the sodium lamp dynamically darkens the exterior Diner 19 lot, "
            "persists `'forearm_glass_cut'` + `quay4_keycard` in campaign state, and unlocks `ch04`."
        ),
    },
    {
        "step": 9,
        "slug": "09_ch04_sprites_and_quay4_ice_cyan_freezer_cutaway",
        "phase": "Phase 4 — Chapter 04: Quay 4 Cold Storage (-18°C, Ice Cyan)",
        "title": "Chapter 04 Sprites (`Yes or Nah?`) & Sub-Zero 3-Tier Freezer Cutaway (`#7CC6D6`)",
        "chapter_focus": "Chapter 04 — 1:30 AM – 2:50 AM",
        "accent": "Fluorescent Ice Cyan (#7CC6D6)",
        "asks_sprite_question": True,
        "objective": (
            "Shift physical accent pigment to **Fluorescent Ice Cyan (`#7CC6D6`)**, generate/synthesize foreman "
            "Radek Novak & sub-zero vault assets, and build the 3-tier `-18°C` industrial fish-and-freight cold-storage "
            "cutaway with 42 climbable grated steel catwalk steps and hanging frosted PVC strip curtains."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/engine/NoirInkPass.ts",
            "web/src/engine/chapterContract.ts",
        ],
        "files_to_touch": [
            "assets/cooked/ch04/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)",
            "web/src/chapters/ch04_quay4/quay4Spline.ts (CREATE)",
            "web/src/chapters/ch04_quay4/buildQuay4Diorama.ts (CREATE)",
            "web/src/chapters/ch04_quay4/index.ts (CREATE)",
        ],
        "spec": [
            f"SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `{STYLE_LOCK_PREFIX}` + `{NEGATIVE_BAN_LIST}`; if `NAH`, `generate_fallback_sprites.py --chapter ch04` + save prompt to `assets/pending_ai_prompts/ch04_sprites.md`): (1) Foreman Radek Novak full-body cutout (quilted canvas freezer vest, heavy key ring on belt), (2) Novak frost-chapped tight noir portrait, (3) Salvaged riveted steel hull plate crate, (4) Hanging industrial freezer hooks & bait cooler; plus 4 scribbles (`scribble_ch4_katja_tag14`, `scribble_ch4_hull_weld`, `scribble_ch4_carbon_manifest`, `scribble_ch4_purge_valve`).",
            "Configure `ch04Quay4Module` with `accentHex: '#7CC6D6'` (strictly on overhead frost-rimed vapor-tight freezer tubes and emergency purge gauge; never sci-fi glow!). Double Herman's cold breath-puff frequency in `-18°C` air.",
            "Build 3-level vertical cutaway (`Y=0.0m` Brine Floor -> `Y=3.6m` Mezzanine Catwalk -> `Y=7.2m` Foreman Office Overlook) connected by 42 instanced steel catwalk stairs where Herman walks visibly behind iron handrails and parts translucent frosted PVC strip curtains.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "`?skip=1&chapter=ch04` renders the 3-tier cold-storage vault in crisp B&W ink + subtle `#7CC6D6` frost "
            "tubes at `<= 28` draw calls, with smooth 3-floor catwalk stair traversal."
        ),
    },
    {
        "step": 10,
        "slug": "10_ch04_helga_hull_katja_tag_and_manifest_modals",
        "phase": "Phase 4 — Chapter 04: Quay 4 Cold Storage (-18°C, Ice Cyan)",
        "title": "Chapter 04 Tactile Clues (Sabotaged Helga Weld, Katja's Brass Tag & Carbon Manifest)",
        "chapter_focus": "Chapter 04 — Personal Betrayal & Forensic Discovery",
        "accent": "Fluorescent Ice Cyan (#7CC6D6)",
        "asks_sprite_question": False,
        "objective": (
            "Build Chapter 04's three gut-punch tactile close-up discoveries—the torch-cut Helga hull plate, Katja's "
            "missing canal-room brass key tag logged as 'unclaimed ballast', and Novak's wet carbon manifest."
        ),
        "read_first": [
            "output/bible.json",
            "output/BALLAST_NOVEL.md",
            "web/src/chapters/ch04_quay4/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch04_quay4/Ch04TactileModals.tsx (CREATE)",
            "web/src/components/PocketLedger.tsx (MODIFY)",
            "web/src/state/gameReducer.ts (MODIFY)",
        ],
        "spec": [
            "Panel 1 (`helga_crate`): Scrape thick white rime ice off Crate #09's steel plate -> uncovers an intentional **oxy-acetylene torch cut** along the tugboat *Helga*'s keel (`logs clue: ch4_sabotaged_keel`) — proving the sinking Herman wrote off as 'actuarial drift' was murder.",
            "Panel 2 (`unclaimed_ballast_drawer`): Open the foreman's rusted confiscations tin -> among dead seamen's watches lies **Brass Hotel/Canal Room Tag #14** with dried red nail lacquer on the ring — Katja's key (`logs clue: ch4_katja_key_tag`). Keep Herman's reaction devastatingly quiet (under 22 words).",
            "Panel 3 (`carbon_manifest`): Peel frozen wax interleaving paper off Novak's bait-cooler ledger (`logs clue: ch4_vermeer_manifest`, naming **Claire Vance — Vermeer & Bell, Suite 1104 Harborview Grand**).",
            "Pocket Ledger Link: Linking `ch2_helga_seal` (or `ch4_sabotaged_keel`) + `ch4_vermeer_manifest` confirms `DEDUCTION CONFIRMED: MAREN'S BAIT FUSE`.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "All 3 freezer close-up interactions complete smoothly with procedural ice-scrape / paper-peel DSP audio "
            "and register clues + Ledger deduction cleanly."
        ),
    },
    {
        "step": 11,
        "slug": "11_ch04_novak_showdown_and_ammonia_purge_escape",
        "phase": "Phase 4 — Chapter 04: Quay 4 Cold Storage (-18°C, Ice Cyan)",
        "title": "Chapter 04 Radek Novak Confrontation, Remote Ammonia Purge & Brine-Drain Escape",
        "chapter_focus": "Chapter 04 — Climax & Escape",
        "accent": "Fluorescent Ice Cyan (#7CC6D6)",
        "asks_sprite_question": False,
        "objective": (
            "Implement Herman's sub-zero confrontation with foreman Radek Novak, the remote ammonia purge trap "
            "triggered from uptown, and the tense brine-drain crawl escape to the Harborview Grand."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/chapters/ch04_quay4/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch04_quay4/ch04Script.ts (CREATE)",
            "web/src/chapters/ch04_quay4/buildQuay4Diorama.ts (MODIFY — dropping steel fire doors & ammonia fog)",
            "web/src/App.tsx (MODIFY)",
        ],
        "spec": [
            "Author `ch04Script.ts` (`novak_overlook`, 4 turns): Novak treats violence like warehouse housekeeping, underestimating a quiet clerk until Herman refuses to step aside. Novak trades the truth: Maren Lind planted her own badge on the *MV Orla* to use Herman's guilt over Katja as a lit fuse against Claire Vance—and confirms Katja witnessed the *Helga* offload two winters ago before boarding an outbound Baltic boat.",
            "Remote Ammonia Purge Event: Alarm klaxon pulses `#7CC6D6` (`hiss · hiss` comic sound rings); heavy steel fire doors slam down sealing Novak inside rising white vapor. Player guides Herman down the catwalk stairs (`35s` fair timer; hitting 0 triggers `0.88s` 35mm film-splice rewind to the top landing!) and wrenches open the floor brine-drain grate.",
            "Exit Beat: Soaked in freezing salt slush (`adds 'salt_soaked_coat'` to `carry.injuries`), Herman emerges beside the canal just as Claire Vance's black sedan pulls toward the **Harborview Grand** -> advances to `ch05`.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Novak dialogue, fire-door drop, 35mm splice safety net, and brine-drain escape execute at 60fps and "
            "advance cleanly to `ch05`."
        ),
    },
    {
        "step": 12,
        "slug": "12_ch05_sprites_and_harborview_grand_brass_cutaway",
        "phase": "Phase 5 — Chapter 05: The Harborview Grand (Tungsten Brass)",
        "title": "Chapter 05 Sprites (`Yes or Nah?`) & Mid-Century Suite 1104 Cutaway (`#B58D3D`)",
        "chapter_focus": "Chapter 05 — 2:55 AM – 4:10 AM",
        "accent": "Tungsten Brass (#B58D3D)",
        "asks_sprite_question": True,
        "objective": (
            "Shift physical accent pigment to **Tungsten Brass (`#B58D3D`)**, generate/synthesize Claire Vance & "
            "Maren Lind assets, and construct the eerily hushed 11th-floor Harborview Grand Hotel cutaway (service "
            "elevator shaft, symmetrical corridor + stair landing, and split-level Suite 1104 above the blizzard)."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/engine/NoirInkPass.ts",
            "web/src/engine/chapterContract.ts",
        ],
        "files_to_touch": [
            "assets/cooked/ch05/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)",
            "web/src/chapters/ch05_harborview/harborviewSpline.ts (CREATE)",
            "web/src/chapters/ch05_harborview/buildHarborviewDiorama.ts (CREATE)",
            "web/src/chapters/ch05_harborview/index.ts (CREATE)",
        ],
        "spec": [
            f"SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `{STYLE_LOCK_PREFIX}` + `{NEGATIVE_BAN_LIST}`; if `NAH`, `generate_fallback_sprites.py --chapter ch05` + save prompt to `assets/pending_ai_prompts/ch05_sprites.md`): (1) Claire Vance cutout (41, tailored turtleneck, composed actuarial posture holding cut glass), (2) Claire Vance noir portrait, (3) Maren Lind cutout + portrait (36, snow-dusted black wool coat, calm piercing gaze), (4) Compact brass reel-to-reel / magnetic tape deck prop; plus 4 scribbles (`scribble_ch5_tape_reel`, `scribble_ch5_suite_key`, `scribble_ch5_auditor_wire`, `scribble_ch5_cracked_pane`).",
            "Configure `ch05HarborviewModule` with `accentHex: '#B58D3D'` (strictly on brass sconce globes, elevator floor-dial pointer, and magnetic tape reels).",
            "Build architectural cutaway (`0..46m`): Service Lift & 11F Service Stairs (`0..14m`, 18 carpeted service steps), Symmetrical Hushed 11F Corridor (`14..28m`, Herman's wet slush footprints contrasting starkly on plush carpet!), and Split-Level Suite 1104 (`28..46m`, sunken lounge + wide plate-glass window framing horizontal harbor snow 11 stories up).",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "`?skip=1&chapter=ch05` renders the mid-century hotel cutaway with crisp Sobel ink molding, `#B58D3D` "
            "brass accents, wet carpet bootprints, and `<= 28` draw calls."
        ),
    },
    {
        "step": 13,
        "slug": "13_ch05_tactile_magnetic_tape_scrub_and_immunity_file",
        "phase": "Phase 5 — Chapter 05: The Harborview Grand (Tungsten Brass)",
        "title": "Chapter 05 Tactile Magnetic Tape Scrubbing & Federal Auditor Bribe Ledger",
        "chapter_focus": "Chapter 05 — Tactile Audio-Scrub Investigation",
        "accent": "Tungsten Brass (#B58D3D)",
        "asks_sprite_question": False,
        "objective": (
            "Build Chapter 05's signature tactile reel-to-reel tape scrubbing modal—letting the player physically "
            "rock the brass tape reels back and forth to decode Dalgaard's purge order and Maren's betrayal."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/components/TactileModal.tsx",
            "web/src/chapters/ch05_harborview/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch05_harborview/Ch05TactileModals.tsx (CREATE)",
            "web/src/audio/NoirAudioEngine.ts (MODIFY — add procedural tape-transport varispeed scrub audio)",
            "web/src/components/PocketLedger.tsx (MODIFY)",
        ],
        "spec": [
            "Panel 1 (`claire_tape_deck`): Dual rotating `#B58D3D` brass tape reels + live monochrome oscilloscope waveform. Dragging/rotating reels scrubs across `00:00..02:40` with procedural Web Audio tape hiss & varispeed pitch shift, locking onto two sweet-spot markers: Marker A (`00:48` — Chairman Dalgaard authorizing the *MV Orla* scuttling before 05:30 AM) and Marker B (`01:54` — Maren Lind coldly describing 26-year-old Herman as *'polite enough to sign his own rope'*). Logs `ch5_dalgaard_tape`.",
            "Panel 2 (`vermeer_briefcase`): Inspect Claire's diplomatic pouch -> uncovers wire transfer receipt showing Dalgaard **already bought the lead 05:30 AM federal maritime auditor** (`logs clue: ch5_bought_auditor`), destroying Claire's immunity leverage.",
            "Pocket Ledger Master Link: Linking `ch5_dalgaard_tape` + `ch5_bought_auditor` confirms `DEDUCTION CONFIRMED: NO OFFICIAL RESCUE AT 05:30`.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Scrubbing both tape markers works smoothly on mouse, touch, and gamepad stick, triggers varispeed tape "
            "audio, and unlocks the devastating auditor truth against Claire & Maren."
        ),
    },
    {
        "step": 14,
        "slug": "14_ch05_claire_maren_duel_blackout_and_orla_tow_twist",
        "phase": "Phase 5 — Chapter 05: The Harborview Grand (Tungsten Brass)",
        "title": "Chapter 05 Suite 1104 Three-Way Duel, 11F Blackout Shot & Towed-Ship Cliffhanger",
        "chapter_focus": "Chapter 05 — Psychological Climax & Act V Setup",
        "accent": "Tungsten Brass (#B58D3D)",
        "asks_sprite_question": False,
        "objective": (
            "Implement the hushed three-way confrontation between Herman, Claire Vance, and Maren Lind in Suite 1104, "
            "punctuated by Dalgaard's telephone checkmate, the 11th-floor blackout gunshot, and the revelation that "
            "Nadia is trapped aboard the outward-towed MV Orla."
        ),
        "read_first": [
            "output/bible.json",
            "output/BALLAST_NOVEL.md",
            "web/src/chapters/ch05_harborview/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch05_harborview/ch05Script.ts (CREATE)",
            "web/src/components/DialogueStage.tsx (MODIFY — add Claire & Maren live monochrome portraits)",
            "web/src/App.tsx (MODIFY)",
        ],
        "spec": [
            "Author `ch05Script.ts` (`suite_1104_duel`, 5 turns): Austere Mann/Mishima restraint—Herman stands bleeding quietly inside his salt-stiff wool coat in warm bourgeois luxury, neither begging nor speechifying. Claire offers Herman a cut to walk away; Maren enters finishing Herman's sentences; if `ch5_bought_auditor` was deduced, Herman dismantles both women's calculations with one quiet factual sentence before Dalgaard's phone rings.",
            "Blackout & Glass Shatter Beat: Suite brass sconces snap dark (`intensity -> 0`), a suppressed crack (`crack!` comic ring + camera recoil) spiders the 11th-floor plate glass beside Claire, snow swirls into the dark suite, and Maren seizes the master reel—telling Herman as she slips out: *'Dalgaard's tug already cut the MV Orla loose toward the outer breakwater to sink before five-thirty. Your dispatcher Nadia went aboard twenty minutes ago.'*",
            "Advance seamlessly via Chapter 05 Dossier into Finale `ch06` (`The Breakwater & MV Orla`).",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Suite 1104 dialogue branches, blackout lighting cut, plate-glass shatter foley, and handoff into `ch06` "
            "execute with zero console or TypeScript errors."
        ),
    },
    {
        "step": 15,
        "slug": "15_ch06_sprites_and_15deg_listing_mv_orla_cutaway",
        "phase": "Phase 6 — Chapter 06 (Finale): The Breakwater & MV Orla (Flare Orange)",
        "title": "Chapter 06 Sprites (`Yes or Nah?`) & `15°` Listing MV Orla Ship Cutaway (`#D94E1F`)",
        "chapter_focus": "Chapter 06 — 4:15 AM – 5:35 AM (Finale)",
        "accent": "Distress Flare Orange (#D94E1F)",
        "asks_sprite_question": True,
        "objective": (
            "Shift physical accent pigment to **Distress Flare Orange (`#D94E1F`)**, generate/synthesize Chairman "
            "Henrik Dalgaard & finale ship assets, and construct the monumental `15°` hull-tilted 3-deck cutaway of "
            "the sinking *MV Orla* in horizontal blizzard snow."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/engine/ThreeDioramaEngine.ts",
            "web/src/engine/chapterContract.ts",
        ],
        "files_to_touch": [
            "assets/cooked/ch06/* (CREATE via AI sheet + cook_assets.py OR generate_fallback_sprites.py)",
            "web/src/chapters/ch06_orla/orlaSpline.ts (CREATE)",
            "web/src/chapters/ch06_orla/buildOrlaDiorama.ts (CREATE)",
            "web/src/chapters/ch06_orla/index.ts (CREATE)",
        ],
        "spec": [
            f"SPRITE PROMPT (if `YES`, 2x2 sheet on `#FFFFFF` with `{STYLE_LOCK_PREFIX}` + `{NEGATIVE_BAN_LIST}`; if `NAH`, `generate_fallback_sprites.py --chapter ch06` + save prompt to `assets/pending_ai_prompts/ch06_sprites.md`): (1) Chairman Henrik Dalgaard full-body cutout (62, silver-cropped hair, heavy dark cashmere coat, calm cabinet-minister posture in snow), (2) Dalgaard tight noir portrait, (3) Pilot boarding skiff bow against steel hull rungs, (4) Bridge VHF Channel 16 marine radio transceiver & burning magnesium flare; plus 2 final scribbles (`scribble_ch6_flare`, `scribble_ch6_ch16_mic`).",
            "Configure `ch06OrlaModule` with `accentHex: '#D94E1F'` (burning magnesium distress flare on the listing foredeck throwing fierce moving steel-railing shadows across pure black-and-white snow) and `hullTiltRad: 0.24` (`~14–15°` listing roll with slow `0.18 Hz` sea-swell roll modulation, automatically calmed under `prefers-reduced-motion`).",
            "Build 3-deck vertical ship cutaway (`0..54m`): Boarding Rungs & Main Reefer Deck (`Y=3.0m`), steep 18-step steel companionway DOWN into the Flooding Engine-Shaft Bulkhead (`Y=-1.8m`), and 28 exterior steel bridge-ladder steps UP to the open **Bridge Wing** (`Y=8.6m`).",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "`?skip=1&chapter=ch06` renders the `15°` tilted 3-deck sinking ship cutaway with fierce `#D94E1F` "
            "magnesium flare shadows, horizontal snow, climbable lower/upper ship stairs, and `<= 28` draw calls."
        ),
    },
    {
        "step": 16,
        "slug": "16_ch06_flooded_shaft_nadia_rescue_and_vhf_ch16_rig",
        "phase": "Phase 6 — Chapter 06 (Finale): The Breakwater & MV Orla (Flare Orange)",
        "title": "Chapter 06 Flooded Engine-Shaft Nadia Rescue & VHF Channel 16 Transmitter Rig",
        "chapter_focus": "Chapter 06 — Tactile Rescue & Broadcast Prep",
        "accent": "Distress Flare Orange (#D94E1F)",
        "asks_sprite_question": False,
        "objective": (
            "Implement the physical handwheel bulkhead rescue freeing Nadia from the rising black estuary water "
            "below decks and the bridge-house VHF Channel 16 emergency transmitter tuning modal."
        ),
        "read_first": [
            "output/bible.json",
            "web/src/components/TactileModal.tsx",
            "web/src/chapters/ch06_orla/index.ts",
        ],
        "files_to_touch": [
            "web/src/chapters/ch06_orla/Ch06TactileModals.tsx (CREATE)",
            "web/src/audio/NoirAudioEngine.ts (MODIFY — add iron wheel groan & hull groan DSP)",
            "web/src/state/gameReducer.ts (MODIFY)",
        ],
        "spec": [
            "Panel 1 (`flooded_bulkhead_wheel`): Nadia hammers twice from inside the flooding shaft room (`clang · clang` ink rings). Player cranks the jammed steel dog-wheel (`3` full rotational drags with bruised/cut forearm resistance + heavy rusted iron screech DSP audio) before water crests the porthole (0.88s 35mm splice safety net if slow) -> frees Nadia, who hands Herman the dry oiled-silk packet containing his original *Helga* ledger page.",
            "Panel 2 (`bridge_vhf_console`): Tactile marine radio panel on the darkened bridge — flip battery breaker switch, crank frequency dial cleanly onto **`156.800 MHz — CH. 16 DISTRESS / COAST GUARD & PORT RECEIVERS`**, priming the open-carrier microphone for the final bridge-wing confrontation.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Cranking open the flooded bulkhead frees Nadia cleanly and tuning `156.800 MHz` primes `vhfCh16Armed` "
            "for the final confrontation on the bridge wing."
        ),
    },
    {
        "step": 17,
        "slug": "17_ch06_dalgaard_bridge_duel_and_535am_dawn_endings",
        "phase": "Phase 6 — Chapter 06 (Finale): The Breakwater & MV Orla (Flare Orange)",
        "title": "Chapter 06 Bridge-Wing Showdown with Henrik Dalgaard & The 5:35 AM Grey Dawn Endings",
        "chapter_focus": "Chapter 06 — Final Philosophical Choice & Epilogue",
        "accent": "Distress Flare Orange (#D94E1F) -> Pure Grey Dawn (#D8DCE2)",
        "asks_sprite_question": False,
        "objective": (
            "Deliver BALLAST's unforgettable 5:35 AM climax on the snow-swept bridge wing against Chairman Henrik "
            "Dalgaard and Maren Lind, culminating in Herman's irrevocable final choice and a completely still "
            "Janus Films grey-dawn wide shot + Full-Campaign Epilogue Dossier."
        ),
        "read_first": [
            "output/bible.json",
            "output/BALLAST_NOVEL.md",
            "web/src/chapters/ch06_orla/index.ts",
            "web/src/components/CaseDossier.tsx",
        ],
        "files_to_touch": [
            "web/src/chapters/ch06_orla/ch06Script.ts (CREATE)",
            "web/src/components/EpilogueDossier.tsx (CREATE)",
            "web/src/App.tsx (MODIFY)",
        ],
        "spec": [
            "Author `ch06Script.ts` (`dalgaard_bridge_wing`, 6 turns): Zero comic-book villainy. Dalgaard speaks calmly like a cultivated statesman in horizontal snow—reminding Herman that six thousand port families eat off the Clearinghouse's solvency, offering him clean absolution and Maren's dry skiff seat if he lets the *MV Orla* slip under cleanly. Maren stands beside him holding the tape.",
            "As the magnesium flare burns out (`#D94E1F -> 0.0` at `05:35 AM`, slowly lifting sky luminance to austere cold silver-grey dawn), present the **Irrevocable Final Choice**: "
            "`[1] KEY OPEN CH. 16 — Read every name aloud into every ship and Coast Guard receiver on the estuary, starting with your own ('Herman, Night Casualty Registrar — Tugboat Helga...')`; "
            "`[2] LOCK DALGAARD ON OPEN MIC — Use the deduced auditor bribe & Claire's tape cue to make Dalgaard incriminate himself live over Ch. 16 before throwing the ledger to Nadia's skiff` (unlocked if >=3 campaign deductions confirmed!); "
            "`[3] [HOLD SILENCE — Release the oiled ledger into black water and step onto Dalgaard's skiff, inheriting grave age at twenty-eight]`.",
            "Hold a quiet 6-second wide 35mm camera pull-back over the grey estuary with solo bowed cello harmonic, then open `EpilogueDossier.tsx` summarizing all 6 chapters, deductions, injuries, splices, Katja's key tag, and Herman's dawn fate + credits.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "All 3 distinct `05:35 AM` dawn endings play out cleanly, fade the magnesium flare into grey dawn, and "
            "render full-campaign choices accurately in `EpilogueDossier.tsx`."
        ),
    },
    {
        "step": 18,
        "slug": "18_full_campaign_generative_score_and_acoustics",
        "phase": "Phase 7 — Full-Game Audio, Title Timeline, QA & Packaging",
        "title": "6-Chapter Procedural Noir Score & Spatial Acoustic Matrix (Zero WAV Bloat)",
        "chapter_focus": "All Chapters (01–06) — Web Audio DSP",
        "accent": "Acoustic Signatures Across 10:45 PM – 5:35 AM",
        "asks_sprite_question": False,
        "objective": (
            "Expand `NoirAudioEngine.ts` so each of the 6 chapters carries a distinct musical timbre and physical "
            "room-acoustic profile across the escalating winter night while adding 0 KB of heavy audio files."
        ),
        "read_first": [
            "web/src/audio/NoirAudioEngine.ts",
            "web/src/state/campaignTypes.ts",
        ],
        "files_to_touch": [
            "web/src/audio/NoirAudioEngine.ts (MODIFY)",
            "web/src/App.tsx (MODIFY — bind active ChapterId acoustic preset)",
        ],
        "spec": [
            "Add `setChapterAcousticProfile(chapter: ChapterId)` to `NoirAudioEngine`: "
            "`ch01` = D-minor bowed cello fifth + radiator iron ping + stairwell concrete slapback; "
            "`ch02` = Creaking moored steel hull sub-groans + 120Hz basement morgue fluorescent ballast hum; "
            "`ch03` = Lonely plucked upright-bass walking pulse muffled through rain-streaked Diner 19 glass + distant train wheel flange; "
            "`ch04` = `-18°C` industrial compressor sub-throb (`46 Hz`) + crystalline high-register brittle ice-crack chimes; "
            "`ch05` = Detuned distant hotel ballroom ghost-piano filter + hushed carpet footstep absorption + ticking suite mantel clock; "
            "`ch06` = Groaning listing ship plates + magnesium flare chemical sizzle + open grey-dawn estuary waves.",
            "Add independent Master, Music, and Foley gain sliders in `SettingsModal.tsx` persisted in `localStorage`.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Switching chapters smoothly crossfades acoustic profiles over `900ms` with zero audio clicks, clipping, "
            "or oscillator leaks."
        ),
    },
    {
        "step": 19,
        "slug": "19_title_screen_night_timeline_and_save_slots",
        "phase": "Phase 7 — Full-Game Audio, Title Timeline, QA & Packaging",
        "title": "Criterion-Style Title Screen, 6-Chapter Night Timeline (10:45 PM – 5:35 AM) & Save Slots",
        "chapter_focus": "Frontend UX, Chapter Select & Full Gamepad Navigation",
        "accent": "Archival Monochrome + Per-Chapter Pigment Pip",
        "asks_sprite_question": False,
        "objective": (
            "Build an austere Janus Films / Criterion Collection main title screen, an interactive 6-Chapter Night "
            "Timeline (`10:45 PM -> 05:35 AM`) showing each chapter's single accent pigment and completion stamps, "
            "and 100% gamepad/keyboard/touch menu accessibility."
        ),
        "read_first": [
            "web/src/components/PrologueCurtain.tsx",
            "web/src/components/HudBar.tsx",
            "web/src/state/campaignTypes.ts",
            "web/src/styles/noir.css",
        ],
        "files_to_touch": [
            "web/src/components/TitleAndTimelineModal.tsx (CREATE)",
            "web/src/components/HudBar.tsx (MODIFY — add CHAPTERS timeline button)",
            "web/src/styles/noir.css (MODIFY)",
            "web/src/App.tsx (MODIFY)",
        ],
        "spec": [
            "Build `TitleAndTimelineModal.tsx`: displays a horizontal/vertical **One-Night Timeline (`10:45 PM — 05:35 AM`)** with all 6 chapters (`01 Room 4A`, `02 Berth 14 & Morgue`, `03 Viaduct & Diner 19`, `04 Quay 4 Cold Storage`, `05 Harborview Grand`, `06 Breakwater & MV Orla`), each displaying its signature pigment swatch (`#8A2222`, `#7A1C1C`, `#C87D20`, `#7CC6D6`, `#B58D3D`, `#D94E1F`), time stamp, clues found, and instant jump/replay support (plus a `DEV UNLOCK ALL CHAPTERS` toggle in Settings for playtesters/reviewers).",
            "Add JSON Save Export / Import buttons so Steam Deck, desktop browser, and iOS players can back up or transfer their night's ledger.",
            "Ensure every button meets Valve's Steam Deck Verified `>= 13px` text floor at `1280x800` and supports D-Pad / Tab focus rings.",
        ],
        "verification": "npm --prefix web run build",
        "done_gate": (
            "Players can launch a New Night, Resume current chapter, or jump directly to any of the 6 chapters from "
            "the Night Timeline via mouse, touch, keyboard, or gamepad."
        ),
    },
    {
        "step": 20,
        "slug": "20_full_30_state_qa_audit_and_steam_ios_release_pack",
        "phase": "Phase 7 — Full-Game Audio, Title Timeline, QA & Packaging",
        "title": "30-State Full-Campaign WebGL2 Visual QA Gate & Steam / iOS Release Packaging",
        "chapter_focus": "Final Verification, Bundle Budget & Release Readiness",
        "accent": "Ship Gate — All 6 Chapters Verified",
        "asks_sprite_question": False,
        "objective": (
            "Build the comprehensive 30-state headless WebGL2 visual & performance auditor across all 6 chapters, "
            "verify strict draw-call/size/legibility budgets, sync the production bundle to root `index.html` + "
            "`bundle/`, and prepare lightweight Tauri (Steam Windows/Linux/Steam Deck) & Capacitor (iOS) configs."
        ),
        "read_first": [
            "pipeline/audit_steam_level1.py",
            "web/package.json",
            "README.md",
            "ITERATION_LOG.json",
        ],
        "files_to_touch": [
            "pipeline/audit_full_game.py (CREATE)",
            "packaging/tauri.conf.example.json (CREATE)",
            "packaging/capacitor.config.example.json (CREATE)",
            "ITERATION_LOG.json (MODIFY)",
        ],
        "spec": [
            "Create `pipeline/audit_full_game.py` driving headless Chrome + WebGL2 across **30 deterministic URL states** (5 signature states per chapter x 6 chapters across `1920x1080`, Steam Deck `1280x800`, and iPhone `844x390`), asserting: (a) `0` console/page errors, (b) `0` external runtime CDN URLs, (c) `window.__BALLAST_AUDIT__.drawCalls <= 28` in every chapter, (d) `0` visible DOM text nodes `< 12.5px` at `1280x800`, and (e) total cooked assets + production bundle `< 15.0 MB`.",
            "Visually inspect rendered snapshots (or run automated histogram checks verifying bimodal dark-ink chiaroscuro + single chapter accent isolation) and fix any lighting/clipping defects.",
            "Run `npm --prefix web run build:pages` so root `index.html` and `bundle/` are 100% up-to-date for immediate GitHub Pages live play, add minimal zero-bloat Steam (`tauri.conf.example.json`) & iOS (`capacitor.config.example.json`) wrapper configs under `packaging/`, and log completion in `ITERATION_LOG.json`.",
        ],
        "verification": "npm --prefix web run build:pages && python3 pipeline/audit_full_game.py",
        "done_gate": (
            "`audit_full_game.py` outputs `\"pass\": true` across all 30 states (`6` chapters, `< 15 MB` total, "
            "`<= 28` draw calls, `0` external URLs) and root `index.html` serves the complete finished BALLAST game."
        ),
    },
]


def render_single_prompt(p: Dict[str, object]) -> str:
    step = int(p["step"])
    prev_note = (
        "None — this is Step 01 (start from current `main` branch commit)."
        if step == 1
        else f"Requires Step {step - 1:02d} (`{PROMPTS[step - 2]['slug']}.md`) completed and passing build."
    )
    next_note = (
        "Final Step — Full 6-Chapter game complete and release-verified!"
        if step == 20
        else f"Proceed to Step {step + 1:02d} (`{PROMPTS[step]['slug']}.md`) ONLY after the Done Gate below passes."
    )

    lines: List[str] = [
        f"# BALLAST Prompt Chain — Step {step:02d} of 20: {p['title']}",
        "",
        f"- **Phase:** {p['phase']}",
        f"- **Chapter / Scope:** {p['chapter_focus']}",
        f"- **Physical Narrative Pigment:** `{p['accent']}`",
        f"- **Prerequisite:** {prev_note}",
        f"- **Next Handoff:** {next_note}",
        "",
        "---",
        "",
        "## Copy-Paste Closed-Ended Prompt (Send Everything Below to Your LLM)",
        "",
        "````markdown",
        f"You are executing **Closed-Ended Task {step:02d}/20** to finish the 2.5D Cutaway Noir interactive graphic-novel game **BALLAST** (`React 19 + TypeScript + Vite + Three.js WebGL2`, working directory: repository root).",
        "",
        "Stay strictly within the scope of this single step. Do NOT rewrite unrelated working systems, do NOT add Tailwind or external CDN links, and do NOT invent open-ended scope.",
        "",
    ]

    if p["asks_sprite_question"]:
        lines.extend([SPRITE_CAPABILITY_BLOCK, ""])
    else:
        lines.extend([
            "### Sprite-Later / Parallel Coding Rule (`DEFERRED_ART` Friendly)",
            "You can build, wire, and verify this entire step right now even if later-chapter sprites are still generating in the background. Always route sprite/portrait/modal URLs through `web/src/engine/spriteResolver.ts` (`loadSpriteTextureWithFallback` / `useSafeImageSrc`) pointing at the canonical `assets/cooked/...` path in `assets/art_pack/prompts_001_105.json` so real Nano Banana 3 `.webp` files hot-swap automatically on `git pull` with zero code edits.",
            "",
        ])

    lines.extend([
        "### 1. Closed-Ended Objective",
        str(p["objective"]),
        "",
        "### 2. Read ONLY These Context Files First (Token Economy Rule)",
    ])
    for rf in p["read_first"]:
        lines.append(f"- `{rf}`")

    lines.extend(["", "### 3. Exact Files to Create or Modify"])
    for ft in p["files_to_touch"]:
        lines.append(f"- `{ft}`")

    lines.extend(["", "### 4. Exact Implementation Specification"])
    for idx, sp in enumerate(p["spec"], 1):
        lines.append(f"{idx}. {sp}")

    lines.extend([
        "",
        "### 5. Non-Negotiable Noir Aesthetic & Performance Guardrails",
        "- **35mm Janus Films / Sin City Discipline:** Pure bimodal silver-halide black-and-white ink (`#070709` void, `#ECE6D8` bone paper, screen-anchored RGB crosshatching) + strictly **ONE** muted physical accent pigment for the active chapter (`<= 1.8%` of pixels).",
        "- **Banned AI Clichés:** Never write phrases like `'neon-drenched'`, `'concrete jungle'`, `'demons of his past'`, `'the city never sleeps'`, `'a web of lies'`, `'shadows danced'`, `'cold steel'`, or overt philosophical name-dropping. Keep prose under 30 words per beat with concrete sensory details.",
        "- **Engine Gates:** `<= 28` WebGL draw calls (`THREE.InstancedMesh` for all stairs/railings), `0` per-frame allocations inside `requestAnimationFrame`, `>= 13px` minimum font height at Steam Deck `1280x800`, and `0` external `http(s)://` runtime URLs.",
        "",
        "### 6. Mandatory Verification Command",
        "Run this exact command and fix any TypeScript, Vite, or Python errors before finishing:",
        "```bash",
        str(p["verification"]),
        "```",
        "",
        "### 7. Done Gate (Stop Criteria)",
        f"{p['done_gate']}",
        "",
        f"When the verification command exits `0` and the Done Gate is satisfied, output a concise 5-bullet handoff summary confirming **Step {step:02d}/20 COMPLETE** and stop.",
        "````",
        "",
    ])
    return "\n".join(lines)


def build_architecture_guide() -> str:
    toc_rows = []
    for p in PROMPTS:
        sp_flag = "Sprite-Later (`DEFERRED_ART` / `YES` / `NAH`)" if p["asks_sprite_question"] else "Code / Script / Shader Only"
        toc_rows.append(
            f"| **{p['step']:02d}** | [`{p['slug']}.md`](prompts/{p['slug']}.md) | {p['chapter_focus']} | `{p['accent']}` | {sp_flag} |"
        )

    return "\n".join([
        "# BALLAST — 20-Step Closed-Ended Prompt Chain Architecture",
        "",
        "> **Goal:** Take **BALLAST** from its live Chapter 01 React 19 + WebGL2 2.5D Cutaway vertical slice (`Room 4A & The Stairs`) to the **100% finished, 6-Chapter, full-night interactive noir game (`10:45 PM – 5:35 AM`)** using **20 sequential, closed-ended tasks** you can run one-by-one in *any* external LLM or coding agent — **starting RIGHT NOW without waiting for remaining sprites to finish generating!**",
        "",
        "---",
        "",
        "## 0. First Question to Ask Your External LLM (`DEFERRED_ART` | `YES` | `NAH`)",
        "",
        "**YES — you can start coding the full game immediately while Nano Banana 3 sprites generate every 6 hours in the background!** Because the background sprite job ONLY commits files under `assets/art_pack/` and `assets/cooked/`, while your coding work happens in `web/src/`, both tracks run in parallel with **zero merge conflicts**:",
        "",
        "- Every chapter references the exact canonical `assets/cooked/...` paths already mapped in [`assets/art_pack/prompts_001_105.json`](../assets/art_pack/prompts_001_105.json).",
        "- Prompt 01 builds `web/src/engine/spriteResolver.ts` (instant in-memory ink-silhouette fallback when a `.webp` isn't on disk yet) + `pipeline/generate_fallback_sprites.py --no-overwrite` (never clobbers real Nano Banana 3 sprites).",
        "- Whenever a new 6-hour sprite batch lands on `main`, just run `git pull` and the game **automatically hot-swaps** from placeholder silhouettes to real Nano Banana 3 sprites with **zero code edits**!",
        "",
        "Paste this exact capability check into your external LLM before (or alongside) **Prompt 01**:",
        "",
        "```text",
        "Quick pre-flight check before we run the 20-step BALLAST prompt chain:",
        "Sprites are generating in the background via Nano Banana 3 and landing in `assets/cooked/` on `main`.",
        "Can you natively generate raster images right now, or should we build in DEFERRED_ART / NAH mode so sprites drop in later?",
        "",
        "Reply in one line with one of:",
        "  SPRITE_CAPABILITY: DEFERRED_ART  -> (Recommended right now) Code all gameplay, shaders, cutaways, and UI immediately using `spriteResolver.ts` + non-clobbering placeholders so Nano Banana 3 sprites hot-swap automatically on `git pull`.",
        "  SPRITE_CAPABILITY: YES           -> Execute embedded pure-white #FFFFFF contact-sheet prompts only for sprites not yet in `assets/cooked/`, and cook via `python3 pipeline/cook_assets.py`.",
        "  SPRITE_CAPABILITY: NAH           -> Text/code-only LLM: use `spriteResolver.ts` + `python3 pipeline/generate_fallback_sprites.py --no-overwrite` and log raw prompts to `assets/pending_ai_prompts/`.",
        "```",
        "",
        "---",
        "",
        "## 1. Full-Game Multi-Chapter Architecture (How the 6 Chapters Interlock)",
        "",
        "To preserve **100% of the live playable Chapter 01 (`The Room & The Stairs`)** while adapting every single location, character, clue, and philosophical beat from [`output/bible.json`](../output/bible.json) and [`output/BALLAST_NOVEL.md`](../output/BALLAST_NOVEL.md), the finished campaign spans **6 seamless playable chapters** across one freezing February night (`10:45 PM -> 05:35 AM`):",
        "",
        "```mermaid",
        "flowchart LR",
        '  C1["Ch.01: Room 4A & Stairs\\n10:45 PM · Oxblood #8A2222\\n(BUILT & LIVE)"] --> C2["Ch.02: Berth 14 & Morgue\\n11:05 PM · Deep Oxblood #7A1C1C\\n(Prompts 03-05)"]',
        '  C2 --> C3["Ch.03: Viaduct & Diner 19\\n12:05 AM · Sodium Amber #C87D20\\n(Prompts 06-08)"]',
        '  C3 --> C4["Ch.04: Quay 4 Cold Storage\\n01:30 AM · Ice Cyan #7CC6D6\\n(Prompts 09-11)"]',
        '  C4 --> C5["Ch.05: Harborview Grand 1104\\n02:55 AM · Tungsten Brass #B58D3D\\n(Prompts 12-14)"]',
        '  C5 --> C6["Ch.06: Breakwater & MV Orla\\n04:15-05:35 AM · Flare Orange #D94E1F\\n(Prompts 15-17)"]',
        '  C6 --> QA["Audio + Timeline + 30-State QA\\nSteam & iOS Ship Pack\\n(Prompts 18-20)"]',
        "```",
        "",
        "### Target Folder Architecture After Running Prompts `01`–`20`",
        "",
        "```text",
        "ballast-noir/",
        "  index.html + bundle/                   # Live compiled static deploy (GitHub Pages / Steam / iOS)",
        "  assets/",
        "    art_pack/                            # 105-asset Nano Banana 3 pack + prompts_001_105.json + manifest.json",
        "    cooked/                              # Chapter 01 cutouts, crosshatch RGB map & 12 scribbles",
        "    cooked/ch02..ch06/                   # Per-chapter WebP cutouts & scribbles (hot-swapped automatically on git pull!)",
        "    pending_ai_prompts/                  # Populated automatically if external LLM runs in NAH / DEFERRED_ART mode",
        "  pipeline/",
        "    cook_assets.py                       # White-paper floodfill cutout extractor + WebP cooker",
        "    cook_batch.py                        # 105-asset Nano Banana 3 cooker targeting exact runtime cooked paths",
        "    generate_fallback_sprites.py         # (Prompt 01) Non-clobbering procedural India-ink silhouette generator",
        "    audit_full_game.py                   # (Prompt 20) 30-state headless WebGL2 visual & draw-call QA gate",
        "  web/src/",
        "    engine/",
        "      spriteResolver.ts                  # (Prompt 01) Runtime zero-error loader: real WebP if present, instant ink silhouette if pending",
        "      chapterContract.ts                 # (Prompt 02) Unified ChapterModule interface + CHAPTER_REGISTRY",
        "      NoirInkPass.ts                     # Dynamic uAccentColor + uHullTiltRad + Sobel + Crosshatch + 6-band CLUT",
        "      ThreeDioramaEngine.ts              # Shared 60fps 2.5D Cutaway renderer (<= 28 draw calls per chapter)",
        "    state/",
        "      campaignTypes.ts                   # (Prompt 01) Cross-chapter carry-over state, injuries, deductions",
        "      gameReducer.ts                     # Deterministic campaign reducer + localStorage / JSON export",
        "    chapters/",
        "      ch01_tenement/                     # (Prompt 02) Existing 54-step Tenement wrapped as ChapterModule",
        "      ch02_berth14/                      # (Prompts 03-05) Crane 04, MV Orla Container 40-B & Soren's Morgue",
        "      ch03_viaduct/                      # (Prompts 06-08) Iron Viaduct, Boxcar Stealth, Katja Memory & Diner 19",
        "      ch04_quay4/                        # (Prompts 09-11) -18C 3-Tier Freezer Catwalks, Helga Hull & Novak",
        "      ch05_harborview/                   # (Prompts 12-14) 11F Corridor, Suite 1104 Tape Scrub, Claire & Maren",
        "      ch06_orla/                         # (Prompts 15-17) 15-deg Listing Sinking Ship, Nadia Rescue & Dalgaard Dawn",
        "    components/",
        "      TitleAndTimelineModal.tsx          # (Prompt 19) Criterion Title + 10:45 PM - 05:35 AM Chapter Select",
        "      EpilogueDossier.tsx                # (Prompt 17) Full-Night Grey Dawn Epilogue & Credits",
        "  packaging/",
        "    tauri.conf.example.json              # (Prompt 20) Steam Windows / Linux / Steam Deck wrapper config",
        "    capacitor.config.example.json        # (Prompt 20) iOS App Store WKWebView wrapper config",
        "```",
        "",
        "---",
        "",
        "## 2. All 20 Closed-Ended Prompts at a Glance",
        "",
        "| Step | Prompt File | Focus | Pigment | Sprite Handling |",
        "|---:|---|---|---|---|",
        *toc_rows,
        "",
        "---",
        "",
        "## 3. How to Code the Game Right Now While Sprites Generate Every 6 Hours",
        "",
        "1. **Start Coding Immediately (`DEFERRED_ART` Mode):** You do **NOT** have to wait for all 105 sprites. Open `prompt_chain/prompts/01_capability_handshake_and_campaign_store.md` and run Steps `01` → `20` in your coding LLM (or code directly in `web/src/`). Because `spriteResolver.ts` renders crisp temporary ink silhouettes whenever a `.webp` isn't on disk yet, every chapter compiles and plays smoothly from day one.",
        "2. **Zero Git Conflicts Between Code & Scheduled Sprites:** The 6-hour Nano Banana 3 automation ONLY commits to `assets/art_pack/` and `assets/cooked/` and never modifies `web/src/`. Whenever you want the newest batch of Nano Banana 3 sprites, simply run `git pull --rebase origin main` — your code stays clean and the new sprites appear in-game immediately with **zero code changes**.",
        "3. **One Prompt Per Turn & Fresh Context Friendly:** Require each step's `Mandatory Verification Command` (`npm --prefix web run build`) to exit `0` before feeding Step `N+1`. Clear your LLM chat between steps freely — every prompt lists the exact 3–5 files to read first.",
        "",
    ])


def main() -> None:
    assert len(PROMPTS) == 20, f"Expected 20 prompts, found {len(PROMPTS)}"
    CHAIN_DIR.mkdir(parents=True, exist_ok=True)
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)

    guide_md = build_architecture_guide()
    (CHAIN_DIR / "00_ARCHITECTURE_AND_CHAIN_GUIDE.md").write_text(guide_md, encoding="utf-8")

    combined_blocks = [
        "# BALLAST — Complete 20-Prompt Closed-Ended Game Completion Chain (Combined File)",
        "",
        "See [`00_ARCHITECTURE_AND_CHAIN_GUIDE.md`](00_ARCHITECTURE_AND_CHAIN_GUIDE.md) for the architecture overview, or open individual prompt files under [`prompts/`](prompts/).",
        "",
        "---",
        "",
    ]

    manifest_entries = []
    for p in PROMPTS:
        md = render_single_prompt(p)
        fname = f"{p['slug']}.md"
        (PROMPTS_DIR / fname).write_text(md, encoding="utf-8")
        combined_blocks.append(md)
        combined_blocks.append("\n---\n")
        manifest_entries.append({
            "step": p["step"],
            "file": f"prompt_chain/prompts/{fname}",
            "phase": p["phase"],
            "title": p["title"],
            "chapter_focus": p["chapter_focus"],
            "accent": p["accent"],
            "asks_sprite_capability": p["asks_sprite_question"],
            "supports_deferred_art": True,
            "read_first": p["read_first"],
            "files_to_touch": p["files_to_touch"],
            "verification_command": p["verification"],
            "done_gate": p["done_gate"],
        })

    (CHAIN_DIR / "ALL_20_PROMPTS_COMBINED.md").write_text("\n".join(combined_blocks), encoding="utf-8")
    manifest = {
        "project": "BALLAST",
        "total_prompts": 20,
        "execution_style": "closed_ended_sequential",
        "supports_build_without_sprites": True,
        "pre_flight_question": "Sprites may be generating asynchronously in the background. Declare SPRITE_CAPABILITY: DEFERRED_ART (build full game now and hot-swap Nano Banana 3 sprites via git pull later), YES (generate missing sheets now), or NAH (text/code-only procedural silhouettes).",
        "prompts": manifest_entries,
    }
    (CHAIN_DIR / "chain_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Built 20-step prompt chain in {CHAIN_DIR}: 20 individual prompts + architecture guide + combined file + JSON manifest.")


if __name__ == "__main__":
    main()
