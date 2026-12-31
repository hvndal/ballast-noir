#!/usr/bin/env python3
"""
BALLAST — 105-Asset Nano Banana 3 Batch Cooker & Prompt Catalog (`pipeline/cook_batch.py`).

Processes Nano Banana 3 generated artifacts into:
  1. `assets/art_pack/<batch_dir>/<NNN>_<slug>.webp` — archival high-resolution source WebP
  2. `assets/cooked/<runtime_subpath>.webp` — game-ready zero-fringe transparent cutouts
     (via border flood-fill alpha extraction for sprites/props and luminance ink extraction
     for Pocket Ledger scribbles) or high-contrast 35mm darkroom prints (portraits, modals,
     and 16:9 scene plates), pre-populating every path referenced across Chapters 01-06.
  3. `assets/art_pack/manifest.json`, `assets/art_pack/prompts_001_105.json`, and
     `assets/art_pack/README.md` — live cumulative inventory & resumable queue.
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
RAW_STAGING_DIR = REPO / "assets" / "art_pack" / "_raw_staging"
ART_PACK_DIR = REPO / "assets" / "art_pack"
COOKED_DIR = REPO / "assets" / "cooked"

CUTOUT_SUFFIX = (
    " Archival 35mm noir graphic-novel ink illustration in bold dip-pen black India ink (#070709) "
    "and razor-sharp white negative space, sparse copperplate diagonal crosshatching, Frank Miller "
    "Sin City and Eduardo Risso chiaroscuro style. Single isolated subject centered on solid flat "
    "pure white #FFFFFF background, no cast floor shadow, no color, no gray backdrop, no border frame, no text."
)

SCRIBBLE_SUFFIX = (
    " Hand-drawn detective pocket-notebook dip-pen sketch in stark black fountain ink (#0E0E10) on "
    "solid flat pure white #FFFFFF paper, raw expressive crosshatched nib strokes, isolated single "
    "icon, no color, no drop shadow, no frame border, no printed typography."
)

PORTRAIT_SUFFIX = (
    " Tight shoulder-up 35mm silver-halide noir graphic-novel character portrait, stark black India "
    "ink (#070709) chiaroscuro and crisp silver-white highlights, Janus Films and Eduardo Risso dramatic "
    "lighting, pure monochrome black-and-white, no color, no border frame, no text."
)

PLATE_SUFFIX = (
    " 35mm anamorphic Janus Films and Sin City hand-inked noir graphic-novel frame, deep velvet India-ink "
    "blacks (#070709), crisp bone-white highlights (#ECE6D8), tactile 35mm film grain and copperplate "
    "crosshatching, strictly zero neon or sci-fi glow, no speech bubbles, no text watermark."
)


# Complete 105-Asset Catalog (11 batches: 10 x 10 + 5 = 105)
CATALOG: List[Dict[str, object]] = [
    # ==================== BATCH 01 (001-010): HERMAN VOSS SPRITES ====================
    {"num": 1, "batch": 1, "image_name": "herman_idle_coat", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_idle_coat.webp"],
     "title": "Herman Voss — Standing Idle in Damp Wool Overcoat",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white shirt collar under heavy knee-length black wool winter overcoat with upturned collar and stark white rim highlight, hands near coat pockets, dark trousers, scuffed winter boots, three-quarter side view)."},
    {"num": 2, "batch": 1, "image_name": "herman_injured_walk", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_injured_walk.webp"],
     "title": "Herman Voss — Striding Forward Clutching Cut Forearm",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, damp tousled dark hair, no glasses, heavy black wool winter overcoat with stark white rim highlights) striding forward in profile-three-quarter view while holding his injured bandaged left forearm close against his coat ribs."},
    {"num": 3, "batch": 1, "image_name": "herman_boxcar_crouch", "kind": "cutout", "aspect": "3:4", "chapter": "ch03",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_boxcar_crouch.webp"],
     "title": "Herman Voss — Low Stealth Crouch Between Freight Couplings",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, heavy black wool winter overcoat with upturned collar) in a low stealth crouch pose, one hand steadying his coat hem, alert three-quarter view."},
    {"num": 4, "batch": 1, "image_name": "herman_revolver_hip", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_revolver_hip.webp"],
     "title": "Herman Voss — Reluctant Low Hip Grip on .38 Snub-Nose",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat) standing tense in three-quarter profile holding a compact snub-nose .38 revolver low beside his right hip."},
    {"num": 5, "batch": 1, "image_name": "herman_flashlight_stairs", "kind": "cutout", "aspect": "3:4", "chapter": "ch02-ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_flashlight_stairs.webp"],
     "title": "Herman Voss — Aiming Brass Harbor Flashlight Down Stairs",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, heavy black wool winter overcoat) stepping cautiously forward aiming a vintage cylindrical harbor flashlight slightly downward ahead of him, no painted light cone."},
    {"num": 6, "batch": 1, "image_name": "herman_wheel_brace", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_wheel_brace.webp"],
     "title": "Herman Voss — Wrenching Jammed Steel Bulkhead Dog-Wheel",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, heavy black wool winter overcoat) bracing boots wide and straining forward with both hands in a circular wrenching grip."},
    {"num": 7, "batch": 1, "image_name": "herman_ledger_notes", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_ledger_notes.webp"],
     "title": "Herman Voss — Writing Clue Entry in Open Pocket Ledger",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, heavy black wool winter overcoat) standing in three-quarter view writing in a small open pocket ledger with a short pencil."},
    {"num": 8, "batch": 1, "image_name": "herman_ladder_climb", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_ladder_climb.webp"],
     "title": "Herman Voss — Ascending Vertical Steel Hull & Viaduct Rungs",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, heavy black wool winter overcoat) seen from rear-three-quarter angle mid-climb on vertical steel ladder rungs."},
    {"num": 9, "batch": 1, "image_name": "herman_gale_brace", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_gale_brace.webp"],
     "title": "Herman Voss — Leaning Into Horizontal Blizzard on Listing Deck",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, windswept dark hair, no glasses, heavy black wool winter overcoat billowing back) leaning into a fierce freezing shipboard gale while holding his upturned collar shut."},
    {"num": 10, "batch": 1, "image_name": "herman_bakelite_receiver", "kind": "cutout", "aspect": "3:4", "chapter": "ch01-ch05",
     "pack_dir": "01_herman_sprites", "cooked": ["sprites/herman_bakelite_receiver.webp"],
     "title": "Herman Voss — Listening Silently on Black Bakelite Receiver",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean man, tousled dark hair, no glasses, heavy black wool winter overcoat) holding a black vintage Bakelite telephone receiver to his right ear with coiled cord, head bowed."},

    # ==================== BATCH 02 (011-020): FULL CAST SPRITES ====================
    {"num": 11, "batch": 2, "image_name": "soren_autopsy_apron", "kind": "cutout", "aspect": "3:4", "chapter": "ch02",
     "pack_dir": "02_cast_sprites", "cooked": ["ch02/soren_cutout.webp", "sprites/soren_autopsy_apron.webp"],
     "title": "Dr. Emil Soren — Stooped Coroner in Rubberized Autopsy Apron",
     "subject": "Single full-body 2D game character sprite of Dr. Emil Soren (64-year-old stooped municipal harbor coroner, thinning combed hair, wire-rim spectacles, weary hollow eyes, dark rubberized autopsy apron over rolled shirt sleeves and tie, holding surgical forceps)."},
    {"num": 12, "batch": 2, "image_name": "soren_ledger_clipboard", "kind": "cutout", "aspect": "3:4", "chapter": "ch02",
     "pack_dir": "02_cast_sprites", "cooked": ["sprites/soren_ledger_clipboard.webp"],
     "title": "Dr. Emil Soren — Signing Pre-Dated Certificate on Clipboard",
     "subject": "Single full-body 2D game character sprite of Dr. Emil Soren (64-year-old stooped harbor coroner with wire-rim spectacles and dark autopsy apron over rolled dress shirt) writing reluctantly on a metal clipboard with a fountain pen."},
    {"num": 13, "batch": 2, "image_name": "berth_turnstile_watchman", "kind": "cutout", "aspect": "3:4", "chapter": "ch02",
     "pack_dir": "02_cast_sprites", "cooked": ["ch02/guard_cutout.webp", "sprites/berth_turnstile_watchman.webp"],
     "title": "Berth 14 Turnstile Watchman in Heavy Oilskin Slicker",
     "subject": "Single full-body 2D game character sprite of a burly middle-aged northern port gate watchman in a heavy wet black oilskin slicker coat, dark peaked maritime guard cap, wool scarf, gloved hands near belt key ring."},
    {"num": 14, "batch": 2, "image_name": "nadia_parka_standing", "kind": "cutout", "aspect": "3:4", "chapter": "ch03",
     "pack_dir": "02_cast_sprites", "cooked": ["ch03/nadia_cutout.webp", "sprites/nadia_parka_standing.webp"],
     "title": "Nadia Kowalski — Heavy Knit Sweater, Winter Parka & Ear Pencil",
     "subject": "Single full-body 2D game character sprite of Nadia Kowalski (31-year-old harbor radio dispatcher, sharp tired eyes, dark hair tied back with a wooden pencil behind her ear, thick cable-knit sweater under an unzipped dark winter utility parka, sturdy boots, holding a folded shipping photostat)."},
    {"num": 15, "batch": 2, "image_name": "nadia_soaked_packet", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "02_cast_sprites", "cooked": ["ch06/nadia_rescued_cutout.webp", "sprites/nadia_soaked_packet.webp"],
     "title": "Nadia Kowalski — Shivering From Engine Shaft With Oiled-Silk Packet",
     "subject": "Single full-body 2D game character sprite of Nadia Kowalski (31-year-old harbor dispatcher, wet dark hair clinging to cheek, drenched winter parka) shivering slightly while clutching a wrapped oiled-silk ledger packet tightly to her chest."},
    {"num": 16, "batch": 2, "image_name": "novak_freezer_vest", "kind": "cutout", "aspect": "3:4", "chapter": "ch04",
     "pack_dir": "02_cast_sprites", "cooked": ["ch04/novak_cutout.webp", "sprites/novak_freezer_vest.webp"],
     "title": "Foreman Radek Novak — Quilted Sub-Zero Vest & Belt Key Ring",
     "subject": "Single full-body 2D game character sprite of cold-storage foreman Radek Novak (48-year-old stocky dock foreman, thick quilted sub-zero canvas freezer vest over heavy turtleneck, insulated gloves, heavy iron key ring on belt, holding a short steel cargo hook)."},
    {"num": 17, "batch": 2, "image_name": "claire_vance_standing", "kind": "cutout", "aspect": "3:4", "chapter": "ch05",
     "pack_dir": "02_cast_sprites", "cooked": ["ch05/claire_cutout.webp", "sprites/claire_vance_standing.webp"],
     "title": "Claire Vance — Tailored Turtleneck & Crystal Glass in Suite 1104",
     "subject": "Single full-body 2D game character sprite of senior maritime lawyer Claire Vance (41, sharp composed posture, sleek pinned-back hair, tailored dark cashmere turtleneck and pressed wool trousers, holding a cut-crystal whisky tumbler)."},
    {"num": 18, "batch": 2, "image_name": "maren_lind_overcoat", "kind": "cutout", "aspect": "3:4", "chapter": "ch05-ch06",
     "pack_dir": "02_cast_sprites", "cooked": ["ch05/maren_cutout.webp", "sprites/maren_lind_overcoat.webp"],
     "title": "Maren Lind — Snow-Dusted Black Overcoat & Leather Portfolio",
     "subject": "Single full-body 2D game character sprite of Compliance Director Maren Lind (36, calm clinical gaze, tailored knee-length black wool coat with snow flecks on shoulders, leather gloved hands holding a slim archival portfolio)."},
    {"num": 19, "batch": 2, "image_name": "dalgaard_bridge_cashmere", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "02_cast_sprites", "cooked": ["ch06/dalgaard_cutout.webp", "sprites/dalgaard_bridge_cashmere.webp"],
     "title": "Chairman Henrik Dalgaard — Cropped Silver Hair & Heavy Cashmere Coat",
     "subject": "Single full-body 2D game character sprite of Port Authority Chairman Henrik Dalgaard (62, granite patrician features, cropped silver hair, double-breasted dark cashmere maritime overcoat, hands clasped calmly in leather gloves)."},
    {"num": 20, "batch": 2, "image_name": "railyard_lantern_guard", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch04",
     "pack_dir": "02_cast_sprites", "cooked": ["ch03/patrol_guard_cutout.webp", "sprites/railyard_lantern_guard.webp"],
     "title": "Quay 4 Night Patrolman Sweeping Storm Lantern",
     "subject": "Single full-body 2D game character sprite of a syndicate freight-yard night patrolman in a heavy dark trenchcoat and fur-lined winter cap walking in profile while holding an industrial caged storm lantern forward."},

    # ==================== BATCH 03 (021-030): 35MM NOIR PORTRAITS ====================
    {"num": 21, "batch": 3, "image_name": "portrait_herman_bruised", "kind": "portrait", "aspect": "1:1", "chapter": "ch03-ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["portraits/portrait_herman_injured.webp"],
     "title": "35mm Dialogue Portrait — Herman Voss (Wet Hair, Bruised Jaw, Quiet Gaze)",
     "subject": "Close-up portrait of 28-year-old Herman Voss with snow-wet dark hair, a subtle cheekbone scrape, upturned wet wool coat collar, and quiet relentless melancholic eyes, no glasses."},
    {"num": 22, "batch": 3, "image_name": "portrait_emil_soren", "kind": "portrait", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "03_noir_portraits", "cooked": ["ch02/portrait_soren.webp", "portraits/portrait_emil_soren.webp"],
     "title": "35mm Dialogue Portrait — Dr. Emil Soren Under Morgue Tubes",
     "subject": "Close-up portrait of 64-year-old coroner Dr. Emil Soren under harsh overhead morgue tube shadow, wire-rim spectacles reflecting clinical light, deep lines of compromised conscience."},
    {"num": 23, "batch": 3, "image_name": "portrait_gate_watchman", "kind": "portrait", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "03_noir_portraits", "cooked": ["ch02/portrait_guard.webp", "portraits/portrait_gate_watchman.webp"],
     "title": "35mm Dialogue Portrait — Berth 14 Watchman Behind Sleet Glass",
     "subject": "Close-up portrait of a weathered port turnstile watchman in peaked maritime cap and oilskin collar viewed behind sleet-beaded booth glass."},
    {"num": 24, "batch": 3, "image_name": "portrait_nadia_kowalski", "kind": "portrait", "aspect": "1:1", "chapter": "ch03-ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["ch03/portrait_nadia.webp", "portraits/portrait_nadia_kowalski.webp"],
     "title": "35mm Dialogue Portrait — Nadia Kowalski in Rain-Beaded Diner Light",
     "subject": "Close-up portrait of 31-year-old Nadia Kowalski, fierce sleepless eyes, dark hair tied back with a wooden dispatcher pencil behind her ear, rain streaks cast across her cable-knit collar."},
    {"num": 25, "batch": 3, "image_name": "portrait_katja_memory", "kind": "portrait", "aspect": "1:1", "chapter": "ch03-ch04",
     "pack_dir": "03_noir_portraits", "cooked": ["portraits/portrait_katja_memory.webp"],
     "title": "35mm Memory Portrait — Katja in Dark Wool Scarf by Frozen Canal",
     "subject": "Poignant 35mm European art-house close-up portrait of Katja (26, dark wool winter scarf wrapped high, half of her face in soft silver shadow, unsentimental tender half-glance over shoulder in falling snow)."},
    {"num": 26, "batch": 3, "image_name": "portrait_radek_novak", "kind": "portrait", "aspect": "1:1", "chapter": "ch04",
     "pack_dir": "03_noir_portraits", "cooked": ["ch04/portrait_novak.webp", "portraits/portrait_radek_novak.webp"],
     "title": "35mm Dialogue Portrait — Foreman Radek Novak With Sub-Zero Breath",
     "subject": "Close-up portrait of 48-year-old freezer foreman Radek Novak, frost-chapped heavy jaw, quilted collar, plume of freezing white breath vapor curling across stark black shadow."},
    {"num": 27, "batch": 3, "image_name": "portrait_claire_vance", "kind": "portrait", "aspect": "1:1", "chapter": "ch05",
     "pack_dir": "03_noir_portraits", "cooked": ["ch05/portrait_claire.webp", "portraits/portrait_claire_vance.webp"],
     "title": "35mm Dialogue Portrait — Claire Vance in Blind-Slatted Shadow",
     "subject": "Close-up portrait of 41-year-old maritime attorney Claire Vance, razor-composed expression, dark turtleneck, horizontal hotel window blind shadow bars slicing across her cheekbones."},
    {"num": 28, "batch": 3, "image_name": "portrait_maren_lind", "kind": "portrait", "aspect": "1:1", "chapter": "ch05-ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["ch05/portrait_maren.webp", "portraits/portrait_maren_lind.webp"],
     "title": "35mm Dialogue Portrait — Maren Lind With Snow on Black Collar",
     "subject": "Close-up portrait of 36-year-old Maren Lind, unblinking calm analytical eyes, crisp cheekbones, melting snowflakes dotted on her black wool coat lapel."},
    {"num": 29, "batch": 3, "image_name": "portrait_henrik_dalgaard", "kind": "portrait", "aspect": "1:1", "chapter": "ch06",
     "pack_dir": "03_noir_portraits", "cooked": ["ch06/portrait_dalgaard.webp", "portraits/portrait_henrik_dalgaard.webp"],
     "title": "35mm Dialogue Portrait — Chairman Henrik Dalgaard on Bridge Wing",
     "subject": "Close-up portrait of 62-year-old Chairman Henrik Dalgaard, severe cabinet-minister composure, cropped silver hair, deep-set shadowed eyes amid blowing shipboard snow."},
    {"num": 30, "batch": 3, "image_name": "portrait_harbor_dispatcher", "kind": "portrait", "aspect": "1:1", "chapter": "ch01-ch02",
     "pack_dir": "03_noir_portraits", "cooked": ["portraits/portrait_harbor_dispatcher.webp"],
     "title": "35mm Dialogue Portrait — Night Harbor Radio Operator Behind Mic",
     "subject": "Close-up portrait of an older night harbor radio operator wearing vintage Bakelite single-ear headphones behind a perforated chrome broadcast microphone."},

    # ==================== BATCH 04 (031-040): CH01 & CH02 PROPS ====================
    {"num": 31, "batch": 4, "image_name": "prop_iron_radiator", "kind": "cutout", "aspect": "1:1", "chapter": "ch01",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_iron_radiator.webp"],
     "title": "Cast-Iron Tenement Steam Radiator With Bleed Valve",
     "subject": "2D game prop cutout of a ribbed vintage cast-iron tenement steam radiator with flaking paint texture and brass side bleed valve."},
    {"num": 32, "batch": 4, "image_name": "prop_bakelite_phone", "kind": "cutout", "aspect": "1:1", "chapter": "ch01",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_bakelite_phone.webp"],
     "title": "Vintage Black Bakelite Rotary Telephone & Coiled Cord",
     "subject": "2D game prop cutout of a heavy 1950s black Bakelite rotary desk telephone with metallic finger wheel and thick coiled handset cord."},
    {"num": 33, "batch": 4, "image_name": "prop_vestibule_mailboxes", "kind": "cutout", "aspect": "1:1", "chapter": "ch01",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_vestibule_mailboxes.webp"],
     "title": "Dented Brass Tenement Mailboxes With Box 4A Forced Open",
     "subject": "2D game prop cutout of a wall-mounted bank of six weathered tenement brass mailboxes with one middle door pried ajar holding a corner of an envelope."},
    {"num": 34, "batch": 4, "image_name": "prop_harbor_streetlamp", "kind": "cutout", "aspect": "3:4", "chapter": "ch01-ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_harbor_streetlamp.webp"],
     "title": "Snow-Crusted Cast-Iron Calder Harbor Streetlamp",
     "subject": "2D game prop cutout of a tall fluted northern European cast-iron harbor streetlamp post with glass lantern head encrusted in wet winter snow."},
    {"num": 35, "batch": 4, "image_name": "prop_reefer_container", "kind": "cutout", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["ch02/container_40b.webp", "props/prop_reefer_container.webp"],
     "title": "Open Corrugated Reefer Container 40-B With Seated Frozen Silhouettes",
     "subject": "2D game prop cutout of an industrial corrugated steel refrigerated shipping container end-frame with heavy locking bars swung open, revealing stark shadowed silhouettes seated motionless inside frost."},
    {"num": 36, "batch": 4, "image_name": "prop_harbor_ambulance", "kind": "cutout", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["ch02/harbor_ambulance.webp", "props/prop_harbor_ambulance.webp"],
     "title": "Municipal Harbor Ambulance & Wheeled Morgue Gurney",
     "subject": "2D game prop cutout of a boxy vintage European municipal harbor ambulance van in three-quarter side profile with rear doors open beside a wheeled steel gurney."},
    {"num": 37, "batch": 4, "image_name": "prop_mooring_bollard", "kind": "cutout", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_mooring_bollard.webp"],
     "title": "Cast-Iron Quay Mooring Bollard Wrapped With Frozen Hawser",
     "subject": "2D game prop cutout of a massive twin-horn cast-iron quay mooring bollard wrapped tightly in thick braided ship hawser rope dusted with ice."},
    {"num": 38, "batch": 4, "image_name": "prop_ship_gangway", "kind": "cutout", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_ship_gangway.webp"],
     "title": "Serrated Aluminum Ship Boarding Gangway & Rope Stanchions",
     "subject": "2D game prop cutout of an angled serrated-step maritime boarding gangway ramp with iron stanchions and taut safety ropes in side-view."},
    {"num": 39, "batch": 4, "image_name": "prop_autopsy_table", "kind": "cutout", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_autopsy_table.webp"],
     "title": "Porcelain & Stainless Municipal Morgue Drain Table",
     "subject": "2D game prop cutout of a vintage porcelain-pedestal and grooved stainless-steel municipal morgue autopsy drain table with side instrument tray."},
    {"num": 40, "batch": 4, "image_name": "prop_mortuary_drawers", "kind": "cutout", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "04_ch01_ch02_props", "cooked": ["props/prop_mortuary_drawers.webp"],
     "title": "Numbered Steel Cold-Drawer Wall Bank in Basement Morgue",
     "subject": "2D game prop cutout of a 3x3 bank of heavy stainless-steel basement morgue cold drawers with latch handles, one drawer slightly unlatched."},

    # ==================== BATCH 05 (041-050): CH03 & CH04 PROPS ====================
    {"num": 41, "batch": 5, "image_name": "prop_freight_boxcar", "kind": "cutout", "aspect": "16:9", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_freight_boxcar.webp"],
     "title": "Riveted Steel Harbor Rail Freight Boxcar With Sliding Door",
     "subject": "2D side-view game prop cutout of a weathered riveted steel port railway freight boxcar on iron bogie wheels with heavy corrugated sliding door."},
    {"num": 42, "batch": 5, "image_name": "prop_diner_booth", "kind": "cutout", "aspect": "4:3", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch03/diner_booth_silhouette.webp", "props/prop_diner_booth.webp"],
     "title": "Seated Booth Silhouettes Behind Rain-Streaked Diner 19 Glass",
     "subject": "2D game prop cutout of a vinyl diner window booth frame with two silhouetted coat-wearing figures seated opposite each other behind rain-beaded plate glass."},
    {"num": 43, "batch": 5, "image_name": "prop_security_flatbed", "kind": "cutout", "aspect": "16:9", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch03/quay4_truck.webp", "props/prop_security_flatbed.webp"],
     "title": "Quay 4 Security Pickup Truck With Tire Snow Chains",
     "subject": "2D side-three-quarter game prop cutout of a rugged 1970s industrial harbor security flatbed pickup truck fitted with tire snow chains and roof spotlight."},
    {"num": 44, "batch": 5, "image_name": "prop_diner_urn", "kind": "cutout", "aspect": "1:1", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_diner_urn.webp"],
     "title": "Commercial Diner Chrome Coffee Urn & Chipped Ceramic Mug",
     "subject": "2D game prop cutout of a tall vintage commercial diner chrome coffee brewer urn beside a thick diner ceramic mug and napkin dispenser."},
    {"num": 45, "batch": 5, "image_name": "prop_viaduct_lamp", "kind": "cutout", "aspect": "3:4", "chapter": "ch03",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_viaduct_lamp.webp"],
     "title": "Iron Viaduct Semaphore Signal & Caged Highway Lamp Mast",
     "subject": "2D game prop cutout of a riveted lattice-iron rail viaduct mast holding a semaphore blade and an overhanging caged highway sodium lamp fixture."},
    {"num": 46, "batch": 5, "image_name": "prop_helga_crate", "kind": "cutout", "aspect": "4:3", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch04/helga_hull_crate.webp", "props/prop_helga_crate.webp"],
     "title": "Salvaged Timber Crate Holding Torch-Cut Riveted Helga Hull Plate",
     "subject": "2D game prop cutout of an open heavy timber-and-angle-iron evidence crate holding a curved salvaged ship steel hull plate encrusted in frost and rivets."},
    {"num": 47, "batch": 5, "image_name": "prop_freezer_hooks", "kind": "cutout", "aspect": "3:4", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["ch04/freezer_hooks_cooler.webp", "props/prop_freezer_hooks.webp"],
     "title": "Hanging Cold-Storage Chain Hooks & Industrial Bait Cooler",
     "subject": "2D game prop cutout of overhead steel cold-storage rail chains with heavy iron cargo hooks hanging above a dented galvanized fish-bait cooler chest."},
    {"num": 48, "batch": 5, "image_name": "prop_ammonia_manifold", "kind": "cutout", "aspect": "3:4", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_ammonia_manifold.webp"],
     "title": "Rime-Frosted Anhydrous Ammonia Pipe Manifold & Purge Wheel",
     "subject": "2D game prop cutout of an industrial sub-zero refrigeration ammonia pipe manifold thickly coated in rime ice crystals with round pressure gauge and iron purge handwheel."},
    {"num": 49, "batch": 5, "image_name": "prop_freezer_curtains", "kind": "cutout", "aspect": "3:4", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_freezer_curtains.webp"],
     "title": "Hanging Frost-Scratched PVC Freezer Strip Curtain Frame",
     "subject": "2D game prop cutout of a heavy steel cold-vault doorway header hung with overlapping vertical industrial freezer strip curtains streaked with frost scratches."},
    {"num": 50, "batch": 5, "image_name": "prop_brine_grate", "kind": "cutout", "aspect": "4:3", "chapter": "ch04",
     "pack_dir": "05_ch03_ch04_props", "cooked": ["props/prop_brine_grate.webp"],
     "title": "Heavy Iron Cold-Storage Floor Brine Drain Grate",
     "subject": "2D game prop cutout of a heavy rectangular slotted cast-iron industrial floor brine drain grate pried halfway open with an iron crowbar."},

    # ==================== BATCH 06 (051-060): CH05 & CH06 PROPS ====================
    {"num": 51, "batch": 6, "image_name": "prop_reel_recorder", "kind": "cutout", "aspect": "4:3", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["ch05/brass_reel_deck.webp", "props/prop_reel_recorder.webp"],
     "title": "Mid-Century Portable Reel-to-Reel Magnetic Tape Recorder",
     "subject": "2D game prop cutout of a precision 1960s Nagra-style portable reel-to-reel magnetic tape deck with twin spoked metal reels, toggle switches, and analog VU meter."},
    {"num": 52, "batch": 6, "image_name": "prop_elevator_dial", "kind": "cutout", "aspect": "4:3", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_elevator_dial.webp"],
     "title": "Harborview Grand Half-Moon Mechanical Elevator Floor Dial",
     "subject": "2D game prop cutout of an ornate mid-century hotel brass semi-circular mechanical elevator floor indicator dial with pointer arrow aimed at floor 11."},
    {"num": 53, "batch": 6, "image_name": "prop_hotel_trolley", "kind": "cutout", "aspect": "4:3", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_hotel_trolley.webp"],
     "title": "11th-Floor Hotel Service Linen Cart With Folded Towels",
     "subject": "2D game prop cutout of a hushed luxury hotel housekeeping brass-and-canvas service trolley stacked with crisp folded linens and ice bucket."},
    {"num": 54, "batch": 6, "image_name": "prop_suite_decanter", "kind": "cutout", "aspect": "1:1", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_suite_decanter.webp"],
     "title": "Mid-Century Suite 1104 Bar Cart With Cut-Crystal Decanter",
     "subject": "2D game prop cutout of a sleek mid-century walnut-and-brass hotel lounge bar cart holding a faceted crystal whisky decanter and two lowball tumblers."},
    {"num": 55, "batch": 6, "image_name": "prop_diplomatic_pouch", "kind": "cutout", "aspect": "4:3", "chapter": "ch05",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_diplomatic_pouch.webp"],
     "title": "Leather Actuarial Diplomatic Briefcase With Brass Clasps",
     "subject": "2D game prop cutout of a structured dark leather maritime lawyer's attaché briefcase unlatched on a table with legal folders and teleprinter slips peeking out."},
    {"num": 56, "batch": 6, "image_name": "prop_pilot_skiff", "kind": "cutout", "aspect": "16:9", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["ch06/pilot_skiff.webp", "props/prop_pilot_skiff.webp"],
     "title": "Harbor Pilot Boarding Skiff Bow Against Steel Hull Rungs",
     "subject": "2D game prop cutout of a battered harbor pilot motor skiff bow with heavy rubber gunwale fenders and coiled mooring line dusted in snow."},
    {"num": 57, "batch": 6, "image_name": "prop_vhf_transceiver", "kind": "cutout", "aspect": "4:3", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["ch06/vhf_and_flare.webp", "props/prop_vhf_transceiver.webp"],
     "title": "Marine Bridge VHF Channel 16 Radio & Magnesium Distress Flare",
     "subject": "2D game prop cutout of a rugged ship-bridge marine VHF radio transceiver unit with coiled fist-microphone beside a cylindrical maritime hand distress flare."},
    {"num": 58, "batch": 6, "image_name": "prop_bulkhead_door", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_bulkhead_door.webp"],
     "title": "Heavy Naval Steel Watertight Door With Central Dog-Wheel",
     "subject": "2D game prop cutout of a heavy round-cornered naval steel ship watertight bulkhead door with thick round porthole glass and central six-spoke locking wheel."},
    {"num": 59, "batch": 6, "image_name": "prop_bridge_telegraph", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_bridge_telegraph.webp"],
     "title": "Ship Bridge Engine-Order Telegraph & Binnacle Compass",
     "subject": "2D game prop cutout of a classic ship bridge pedestal engine-order telegraph lever stand paired with a hooded maritime binnacle compass."},
    {"num": 60, "batch": 6, "image_name": "prop_orla_lifering", "kind": "cutout", "aspect": "1:1", "chapter": "ch06",
     "pack_dir": "06_ch05_ch06_props", "cooked": ["props/prop_orla_lifering.webp"],
     "title": "Ice-Crusted Ship Deck Lifebuoy Ring Mounted on Railing",
     "subject": "2D game prop cutout of a weathered maritime cork lifebuoy ring strapped to a section of listing steel ship deck railing with icicles hanging below."},

    # ==================== BATCH 07 (061-070): LEDGER SCRIBBLES PART 1 ====================
    {"num": 61, "batch": 7, "image_name": "scribble_zero_dial", "kind": "scribble", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_thermostat.webp"],
     "title": "Pocket Ledger Scribble — Spider-Cracked Zeroed Thermostat",
     "subject": "Quick notebook ink sketch of a round refrigeration temperature gauge with spider-cracked glass and indicator needle resting flat at zero."},
    {"num": 62, "batch": 7, "image_name": "scribble_helga_seal", "kind": "scribble", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_helga_seal.webp"],
     "title": "Pocket Ledger Scribble — Crushed Brass Customs Seal (Tug Helga)",
     "subject": "Quick notebook ink sketch of a crimped circular maritime customs lead-and-brass wire seal stamped with a small tugboat anchor mark."},
    {"num": 63, "batch": 7, "image_name": "scribble_maren_badge", "kind": "scribble", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_maren_badge.webp"],
     "title": "Pocket Ledger Scribble — Stained Magnetic Port Compliance Badge",
     "subject": "Quick notebook ink sketch of a clip-on port authority magnetic ID card with a dark ink smudge across its lower corner."},
    {"num": 64, "batch": 7, "image_name": "scribble_ammonia_slide", "kind": "scribble", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_ammonia.webp"],
     "title": "Pocket Ledger Scribble — Chemical Lung-Frost Autopsy Slide",
     "subject": "Quick notebook ink sketch of a glass pathology microscope slide showing crystalline chemical frost patterns alongside a small glass vial."},
    {"num": 65, "batch": 7, "image_name": "scribble_coal_steps", "kind": "scribble", "aspect": "1:1", "chapter": "ch02",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch2_coal_steps.webp"],
     "title": "Pocket Ledger Scribble — Crane 04 Seawall Coal Steps",
     "subject": "Quick notebook ink sketch of narrow stone seawall steps descending beneath an iron harbor crane hook toward dark water."},
    {"num": 66, "batch": 7, "image_name": "scribble_brother_photo", "kind": "scribble", "aspect": "1:1", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_brother_photo.webp"],
     "title": "Pocket Ledger Scribble — Salt-Curled Seaman Snapshot",
     "subject": "Quick notebook ink sketch of a curled vintage instant photograph showing a young deckhand in a knit watch cap standing by a tugboat rail."},
    {"num": 67, "batch": 7, "image_name": "scribble_helga_sheet", "kind": "scribble", "aspect": "1:1", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_helga_ledger.webp"],
     "title": "Pocket Ledger Scribble — Signed Helga Casualty Photostat",
     "subject": "Quick notebook ink sketch of a folded maritime casualty ledger form with tabular ruled lines and an underlined cursive signature at the bottom."},
    {"num": 68, "batch": 7, "image_name": "scribble_freezer_card", "kind": "scribble", "aspect": "1:1", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_keycard.webp"],
     "title": "Pocket Ledger Scribble — Punched Quay 4 Freezer Access Card",
     "subject": "Quick notebook ink sketch of a heavy industrial punched-hole plastic cold-storage gate keycard on a steel lanyard clip."},
    {"num": 69, "batch": 7, "image_name": "scribble_shattered_lamp", "kind": "scribble", "aspect": "1:1", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_sodium_lamp.webp"],
     "title": "Pocket Ledger Scribble — Shattered Sodium Lamp & Iron Wrench",
     "subject": "Quick notebook ink sketch of a broken overhead caged streetlamp bulb bursting into glass shards beside a heavy iron pipe wrench."},
    {"num": 70, "batch": 7, "image_name": "scribble_canal_matchbook", "kind": "scribble", "aspect": "1:1", "chapter": "ch03",
     "pack_dir": "07_ledger_scribbles_a", "cooked": ["scribbles/scribble_ch3_matchbook.webp"],
     "title": "Pocket Ledger Scribble — Damp Canal-Street Matchbook",
     "subject": "Quick notebook ink sketch of a bent paper matchbook flipped open to show three remaining paper matches."},

    # ==================== BATCH 08 (071-080): LEDGER SCRIBBLES PART 2 ====================
    {"num": 71, "batch": 8, "image_name": "scribble_room_tag", "kind": "scribble", "aspect": "1:1", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_katja_tag14.webp"],
     "title": "Pocket Ledger Scribble — Katja's Diamond Brass Key Tag #14",
     "subject": "Quick notebook ink sketch of a vintage diamond-shaped hotel room brass key fob attached to an iron skeleton key on a split ring."},
    {"num": 72, "batch": 8, "image_name": "scribble_torch_weld", "kind": "scribble", "aspect": "1:1", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_hull_weld.webp"],
     "title": "Pocket Ledger Scribble — Oxy-Acetylene Torch Cut Across Keel",
     "subject": "Quick notebook ink sketch of a riveted ship steel plate sliced cleanly through by a jagged slag-beaded oxy-acetylene torch cut."},
    {"num": 73, "batch": 8, "image_name": "scribble_carbon_manifest", "kind": "scribble", "aspect": "1:1", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_carbon_manifest.webp"],
     "title": "Pocket Ledger Scribble — Wax-Interleaved Carbon Shipping Manifest",
     "subject": "Quick notebook ink sketch of a multi-ply carbon-copy cargo manifest pad with top wax tissue sheet peeled diagonally back."},
    {"num": 74, "batch": 8, "image_name": "scribble_purge_valve", "kind": "scribble", "aspect": "1:1", "chapter": "ch04",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch4_purge_valve.webp"],
     "title": "Pocket Ledger Scribble — Emergency Ammonia Purge Wheel",
     "subject": "Quick notebook ink sketch of a spoked industrial shutoff valve wheel and pressurized pipe joint venting vapor."},
    {"num": 75, "batch": 8, "image_name": "scribble_tape_spools", "kind": "scribble", "aspect": "1:1", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_tape_reel.webp"],
     "title": "Pocket Ledger Scribble — Twin Magnetic Tape Spools & Waveform",
     "subject": "Quick notebook ink sketch of two interlocking reel-to-reel magnetic tape spools threading past a playback head."},
    {"num": 76, "batch": 8, "image_name": "scribble_suite_fob", "kind": "scribble", "aspect": "1:1", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_suite_key.webp"],
     "title": "Pocket Ledger Scribble — Harborview Grand Suite 1104 Key Fob",
     "subject": "Quick notebook ink sketch of an ornate luxury hotel heavy tasseled brass suite key."},
    {"num": 77, "batch": 8, "image_name": "scribble_auditor_wire", "kind": "scribble", "aspect": "1:1", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_auditor_wire.webp"],
     "title": "Pocket Ledger Scribble — Bought Federal Auditor Wire Slip",
     "subject": "Quick notebook ink sketch of a perforated bank wire transfer tape strip pinned to an official maritime seal stamp."},
    {"num": 78, "batch": 8, "image_name": "scribble_bullet_glass", "kind": "scribble", "aspect": "1:1", "chapter": "ch05",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch5_cracked_pane.webp"],
     "title": "Pocket Ledger Scribble — Spider-Cracked 11th-Floor Window Pane",
     "subject": "Quick notebook ink sketch of a single round bullet puncture radiating concentric spiderweb fractures through thick plate glass."},
    {"num": 79, "batch": 8, "image_name": "scribble_marine_flare", "kind": "scribble", "aspect": "1:1", "chapter": "ch06",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch6_flare.webp"],
     "title": "Pocket Ledger Scribble — Burning Magnesium Hand Distress Flare",
     "subject": "Quick notebook ink sketch of a maritime handheld distress flare cylinder spitting fierce hatched sparks and smoke."},
    {"num": 80, "batch": 8, "image_name": "scribble_vhf_microphone", "kind": "scribble", "aspect": "1:1", "chapter": "ch06",
     "pack_dir": "08_ledger_scribbles_b", "cooked": ["scribbles/scribble_ch6_ch16_mic.webp"],
     "title": "Pocket Ledger Scribble — Coiled VHF Ch. 16 Fist Microphone",
     "subject": "Quick notebook ink sketch of a ribbed marine radio push-to-talk fist microphone with heavy coiled cord."},

    # ==================== BATCH 09 (081-090): TACTILE FORENSIC MODAL PLATES ====================
    {"num": 81, "batch": 9, "image_name": "modal_wax_envelope", "kind": "plate", "aspect": "4:3", "chapter": "ch01",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch1_wax_envelope.webp"],
     "title": "Tactile Modal Plate — Box 4A Damp Envelope With Oxblood Wax Seal",
     "subject": "First-person overhead forensic macro close-up of a damp heavy Manila envelope resting on dark wood, strictly monochrome black-and-white ink EXCEPT for one deep oxblood red (#8A2222) cracked wax seal."},
    {"num": 82, "batch": 9, "image_name": "modal_revolver_cylinder", "kind": "plate", "aspect": "4:3", "chapter": "ch01",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch1_revolver_cylinder.webp"],
     "title": "Tactile Modal Plate — Open .38 Cylinder Showing Two Brass Rounds",
     "subject": "Macro noir graphic-novel close-up of gloved hands swinging open the 6-chamber cylinder of a worn snub-nose .38 revolver: four empty black chambers and two dull cartridges, pure high-contrast monochrome silver-halide ink."},
    {"num": 83, "batch": 9, "image_name": "modal_zero_thermostat", "kind": "plate", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch2_zero_thermostat.webp"],
     "title": "Tactile Modal Plate — Frost-Cracked Reefer Dial With Red Needle at Zero",
     "subject": "Macro noir close-up of a frost-crusted corrugated shipping container refrigeration dial with spider-cracked glass; strictly monochrome black-and-white ink EXCEPT for the single deep oxblood (#7A1C1C) indicator needle resting dead flat on zero."},
    {"num": 84, "batch": 9, "image_name": "modal_clerk_effects", "kind": "plate", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch2_clerk_effects.webp"],
     "title": "Tactile Modal Plate — Oxblood-Streaked Port Badge & Tug Helga Seal",
     "subject": "Macro noir close-up on wet dark wool cloth showing a magnetic port compliance ID card with a single oxblood (#7A1C1C) corner smear beside a tarnished round customs wire seal."},
    {"num": 85, "batch": 9, "image_name": "modal_autopsy_certificate", "kind": "plate", "aspect": "4:3", "chapter": "ch02",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch2_autopsy_certificate.webp"],
     "title": "Tactile Modal Plate — Pre-Signed Hypothermia Sheet & Ammonia Slide",
     "subject": "Macro noir close-up on a stainless morgue tray: a pre-signed paper death certificate under a magnifying loupe beside a frosted chemical lung slide, single oxblood (#7A1C1C) official stamp."},
    {"num": 86, "batch": 9, "image_name": "modal_diner_formica", "kind": "plate", "aspect": "4:3", "chapter": "ch03",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch3_diner_formica.webp"],
     "title": "Tactile Modal Plate — Diner 19 Booth Table Under Sodium Amber Light",
     "subject": "Overhead noir close-up of a wet Formica diner tabletop beside rain-streaked glass: a curled seaman snapshot next to a casualty ledger sheet and black coffee mug, strictly monochrome ink with ONE warm sodium-amber (#C87D20) window reflection pool."},
    {"num": 87, "batch": 9, "image_name": "modal_sabotaged_keel", "kind": "plate", "aspect": "4:3", "chapter": "ch04",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch4_sabotaged_keel.webp"],
     "title": "Tactile Modal Plate — Rime-Scraped Torch Cut on Helga Keel Plate",
     "subject": "Macro noir close-up of white rime ice scraped off a salvaged ship steel keel plate to reveal an intentional melted oxy-acetylene torch cut across iron rivets, strictly monochrome ink with subtle pale ice-cyan (#7CC6D6) freezer tube reflection."},
    {"num": 88, "batch": 9, "image_name": "modal_confiscation_tin", "kind": "plate", "aspect": "4:3", "chapter": "ch04",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch4_confiscation_tin.webp"],
     "title": "Tactile Modal Plate — Seamen's Stopped Watches & Katja's Brass Tag #14",
     "subject": "Macro noir close-up inside an open rusted tin box holding dead seamen's stopped pocket watches, coins, and a diamond-shaped hotel key tag with a tiny dried crimson lacquer speck, cold #7CC6D6 freezer rim light on pure black-and-white ink."},
    {"num": 89, "batch": 9, "image_name": "modal_brass_reels", "kind": "plate", "aspect": "4:3", "chapter": "ch05",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch5_brass_reels.webp"],
     "title": "Tactile Modal Plate — Spinning Tungsten-Brass Magnetic Tape Reels",
     "subject": "Macro noir close-up of a mid-century reel-to-reel magnetic tape recorder in a dark luxury hotel suite, strictly monochrome black-and-white ink EXCEPT for the twin warm tungsten-brass (#B58D3D) metal tape spools and VU meter."},
    {"num": 90, "batch": 9, "image_name": "modal_marine_vhf", "kind": "plate", "aspect": "4:3", "chapter": "ch06",
     "pack_dir": "09_tactile_modals", "cooked": ["modals/modal_ch6_marine_vhf.webp"],
     "title": "Tactile Modal Plate — Ice-Crusted VHF Dial Tuned to 156.80 MHz Ch. 16",
     "subject": "Macro noir close-up of an ice-dusted ship bridge marine VHF transceiver rotary tuner and toggle breaker in darkness, strictly monochrome ink illuminated along one edge by fierce distress-flare orange (#D94E1F)."},

    # ==================== BATCH 10 (091-100): 35MM CHAPTER SCENE PLATES ====================
    {"num": 91, "batch": 10, "image_name": "scene_tenement_stairwell", "kind": "plate", "aspect": "16:9", "chapter": "ch01",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch1_tenement_stairwell.webp"],
     "title": "35mm Chapter Plate — Four-Flight Tenement Cutaway & Curb Sedan",
     "subject": "Wide architectural side-cutaway 2.5D diorama frame of a bleak 4-story port tenement building in winter snow: Herman in dark wool coat descending zigzag stairwell flights toward a snowy curb where an unmarked sedan idles with a single oxblood (#8A2222) tail-lamp."},
    {"num": 92, "batch": 10, "image_name": "scene_berth_fourteen", "kind": "plate", "aspect": "16:9", "chapter": "ch02",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch2_berth14_orla.webp"],
     "title": "35mm Chapter Plate — Moored MV Orla & Crane 04 Oxblood Beacon",
     "subject": "Wide 35mm noir harbor shot of the ice-caked reefer vessel MV Orla moored beneath towering lattice gantry Crane 04 in driving snow, pure black-and-white ink chiaroscuro with ONE small deep oxblood (#7A1C1C) crane warning beacon."},
    {"num": 93, "batch": 10, "image_name": "scene_basement_morgue", "kind": "plate", "aspect": "16:9", "chapter": "ch02",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch2_basement_morgue.webp"],
     "title": "35mm Chapter Plate — Dr. Soren & Herman Across the Autopsy Table",
     "subject": "Wide 35mm European noir frame inside a tiled municipal basement morgue: stooped coroner Dr. Soren and coat-clad Herman standing opposite each other across a gleaming porcelain drain table under stark overhead light."},
    {"num": 94, "batch": 10, "image_name": "scene_iron_viaduct", "kind": "plate", "aspect": "16:9", "chapter": "ch03",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch3_iron_viaduct.webp"],
     "title": "35mm Chapter Plate — Elevated Iron Viaduct & Boxcar Searchlights",
     "subject": "Wide 35mm Jean-Pierre Melville noir composition of an elevated riveted iron viaduct staircase descending into a snowbound harbor rail yard of steel boxcars raked by two sweeping sodium-amber (#C87D20) lantern beams."},
    {"num": 95, "batch": 10, "image_name": "scene_diner_nineteen", "kind": "plate", "aspect": "16:9", "chapter": "ch03",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch3_diner19_amber.webp"],
     "title": "35mm Chapter Plate — All-Night Diner 19 Glowing Sodium Amber in Snow",
     "subject": "Wide 35mm noir night exterior of a solitary harbor-road diner in black winter slush; pure silver-halide black-and-white ink everywhere EXCEPT warm sodium-amber (#C87D20) light spilling through rain-beaded plate-glass windows onto two silhouetted booth figures."},
    {"num": 96, "batch": 10, "image_name": "scene_katja_canal", "kind": "plate", "aspect": "16:9", "chapter": "ch03",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch3_katja_canal_memory.webp"],
     "title": "35mm Memory Plate — Katja by the Frozen Calder Canal Rail",
     "subject": "Pure silver-halide monochrome 35mm Janus Films flashback wide frame: a quiet winter canal lined with shuttered brick warehouses, Katja in dark wool scarf leaning on an iron bridge rail looking back through gentle snow, zero color."},
    {"num": 97, "batch": 10, "image_name": "scene_freezer_catwalks", "kind": "plate", "aspect": "16:9", "chapter": "ch04",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch4_quay4_freezer.webp"],
     "title": "35mm Chapter Plate — Three-Tier -18C Cold-Storage Catwalks",
     "subject": "Architectural 2.5D cutaway wide shot of a cavernous three-tier industrial cold-storage vault with climbable steel-grate catwalk stairs, hanging hooks, white breath vapor, and subtle pale ice-cyan (#7CC6D6) vapor-tight ceiling tubes."},
    {"num": 98, "batch": 10, "image_name": "scene_suite_lounge", "kind": "plate", "aspect": "16:9", "chapter": "ch05",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch5_suite1104_brass.webp"],
     "title": "35mm Chapter Plate — Hushed Suite 1104 Above the Harbor Blizzard",
     "subject": "Wide 35mm noir interior cutaway of mid-century luxury Hotel Suite 1104 eleven stories above a snow-swept harbor: sunken lounge, wet slush footprints on carpet, panoramic blizzard window, and warm tungsten-brass (#B58D3D) wall sconces."},
    {"num": 99, "batch": 10, "image_name": "scene_listing_orla", "kind": "plate", "aspect": "16:9", "chapter": "ch06",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch6_listing_orla_flare.webp"],
     "title": "35mm Chapter Plate — 15-Degree Listing MV Orla & Magnesium Flare",
     "subject": "Monumental 16:9 2.5D cutaway wide shot of the reefer ship MV Orla listing at a dramatic 15-degree tilt in black breakwater swells and horizontal snow; one burning magnesium distress flare (#D94E1F) on the foredeck casts long ink-black railing shadows."},
    {"num": 100, "batch": 10, "image_name": "scene_breakwater_dawn", "kind": "plate", "aspect": "16:9", "chapter": "ch06",
     "pack_dir": "10_chapter_scenes", "cooked": ["scenes/scene_ch6_535am_grey_dawn.webp"],
     "title": "35mm Finale Plate — 05:35 AM Grey Dawn Over Calder Breakwater",
     "subject": "Completely still, austere 35mm Bela Tarr and Janus Films wide horizon shot at 05:35 AM grey winter dawn: calm slate-silver estuary water, snow-dusted stone breakwater, distant Coast Guard cutter silhouette, pure monochrome silver-grey and black ink."},

    # ==================== BATCH 11 (101-105): CRITERION UI & EPILOGUE ART ====================
    {"num": 101, "batch": 11, "image_name": "ui_criterion_title", "kind": "plate", "aspect": "16:9", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_criterion_title_bg.webp"],
     "title": "Criterion Key Art — Lone Figure on Snowy Quay Facing Listing Ship",
     "subject": "Criterion Collection style 35mm noir title-screen key art with generous dark negative space on the left for typography: on the right, a lone figure in a black wool coat stands at a snowy stone quay edge facing a distant listing cargo vessel with one tiny #8A2222 oxblood mast light."},
    {"num": 102, "batch": 11, "image_name": "ui_harbor_compass", "kind": "scribble", "aspect": "1:1", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_harbor_compass_emblem.webp"],
     "title": "Hand-Inked Harbor Pilot Compass Rose & Tide Dial Emblem",
     "subject": "Precision copperplate dip-pen maritime compass rose and 12-hour night tide ring emblem."},
    {"num": 103, "batch": 11, "image_name": "ui_film_splice", "kind": "plate", "aspect": "16:9", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_35mm_splice_strip.webp"],
     "title": "Archival 35mm Acetate Film-Splice Leader With Sprocket Holes",
     "subject": "High-contrast macro darkroom contact print of a physical 35mm black-and-white cinema film splice seam with rectangular sprocket perforations,diagonal splice tape line, and silver-halide grain."},
    {"num": 104, "batch": 11, "image_name": "ui_deduction_stamp", "kind": "scribble", "aspect": "1:1", "chapter": "ui",
     "pack_dir": "11_title_and_emblems", "cooked": ["ui/ui_deduction_anchor_stamp.webp"],
     "title": "Hand-Carved Maritime Anchor & Balance Rubber-Stamp Emblem",
     "subject": "Weathered circular rubber-stamp ink impression showing a fouled harbor anchor crossed with actuarial balance scales, no words."},
    {"num": 105, "batch": 11, "image_name": "scene_seawall_epilogue", "kind": "plate", "aspect": "16:9", "chapter": "ch06",
     "pack_dir": "11_title_and_emblems", "cooked": ["scenes/scene_epilogue_seawall_ledger.webp"],
     "title": "35mm Epilogue Still-Life — Wet Pocket Ledger, Tag #14 & .38 on Seawall",
     "subject": "Quiet 35mm monochrome morning still-life on snow-dusted granite seawall stone: an open damp pocket notebook fluttering in dawn wind beside a diamond brass key tag and an unloaded snub-nose revolver, zero color."},

    # ==================== BATCH 12 (106-115): PRIORITY 1 HERMAN VOSS LOCOMOTION ====================
    {"num": 106, "batch": 12, "priority": 1, "image_name": "herman_walk_contact_a", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_walk_contact_a.webp"],
     "title": "Herman Voss Walk Frame 1 — Right Boot Contact Strike",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, walk cycle frame 1: right boot heel strike forward, left coat tail swinging back, quiet resolute posture."},
    {"num": 107, "batch": 12, "priority": 1, "image_name": "herman_walk_pass_a", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_walk_pass_a.webp"],
     "title": "Herman Voss Walk Frame 2 — Passing Stride Over Right Boot",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, walk cycle frame 2: passing stride over planted right boot, hands near coat pockets, quiet downward gaze."},
    {"num": 108, "batch": 12, "priority": 1, "image_name": "herman_walk_contact_b", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_walk_contact_b.webp"],
     "title": "Herman Voss Walk Frame 3 — Left Boot Contact Strike",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, walk cycle frame 3: left boot heel strike forward, right shoulder swinging naturally, wool coat parting slightly."},
    {"num": 109, "batch": 12, "priority": 1, "image_name": "herman_walk_pass_b", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_walk_pass_b.webp"],
     "title": "Herman Voss Walk Frame 4 — Passing Stride Over Left Boot",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, walk cycle frame 4: passing stride over planted left boot, shoulders hunched slightly against winter draft."},
    {"num": 110, "batch": 12, "priority": 1, "image_name": "herman_hurry_stride", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_hurry_stride.webp"],
     "title": "Herman Voss — Urgent Brisk Forward Hurry Stride",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, urgent brisk forward-leaning stride with overcoat hem billowing sharply behind him."},
    {"num": 111, "batch": 12, "priority": 1, "image_name": "herman_turn_pivot", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_turn_pivot.webp"],
     "title": "Herman Voss — Mid-Turn Pivot Over Shoulder",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, mid-turn pivot glancing sharply back over his shoulder as his heavy wool coat flares around his calves."},
    {"num": 112, "batch": 12, "priority": 1, "image_name": "herman_stair_descend_a", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_stair_descend_a.webp"],
     "title": "Herman Voss Descending Stairs Frame A — Lower Step Plant",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, descending stairs frame A: right boot reaching downward onto a lower step, left hand grazing an unseen handrail, no stairs drawn."},
    {"num": 113, "batch": 12, "priority": 1, "image_name": "herman_stair_descend_b", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_stair_descend_b.webp"],
     "title": "Herman Voss Descending Stairs Frame B — Passing Downward",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, descending stairs frame B: left foot stepping down past bent right knee, wool coat draping along downward diagonal slope, no stairs drawn."},
    {"num": 114, "batch": 12, "priority": 1, "image_name": "herman_stair_ascend_a", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_stair_ascend_a.webp"],
     "title": "Herman Voss Ascending Stairs Frame A — Knee Raised Climb",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, ascending stairs frame A: leaning forward climbing a step, right knee raised onto higher tread, no stairs drawn."},
    {"num": 115, "batch": 12, "priority": 1, "image_name": "herman_stair_ascend_b", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01b_herman_locomotion", "cooked": ["sprites/herman_stair_ascend_b.webp"],
     "title": "Herman Voss Ascending Stairs Frame B — Upward Push-Off",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, ascending stairs frame B: pushing upward onto planted left boot, right hand raised slightly forward for balance, no stairs drawn."},

    # ==================== BATCH 13 (116-120): PRIORITY 1 HERMAN VOSS ACTIONS ====================
    {"num": 116, "batch": 13, "priority": 1, "image_name": "herman_crouch_walk", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01c_herman_actions", "cooked": ["sprites/herman_crouch_walk.webp"],
     "title": "Herman Voss — Low Stealth Creeping Stride",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, low stealth creeping stride with knees bent and head tucked deep into upturned coat collar."},
    {"num": 117, "batch": 13, "priority": 1, "image_name": "herman_kneel_inspect", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01c_herman_actions", "cooked": ["sprites/herman_kneel_inspect.webp"],
     "title": "Herman Voss — Kneeling Clue Inspection Pose",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, kneeling on one knee examining a low floor or mailbox clue closely with bare right hand extended."},
    {"num": 118, "batch": 13, "priority": 1, "image_name": "herman_door_knock", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01c_herman_actions", "cooked": ["sprites/herman_door_knock.webp"],
     "title": "Herman Voss — Door Knock & Latch Reach Pose",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, standing tall raising his right knuckles to knock on a door or grip a latch."},
    {"num": 119, "batch": 13, "priority": 1, "image_name": "herman_wall_lean", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01c_herman_actions", "cooked": ["sprites/herman_wall_lean.webp"],
     "title": "Herman Voss — Quiet Reflective Wall-Lean Idle",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, quiet reflective idle leaning one shoulder back as if against a tenement wall, hands deep in coat pockets, weary eyes."},
    {"num": 120, "batch": 13, "priority": 1, "tier": "essential", "image_name": "herman_collar_snow", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01c_herman_actions", "cooked": ["sprites/herman_collar_snow.webp"],
     "title": "Herman Voss — Bracing Collar Tightly Against Winter Snow",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, pulling his heavy wool coat collar tightly up around his jaw while bracing against blowing winter snow."},

    # ==================== BATCH 14 (121-132): ESSENTIAL MOVEMENT & CORE GAMEPLAY PACK ====================
    {"num": 121, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/01_herman_sprites/001_herman_idle_coat.webp",
     "image_name": "herman_stairs_flashlight_down", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/herman_stairs_flashlight_down.webp"],
     "title": "Herman Voss — Descending Stairs Aiming Brass Flashlight Downward",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, stepping cautiously downward on unseen stairs while aiming a cylindrical brass harbor flashlight downward ahead of his boots, no stairs drawn, no painted light cone."},
    {"num": 122, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/01_herman_sprites/001_herman_idle_coat.webp",
     "image_name": "herman_stairs_flashlight_up", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/herman_stairs_flashlight_up.webp"],
     "title": "Herman Voss — Ascending Stairs Aiming Brass Flashlight Upward",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, open white dress shirt collar under heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, leaning forward climbing unseen stairs with right knee raised while aiming a cylindrical brass harbor flashlight forward-upward, no stairs drawn, no painted light cone."},
    {"num": 123, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/01_herman_sprites/001_herman_idle_coat.webp",
     "image_name": "herman_hurt_idle", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch06",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/herman_hurt_idle.webp"],
     "title": "Herman Voss — Winded Injured Standing Idle Clutching Rib/Forearm",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, damp tousled dark hair, no glasses, heavy black wool winter overcoat slightly scuffed with snow), facing right in three-quarter side profile, standing winded and hunched slightly while pressing his right hand over his bandaged left forearm."},
    {"num": 124, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/01_herman_sprites/001_herman_idle_coat.webp",
     "image_name": "herman_door_open_push", "kind": "cutout", "aspect": "3:4", "chapter": "all",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/herman_door_open_push.webp"],
     "title": "Herman Voss — Leaning Shoulder-First Pushing Heavy Door Open",
     "subject": "Single full-body 2D game character sprite of Herman Voss (28-year-old lean maritime clerk, tousled dark damp hair, no glasses, heavy knee-length black wool winter overcoat with upturned collar), facing right in three-quarter side profile, bracing boots and leaning forward shoulder-first with both palms pushing open an unseen heavy frosted door, no door drawn."},
    {"num": 125, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/014_nadia_parka_standing.webp",
     "image_name": "nadia_walk_stride_a", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch06",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/nadia_walk_stride_a.webp"],
     "title": "Nadia Kowalski Walk Frame A — Brisk Right Boot Stride",
     "subject": "Single full-body 2D game character sprite of Nadia Kowalski (31-year-old harbor radio dispatcher, dark hair tied back with pencil behind ear, thick cable-knit sweater under unzipped dark winter utility parka, sturdy boots), facing right in three-quarter side profile, walk cycle frame A: brisk forward stride with right boot planted ahead and parka hem swinging."},
    {"num": 126, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/014_nadia_parka_standing.webp",
     "image_name": "nadia_walk_stride_b", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch06",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/nadia_walk_stride_b.webp"],
     "title": "Nadia Kowalski Walk Frame B — Passing Stride Glancing Back",
     "subject": "Single full-body 2D game character sprite of Nadia Kowalski (31-year-old harbor radio dispatcher, dark hair tied back with pencil behind ear, thick cable-knit sweater under unzipped dark winter utility parka, sturdy boots), facing right in three-quarter side profile, walk cycle frame B: passing stride over left boot while glancing alertly ahead with one hand near parka pocket."},
    {"num": 127, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/014_nadia_parka_standing.webp",
     "image_name": "nadia_radio_call", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch06",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/nadia_radio_call.webp"],
     "title": "Nadia Kowalski — Crouching Low Keying Handheld Harbor Radio",
     "subject": "Single full-body 2D game character sprite of Nadia Kowalski (31-year-old harbor radio dispatcher, dark hair tied back, thick knit sweater under dark winter utility parka), facing right in three-quarter side profile, crouched low on one knee speaking quietly into a rugged vintage handheld VHF radio handset."},
    {"num": 128, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/020_railyard_lantern_guard.webp",
     "image_name": "patrol_guard_walk_a", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch04",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/patrol_guard_walk_a.webp"],
     "title": "Night Patrolman Walk Frame A — Heavy Boot Patrol Stride",
     "subject": "Single full-body 2D game character sprite of a syndicate freight-yard night patrolman in a heavy dark trenchcoat and fur-lined winter cap, facing right in side profile, walk cycle frame A: heavy boot stride forward while carrying an industrial caged storm lantern low at arm's length, no painted light cone."},
    {"num": 129, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/020_railyard_lantern_guard.webp",
     "image_name": "patrol_guard_walk_b", "kind": "cutout", "aspect": "3:4", "chapter": "ch03-ch04",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/patrol_guard_walk_b.webp"],
     "title": "Night Patrolman Walk Frame B — Passing Stride Raising Lantern",
     "subject": "Single full-body 2D game character sprite of a syndicate freight-yard night patrolman in a heavy dark trenchcoat and fur-lined winter cap, facing right in side profile, walk cycle frame B: passing step raising his caged storm lantern forward to sweep unseen boxcars, no painted light cone."},
    {"num": 130, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/016_novak_freezer_vest.webp",
     "image_name": "novak_walk_hook", "kind": "cutout", "aspect": "3:4", "chapter": "ch04",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/novak_walk_hook.webp"],
     "title": "Foreman Radek Novak — Stalking Walk Stride With Cargo Hook",
     "subject": "Single full-body 2D game character sprite of cold-storage foreman Radek Novak (48-year-old stocky dock foreman in thick quilted sub-zero freezer vest over heavy turtleneck, insulated gloves, iron key ring at belt), facing right in three-quarter profile, heavy stalking walk stride forward gripping a short steel cargo hook low in his right hand."},
    {"num": 131, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/018_maren_lind_overcoat.webp",
     "image_name": "maren_walk_coat", "kind": "cutout", "aspect": "3:4", "chapter": "ch05-ch06",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/maren_walk_coat.webp"],
     "title": "Maren Lind — Composed Measured Walk Stride With Portfolio",
     "subject": "Single full-body 2D game character sprite of Compliance Director Maren Lind (36, clinical composure, tailored knee-length black wool coat dusted with snow flecks, leather gloves), facing right in three-quarter profile, measured unhurried walking stride holding a slim leather archival portfolio against her hip."},
    {"num": 132, "batch": 14, "priority": 1, "tier": "essential", "ref_image": "assets/art_pack/02_cast_sprites/019_dalgaard_bridge_cashmere.webp",
     "image_name": "dalgaard_bridge_gesture", "kind": "cutout", "aspect": "3:4", "chapter": "ch06",
     "pack_dir": "01d_essential_movement", "cooked": ["sprites/dalgaard_bridge_gesture.webp"],
     "title": "Chairman Henrik Dalgaard — Turning Authoritative Bridge-Wing Stance",
     "subject": "Single full-body 2D game character sprite of Port Authority Chairman Henrik Dalgaard (62, granite patrician features, cropped silver hair, double-breasted dark cashmere maritime overcoat billowing slightly in gale), facing right in three-quarter profile, turning sharply with one leather-gloved hand raised in a cold commanding gesture."},
]


def tier_for(entry: Dict[str, object]) -> str:
    """Classify each asset as 'essential' (character movement/gameplay/portraits) or 'deferred_later'."""
    explicit = entry.get("tier")
    if isinstance(explicit, str) and explicit in ("essential", "deferred_later"):
        return explicit
    num = int(entry["num"])
    # Core characters, locomotion, actions, and dialogue portraits are essential.
    if num <= 30 or num >= 106:
        return "essential"
    # Props (#031-#060), scribbles (#061-#080), modal plates (#081-#090),
    # 16:9 scene plates (#091-#100), and UI emblems (#101-#105) are deferred_later.
    return "deferred_later"


def default_ref_for(entry: Dict[str, object]) -> Optional[str]:
    explicit = entry.get("ref_image")
    if isinstance(explicit, str) and explicit:
        return explicit
    image_name = str(entry["image_name"])
    if image_name.startswith("herman_") or image_name == "portrait_herman_bruised":
        return "assets/art_pack/01_herman_sprites/001_herman_idle_coat.webp"
    return None


def full_prompt_for(entry: Dict[str, object]) -> str:
    subj = str(entry["subject"])
    kind = str(entry["kind"])
    if kind == "cutout":
        return subj + CUTOUT_SUFFIX
    if kind == "scribble":
        return subj + SCRIBBLE_SUFFIX
    if kind == "portrait":
        return subj + PORTRAIT_SUFFIX
    return subj + PLATE_SUFFIX


def find_artifact(image_name: str) -> Optional[Path]:
    # Check raw staging inside repo first (used by generate_nano_banana_pack.py), then Antigravity artifact dir
    if RAW_STAGING_DIR.exists():
        staged = sorted(RAW_STAGING_DIR.glob(f"*{image_name}*.png")) + sorted(RAW_STAGING_DIR.glob(f"*{image_name}*.jpg")) + sorted(RAW_STAGING_DIR.glob(f"*{image_name}*.webp"))
        if staged:
            return staged[-1]
    matches = sorted(ARTIFACT_DIR.glob(f"{image_name}_*.jpg")) + sorted(ARTIFACT_DIR.glob(f"{image_name}_*.png"))
    if not matches:
        for ext in (".png", ".jpg", ".webp"):
            exact = ARTIFACT_DIR / f"{image_name}{ext}"
            if exact.exists():
                return exact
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

    master_rel = f"art_pack/{pack_dir}/{num:03d}_{image_name}.webp"
    master_dest = REPO / "assets" / master_rel
    master_dest.parent.mkdir(parents=True, exist_ok=True)
    master_img = raw_img.copy()
    if max(master_img.size) > 1280:
        master_img.thumbnail((1280, 1280), Image.Resampling.LANCZOS)
    master_img.save(master_dest, "WEBP", quality=86, method=6)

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
            plate = raw_img.copy()
            plate.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
            plate.save(dest, "WEBP", quality=85, method=6)
            stats = {"w": plate.width, "h": plate.height, "bytes": dest.stat().st_size}
        cooked_outputs.append({"path": f"assets/cooked/{rel}", **stats})

    return {
        "num": num,
        "batch": entry["batch"],
        "tier": tier_for(entry),
        "id": image_name,
        "title": entry["title"],
        "kind": kind,
        "chapter": entry["chapter"],
        "master_path": f"assets/{master_rel}",
        "master_bytes": master_dest.stat().st_size,
        "cooked": cooked_outputs,
    }


def rebuild_manifest_and_catalog() -> Dict[str, object]:
    ART_PACK_DIR.mkdir(parents=True, exist_ok=True)
    completed: List[Dict[str, object]] = []
    full_queue: List[Dict[str, object]] = []

    for entry in CATALOG:
        num = int(entry["num"])
        image_name = str(entry["image_name"])
        pack_dir = str(entry["pack_dir"])
        master_rel = f"assets/art_pack/{pack_dir}/{num:03d}_{image_name}.webp"
        master_dest = REPO / master_rel
        is_done = master_dest.exists()

        prompt_text = full_prompt_for(entry)
        tier = tier_for(entry)
        priority = int(entry.get("priority", 1 if tier == "essential" else 3))
        ref_rel = default_ref_for(entry)
        full_queue.append({
            "num": num,
            "batch": entry["batch"],
            "priority": priority,
            "tier": tier,
            "id": image_name,
            "title": entry["title"],
            "kind": entry["kind"],
            "aspect": entry["aspect"],
            "chapter": entry["chapter"],
            "status": "completed" if is_done else "queued",
            "ref_image": ref_rel,
            "master_path": master_rel,
            "cooked_paths": [f"assets/cooked/{r}" for r in entry["cooked"]],  # type: ignore[union-attr]
            "prompt": prompt_text,
        })

        if is_done:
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
                "priority": priority,
                "tier": tier,
                "id": image_name,
                "title": entry["title"],
                "kind": entry["kind"],
                "chapter": entry["chapter"],
                "master_path": master_rel,
                "master_bytes": master_dest.stat().st_size,
                "cooked": cooked_info,
            })

    essential_items = [q for q in full_queue if q["tier"] == "essential"]
    essential_completed = [q for q in essential_items if q["status"] == "completed"]
    essential_queued = [q for q in essential_items if q["status"] == "queued"]
    deferred_items = [q for q in full_queue if q["tier"] == "deferred_later"]
    deferred_queued = [q for q in deferred_items if q["status"] == "queued"]

    manifest = {
        "project": "BALLAST",
        "generator": "Nano Banana 3 (gemini-nano-banana-3 / 35mm India-Ink Noir Pipeline)",
        "quota_policy": "essential_only_movement_and_gameplay",
        "total_planned": len(CATALOG),
        "total_completed": len(completed),
        "total_queued": len(CATALOG) - len(completed),
        "essential_planned": len(essential_items),
        "essential_completed": len(essential_completed),
        "essential_queued": len(essential_queued),
        "deferred_queued": len(deferred_queued),
        "assets": completed,
    }
    (ART_PACK_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    queue_json = json.dumps(full_queue, indent=2) + "\n"
    (ART_PACK_DIR / "prompts_001_105.json").write_text(queue_json, encoding="utf-8")
    (ART_PACK_DIR / "prompts_all.json").write_text(queue_json, encoding="utf-8")

    # Build permanent note for all deferred non-essential assets (saved for way later)
    deferred_rows = []
    for item in deferred_queued:
        cooked_str = ", ".join(f"`{p}`" for p in item["cooked_paths"])
        deferred_rows.append(
            f"| `{item['num']:03d}` | Batch `{item['batch']:02d}` | `{item['id']}` | {item['kind']} ({item['aspect']}) | `{item['chapter']}` | {item['title']} | {cooked_str} |"
        )
    deferred_table = "\n".join(deferred_rows) if deferred_rows else "_All deferred items completed._"
    deferred_md = f"""# BALLAST — Deferred Non-Essential Art Backlog (Saved For Way Later)

> **Quota Policy (Updated Dec 31, 2026):** Nano Banana 3 generation quota is reserved **strictly for Essential Movement & Core Gameplay Sprites** (`tier: "essential"`, e.g. Herman locomotion/stairs/actions + cast/enemy walk cycles `#121`–`#132`).
>
> All **{len(deferred_queued)} remaining non-essential static props, extra ledger scribbles, forensic modal plates, 16:9 chapter scene plates, and UI emblems** (`#046`–`#105`) are **intentionally deferred for way later** so we never burn image quota on secondary art while building core gameplay.

## How Nothing Is Lost
- Every deferred asset keeps its **exact archival 35mm India-ink prompt, aspect ratio, and `assets/cooked/` runtime target path** inside [`prompts_all.json`](prompts_all.json) (filtered by `"tier": "deferred_later"` and `"status": "queued"`).
- Meanwhile, Chapters 02–06 can be coded immediately in `DEFERRED_ART` mode using procedural ink placeholders — whenever you decide way later to generate these deferred items, they will hot-swap in automatically with zero code edits.

## How to Resume This Deferred Backlog Way Later
When you want to generate these {len(deferred_queued)} deferred artworks later:

```bash
# Option A — Run via Gemini API key one-at-a-time (only deferred_later items):
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --tier deferred_later --push-every 10

# Option B — Ask Antigravity in chat:
# "Resume generating the deferred_later items in assets/art_pack/DEFERRED_BACKLOG.md"
```

## Deferred Assets List ({len(deferred_queued)} Saved For Later)

| # | Batch | Asset ID | Type | Chapter | Title | Runtime `assets/cooked/` Target(s) |
|---:|---|---|---|---|---|---|
{deferred_table}
"""
    (ART_PACK_DIR / "DEFERRED_BACKLOG.md").write_text(deferred_md, encoding="utf-8")

    # Build human-readable assets/art_pack/README.md
    rows = []
    for item in full_queue:
        if item["status"] == "completed":
            badge = "DONE (Nano Banana 3)"
        elif item["tier"] == "essential":
            badge = "QUEUED · ESSENTIAL"
        else:
            badge = "DEFERRED · WAY LATER"
        cooked_str = ", ".join(f"`{p}`" for p in item["cooked_paths"])
        rows.append(
            f"| `{item['num']:03d}` | Batch `{item['batch']:02d}` | `{item['id']}` | {item['kind']} ({item['aspect']}) | `{item['chapter']}` | **{badge}** | {cooked_str} |"
        )
    table_md = "\n".join(rows)
    total_n = len(CATALOG)
    readme_md = f"""# BALLAST — {total_n}-Sprite & Noir Art Nano Banana 3 Pack (`assets/art_pack/`)

- **Completed & Cooked in Repo:** **{len(completed)} / {total_n}** bespoke Nano Banana 3 assets (plus `49` foundational creative artworks in [`../../creative_gallery/`](../../creative_gallery/) = **{49 + len(completed)} total AI artworks** currently in repo).
- **Active Quota Policy — Essential Sprites Only (`{len(essential_completed)} / {len(essential_items)}` done, `{len(essential_queued)}` queued):**
  - Already live: **25/25 Herman Voss core/locomotion/action sprites** (`#001`–`#010`, `#106`–`#120`), **10/10 cast standing sprites** (`#011`–`#020`), **10/10 35mm dialogue portraits** (`#021`–`#030`), plus **15 Ch.01–Ch.03 props** (`#031`–`#045`).
  - Queued for Jan 1+ essential-only runs (**Batch 14 `#121`–`#132`**): 12 essential movement & gameplay cutouts (Herman flashlight stair climb/descend, hurt idle, door push + Nadia walk/radio, Night Patrolman walk, Novak walk, Maren walk, Dalgaard bridge gesture).
- **Deferred For Way Later (`{len(deferred_queued)}` items, `#046`–`#105`):** Saved cleanly in **[`DEFERRED_BACKLOG.md`](DEFERRED_BACKLOG.md)** so scheduled runs **never** spend quota on non-essential static props, extra scribbles, modal plates, scene plates, or UI emblems until you ask later.
- **Resumable One-at-a-Time Generator:** [`../../pipeline/generate_nano_banana_pack.py`](../../pipeline/generate_nano_banana_pack.py)
- **Full Machine-Readable Prompt Queue (`001–{total_n}`):** [`prompts_all.json`](prompts_all.json) (mirrored in [`prompts_001_105.json`](prompts_001_105.json) for link compatibility)

## Resuming One-at-a-Time With Auto Git Push Every 10 Sprites
```bash
# Default: generates ONLY essential movement/gameplay sprites (tier=essential):
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --tier essential --push-every 10

# Way later: generate the deferred props, scribbles, modals & scene plates:
GEMINI_API_KEY="..." python3 pipeline/generate_nano_banana_pack.py --tier deferred_later --push-every 10
```

## Full {total_n}-Asset Inventory (`001` – `{total_n}`)

| # | Batch | Asset ID | Type | Chapter | Status | Runtime `assets/cooked/` Target(s) |
|---:|---|---|---|---|---|---|
{table_md}
"""
    (ART_PACK_DIR / "README.md").write_text(readme_md, encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch", type=int, default=None, help="Specific batch number (1..13) to cook")
    parser.add_argument("--num", type=int, default=None, help="Single asset number (1..120) to cook")
    parser.add_argument("--available", action="store_true", help="Cook all newly available Nano Banana artifacts on disk")
    args = parser.parse_args()

    cooked_now = []
    if args.num is not None:
        items = [e for e in CATALOG if int(e["num"]) == args.num]
        for entry in items:
            res = cook_item(entry)
            cooked_now.append(res)
            print(f"  [#{res['num']:03d}] {res['id']} -> {res['master_path']}")
    elif args.batch is not None:
        items = [e for e in CATALOG if int(e["batch"]) == args.batch]
        for entry in items:
            res = cook_item(entry)
            cooked_now.append(res)
            print(f"  [#{res['num']:03d}] {res['id']} -> {res['master_path']}")
    elif args.available:
        for entry in CATALOG:
            num = int(entry["num"])
            image_name = str(entry["image_name"])
            pack_dir = str(entry["pack_dir"])
            master_dest = REPO / "assets" / f"art_pack/{pack_dir}/{num:03d}_{image_name}.webp"
            if not master_dest.exists() and find_artifact(image_name) is not None:
                res = cook_item(entry)
                cooked_now.append(res)
                print(f"  [#{res['num']:03d}] {res['id']} -> {res['master_path']}")
    else:
        raise SystemExit("Pass --batch <1..13>, --num <1..120>, or --available")

    manifest = rebuild_manifest_and_catalog()
    print(
        f"Cooked {len(cooked_now)} new asset(s). "
        f"Cumulative Nano Banana 3 Pack: {manifest['total_completed']}/{manifest['total_planned']}."
    )


if __name__ == "__main__":
    main()
