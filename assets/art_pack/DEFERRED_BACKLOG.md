# BALLAST — Deferred Non-Essential Art Backlog (Saved For Way Later)

> **Quota Policy (Updated Dec 31, 2026):** Nano Banana 3 generation quota is reserved **strictly for Essential Movement & Core Gameplay Sprites** (`tier: "essential"`, e.g. Herman locomotion/stairs/actions + cast/enemy walk cycles `#121`–`#132`).
>
> All **60 remaining non-essential static props, extra ledger scribbles, forensic modal plates, 16:9 chapter scene plates, and UI emblems** (`#046`–`#105`) are **intentionally deferred for way later** so we never burn image quota on secondary art while building core gameplay.

## How Nothing Is Lost
- Every deferred asset keeps its **exact archival 35mm India-ink prompt, aspect ratio, and `assets/cooked/` runtime target path** inside [`prompts_all.json`](prompts_all.json) (filtered by `"tier": "deferred_later"` and `"status": "queued"`).
- Meanwhile, Chapters 02–06 can be coded immediately in `DEFERRED_ART` mode using procedural ink placeholders — whenever you decide way later to generate these deferred items, they will hot-swap in automatically with zero code edits.

## How to Resume This Deferred Backlog Way Later
When you want to generate these 60 deferred artworks later:

```bash
# Option A — Run via Gemini API key one-at-a-time (only deferred_later items):
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --tier deferred_later --push-every 10

# Option B — Ask Antigravity in chat:
# "Resume generating the deferred_later items in assets/art_pack/DEFERRED_BACKLOG.md"
```

## Deferred Assets List (60 Saved For Later)

| # | Batch | Asset ID | Type | Chapter | Title | Runtime `assets/cooked/` Target(s) |
|---:|---|---|---|---|---|---|
| `046` | Batch `05` | `prop_helga_crate` | cutout (4:3) | `ch04` | Salvaged Timber Crate Holding Torch-Cut Riveted Helga Hull Plate | `assets/cooked/ch04/helga_hull_crate.webp`, `assets/cooked/props/prop_helga_crate.webp` |
| `047` | Batch `05` | `prop_freezer_hooks` | cutout (3:4) | `ch04` | Hanging Cold-Storage Chain Hooks & Industrial Bait Cooler | `assets/cooked/ch04/freezer_hooks_cooler.webp`, `assets/cooked/props/prop_freezer_hooks.webp` |
| `048` | Batch `05` | `prop_ammonia_manifold` | cutout (3:4) | `ch04` | Rime-Frosted Anhydrous Ammonia Pipe Manifold & Purge Wheel | `assets/cooked/props/prop_ammonia_manifold.webp` |
| `049` | Batch `05` | `prop_freezer_curtains` | cutout (3:4) | `ch04` | Hanging Frost-Scratched PVC Freezer Strip Curtain Frame | `assets/cooked/props/prop_freezer_curtains.webp` |
| `050` | Batch `05` | `prop_brine_grate` | cutout (4:3) | `ch04` | Heavy Iron Cold-Storage Floor Brine Drain Grate | `assets/cooked/props/prop_brine_grate.webp` |
| `051` | Batch `06` | `prop_reel_recorder` | cutout (4:3) | `ch05` | Mid-Century Portable Reel-to-Reel Magnetic Tape Recorder | `assets/cooked/ch05/brass_reel_deck.webp`, `assets/cooked/props/prop_reel_recorder.webp` |
| `052` | Batch `06` | `prop_elevator_dial` | cutout (4:3) | `ch05` | Harborview Grand Half-Moon Mechanical Elevator Floor Dial | `assets/cooked/props/prop_elevator_dial.webp` |
| `053` | Batch `06` | `prop_hotel_trolley` | cutout (4:3) | `ch05` | 11th-Floor Hotel Service Linen Cart With Folded Towels | `assets/cooked/props/prop_hotel_trolley.webp` |
| `054` | Batch `06` | `prop_suite_decanter` | cutout (1:1) | `ch05` | Mid-Century Suite 1104 Bar Cart With Cut-Crystal Decanter | `assets/cooked/props/prop_suite_decanter.webp` |
| `055` | Batch `06` | `prop_diplomatic_pouch` | cutout (4:3) | `ch05` | Leather Actuarial Diplomatic Briefcase With Brass Clasps | `assets/cooked/props/prop_diplomatic_pouch.webp` |
| `056` | Batch `06` | `prop_pilot_skiff` | cutout (16:9) | `ch06` | Harbor Pilot Boarding Skiff Bow Against Steel Hull Rungs | `assets/cooked/ch06/pilot_skiff.webp`, `assets/cooked/props/prop_pilot_skiff.webp` |
| `057` | Batch `06` | `prop_vhf_transceiver` | cutout (4:3) | `ch06` | Marine Bridge VHF Channel 16 Radio & Magnesium Distress Flare | `assets/cooked/ch06/vhf_and_flare.webp`, `assets/cooked/props/prop_vhf_transceiver.webp` |
| `058` | Batch `06` | `prop_bulkhead_door` | cutout (3:4) | `ch06` | Heavy Naval Steel Watertight Door With Central Dog-Wheel | `assets/cooked/props/prop_bulkhead_door.webp` |
| `059` | Batch `06` | `prop_bridge_telegraph` | cutout (3:4) | `ch06` | Ship Bridge Engine-Order Telegraph & Binnacle Compass | `assets/cooked/props/prop_bridge_telegraph.webp` |
| `060` | Batch `06` | `prop_orla_lifering` | cutout (1:1) | `ch06` | Ice-Crusted Ship Deck Lifebuoy Ring Mounted on Railing | `assets/cooked/props/prop_orla_lifering.webp` |
| `061` | Batch `07` | `scribble_zero_dial` | scribble (1:1) | `ch02` | Pocket Ledger Scribble — Spider-Cracked Zeroed Thermostat | `assets/cooked/scribbles/scribble_ch2_thermostat.webp` |
| `062` | Batch `07` | `scribble_helga_seal` | scribble (1:1) | `ch02` | Pocket Ledger Scribble — Crushed Brass Customs Seal (Tug Helga) | `assets/cooked/scribbles/scribble_ch2_helga_seal.webp` |
| `063` | Batch `07` | `scribble_maren_badge` | scribble (1:1) | `ch02` | Pocket Ledger Scribble — Stained Magnetic Port Compliance Badge | `assets/cooked/scribbles/scribble_ch2_maren_badge.webp` |
| `064` | Batch `07` | `scribble_ammonia_slide` | scribble (1:1) | `ch02` | Pocket Ledger Scribble — Chemical Lung-Frost Autopsy Slide | `assets/cooked/scribbles/scribble_ch2_ammonia.webp` |
| `065` | Batch `07` | `scribble_coal_steps` | scribble (1:1) | `ch02` | Pocket Ledger Scribble — Crane 04 Seawall Coal Steps | `assets/cooked/scribbles/scribble_ch2_coal_steps.webp` |
| `066` | Batch `07` | `scribble_brother_photo` | scribble (1:1) | `ch03` | Pocket Ledger Scribble — Salt-Curled Seaman Snapshot | `assets/cooked/scribbles/scribble_ch3_brother_photo.webp` |
| `067` | Batch `07` | `scribble_helga_sheet` | scribble (1:1) | `ch03` | Pocket Ledger Scribble — Signed Helga Casualty Photostat | `assets/cooked/scribbles/scribble_ch3_helga_ledger.webp` |
| `068` | Batch `07` | `scribble_freezer_card` | scribble (1:1) | `ch03` | Pocket Ledger Scribble — Punched Quay 4 Freezer Access Card | `assets/cooked/scribbles/scribble_ch3_keycard.webp` |
| `069` | Batch `07` | `scribble_shattered_lamp` | scribble (1:1) | `ch03` | Pocket Ledger Scribble — Shattered Sodium Lamp & Iron Wrench | `assets/cooked/scribbles/scribble_ch3_sodium_lamp.webp` |
| `070` | Batch `07` | `scribble_canal_matchbook` | scribble (1:1) | `ch03` | Pocket Ledger Scribble — Damp Canal-Street Matchbook | `assets/cooked/scribbles/scribble_ch3_matchbook.webp` |
| `071` | Batch `08` | `scribble_room_tag` | scribble (1:1) | `ch04` | Pocket Ledger Scribble — Katja's Diamond Brass Key Tag #14 | `assets/cooked/scribbles/scribble_ch4_katja_tag14.webp` |
| `072` | Batch `08` | `scribble_torch_weld` | scribble (1:1) | `ch04` | Pocket Ledger Scribble — Oxy-Acetylene Torch Cut Across Keel | `assets/cooked/scribbles/scribble_ch4_hull_weld.webp` |
| `073` | Batch `08` | `scribble_carbon_manifest` | scribble (1:1) | `ch04` | Pocket Ledger Scribble — Wax-Interleaved Carbon Shipping Manifest | `assets/cooked/scribbles/scribble_ch4_carbon_manifest.webp` |
| `074` | Batch `08` | `scribble_purge_valve` | scribble (1:1) | `ch04` | Pocket Ledger Scribble — Emergency Ammonia Purge Wheel | `assets/cooked/scribbles/scribble_ch4_purge_valve.webp` |
| `075` | Batch `08` | `scribble_tape_spools` | scribble (1:1) | `ch05` | Pocket Ledger Scribble — Twin Magnetic Tape Spools & Waveform | `assets/cooked/scribbles/scribble_ch5_tape_reel.webp` |
| `076` | Batch `08` | `scribble_suite_fob` | scribble (1:1) | `ch05` | Pocket Ledger Scribble — Harborview Grand Suite 1104 Key Fob | `assets/cooked/scribbles/scribble_ch5_suite_key.webp` |
| `077` | Batch `08` | `scribble_auditor_wire` | scribble (1:1) | `ch05` | Pocket Ledger Scribble — Bought Federal Auditor Wire Slip | `assets/cooked/scribbles/scribble_ch5_auditor_wire.webp` |
| `078` | Batch `08` | `scribble_bullet_glass` | scribble (1:1) | `ch05` | Pocket Ledger Scribble — Spider-Cracked 11th-Floor Window Pane | `assets/cooked/scribbles/scribble_ch5_cracked_pane.webp` |
| `079` | Batch `08` | `scribble_marine_flare` | scribble (1:1) | `ch06` | Pocket Ledger Scribble — Burning Magnesium Hand Distress Flare | `assets/cooked/scribbles/scribble_ch6_flare.webp` |
| `080` | Batch `08` | `scribble_vhf_microphone` | scribble (1:1) | `ch06` | Pocket Ledger Scribble — Coiled VHF Ch. 16 Fist Microphone | `assets/cooked/scribbles/scribble_ch6_ch16_mic.webp` |
| `081` | Batch `09` | `modal_wax_envelope` | plate (4:3) | `ch01` | Tactile Modal Plate — Box 4A Damp Envelope With Oxblood Wax Seal | `assets/cooked/modals/modal_ch1_wax_envelope.webp` |
| `082` | Batch `09` | `modal_revolver_cylinder` | plate (4:3) | `ch01` | Tactile Modal Plate — Open .38 Cylinder Showing Two Brass Rounds | `assets/cooked/modals/modal_ch1_revolver_cylinder.webp` |
| `083` | Batch `09` | `modal_zero_thermostat` | plate (4:3) | `ch02` | Tactile Modal Plate — Frost-Cracked Reefer Dial With Red Needle at Zero | `assets/cooked/modals/modal_ch2_zero_thermostat.webp` |
| `084` | Batch `09` | `modal_clerk_effects` | plate (4:3) | `ch02` | Tactile Modal Plate — Oxblood-Streaked Port Badge & Tug Helga Seal | `assets/cooked/modals/modal_ch2_clerk_effects.webp` |
| `085` | Batch `09` | `modal_autopsy_certificate` | plate (4:3) | `ch02` | Tactile Modal Plate — Pre-Signed Hypothermia Sheet & Ammonia Slide | `assets/cooked/modals/modal_ch2_autopsy_certificate.webp` |
| `086` | Batch `09` | `modal_diner_formica` | plate (4:3) | `ch03` | Tactile Modal Plate — Diner 19 Booth Table Under Sodium Amber Light | `assets/cooked/modals/modal_ch3_diner_formica.webp` |
| `087` | Batch `09` | `modal_sabotaged_keel` | plate (4:3) | `ch04` | Tactile Modal Plate — Rime-Scraped Torch Cut on Helga Keel Plate | `assets/cooked/modals/modal_ch4_sabotaged_keel.webp` |
| `088` | Batch `09` | `modal_confiscation_tin` | plate (4:3) | `ch04` | Tactile Modal Plate — Seamen's Stopped Watches & Katja's Brass Tag #14 | `assets/cooked/modals/modal_ch4_confiscation_tin.webp` |
| `089` | Batch `09` | `modal_brass_reels` | plate (4:3) | `ch05` | Tactile Modal Plate — Spinning Tungsten-Brass Magnetic Tape Reels | `assets/cooked/modals/modal_ch5_brass_reels.webp` |
| `090` | Batch `09` | `modal_marine_vhf` | plate (4:3) | `ch06` | Tactile Modal Plate — Ice-Crusted VHF Dial Tuned to 156.80 MHz Ch. 16 | `assets/cooked/modals/modal_ch6_marine_vhf.webp` |
| `091` | Batch `10` | `scene_tenement_stairwell` | plate (16:9) | `ch01` | 35mm Chapter Plate — Four-Flight Tenement Cutaway & Curb Sedan | `assets/cooked/scenes/scene_ch1_tenement_stairwell.webp` |
| `092` | Batch `10` | `scene_berth_fourteen` | plate (16:9) | `ch02` | 35mm Chapter Plate — Moored MV Orla & Crane 04 Oxblood Beacon | `assets/cooked/scenes/scene_ch2_berth14_orla.webp` |
| `093` | Batch `10` | `scene_basement_morgue` | plate (16:9) | `ch02` | 35mm Chapter Plate — Dr. Soren & Herman Across the Autopsy Table | `assets/cooked/scenes/scene_ch2_basement_morgue.webp` |
| `094` | Batch `10` | `scene_iron_viaduct` | plate (16:9) | `ch03` | 35mm Chapter Plate — Elevated Iron Viaduct & Boxcar Searchlights | `assets/cooked/scenes/scene_ch3_iron_viaduct.webp` |
| `095` | Batch `10` | `scene_diner_nineteen` | plate (16:9) | `ch03` | 35mm Chapter Plate — All-Night Diner 19 Glowing Sodium Amber in Snow | `assets/cooked/scenes/scene_ch3_diner19_amber.webp` |
| `096` | Batch `10` | `scene_katja_canal` | plate (16:9) | `ch03` | 35mm Memory Plate — Katja by the Frozen Calder Canal Rail | `assets/cooked/scenes/scene_ch3_katja_canal_memory.webp` |
| `097` | Batch `10` | `scene_freezer_catwalks` | plate (16:9) | `ch04` | 35mm Chapter Plate — Three-Tier -18C Cold-Storage Catwalks | `assets/cooked/scenes/scene_ch4_quay4_freezer.webp` |
| `098` | Batch `10` | `scene_suite_lounge` | plate (16:9) | `ch05` | 35mm Chapter Plate — Hushed Suite 1104 Above the Harbor Blizzard | `assets/cooked/scenes/scene_ch5_suite1104_brass.webp` |
| `099` | Batch `10` | `scene_listing_orla` | plate (16:9) | `ch06` | 35mm Chapter Plate — 15-Degree Listing MV Orla & Magnesium Flare | `assets/cooked/scenes/scene_ch6_listing_orla_flare.webp` |
| `100` | Batch `10` | `scene_breakwater_dawn` | plate (16:9) | `ch06` | 35mm Finale Plate — 05:35 AM Grey Dawn Over Calder Breakwater | `assets/cooked/scenes/scene_ch6_535am_grey_dawn.webp` |
| `101` | Batch `11` | `ui_criterion_title` | plate (16:9) | `ui` | Criterion Key Art — Lone Figure on Snowy Quay Facing Listing Ship | `assets/cooked/ui/ui_criterion_title_bg.webp` |
| `102` | Batch `11` | `ui_harbor_compass` | scribble (1:1) | `ui` | Hand-Inked Harbor Pilot Compass Rose & Tide Dial Emblem | `assets/cooked/ui/ui_harbor_compass_emblem.webp` |
| `103` | Batch `11` | `ui_film_splice` | plate (16:9) | `ui` | Archival 35mm Acetate Film-Splice Leader With Sprocket Holes | `assets/cooked/ui/ui_35mm_splice_strip.webp` |
| `104` | Batch `11` | `ui_deduction_stamp` | scribble (1:1) | `ui` | Hand-Carved Maritime Anchor & Balance Rubber-Stamp Emblem | `assets/cooked/ui/ui_deduction_anchor_stamp.webp` |
| `105` | Batch `11` | `scene_seawall_epilogue` | plate (16:9) | `ch06` | 35mm Epilogue Still-Life — Wet Pocket Ledger, Tag #14 & .38 on Seawall | `assets/cooked/scenes/scene_epilogue_seawall_ledger.webp` |
