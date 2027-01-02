# BALLAST — 132-Sprite & Noir Art Nano Banana 3 Pack (`assets/art_pack/`)

- **Completed & Cooked in Repo:** **62 / 132** bespoke Nano Banana 3 assets (plus `49` foundational creative artworks in [`../../creative_gallery/`](../../creative_gallery/) = **111 total AI artworks** currently in repo).
- **Active Quota Policy — Essential Sprites Only (`47 / 57` done, `10` queued):**
  - Already live: **25/25 Herman Voss core/locomotion/action sprites** (`#001`–`#010`, `#106`–`#120`), **10/10 cast standing sprites** (`#011`–`#020`), **10/10 35mm dialogue portraits** (`#021`–`#030`), plus **15 Ch.01–Ch.03 props** (`#031`–`#045`).
  - Queued for Jan 1+ essential-only runs (**Batch 14 `#121`–`#132`**): 12 essential movement & gameplay cutouts (Herman flashlight stair climb/descend, hurt idle, door push + Nadia walk/radio, Night Patrolman walk, Novak walk, Maren walk, Dalgaard bridge gesture).
- **Deferred For Way Later (`60` items, `#046`–`#105`):** Saved cleanly in **[`DEFERRED_BACKLOG.md`](DEFERRED_BACKLOG.md)** so scheduled runs **never** spend quota on non-essential static props, extra scribbles, modal plates, scene plates, or UI emblems until you ask later.
- **Resumable One-at-a-Time Generator:** [`../../pipeline/generate_nano_banana_pack.py`](../../pipeline/generate_nano_banana_pack.py)
- **Full Machine-Readable Prompt Queue (`001–132`):** [`prompts_all.json`](prompts_all.json) (mirrored in [`prompts_001_105.json`](prompts_001_105.json) for link compatibility)

## Resuming One-at-a-Time With Auto Git Push Every 10 Sprites
```bash
# Default: generates ONLY essential movement/gameplay sprites (tier=essential):
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --tier essential --push-every 10

# Way later: generate the deferred props, scribbles, modals & scene plates:
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --tier deferred_later --push-every 10
```

## Full 132-Asset Inventory (`001` – `132`)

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
| `046` | Batch `05` | `prop_helga_crate` | cutout (4:3) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/ch04/helga_hull_crate.webp`, `assets/cooked/props/prop_helga_crate.webp` |
| `047` | Batch `05` | `prop_freezer_hooks` | cutout (3:4) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/ch04/freezer_hooks_cooler.webp`, `assets/cooked/props/prop_freezer_hooks.webp` |
| `048` | Batch `05` | `prop_ammonia_manifold` | cutout (3:4) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_ammonia_manifold.webp` |
| `049` | Batch `05` | `prop_freezer_curtains` | cutout (3:4) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_freezer_curtains.webp` |
| `050` | Batch `05` | `prop_brine_grate` | cutout (4:3) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_brine_grate.webp` |
| `051` | Batch `06` | `prop_reel_recorder` | cutout (4:3) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/ch05/brass_reel_deck.webp`, `assets/cooked/props/prop_reel_recorder.webp` |
| `052` | Batch `06` | `prop_elevator_dial` | cutout (4:3) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_elevator_dial.webp` |
| `053` | Batch `06` | `prop_hotel_trolley` | cutout (4:3) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_hotel_trolley.webp` |
| `054` | Batch `06` | `prop_suite_decanter` | cutout (1:1) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_suite_decanter.webp` |
| `055` | Batch `06` | `prop_diplomatic_pouch` | cutout (4:3) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_diplomatic_pouch.webp` |
| `056` | Batch `06` | `prop_pilot_skiff` | cutout (16:9) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/ch06/pilot_skiff.webp`, `assets/cooked/props/prop_pilot_skiff.webp` |
| `057` | Batch `06` | `prop_vhf_transceiver` | cutout (4:3) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/ch06/vhf_and_flare.webp`, `assets/cooked/props/prop_vhf_transceiver.webp` |
| `058` | Batch `06` | `prop_bulkhead_door` | cutout (3:4) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_bulkhead_door.webp` |
| `059` | Batch `06` | `prop_bridge_telegraph` | cutout (3:4) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_bridge_telegraph.webp` |
| `060` | Batch `06` | `prop_orla_lifering` | cutout (1:1) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/props/prop_orla_lifering.webp` |
| `061` | Batch `07` | `scribble_zero_dial` | scribble (1:1) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch2_thermostat.webp` |
| `062` | Batch `07` | `scribble_helga_seal` | scribble (1:1) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch2_helga_seal.webp` |
| `063` | Batch `07` | `scribble_maren_badge` | scribble (1:1) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch2_maren_badge.webp` |
| `064` | Batch `07` | `scribble_ammonia_slide` | scribble (1:1) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch2_ammonia.webp` |
| `065` | Batch `07` | `scribble_coal_steps` | scribble (1:1) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch2_coal_steps.webp` |
| `066` | Batch `07` | `scribble_brother_photo` | scribble (1:1) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch3_brother_photo.webp` |
| `067` | Batch `07` | `scribble_helga_sheet` | scribble (1:1) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch3_helga_ledger.webp` |
| `068` | Batch `07` | `scribble_freezer_card` | scribble (1:1) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch3_keycard.webp` |
| `069` | Batch `07` | `scribble_shattered_lamp` | scribble (1:1) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch3_sodium_lamp.webp` |
| `070` | Batch `07` | `scribble_canal_matchbook` | scribble (1:1) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch3_matchbook.webp` |
| `071` | Batch `08` | `scribble_room_tag` | scribble (1:1) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch4_katja_tag14.webp` |
| `072` | Batch `08` | `scribble_torch_weld` | scribble (1:1) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch4_hull_weld.webp` |
| `073` | Batch `08` | `scribble_carbon_manifest` | scribble (1:1) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch4_carbon_manifest.webp` |
| `074` | Batch `08` | `scribble_purge_valve` | scribble (1:1) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch4_purge_valve.webp` |
| `075` | Batch `08` | `scribble_tape_spools` | scribble (1:1) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch5_tape_reel.webp` |
| `076` | Batch `08` | `scribble_suite_fob` | scribble (1:1) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch5_suite_key.webp` |
| `077` | Batch `08` | `scribble_auditor_wire` | scribble (1:1) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch5_auditor_wire.webp` |
| `078` | Batch `08` | `scribble_bullet_glass` | scribble (1:1) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch5_cracked_pane.webp` |
| `079` | Batch `08` | `scribble_marine_flare` | scribble (1:1) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch6_flare.webp` |
| `080` | Batch `08` | `scribble_vhf_microphone` | scribble (1:1) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/scribbles/scribble_ch6_ch16_mic.webp` |
| `081` | Batch `09` | `modal_wax_envelope` | plate (4:3) | `ch01` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch1_wax_envelope.webp` |
| `082` | Batch `09` | `modal_revolver_cylinder` | plate (4:3) | `ch01` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch1_revolver_cylinder.webp` |
| `083` | Batch `09` | `modal_zero_thermostat` | plate (4:3) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch2_zero_thermostat.webp` |
| `084` | Batch `09` | `modal_clerk_effects` | plate (4:3) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch2_clerk_effects.webp` |
| `085` | Batch `09` | `modal_autopsy_certificate` | plate (4:3) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch2_autopsy_certificate.webp` |
| `086` | Batch `09` | `modal_diner_formica` | plate (4:3) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch3_diner_formica.webp` |
| `087` | Batch `09` | `modal_sabotaged_keel` | plate (4:3) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch4_sabotaged_keel.webp` |
| `088` | Batch `09` | `modal_confiscation_tin` | plate (4:3) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch4_confiscation_tin.webp` |
| `089` | Batch `09` | `modal_brass_reels` | plate (4:3) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch5_brass_reels.webp` |
| `090` | Batch `09` | `modal_marine_vhf` | plate (4:3) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/modals/modal_ch6_marine_vhf.webp` |
| `091` | Batch `10` | `scene_tenement_stairwell` | plate (16:9) | `ch01` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch1_tenement_stairwell.webp` |
| `092` | Batch `10` | `scene_berth_fourteen` | plate (16:9) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch2_berth14_orla.webp` |
| `093` | Batch `10` | `scene_basement_morgue` | plate (16:9) | `ch02` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch2_basement_morgue.webp` |
| `094` | Batch `10` | `scene_iron_viaduct` | plate (16:9) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch3_iron_viaduct.webp` |
| `095` | Batch `10` | `scene_diner_nineteen` | plate (16:9) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch3_diner19_amber.webp` |
| `096` | Batch `10` | `scene_katja_canal` | plate (16:9) | `ch03` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch3_katja_canal_memory.webp` |
| `097` | Batch `10` | `scene_freezer_catwalks` | plate (16:9) | `ch04` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch4_quay4_freezer.webp` |
| `098` | Batch `10` | `scene_suite_lounge` | plate (16:9) | `ch05` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch5_suite1104_brass.webp` |
| `099` | Batch `10` | `scene_listing_orla` | plate (16:9) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch6_listing_orla_flare.webp` |
| `100` | Batch `10` | `scene_breakwater_dawn` | plate (16:9) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_ch6_535am_grey_dawn.webp` |
| `101` | Batch `11` | `ui_criterion_title` | plate (16:9) | `ui` | **DEFERRED · WAY LATER** | `assets/cooked/ui/ui_criterion_title_bg.webp` |
| `102` | Batch `11` | `ui_harbor_compass` | scribble (1:1) | `ui` | **DEFERRED · WAY LATER** | `assets/cooked/ui/ui_harbor_compass_emblem.webp` |
| `103` | Batch `11` | `ui_film_splice` | plate (16:9) | `ui` | **DEFERRED · WAY LATER** | `assets/cooked/ui/ui_35mm_splice_strip.webp` |
| `104` | Batch `11` | `ui_deduction_stamp` | scribble (1:1) | `ui` | **DEFERRED · WAY LATER** | `assets/cooked/ui/ui_deduction_anchor_stamp.webp` |
| `105` | Batch `11` | `scene_seawall_epilogue` | plate (16:9) | `ch06` | **DEFERRED · WAY LATER** | `assets/cooked/scenes/scene_epilogue_seawall_ledger.webp` |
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
| `121` | Batch `14` | `herman_stairs_flashlight_down` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_stairs_flashlight_down.webp` |
| `122` | Batch `14` | `herman_stairs_flashlight_up` | cutout (3:4) | `all` | **DONE (Nano Banana 3)** | `assets/cooked/sprites/herman_stairs_flashlight_up.webp` |
| `123` | Batch `14` | `herman_hurt_idle` | cutout (3:4) | `ch03-ch06` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/herman_hurt_idle.webp` |
| `124` | Batch `14` | `herman_door_open_push` | cutout (3:4) | `all` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/herman_door_open_push.webp` |
| `125` | Batch `14` | `nadia_walk_stride_a` | cutout (3:4) | `ch03-ch06` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/nadia_walk_stride_a.webp` |
| `126` | Batch `14` | `nadia_walk_stride_b` | cutout (3:4) | `ch03-ch06` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/nadia_walk_stride_b.webp` |
| `127` | Batch `14` | `nadia_radio_call` | cutout (3:4) | `ch03-ch06` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/nadia_radio_call.webp` |
| `128` | Batch `14` | `patrol_guard_walk_a` | cutout (3:4) | `ch03-ch04` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/patrol_guard_walk_a.webp` |
| `129` | Batch `14` | `patrol_guard_walk_b` | cutout (3:4) | `ch03-ch04` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/patrol_guard_walk_b.webp` |
| `130` | Batch `14` | `novak_walk_hook` | cutout (3:4) | `ch04` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/novak_walk_hook.webp` |
| `131` | Batch `14` | `maren_walk_coat` | cutout (3:4) | `ch05-ch06` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/maren_walk_coat.webp` |
| `132` | Batch `14` | `dalgaard_bridge_gesture` | cutout (3:4) | `ch06` | **QUEUED · ESSENTIAL** | `assets/cooked/sprites/dalgaard_bridge_gesture.webp` |
