# BALLAST — 120-Sprite & Noir Art Nano Banana 3 Pack (`assets/art_pack/`)

- **Completed & Cooked in Repo:** **60 / 120** bespoke Nano Banana 3 assets (plus `49` foundational creative artworks in [`../../creative_gallery/`](../../creative_gallery/) = **109 total AI artworks** currently in repo).
- **Priority 1 Queue (`#106`–`#120`):** 15 dedicated **Herman Voss Locomotion & Action Sprites** (4-frame walk cycle, brisk hurry stride, turn pivot, 2-frame stair descend/ascend, stealth crouch walk, kneel inspect, door knock, wall lean, snow collar brace) — queued to generate **FIRST** on the autonomous 6-hour Nano Banana 3 schedule, followed by `#038`–`#105`.
- **Resumable One-at-a-Time Generator (Auto-Pushes Every 10 Assets):** [`../../pipeline/generate_nano_banana_pack.py`](../../pipeline/generate_nano_banana_pack.py)
- **Full Machine-Readable Prompt Queue (`001–120`):** [`prompts_all.json`](prompts_all.json) (mirrored in [`prompts_001_105.json`](prompts_001_105.json) for link compatibility)

## Resuming One-at-a-Time With Auto Git Push Every 10 Sprites
```bash
# Resumes automatically from the highest-priority ungenerated asset, generates 1 sprite at a time,
# cooks transparent WebP cutouts into assets/cooked/, and runs git commit + git push every 10 assets:
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --push-every 10
```

## Full 120-Asset Inventory (`001` – `120`)

| # | Batch | Asset ID | Type | Chapter | Status | Runtime `assets/cooked/` Target(s) |
|---:|---|---|---|---|---|---|
| `001` | Batch `01` | `herman_idle_coat` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_idle_coat.webp` |
| `002` | Batch `01` | `herman_injured_walk` | cutout (3:4) | `ch03-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_injured_walk.webp` |
| `003` | Batch `01` | `herman_boxcar_crouch` | cutout (3:4) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_boxcar_crouch.webp` |
| `004` | Batch `01` | `herman_revolver_hip` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_revolver_hip.webp` |
| `005` | Batch `01` | `herman_flashlight_stairs` | cutout (3:4) | `ch02-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_flashlight_stairs.webp` |
| `006` | Batch `01` | `herman_wheel_brace` | cutout (3:4) | `ch06` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_wheel_brace.webp` |
| `007` | Batch `01` | `herman_ledger_notes` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_ledger_notes.webp` |
| `008` | Batch `01` | `herman_ladder_climb` | cutout (3:4) | `ch03-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_ladder_climb.webp` |
| `009` | Batch `01` | `herman_gale_brace` | cutout (3:4) | `ch06` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_gale_brace.webp` |
| `010` | Batch `01` | `herman_bakelite_receiver` | cutout (3:4) | `ch01-ch05` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_bakelite_receiver.webp` |
| `011` | Batch `02` | `soren_autopsy_apron` | cutout (3:4) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/ch02/soren_cutout.webp`, `assets/cooked/sprites/soren_autopsy_apron.webp` |
| `012` | Batch `02` | `soren_ledger_clipboard` | cutout (3:4) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/soren_ledger_clipboard.webp` |
| `013` | Batch `02` | `berth_turnstile_watchman` | cutout (3:4) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/ch02/guard_cutout.webp`, `assets/cooked/sprites/berth_turnstile_watchman.webp` |
| `014` | Batch `02` | `nadia_parka_standing` | cutout (3:4) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/ch03/nadia_cutout.webp`, `assets/cooked/sprites/nadia_parka_standing.webp` |
| `015` | Batch `02` | `nadia_soaked_packet` | cutout (3:4) | `ch06` | **DONE (Nano Banana 3)** | `assets/cooked/ch06/nadia_rescued_cutout.webp`, `assets/cooked/sprites/nadia_soaked_packet.webp` |
| `016` | Batch `02` | `novak_freezer_vest` | cutout (3:4) | `ch04` | **DONE (Nano Banana 3)** | `assets/cooked/ch04/novak_cutout.webp`, `assets/cooked/sprites/novak_freezer_vest.webp` |
| `017` | Batch `02` | `claire_vance_standing` | cutout (3:4) | `ch05` | **DONE (Nano Banana 3)** | `assets/cooked/ch05/claire_cutout.webp`, `assets/cooked/sprites/claire_vance_standing.webp` |
| `018` | Batch `02` | `maren_lind_overcoat` | cutout (3:4) | `ch05-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/ch05/maren_cutout.webp`, `assets/cooked/sprites/maren_lind_overcoat.webp` |
| `019` | Batch `02` | `dalgaard_bridge_cashmere` | cutout (3:4) | `ch06` | **DONE (Nano Banana 3)** | `assets/cooked/ch06/dalgaard_cutout.webp`, `assets/cooked/sprites/dalgaard_bridge_cashmere.webp` |
| `020` | Batch `02` | `railyard_lantern_guard` | cutout (3:4) | `ch03-ch04` | **DONE (Nano Banana 3)** | `assets/cooked/ch03/patrol_guard_cutout.webp`, `assets/cooked/sprites/railyard_lantern_guard.webp` |
| `021` | Batch `03` | `portrait_herman_bruised` | portrait (1:1) | `ch03-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/portraits/portrait_herman_injured.webp` |
| `022` | Batch `03` | `portrait_emil_soren` | portrait (1:1) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/ch02/portrait_soren.webp`, `assets/cooked/portraits/portrait_emil_soren.webp` |
| `023` | Batch `03` | `portrait_gate_watchman` | portrait (1:1) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/ch02/portrait_guard.webp`, `assets/cooked/portraits/portrait_gate_watchman.webp` |
| `024` | Batch `03` | `portrait_nadia_kowalski` | portrait (1:1) | `ch03-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/ch03/portrait_nadia.webp`, `assets/cooked/portraits/portrait_nadia_kowalski.webp` |
| `025` | Batch `03` | `portrait_katja_memory` | portrait (1:1) | `ch03-ch04` | **DONE (Nano Banana 3)** | `assets/cooked/portraits/portrait_katja_memory.webp` |
| `026` | Batch `03` | `portrait_radek_novak` | portrait (1:1) | `ch04` | **DONE (Nano Banana 3)** | `assets/cooked/ch04/portrait_novak.webp`, `assets/cooked/portraits/portrait_radek_novak.webp` |
| `027` | Batch `03` | `portrait_claire_vance` | portrait (1:1) | `ch05` | **DONE (Nano Banana 3)** | `assets/cooked/ch05/portrait_claire.webp`, `assets/cooked/portraits/portrait_claire_vance.webp` |
| `028` | Batch `03` | `portrait_maren_lind` | portrait (1:1) | `ch05-ch06` | **DONE (Nano Banana 3)** | `assets/cooked/ch05/portrait_maren.webp`, `assets/cooked/portraits/portrait_maren_lind.webp` |
| `029` | Batch `03` | `portrait_henrik_dalgaard` | portrait (1:1) | `ch06` | **DONE (Nano Banana 3)** | `assets/cooked/ch06/portrait_dalgaard.webp`, `assets/cooked/portraits/portrait_henrik_dalgaard.webp` |
| `030` | Batch `03` | `portrait_harbor_dispatcher` | portrait (1:1) | `ch01-ch02` | **DONE (Nano Banana 3)** | `assets/cooked/portraits/portrait_harbor_dispatcher.webp` |
| `031` | Batch `04` | `prop_iron_radiator` | cutout (1:1) | `ch01` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_iron_radiator.webp` |
| `032` | Batch `04` | `prop_bakelite_phone` | cutout (1:1) | `ch01` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_bakelite_phone.webp` |
| `033` | Batch `04` | `prop_vestibule_mailboxes` | cutout (1:1) | `ch01` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_vestibule_mailboxes.webp` |
| `034` | Batch `04` | `prop_harbor_streetlamp` | cutout (3:4) | `ch01-ch02` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_harbor_streetlamp.webp` |
| `035` | Batch `04` | `prop_reefer_container` | cutout (4:3) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/ch02/container_40b.webp`, `assets/cooked/props/prop_reefer_container.webp` |
| `036` | Batch `04` | `prop_harbor_ambulance` | cutout (4:3) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/ch02/harbor_ambulance.webp`, `assets/cooked/props/prop_harbor_ambulance.webp` |
| `037` | Batch `04` | `prop_mooring_bollard` | cutout (1:1) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_mooring_bollard.webp` |
| `038` | Batch `04` | `prop_ship_gangway` | cutout (4:3) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_ship_gangway.webp` |
| `039` | Batch `04` | `prop_autopsy_table` | cutout (4:3) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_autopsy_table.webp` |
| `040` | Batch `04` | `prop_mortuary_drawers` | cutout (1:1) | `ch02` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_mortuary_drawers.webp` |
| `041` | Batch `05` | `prop_freight_boxcar` | cutout (16:9) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_freight_boxcar.webp` |
| `042` | Batch `05` | `prop_diner_booth` | cutout (4:3) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/ch03/diner_booth_silhouette.webp`, `assets/cooked/props/prop_diner_booth.webp` |
| `043` | Batch `05` | `prop_security_flatbed` | cutout (16:9) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/ch03/quay4_truck.webp`, `assets/cooked/props/prop_security_flatbed.webp` |
| `044` | Batch `05` | `prop_diner_urn` | cutout (1:1) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_diner_urn.webp` |
| `045` | Batch `05` | `prop_viaduct_lamp` | cutout (3:4) | `ch03` | **DONE (Nano Banana 3)** | `assets/cooked/props/prop_viaduct_lamp.webp` |
| `046` | Batch `05` | `prop_helga_crate` | cutout (4:3) | `ch04` | **QUEUED** | `assets/cooked/ch04/helga_hull_crate.webp`, `assets/cooked/props/prop_helga_crate.webp` |
| `047` | Batch `05` | `prop_freezer_hooks` | cutout (3:4) | `ch04` | **QUEUED** | `assets/cooked/ch04/freezer_hooks_cooler.webp`, `assets/cooked/props/prop_freezer_hooks.webp` |
| `048` | Batch `05` | `prop_ammonia_manifold` | cutout (3:4) | `ch04` | **QUEUED** | `assets/cooked/props/prop_ammonia_manifold.webp` |
| `049` | Batch `05` | `prop_freezer_curtains` | cutout (3:4) | `ch04` | **QUEUED** | `assets/cooked/props/prop_freezer_curtains.webp` |
| `050` | Batch `05` | `prop_brine_grate` | cutout (4:3) | `ch04` | **QUEUED** | `assets/cooked/props/prop_brine_grate.webp` |
| `051` | Batch `06` | `prop_reel_recorder` | cutout (4:3) | `ch05` | **QUEUED** | `assets/cooked/ch05/brass_reel_deck.webp`, `assets/cooked/props/prop_reel_recorder.webp` |
| `052` | Batch `06` | `prop_elevator_dial` | cutout (4:3) | `ch05` | **QUEUED** | `assets/cooked/props/prop_elevator_dial.webp` |
| `053` | Batch `06` | `prop_hotel_trolley` | cutout (4:3) | `ch05` | **QUEUED** | `assets/cooked/props/prop_hotel_trolley.webp` |
| `054` | Batch `06` | `prop_suite_decanter` | cutout (1:1) | `ch05` | **QUEUED** | `assets/cooked/props/prop_suite_decanter.webp` |
| `055` | Batch `06` | `prop_diplomatic_pouch` | cutout (4:3) | `ch05` | **QUEUED** | `assets/cooked/props/prop_diplomatic_pouch.webp` |
| `056` | Batch `06` | `prop_pilot_skiff` | cutout (16:9) | `ch06` | **QUEUED** | `assets/cooked/ch06/pilot_skiff.webp`, `assets/cooked/props/prop_pilot_skiff.webp` |
| `057` | Batch `06` | `prop_vhf_transceiver` | cutout (4:3) | `ch06` | **QUEUED** | `assets/cooked/ch06/vhf_and_flare.webp`, `assets/cooked/props/prop_vhf_transceiver.webp` |
| `058` | Batch `06` | `prop_bulkhead_door` | cutout (3:4) | `ch06` | **QUEUED** | `assets/cooked/props/prop_bulkhead_door.webp` |
| `059` | Batch `06` | `prop_bridge_telegraph` | cutout (3:4) | `ch06` | **QUEUED** | `assets/cooked/props/prop_bridge_telegraph.webp` |
| `060` | Batch `06` | `prop_orla_lifering` | cutout (1:1) | `ch06` | **QUEUED** | `assets/cooked/props/prop_orla_lifering.webp` |
| `061` | Batch `07` | `scribble_zero_dial` | scribble (1:1) | `ch02` | **QUEUED** | `assets/cooked/scribbles/scribble_ch2_thermostat.webp` |
| `062` | Batch `07` | `scribble_helga_seal` | scribble (1:1) | `ch02` | **QUEUED** | `assets/cooked/scribbles/scribble_ch2_helga_seal.webp` |
| `063` | Batch `07` | `scribble_maren_badge` | scribble (1:1) | `ch02` | **QUEUED** | `assets/cooked/scribbles/scribble_ch2_maren_badge.webp` |
| `064` | Batch `07` | `scribble_ammonia_slide` | scribble (1:1) | `ch02` | **QUEUED** | `assets/cooked/scribbles/scribble_ch2_ammonia.webp` |
| `065` | Batch `07` | `scribble_coal_steps` | scribble (1:1) | `ch02` | **QUEUED** | `assets/cooked/scribbles/scribble_ch2_coal_steps.webp` |
| `066` | Batch `07` | `scribble_brother_photo` | scribble (1:1) | `ch03` | **QUEUED** | `assets/cooked/scribbles/scribble_ch3_brother_photo.webp` |
| `067` | Batch `07` | `scribble_helga_sheet` | scribble (1:1) | `ch03` | **QUEUED** | `assets/cooked/scribbles/scribble_ch3_helga_ledger.webp` |
| `068` | Batch `07` | `scribble_freezer_card` | scribble (1:1) | `ch03` | **QUEUED** | `assets/cooked/scribbles/scribble_ch3_keycard.webp` |
| `069` | Batch `07` | `scribble_shattered_lamp` | scribble (1:1) | `ch03` | **QUEUED** | `assets/cooked/scribbles/scribble_ch3_sodium_lamp.webp` |
| `070` | Batch `07` | `scribble_canal_matchbook` | scribble (1:1) | `ch03` | **QUEUED** | `assets/cooked/scribbles/scribble_ch3_matchbook.webp` |
| `071` | Batch `08` | `scribble_room_tag` | scribble (1:1) | `ch04` | **QUEUED** | `assets/cooked/scribbles/scribble_ch4_katja_tag14.webp` |
| `072` | Batch `08` | `scribble_torch_weld` | scribble (1:1) | `ch04` | **QUEUED** | `assets/cooked/scribbles/scribble_ch4_hull_weld.webp` |
| `073` | Batch `08` | `scribble_carbon_manifest` | scribble (1:1) | `ch04` | **QUEUED** | `assets/cooked/scribbles/scribble_ch4_carbon_manifest.webp` |
| `074` | Batch `08` | `scribble_purge_valve` | scribble (1:1) | `ch04` | **QUEUED** | `assets/cooked/scribbles/scribble_ch4_purge_valve.webp` |
| `075` | Batch `08` | `scribble_tape_spools` | scribble (1:1) | `ch05` | **QUEUED** | `assets/cooked/scribbles/scribble_ch5_tape_reel.webp` |
| `076` | Batch `08` | `scribble_suite_fob` | scribble (1:1) | `ch05` | **QUEUED** | `assets/cooked/scribbles/scribble_ch5_suite_key.webp` |
| `077` | Batch `08` | `scribble_auditor_wire` | scribble (1:1) | `ch05` | **QUEUED** | `assets/cooked/scribbles/scribble_ch5_auditor_wire.webp` |
| `078` | Batch `08` | `scribble_bullet_glass` | scribble (1:1) | `ch05` | **QUEUED** | `assets/cooked/scribbles/scribble_ch5_cracked_pane.webp` |
| `079` | Batch `08` | `scribble_marine_flare` | scribble (1:1) | `ch06` | **QUEUED** | `assets/cooked/scribbles/scribble_ch6_flare.webp` |
| `080` | Batch `08` | `scribble_vhf_microphone` | scribble (1:1) | `ch06` | **QUEUED** | `assets/cooked/scribbles/scribble_ch6_ch16_mic.webp` |
| `081` | Batch `09` | `modal_wax_envelope` | plate (4:3) | `ch01` | **QUEUED** | `assets/cooked/modals/modal_ch1_wax_envelope.webp` |
| `082` | Batch `09` | `modal_revolver_cylinder` | plate (4:3) | `ch01` | **QUEUED** | `assets/cooked/modals/modal_ch1_revolver_cylinder.webp` |
| `083` | Batch `09` | `modal_zero_thermostat` | plate (4:3) | `ch02` | **QUEUED** | `assets/cooked/modals/modal_ch2_zero_thermostat.webp` |
| `084` | Batch `09` | `modal_clerk_effects` | plate (4:3) | `ch02` | **QUEUED** | `assets/cooked/modals/modal_ch2_clerk_effects.webp` |
| `085` | Batch `09` | `modal_autopsy_certificate` | plate (4:3) | `ch02` | **QUEUED** | `assets/cooked/modals/modal_ch2_autopsy_certificate.webp` |
| `086` | Batch `09` | `modal_diner_formica` | plate (4:3) | `ch03` | **QUEUED** | `assets/cooked/modals/modal_ch3_diner_formica.webp` |
| `087` | Batch `09` | `modal_sabotaged_keel` | plate (4:3) | `ch04` | **QUEUED** | `assets/cooked/modals/modal_ch4_sabotaged_keel.webp` |
| `088` | Batch `09` | `modal_confiscation_tin` | plate (4:3) | `ch04` | **QUEUED** | `assets/cooked/modals/modal_ch4_confiscation_tin.webp` |
| `089` | Batch `09` | `modal_brass_reels` | plate (4:3) | `ch05` | **QUEUED** | `assets/cooked/modals/modal_ch5_brass_reels.webp` |
| `090` | Batch `09` | `modal_marine_vhf` | plate (4:3) | `ch06` | **QUEUED** | `assets/cooked/modals/modal_ch6_marine_vhf.webp` |
| `091` | Batch `10` | `scene_tenement_stairwell` | plate (16:9) | `ch01` | **QUEUED** | `assets/cooked/scenes/scene_ch1_tenement_stairwell.webp` |
| `092` | Batch `10` | `scene_berth_fourteen` | plate (16:9) | `ch02` | **QUEUED** | `assets/cooked/scenes/scene_ch2_berth14_orla.webp` |
| `093` | Batch `10` | `scene_basement_morgue` | plate (16:9) | `ch02` | **QUEUED** | `assets/cooked/scenes/scene_ch2_basement_morgue.webp` |
| `094` | Batch `10` | `scene_iron_viaduct` | plate (16:9) | `ch03` | **QUEUED** | `assets/cooked/scenes/scene_ch3_iron_viaduct.webp` |
| `095` | Batch `10` | `scene_diner_nineteen` | plate (16:9) | `ch03` | **QUEUED** | `assets/cooked/scenes/scene_ch3_diner19_amber.webp` |
| `096` | Batch `10` | `scene_katja_canal` | plate (16:9) | `ch03` | **QUEUED** | `assets/cooked/scenes/scene_ch3_katja_canal_memory.webp` |
| `097` | Batch `10` | `scene_freezer_catwalks` | plate (16:9) | `ch04` | **QUEUED** | `assets/cooked/scenes/scene_ch4_quay4_freezer.webp` |
| `098` | Batch `10` | `scene_suite_lounge` | plate (16:9) | `ch05` | **QUEUED** | `assets/cooked/scenes/scene_ch5_suite1104_brass.webp` |
| `099` | Batch `10` | `scene_listing_orla` | plate (16:9) | `ch06` | **QUEUED** | `assets/cooked/scenes/scene_ch6_listing_orla_flare.webp` |
| `100` | Batch `10` | `scene_breakwater_dawn` | plate (16:9) | `ch06` | **QUEUED** | `assets/cooked/scenes/scene_ch6_535am_grey_dawn.webp` |
| `101` | Batch `11` | `ui_criterion_title` | plate (16:9) | `ui` | **QUEUED** | `assets/cooked/ui/ui_criterion_title_bg.webp` |
| `102` | Batch `11` | `ui_harbor_compass` | scribble (1:1) | `ui` | **QUEUED** | `assets/cooked/ui/ui_harbor_compass_emblem.webp` |
| `103` | Batch `11` | `ui_film_splice` | plate (16:9) | `ui` | **QUEUED** | `assets/cooked/ui/ui_35mm_splice_strip.webp` |
| `104` | Batch `11` | `ui_deduction_stamp` | scribble (1:1) | `ui` | **QUEUED** | `assets/cooked/ui/ui_deduction_anchor_stamp.webp` |
| `105` | Batch `11` | `scene_seawall_epilogue` | plate (16:9) | `ch06` | **QUEUED** | `assets/cooked/scenes/scene_epilogue_seawall_ledger.webp` |
| `106` | Batch `12` | `herman_walk_contact_a` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_walk_contact_a.webp` |
| `107` | Batch `12` | `herman_walk_pass_a` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_walk_pass_a.webp` |
| `108` | Batch `12` | `herman_walk_contact_b` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_walk_contact_b.webp` |
| `109` | Batch `12` | `herman_walk_pass_b` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_walk_pass_b.webp` |
| `110` | Batch `12` | `herman_hurry_stride` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_hurry_stride.webp` |
| `111` | Batch `12` | `herman_turn_pivot` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_turn_pivot.webp` |
| `112` | Batch `12` | `herman_stair_descend_a` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_stair_descend_a.webp` |
| `113` | Batch `12` | `herman_stair_descend_b` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_stair_descend_b.webp` |
| `114` | Batch `12` | `herman_stair_ascend_a` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_stair_ascend_a.webp` |
| `115` | Batch `12` | `herman_stair_ascend_b` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_stair_ascend_b.webp` |
| `116` | Batch `13` | `herman_crouch_walk` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_crouch_walk.webp` |
| `117` | Batch `13` | `herman_kneel_inspect` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_kneel_inspect.webp` |
| `118` | Batch `13` | `herman_door_knock` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_door_knock.webp` |
| `119` | Batch `13` | `herman_wall_lean` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_wall_lean.webp` |
| `120` | Batch `13` | `herman_collar_snow` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_collar_snow.webp` |
