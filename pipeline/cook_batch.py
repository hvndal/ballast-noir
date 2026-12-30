#!/usr/bin/env python3
"""
BALLAST — 105-Asset Nano Banana Batch Cooker & Manifest Builder (`pipeline/cook_batch.py`).

Processes Nano Banana generated artifacts batch-by-batch (10 assets per batch for
Batches 1-10, plus 5 bonus finale/UI assets in Batch 11 = 105 bespoke assets total)
into:
  1. `assets/art_pack/<batch_dir>/<NNN>_<slug>.webp` — archival high-resolution source WebP
  2. `assets/cooked/<runtime_subpath>.webp` — game-ready zero-fringe transparent cutouts
     (via border flood-fill alpha extraction for sprites/props and luminance ink extraction
     for Pocket Ledger scribbles) or high-contrast 35mm darkroom prints (portraits, modals,
     and 16:9 scene plates), pre-populating every path referenced across Chapters 01-06.
  3. `assets/art_pack/manifest.json` — live cumulative JSON inventory of all cooked assets.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

from PIL import Image, ImageOps

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "pipeline"))

from cook_assets import alpha_floodfill_cutout, scribbles_to_rgba, trim_and_save  # noqa: E402

ARTIFACT_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/f3c542c4-19e3-47ec-9b62-e8557f9fd767"
)
ART_PACK_DIR = REPO / "assets" / "art_pack"
COOKED_DIR = REPO / "assets" / "cooked"


# Complete 105-Asset Catalog (11 batches: 10 x 10 + 5 = 105)
CATALOG: List[Dict[str, object]] = [
    # ==================== BATCH 01 (001-010): HERMAN VOSS SPRITES ====================
    {"num": 1, "batch": 1, "image_name": "herman_idle_coat", "kind": "cutout", "chapter": "all",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_idle_coat.webp"],
     "title": "Herman Voss — Standing Idle in Damp Wool Overcoat"},
    {"num": 2, "batch": 1, "image_name": "herman_injured_walk", "kind": "cutout", "chapter": "ch03-ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_injured_walk.webp"],
     "title": "Herman Voss — Striding Forward Clutching Cut Forearm"},
    {"num": 3, "batch": 1, "image_name": "herman_boxcar_crouch", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_boxcar_crouch.webp"],
     "title": "Herman Voss — Low Stealth Crouch Between Freight Couplings"},
    {"num": 4, "batch": 1, "image_name": "herman_revolver_hip", "kind": "cutout", "chapter": "all",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_revolver_hip.webp"],
     "title": "Herman Voss — Reluctant Low Hip Grip on .38 Snub-Nose"},
    {"num": 5, "batch": 1, "image_name": "herman_flashlight_stairs", "kind": "cutout", "chapter": "ch02-ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_flashlight_stairs.webp"],
     "title": "Herman Voss — Aiming Brass Harbor Flashlight Down Stairs"},
    {"num": 6, "batch": 1, "image_name": "herman_wheel_brace", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_wheel_brace.webp"],
     "title": "Herman Voss — Wrenching Jammed Steel Bulkhead Dog-Wheel"},
    {"num": 7, "batch": 1, "image_name": "herman_ledger_notes", "kind": "cutout", "chapter": "all",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_ledger_notes.webp"],
     "title": "Herman Voss — Writing Clue Entry in Open Pocket Ledger"},
    {"num": 8, "batch": 1, "image_name": "herman_ladder_climb", "kind": "cutout", "chapter": "ch03-ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_ladder_climb.webp"],
     "title": "Herman Voss — Ascending Vertical Steel Hull & Viaduct Rungs"},
    {"num": 9, "batch": 1, "image_name": "herman_gale_brace", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_gale_brace.webp"],
     "title": "Herman Voss — Leaning Into Horizontal Blizzard on Listing Deck"},
    {"num": 10, "batch": 1, "image_name": "herman_bakelite_receiver", "kind": "cutout", "chapter": "ch01-ch05",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_bakelite_receiver.webp"],
     "title": "Herman Voss — Listening Silently on Black Bakelite Receiver"},

    # ==================== BATCH 02 (011-020): FULL CAST SPRITES ====================
    {"num": 11, "batch": 2, "image_name": "soren_autopsy_apron", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "02_cast_sprites", "cooked": ["ch02/soren_cutout.webp", "sprites/soren_autopsy_apron.webp"],
     "title": "Dr. Emil Soren — Stooped Coroner in Rubberized Autopsy Apron"},
    {"num": 12, "batch": 2, "image_name": "soren_ledger_clipboard", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "02_cast_sprites", "cooked": ["sprites/soren_ledger_clipboard.webp"],
     "title": "Dr. Emil Soren — Signing Pre-Dated Certificate on Clipboard"},
    {"num": 13, "batch": 2, "image_name": "berth_turnstile_watchman", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "02_cast_sprites", "cooked": ["ch02/guard_cutout.webp", "sprites/berth_turnstile_watchman.webp"],
     "title": "Berth 14 Turnstile Watchman in Heavy Oilskin Slicker"},
    {"num": 14, "batch": 2, "image_name": "nadia_parka_standing", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "02_cast_sprites", "cooked": ["ch03/nadia_cutout.webp", "sprites/nadia_parka_standing.webp"],
     "title": "Nadia Kowalski — Heavy Knit Sweater, Winter Parka & Ear Pencil"},
    {"num": 15, "batch": 2, "image_name": "nadia_soaked_packet", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "02_cast_sprites", "cooked": ["ch06/nadia_rescued_cutout.webp", "sprites/nadia_soaked_packet.webp"],
     "title": "Nadia Kowalski — Shivering From Engine Shaft With Oiled-Silk Packet"},
    {"num": 16, "batch": 2, "image_name": "novak_freezer_vest", "kind": "cutout", "chapter": "ch04",
     "pack_dir": "02_cast_sprites", "cooked": ["ch04/novak_cutout.webp", "sprites/novak_freezer_vest.webp"],
     "title": "Foreman Radek Novak — Quilted Sub-Zero Vest & Belt Key Ring"},
    {"num": 17, "batch": 2, "image_name": "claire_vance_standing", "kind": "cutout", "chapter": "ch05",
     "pack_dir": "02_cast_sprites", "cooked": ["ch05/claire_cutout.webp", "sprites/claire_vance_standing.webp"],
     "title": "Claire Vance — Tailored Turtleneck & Crystal Glass in Suite 1104"},
    {"num": 18, "batch": 2, "image_name": "maren_lind_overcoat", "kind": "cutout", "chapter": "ch05-ch06",
     "pack_dir": "02_cast_sprites", "cooked": ["ch05/maren_cutout.webp", "sprites/maren_lind_overcoat.webp"],
     "title": "Maren Lind — Snow-Dusted Black Overcoat & Leather Portfolio"},
    {"num": 19, "batch": 2, "image_name": "dalgaard_bridge_cashmere", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "02_cast_sprites", "cooked": ["ch06/dalgaard_cutout.webp", "sprites/dalgaard_bridge_cashmere.webp"],
     "title": "Chairman Henrik Dalgaard — Cropped Silver Hair & Heavy Cashmere Coat"},
    {"num": 20, "batch": 2, "image_name": "railyard_lantern_guard", "kind": "cutout", "chapter": "ch03-ch04",
     "pack_dir": "02_cast_sprites", "cooked": ["ch03/patrol_guard_cutout.webp", "sprites/railyard_lantern_guard.webp"],
     "title": "Quay 4 Night Patrolman Sweeping Storm Lantern"},

    # ==================== BATCH 03 (021-030): 35MM NOIR PORTRAITS ====================
    {"num": 21, "batch": 3, "image_name": "portrait_herman_bruised", "kind": "portrait", "chapter": "ch03-ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["portraits/portrait_herman_injured.webp"],
     "title": "35mm Dialogue Portrait — Herman Voss (Wet Hair, Bruised Jaw, Quiet Gaze)"},
    {"num": 22, "batch": 3, "image_name": "portrait_emil_soren", "kind": "portrait", "chapter": "ch02",
     "pack_dir": "03_noir_portraits", "cooked": ["ch02/portrait_soren.webp", "portraits/portrait_emil_soren.webp"],
     "title": "35mm Dialogue Portrait — Dr. Emil Soren Under Morgue Tubes"},
    {"num": 23, "batch": 3, "image_name": "portrait_gate_watchman", "kind": "portrait", "chapter": "ch02",
     "pack_dir": "03_noir_portraits", "cooked": ["ch02/portrait_guard.webp", "portraits/portrait_gate_watchman.webp"],
     "title": "35mm Dialogue Portrait — Berth 14 Watchman Behind Sleet Glass"},
    {"num": 24, "batch": 3, "image_name": "portrait_nadia_kowalski", "kind": "portrait", "chapter": "ch03-ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["ch03/portrait_nadia.webp", "portraits/portrait_nadia_kowalski.webp"],
     "title": "35mm Dialogue Portrait — Nadia Kowalski in Rain-Beaded Diner Light"},
    {"num": 25, "batch": 3, "image_name": "portrait_katja_memory", "kind": "portrait", "chapter": "ch03-ch04",
     "pack_dir": "03_noir_portraits", "cooked": ["portraits/portrait_katja_memory.webp"],
     "title": "35mm Memory Portrait — Katja in Dark Wool Scarf by Frozen Canal"},
    {"num": 26, "batch": 3, "image_name": "portrait_radek_novak", "kind": "portrait", "chapter": "ch04",
     "pack_dir": "03_noir_portraits", "cooked": ["ch04/portrait_novak.webp", "portraits/portrait_radek_novak.webp"],
     "title": "35mm Dialogue Portrait — Foreman Radek Novak With Sub-Zero Breath"},
    {"num": 27, "batch": 3, "image_name": "portrait_claire_vance", "kind": "portrait", "chapter": "ch05",
     "pack_dir": "03_noir_portraits", "cooked": ["ch05/portrait_claire.webp", "portraits/portrait_claire_vance.webp"],
     "title": "35mm Dialogue Portrait — Claire Vance in Blind-Slatted Shadow"},
    {"num": 28, "batch": 3, "image_name": "portrait_maren_lind", "kind": "portrait", "chapter": "ch05-ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["ch05/portrait_maren.webp", "portraits/portrait_maren_lind.webp"],
     "title": "35mm Dialogue Portrait — Maren Lind With Snow on Black Collar"},
    {"num": 29, "batch": 3, "image_name": "portrait_henrik_dalgaard", "kind": "portrait", "chapter": "ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["ch06/portrait_dalgaard.webp", "portraits/portrait_henrik_dalgaard.webp"],
     "title": "35mm Dialogue Portrait — Chairman Henrik Dalgaard on Bridge Wing"},
    {"num": 30, "batch": 3, "image_name": "portrait_harbor_dispatcher", "kind": "portrait", "chapter": "ch01-ch02",
     "pack_dir": "03_noir_portraits", "cooked": ["portraits/portrait_harbor_dispatcher.webp"],
     "title": "35mm Dialogue Portrait — Night Harbor Radio Operator Behind Mic"},

    # ==================== BATCH 04 (031-040): CH01 & CH02 PROPS ====================
    {"num": 31, "batch": 4, "image_name": "prop_iron_radiator", "kind": "cutout", "chapter": "ch01",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_iron_radiator.webp"],
     "title": "Cast-Iron Tenement Steam Radiator With Bleed Valve"},
    {"num": 32, "batch": 4, "image_name": "prop_bakelite_phone", "kind": "cutout", "chapter": "ch01",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_bakelite_phone.webp"],
     "title": "Vintage Black Bakelite Rotary Telephone & Coiled Cord"},
    {"num": 33, "batch": 4, "image_name": "prop_vestibule_mailboxes", "kind": "cutout", "chapter": "ch01",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_vestibule_mailboxes.webp"],
     "title": "Dented Brass Tenement Mailboxes With Box 4A Forced Open"},
    {"num": 34, "batch": 4, "image_name": "prop_harbor_streetlamp", "kind": "cutout", "chapter": "ch01-ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_harbor_streetlamp.webp"],
     "title": "Snow-Crusted Cast-Iron Calder Harbor Streetlamp"},
    {"num": 35, "batch": 4, "image_name": "prop_reefer_container", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["ch02/container_40b.webp", "props/prop_reefer_container.webp"],
     "title": "Open Corrugated Reefer Container 40-B With Seated Frozen Silhouettes"},
    {"num": 36, "batch": 4, "image_name": "prop_harbor_ambulance", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["ch02/harbor_ambulance.webp", "props/prop_harbor_ambulance.webp"],
     "title": "Municipal Harbor Ambulance & Wheeled Morgue Gurney"},
    {"num": 37, "batch": 4, "image_name": "prop_mooring_bollard", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_mooring_bollard.webp"],
     "title": "Cast-Iron Quay Mooring Bollard Wrapped With Frozen Hawser"},
    {"num": 38, "batch": 4, "image_name": "prop_ship_gangway", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_ship_gangway.webp"],
     "title": "Serrated Aluminum Ship Boarding Gangway & Rope Stanchions"},
    {"num": 39, "batch": 4, "image_name": "prop_autopsy_table", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_autopsy_table.webp"],
     "title": "Porcelain & Stainless Municipal Morgue Drain Table"},
    {"num": 40, "batch": 4, "image_name": "prop_mortuary_drawers", "kind": "cutout", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_mortuary_drawers.webp"],
     "title": "Numbered Steel Cold-Drawer Wall Bank in Basement Morgue"},

    # ==================== BATCH 05 (041-050): CH03 & CH04 PROPS ====================
    {"num": 41, "batch": 5, "image_name": "prop_freight_boxcar", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_freight_boxcar.webp"],
     "title": "Riveted Steel Harbor Rail Freight Boxcar With Sliding Door"},
    {"num": 42, "batch": 5, "image_name": "prop_diner_booth", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch03/diner_booth_silhouette.webp", "props/prop_diner_booth.webp"],
     "title": "Seated Booth Silhouettes Behind Rain-Streaked Diner 19 Glass"},
    {"num": 43, "batch": 5, "image_name": "prop_security_flatbed", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch03/quay4_truck.webp", "props/prop_security_flatbed.webp"],
     "title": "Quay 4 Security Pickup Truck With Tire Snow Chains"},
    {"num": 44, "batch": 5, "image_name": "prop_diner_urn", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_diner_urn.webp"],
     "title": "Commercial Diner Chrome Coffee Urn & Chipped Ceramic Mug"},
    {"num": 45, "batch": 5, "image_name": "prop_viaduct_lamp", "kind": "cutout", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_viaduct_lamp.webp"],
     "title": "Iron Viaduct Semaphore Signal & Caged Highway Lamp Mast"},
    {"num": 46, "batch": 5, "image_name": "prop_helga_crate", "kind": "cutout", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch04/helga_hull_crate.webp", "props/prop_helga_crate.webp"],
     "title": "Salvaged Timber Crate Holding Torch-Cut Riveted Helga Hull Plate"},
    {"num": 47, "batch": 5, "image_name": "prop_freezer_hooks", "kind": "cutout", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch04/freezer_hooks_cooler.webp", "props/prop_freezer_hooks.webp"],
     "title": "Hanging Cold-Storage Chain Hooks & Industrial Bait Cooler"},
    {"num": 48, "batch": 5, "image_name": "prop_ammonia_manifold", "kind": "cutout", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_ammonia_manifold.webp"],
     "title": "Rime-Frosted Anhydrous Ammonia Pipe Manifold & Purge Wheel"},
    {"num": 49, "batch": 5, "image_name": "prop_freezer_curtains", "kind": "cutout", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_freezer_curtains.webp"],
     "title": "Hanging Frost-Scratched PVC Freezer Strip Curtain Frame"},
    {"num": 50, "batch": 5, "image_name": "prop_brine_grate", "kind": "cutout", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_brine_grate.webp"],
     "title": "Heavy Iron Cold-Storage Floor Brine Drain Grate"},

    # ==================== BATCH 06 (051-060): CH05 & CH06 PROPS ====================
    {"num": 51, "batch": 6, "image_name": "prop_reel_recorder", "kind": "cutout", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["ch05/brass_reel_deck.webp", "props/prop_reel_recorder.webp"],
     "title": "Mid-Century Portable Reel-to-Reel Magnetic Tape Recorder"},
    {"num": 52, "batch": 6, "image_name": "prop_elevator_dial", "kind": "cutout", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_elevator_dial.webp"],
     "title": "Harborview Grand Half-Moon Mechanical Elevator Floor Dial"},
    {"num": 53, "batch": 6, "image_name": "prop_hotel_trolley", "kind": "cutout", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_hotel_trolley.webp"],
     "title": "11th-Floor Hotel Service Linen Cart With Folded Towels"},
    {"num": 54, "batch": 6, "image_name": "prop_suite_decanter", "kind": "cutout", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_suite_decanter.webp"],
     "title": "Mid-Century Suite 1104 Bar Cart With Cut-Crystal Decanter"},
    {"num": 55, "batch": 6, "image_name": "prop_diplomatic_pouch", "kind": "cutout", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_diplomatic_pouch.webp"],
     "title": "Leather Actuarial Diplomatic Briefcase With Brass Clasps"},
    {"num": 56, "batch": 6, "image_name": "prop_pilot_skiff", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["ch06/pilot_skiff.webp", "props/prop_pilot_skiff.webp"],
     "title": "Harbor Pilot Boarding Skiff Bow Against Steel Hull Rungs"},
    {"num": 57, "batch": 6, "image_name": "prop_vhf_transceiver", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["ch06/vhf_and_flare.webp", "props/prop_vhf_transceiver.webp"],
     "title": "Marine Bridge VHF Channel 16 Radio & Magnesium Distress Flare"},
    {"num": 58, "batch": 6, "image_name": "prop_bulkhead_door", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_bulkhead_door.webp"],
     "title": "Heavy Naval Steel Watertight Door With Central Dog-Wheel"},
    {"num": 59, "batch": 6, "image_name": "prop_bridge_telegraph", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_bridge_telegraph.webp"],
     "title": "Ship Bridge Engine-Order Telegraph & Binnacle Compass"},
    {"num": 60, "batch": 6, "image_name": "prop_orla_lifering", "kind": "cutout", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_orla_lifering.webp"],
     "title": "Ice-Crusted Ship Deck Lifebuoy Ring Mounted on Railing"},

    # ==================== BATCH 07 (061-070): LEDGER SCRIBBLES PART 1 ====================
    {"num": 61, "batch": 7, "image_name": "scribble_zero_dial", "kind": "scribble", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_thermostat.webp"],
     "title": "Pocket Ledger Scribble — Spider-Cracked Zeroed Thermostat"},
    {"num": 62, "batch": 7, "image_name": "scribble_helga_seal", "kind": "scribble", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_helga_seal.webp"],
     "title": "Pocket Ledger Scribble — Crushed Brass Customs Seal (Tug Helga)"},
    {"num": 63, "batch": 7, "image_name": "scribble_maren_badge", "kind": "scribble", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_maren_badge.webp"],
     "title": "Pocket Ledger Scribble — Stained Magnetic Port Compliance Badge"},
    {"num": 64, "batch": 7, "image_name": "scribble_ammonia_slide", "kind": "scribble", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_ammonia.webp"],
     "title": "Pocket Ledger Scribble — Chemical Lung-Frost Autopsy Slide"},
    {"num": 65, "batch": 7, "image_name": "scribble_coal_steps", "kind": "scribble", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_coal_steps.webp"],
     "title": "Pocket Ledger Scribble — Crane 04 Seawall Coal Steps"},
    {"num": 66, "batch": 7, "image_name": "scribble_brother_photo", "kind": "scribble", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_brother_photo.webp"],
     "title": "Pocket Ledger Scribble — Salt-Curled Seaman Snapshot"},
    {"num": 67, "batch": 7, "image_name": "scribble_helga_sheet", "kind": "scribble", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_helga_ledger.webp"],
     "title": "Pocket Ledger Scribble — Signed Helga Casualty Photostat"},
    {"num": 68, "batch": 7, "image_name": "scribble_freezer_card", "kind": "scribble", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_keycard.webp"],
     "title": "Pocket Ledger Scribble — Punched Quay 4 Freezer Access Card"},
    {"num": 69, "batch": 7, "image_name": "scribble_shattered_lamp", "kind": "scribble", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_sodium_lamp.webp"],
     "title": "Pocket Ledger Scribble — Shattered Sodium Lamp & Iron Wrench"},
    {"num": 70, "batch": 7, "image_name": "scribble_canal_matchbook", "kind": "scribble", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_matchbook.webp"],
     "title": "Pocket Ledger Scribble — Damp Canal-Street Matchbook"},

    # ==================== BATCH 08 (071-080): LEDGER SCRIBBLES PART 2 ====================
    {"num": 71, "batch": 8, "image_name": "scribble_room_tag", "kind": "scribble", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_katja_tag14.webp"],
     "title": "Pocket Ledger Scribble — Katja's Diamond Brass Key Tag #14"},
    {"num": 72, "batch": 8, "image_name": "scribble_torch_weld", "kind": "scribble", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_hull_weld.webp"],
     "title": "Pocket Ledger Scribble — Oxy-Acetylene Torch Cut Across Keel"},
    {"num": 73, "batch": 8, "image_name": "scribble_carbon_manifest", "kind": "scribble", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_carbon_manifest.webp"],
     "title": "Pocket Ledger Scribble — Wax-Interleaved Carbon Shipping Manifest"},
    {"num": 74, "batch": 8, "image_name": "scribble_purge_valve", "kind": "scribble", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_purge_valve.webp"],
     "title": "Pocket Ledger Scribble — Emergency Ammonia Purge Wheel"},
    {"num": 75, "batch": 8, "image_name": "scribble_tape_spools", "kind": "scribble", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_tape_reel.webp"],
     "title": "Pocket Ledger Scribble — Twin Magnetic Tape Spools & Waveform"},
    {"num": 76, "batch": 8, "image_name": "scribble_suite_fob", "kind": "scribble", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_suite_key.webp"],
     "title": "Pocket Ledger Scribble — Harborview Grand Suite 1104 Key Fob"},
    {"num": 77, "batch": 8, "image_name": "scribble_auditor_wire", "kind": "scribble", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_auditor_wire.webp"],
     "title": "Pocket Ledger Scribble — Bought Federal Auditor Wire Slip"},
    {"num": 78, "batch": 8, "image_name": "scribble_bullet_glass", "kind": "scribble", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_cracked_pane.webp"],
     "title": "Pocket Ledger Scribble — Spider-Cracked 11th-Floor Window Pane"},
    {"num": 79, "batch": 8, "image_name": "scribble_marine_flare", "kind": "scribble", "chapter": "ch06",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch6_flare.webp"],
     "title": "Pocket Ledger Scribble — Burning Magnesium Hand Distress Flare"},
    {"num": 80, "batch": 8, "image_name": "scribble_vhf_microphone", "kind": "scribble", "chapter": "ch06",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch6_ch16_mic.webp"],
     "title": "Pocket Ledger Scribble — Coiled VHF Ch. 16 Fist Microphone"},

    # ==================== BATCH 09 (081-090): TACTILE FORENSIC MODAL PLATES ====================
    {"num": 81, "batch": 9, "image_name": "modal_wax_envelope", "kind": "plate", "chapter": "ch01",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch1_wax_envelope.webp"],
     "title": "Tactile Modal Plate — Box 4A Damp Envelope With Oxblood Wax Seal"},
    {"num": 82, "batch": 9, "image_name": "modal_revolver_cylinder", "kind": "plate", "chapter": "ch01",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch1_revolver_cylinder.webp"],
     "title": "Tactile Modal Plate — Open .38 Cylinder Showing Two Brass Rounds"},
    {"num": 83, "batch": 9, "image_name": "modal_zero_thermostat", "kind": "plate", "chapter": "ch02",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch2_zero_thermostat.webp"],
     "title": "Tactile Modal Plate — Frost-Cracked Reefer Dial With Red Needle at Zero"},
    {"num": 84, "batch": 9, "image_name": "modal_clerk_effects", "kind": "plate", "chapter": "ch02",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch2_clerk_effects.webp"],
     "title": "Tactile Modal Plate — Oxblood-Streaked Port Badge & Tug Helga Seal"},
    {"num": 85, "batch": 9, "image_name": "modal_autopsy_certificate", "kind": "plate", "chapter": "ch02",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch2_autopsy_certificate.webp"],
     "title": "Tactile Modal Plate — Pre-Signed Hypothermia Sheet & Ammonia Slide"},
    {"num": 86, "batch": 9, "image_name": "modal_diner_formica", "kind": "plate", "chapter": "ch03",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch3_diner_formica.webp"],
     "title": "Tactile Modal Plate — Diner 19 Booth Table Under Sodium Amber Light"},
    {"num": 87, "batch": 9, "image_name": "modal_sabotaged_keel", "kind": "plate", "chapter": "ch04",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch4_sabotaged_keel.webp"],
     "title": "Tactile Modal Plate — Rime-Scraped Torch Cut on Helga Keel Plate"},
    {"num": 88, "batch": 9, "image_name": "modal_confiscation_tin", "kind": "plate", "chapter": "ch04",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch4_confiscation_tin.webp"],
     "title": "Tactile Modal Plate — Seamen's Stopped Watches & Katja's Brass Tag #14"},
    {"num": 89, "batch": 9, "image_name": "modal_brass_reels", "kind": "plate", "chapter": "ch05",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch5_brass_reels.webp"],
     "title": "Tactile Modal Plate — Spinning Tungsten-Brass Magnetic Tape Reels"},
    {"num": 90, "batch": 9, "image_name": "modal_marine_vhf", "kind": "plate", "chapter": "ch06",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch6_marine_vhf.webp"],
     "title": "Tactile Modal Plate — Ice-Crusted VHF Dial Tuned to 156.80 MHz Ch. 16"},

    # ==================== BATCH 10 (091-100): 35MM CHAPTER SCENE PLATES ====================
    {"num": 91, "batch": 10, "image_name": "scene_tenement_stairwell", "kind": "plate", "chapter": "ch01",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch1_tenement_stairwell.webp"],
     "title": "35mm Chapter Plate — Four-Flight Tenement Cutaway & Curb Sedan"},
    {"num": 92, "batch": 10, "image_name": "scene_berth_fourteen", "kind": "plate", "chapter": "ch02",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch2_berth14_orla.webp"],
     "title": "35mm Chapter Plate — Moored MV Orla & Crane 04 Oxblood Beacon"},
    {"num": 93, "batch": 10, "image_name": "scene_basement_morgue", "kind": "plate", "chapter": "ch02",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch2_basement_morgue.webp"],
     "title": "35mm Chapter Plate — Dr. Soren & Herman Across the Autopsy Table"},
    {"num": 94, "batch": 10, "image_name": "scene_iron_viaduct", "kind": "plate", "chapter": "ch03",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch3_iron_viaduct.webp"],
     "title": "35mm Chapter Plate — Elevated Iron Viaduct & Boxcar Searchlights"},
    {"num": 95, "batch": 10, "image_name": "scene_diner_nineteen", "kind": "plate", "chapter": "ch03",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch3_diner19_amber.webp"],
     "title": "35mm Chapter Plate — All-Night Diner 19 Glowing Sodium Amber in Snow"},
    {"num": 96, "batch": 10, "image_name": "scene_katja_canal", "kind": "plate", "chapter": "ch03",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch3_katja_canal_memory.webp"],
     "title": "35mm Memory Plate — Katja by the Frozen Calder Canal Rail"},
    {"num": 97, "batch": 10, "image_name": "scene_freezer_catwalks", "kind": "plate", "chapter": "ch04",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch4_quay4_freezer.webp"],
     "title": "35mm Chapter Plate — Three-Tier -18C Cold-Storage Catwalks"},
    {"num": 98, "batch": 10, "image_name": "scene_suite_lounge", "kind": "plate", "chapter": "ch05",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch5_suite1104_brass.webp"],
     "title": "35mm Chapter Plate — Hushed Suite 1104 Above the Harbor Blizzard"},
    {"num": 99, "batch": 10, "image_name": "scene_listing_orla", "kind": "plate", "chapter": "ch06",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch6_listing_orla_flare.webp"],
     "title": "35mm Chapter Plate — 15-Degree Listing MV Orla & Magnesium Flare"},
    {"num": 100, "batch": 10, "image_name": "scene_breakwater_dawn", "kind": "plate", "chapter": "ch06",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch6_535am_grey_dawn.webp"],
     "title": "35mm Finale Plate — 05:35 AM Grey Dawn Over Calder Breakwater"},

    # ==================== BATCH 11 (101-105): CRITERION UI & EPILOGUE ART ====================
    {"num": 101, "batch": 11, "image_name": "ui_criterion_title", "kind": "plate", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_criterion_title_bg.webp"],
     "title": "Criterion Key Art — Lone Figure on Snowy Quay Facing Listing Ship"},
    {"num": 102, "batch": 11, "image_name": "ui_harbor_compass", "kind": "scribble", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_harbor_compass_emblem.webp"],
     "title": "Hand-Inked Harbor Pilot Compass Rose & Tide Dial Emblem"},
    {"num": 103, "batch": 11, "image_name": "ui_film_splice", "kind": "plate", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_35mm_splice_strip.webp"],
     "title": "Archival 35mm Acetate Film-Splice Leader With Sprocket Holes"},
    {"num": 104, "batch": 11, "image_name": "ui_deduction_stamp", "kind": "scribble", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_deduction_anchor_stamp.webp"],
     "title": "Hand-Carved Maritime Anchor & Balance Rubber-Stamp Emblem"},
    {"num": 105, "batch": 11, "image_name": "scene_seawall_epilogue", "kind": "plate", "chapter": "ch06",
     "pack_dir": "11_title_and_emblems", "cooked": ["scenes/scene_epilogue_seawall_ledger.webp"],
     "title": "35mm Epilogue Still-Life — Wet Pocket Ledger, Tag #14 & .38 on Seawall"},
]


def find_artifact(image_name: str) -> Optional[Path]:
    matches = sorted(ARTIFACT_DIR.glob(f"{image_name}_*.jpg")) + sorted(ARTIFACT_DIR.glob(f"{image_name}_*.png"))
    if not matches:
        exact_jpg = ARTIFACT_DIR / f"{image_name}.jpg"
        exact_png = ARTIFACT_DIR / f"{image_name}.png"
        if exact_png.exists():
            return exact_png
        if exact_jpg.exists():
            return exact_jpg
        return None
    return matches[-1]


def cook_item(entry: Dict[str, object]) -> Dict[str, object]:
    num = int(entry["num"])
    image_name = str(entry["image_name"])
    kind = str(entry["kind"])
    pack_dir = str(entry["pack_dir"])
    cooked_rel_list: List[str] = list(entry["cooked"])  # type: ignore[arg-type]

    src = find_artifact(image_name)
    if src is None:
        raise FileNotFoundError(f"Missing generated Nano Banana artifact for #{num:03d} ({image_name})")

    raw_img = Image.open(src).convert("RGB")

    # 1. Save archival master WebP inside assets/art_pack/<pack_dir>/<NNN>_<image_name>.webp
    master_rel = f"art_pack/{pack_dir}/{num:03d}_{image_name}.webp"
    master_dest = REPO / "assets" / master_rel
    master_dest.parent.mkdir(parents=True, exist_ok=True)
    master_img = raw_img.copy()
    if max(master_img.size) > 1280:
        master_img.thumbnail((1280, 1280), Image.Resampling.LANCZOS)
    master_img.save(master_dest, "WEBP", quality=86, method=6)

    # 2. Cook game-ready asset(s) into assets/cooked/...
    cooked_outputs: List[Dict[str, object]] = []
    for rel in cooked_rel_list:
        dest = COOKED_DIR / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if kind == "cutout":
            rgba = alpha_floodfill_cutout(raw_img, white_cut=235, black_floor=50)
            stats = trim_and_save(rgba, dest, max_h=560, fmt="WEBP", quality=88)
        elif kind == "scribble":
            rgba = scribbles_to_rgba(raw_img, max_size=220)
            rgba.save(dest, "WEBP", quality=88, method=6)
            stats = {"w": rgba.width, "h": rgba.height, "bytes": dest.stat().st_size}
        elif kind == "portrait":
            gray = ImageOps.grayscale(raw_img)
            lut = [
                7 if v < 34 else 238 if v > 236 else int(((v - 34) / 202.0) ** 1.12 * 231 + 7)
                for v in range(256)
            ]
            toned = gray.point(lut).convert("RGB")
            toned.thumbnail((512, 512), Image.Resampling.LANCZOS)
            toned.save(dest, "WEBP", quality=86, method=6)
            stats = {"w": toned.width, "h": toned.height, "bytes": dest.stat().st_size}
        else:
            # 'plate' (tactile_modal or 35mm scene plate — preserve intentional single chapter accent pigment!)
            plate = raw_img.copy()
            plate.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
            plate.save(dest, "WEBP", quality=85, method=6)
            stats = {"w": plate.width, "h": plate.height, "bytes": dest.stat().st_size}
        cooked_outputs.append({"path": f"assets/cooked/{rel}", **stats})

    return {
        "num": num,
        "batch": entry["batch"],
        "id": image_name,
        "title": entry["title"],
        "kind": kind,
        "chapter": entry["chapter"],
        "master_path": f"assets/{master_rel}",
        "master_bytes": master_dest.stat().st_size,
        "cooked": cooked_outputs,
    }


def rebuild_manifest() -> Dict[str, object]:
    completed: List[Dict[str, object]] = []
    for entry in CATALOG:
        num = int(entry["num"])
        image_name = str(entry["image_name"])
        pack_dir = str(entry["pack_dir"])
        master_dest = REPO / "assets" / f"art_pack/{pack_dir}/{num:03d}_{image_name}.webp"
        if master_dest.exists():
            cooked_info = []
            for rel in entry["cooked"]:  # type: ignore[union-attr]
                cp = COOKED_DIR / str(rel)
                if cp.exists():
                    with Image.open(cp) as im:
                        w, h = im.size
                    cooked_info.append({"path": f"assets/cooked/{rel}", "w": w, "h": h, "bytes": cp.stat().st_size})
            completed.append({
                "num": num,
                "batch": entry["batch"],
                "id": image_name,
                "title": entry["title"],
                "kind": entry["kind"],
                "chapter": entry["chapter"],
                "master_path": f"assets/art_pack/{pack_dir}/{num:03d}_{image_name}.webp",
                "master_bytes": master_dest.stat().st_size,
                "cooked": cooked_info,
            })

    manifest = {
        "project": "BALLAST",
        "generator": "Nano Banana 3 (35mm India-Ink Noir Pipeline)",
        "total_planned": len(CATALOG),
        "total_completed": len(completed),
        "assets": completed,
    }
    ART_PACK_DIR.mkdir(parents=True, exist_ok=True)
    manifest_path = ART_PACK_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", type=int, required=True, help="Batch number (1..11) to cook")
    args = parser.parse_args()

    items = [e for e in CATALOG if int(e["batch"]) == args.batch]
    if not items:
        raise SystemExit(f"No catalog entries for batch {args.batch}")

    cooked_now = []
    for entry in items:
        res = cook_item(entry)
        cooked_now.append(res)
        print(f"  [#{res['num']:03d}] {res['id']} -> {res['master_path']} + {len(res['cooked'])} cooked runtime file(s)")

    manifest = rebuild_manifest()
    print(
        f"Batch {args.batch:02d} cooked OK ({len(cooked_now)} assets). "
        f"Cumulative Nano Banana Pack: {manifest['total_completed']}/{manifest['total_planned']}."
    )


if __name__ == "__main__":
    main()
