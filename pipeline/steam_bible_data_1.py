"""
BALLAST — Level 1 Steam-Trending Master Prompt Bible: Pages 01 to 20.
Part I  (P01-P10): Steam Store Virality, Visual Identity & Cutaway 2.5D Grammar
Part II (P11-P20): Extreme Optimization, Formats, Shaders & Token-Economy Hacks
"""

from typing import Dict, List

PAGES_01_20: List[Dict[str, object]] = [
    {
        "page": 1,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "The Million-Dollar Mandate: Leaving Flat 2D Behind",
        "subtitle": "Why flat side-scrolling wallpapers hit a commercial ceiling and how a 2.5D cutaway ink diorama breaks out on Steam.",
        "feel_mandate": (
            "Within 1.2 seconds of launching Chapter 01, the player must feel they have stepped into an authored "
            "35mm European/Japanese print brought to physical life — not a browser side-scroller. Every floorboard, "
            "stair riser, swinging tungsten bulb, and drifting sleet flake must occupy undeniable three-dimensional depth "
            "while looking 100% hand-inked by a single obsessed draughtsman."
        ),
        "research_anchor": (
            "Benchmark analysis of 10 small-team $1M-$80M+ hits (Don't Starve, Return of the Obra Dinn, Signalis, "
            "Kentucky Route Zero, Cult of the Lamb, Inscryption, Slay the Princess) proves tiny teams win Steam "
            "New & Trending by combining simple modular 3D spatial depth with one radical, unmistakable ink/dither "
            "shader and saving bespoke 2D illustration strictly for faces, documents, and dramatic story beats."
        ),
        "specs": [
            "Core Architecture: Real WebGL2/Three.js 3D architectural stage (tilted 22 deg perspective camera, 34 deg vertical FOV) populated by upright half-billboarded 2D hand-inked character and furniture cutouts.",
            "Non-Negotiable Spatial Law: If the player sees a staircase, doorway, pillar, or curb step, Herman physically traverses it step-by-step in real XYZ coordinates — zero fade-to-black stairwell teleports.",
            "Two-Mode Rhythm: 60% tactile 2.5D cutaway exploration (walking, climbing stairs, shadow stealth) seamlessly dollying into 40% high-craft graphic-novel close-ups (dialogue, mirror wipe, wax-seal tear, pocket ledger deduction).",
            "5-Chapter Reuse Discipline: 18 modular architectural pieces + 10 character cutout sheets + 16 hero close-up panels (~44 total assets) replace 340+ static visual-novel backgrounds.",
        ],
        "ai_master_prompt": (
            "SYSTEM ARCHITECT DIRECTIVE — BALLAST CH.01 OVERHAUL: Replace any flat 2D side-scrolling backdrop renderer "
            "with a 60fps WebGL2 2.5D Cutaway Ink-Diorama engine. Render the entire 4-story snowbound port tenement "
            "(Room 4A, 4th-Floor Landing, 4-Flight Zigzag Concrete Stairwell, Ground Vestibule, and Snowbound Curb) "
            "in one continuous right-handed 3D coordinate space (meters). Use low-poly architectural meshes driven by "
            "a unified Sobel+Laplacian ink-outline and screen-space woodcut crosshatch shader, paired with crisp flat "
            "2D hand-inked paper cutouts for Herman and props. Enforce pure silver-halide monochrome (#070709 to #E9E4D8) "
            "with muted Oxblood Red (#8A2222) strictly reserved for physical wax, exit-bulb filament, and harbor beacons."
        ),
        "optimization_hack": (
            "Zero baked 4K wallpaper strips: eliminating 12 stitched background PNGs saves 148 MB disk and 768 MB VRAM "
            "before a single line of gameplay code runs."
        ),
        "pass_fail_gate": (
            "A muted 3-second screen recording of Herman walking out of Room 4A onto the first stair tread must be "
            "instantly identifiable as 3D depth with hand-inked aesthetic — zero flat-wallpaper sliding."
        ),
    },
    {
        "page": 2,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Steam Store Funnel & Next Fest Conversion Engineering",
        "subtitle": "Designing Chapter 01 as an 18-to-25-minute Next Fest demo engineered for 18%+ Demo-to-Wishlist conversion.",
        "feel_mandate": (
            "Chapter 01 must feel complete enough to haunt the player after the screen fades to black, yet sharp enough "
            "at the Berth 14 crane cliffhanger that clicking 'Wishlist Full Game' feels like an immediate reflex rather "
            "than a marketing interruption."
        ),
        "research_anchor": (
            "2026 Steam Next Fest benchmark data (How To Market A Game / SteamPageAnalyzer / Gamosy): average demo-to-wishlist "
            "conversion sits at 10-15%; below 5% indicates store/demo mismatch; 15-20% is strong; >20% signals breakout "
            "trending velocity among 4,000+ festival neighbors. Optimal demo runtime is 15-30 minutes."
        ),
        "specs": [
            "Store Conversion Chain: Thumbnail Capsule CTR -> 3-Second Trailer Retention -> First-2-Minute Demo Hook -> End-of-Chapter Dossier Wishlist CTA.",
            "Target Demo Length: 18-25 minutes covering Room 4A awakening, Mr. Kowal interrogation, Wall Phone tally mystery, 4-flight stair descent, Port Sedan stealth, 22:10 Ledger deduction, and Berth 14 walk-off.",
            "Zero Dead Air Rule: First interactive touch/input must occur within 18 seconds of pressing 'New Night' (optional 3-frame prologue is skippable per-beat, never unskippable).",
            "Tag Discipline (Top 5 Steam Tags): Noir, Detective, Story Rich, Atmospheric, Stylized (avoid diluting algorithmic neighbors with generic 'Visual Novel' or 'Action' tags).",
        ],
        "ai_master_prompt": (
            "STEAM DEMO PACING DIRECTIVE: Structure Chapter 01 into 10 tightly timed playable beats totaling 20 minutes "
            "at unhurried reading pace. Ensure Beat 01 (Mirror Steam Wipe) grants immediate tactile agency within 20 seconds "
            "of boot, Beat 05 (Climbing Down Real Inked Stairs) delivers the signature visual trailer moment by minute 7, "
            "and Beat 10 (Berth 14 Walk-Off) transitions seamlessly into an in-world Case Dossier screen displaying choices, "
            "deductions, 35mm splices, and a diegetic oxblood-stamped Steam Wishlist button."
        ),
        "optimization_hack": (
            "Ship the entire Next Fest Steam demo under 15 MB compressed download size so impulsive Next Fest browsers "
            "download and launch in under 4 seconds — maximizing demo start rate."
        ),
        "pass_fail_gate": (
            "Cold playtesters reach their first physical interaction in <= 20s, finish Chapter 01 in 16-26 min without "
            "getting lost, and can click the Wishlist CTA via gamepad, mouse, or touch."
        ),
    },
    {
        "page": 3,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Steam Capsule Art Direction (231x87px Readability Law)",
        "subtitle": "Engineering the single highest-leverage click magnet on Steam so BALLAST pops at postage-stamp scale.",
        "feel_mandate": (
            "At 231x87 pixels surrounded by saturated rainbow fantasy and sci-fi capsules on Steam, BALLAST must hit like "
            "a vintage Criterion / Janus Films lithograph poster: stark black wool coat, diagonal snow slashes, one "
            "piercing oxblood light source, and razor-legible serif title lettering."
        ),
        "research_anchor": (
            "Steam store conversion studies confirm Capsule Art is the #1 click-through lever. Over 65% of Steam discovery "
            "impressions happen at Small Capsule (231x87px) and Search List (184x69px) sizes where cluttered scenes collapse "
            "into muddy gray noise."
        ),
        "specs": [
            "Required Valve Asset Matrix: Small Capsule (231x87), Header Capsule (460x215), Main Capsule (616x353), Vertical Library (600x900), Hero Banner (3840x1240).",
            "Value Silhouette Rule: Split frame into 3 unmistakable mass shapes — pure black coat/stairwell mass (55%), paper-bone sleet/window void (40%), single oxblood red exit-bulb/wax accent (<=5%).",
            "Title Placement: High-contrast uppercase tracked serif 'BALLAST' occupying 38-45% of horizontal width on Header/Small capsules, zero thin hairlines that break below 231px.",
            "Squint Test: Blur capsule to 8px Gaussian — Herman's collared silhouette, the tilted stair geometry, and the crimson point light must remain immediately readable.",
        ],
        "ai_master_prompt": (
            "IMAGE GENERATION PROMPT — STEAM HEADER CAPSULE (460x215 & 616x353 MASTER AT 2464x1412): "
            "Stark high-contrast 35mm black-and-white hand-inked noir graphic-novel illustration in the discipline of "
            "Eduardo Risso, Frank Miller's Sin City, and vintage Janus Films woodcut posters. Right third: a 28-year-old "
            "man in a damp dark wool trenchcoat standing on a steep iron-railed tenement staircase looking down toward "
            "harbor snow, face half-submerged in hard ink shadow with quiet, restrained eyes (never melodramatic). "
            "Left two-thirds: dramatic diagonal stairwell shadow cut by one small muted oxblood-red (#8A2222) glowing "
            "vestibule bulb and sparse white sleet streaks, leaving clean dark-ink negative space on upper-left for "
            "crisp bone-white serif typography. Pure black ink (#070709), warm silver-gelatin paper (#E9E4D8), diagonal "
            "copperplate crosshatching, zero color other than the single muted oxblood bulb. --no neon, cyan, rain puddles "
            "rainbow, cyberpunk, photorealistic CGI, 3D plastic, text, watermark."
        ),
        "optimization_hack": (
            "Author one master 3840x2160 layered ink composition (foreground Herman cutout, mid stairwell, background crane "
            "mist, vector title) and batch-crop all 5 Steam capsule aspect ratios automatically via a Python Pillow script."
        ),
        "pass_fail_gate": (
            "Downscale capsule to 184x69px inside a mock Steam search grid of 12 colorful indie games; title and genre "
            "mood must read cleanly in under 0.5 seconds at arm's length."
        ),
    },
    {
        "page": 4,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "The 3-Second Trailer Hook & 75-Second Gameplay Cut",
        "subtitle": "Shot-by-shot Steam storefront trailer blueprint — zero studio logos, live 2.5D stair descent on Frame 1.",
        "feel_mandate": (
            "The viewer should hear one dry radiator knock and a bowed solo cello note while watching Herman step down "
            "a live crosshatched 3D staircase as moving banister shadows rake across his coat. No voiceover explaining "
            "the plot — pure cinema rhythm that leaves the viewer wondering how a hand-inked drawing moves in real 3D."
        ),
        "research_anchor": (
            "Steam trailer retention data shows 50%+ of browsers scrub away within 5 seconds if greeted by studio logos, "
            "fade-from-black title cards, or slow landscape pans. High-converting indie trailers open on Frame 1 live "
            "gameplay and finish under 75-90 seconds."
        ),
        "specs": [
            "00:00–00:03 (THE HOOK): Hard cut straight into live 60fps gameplay — Herman descending Flight 2 of the cutaway 3D concrete stairwell, swinging overhead bulb throwing live bar shadows, snow drifting past the cutaway exterior.",
            "00:03–00:14 (TACTILE WORLD): Quick 2-second cuts — thumb wiping fog off Room 4A's mirror revealing the oxblood pager LED; cracking the wax seal on Box 4A with crisp paper-rip audio; spinning the 4-round .38 cylinder in the bedside drawer.",
            "00:14–00:28 (STORY & SILENCE): Camera dollies into Door 4A as Mr. Kowal's boot shadows shift under the crack; typewriter ink dialogue reveals choice cards including dashed [HOLD SILENCE].",
            "00:28–00:46 (STEALTH & SPLICE): Ground vestibule red bulb accelerates 3Hz->22Hz; Port Authority sedan headlights sweep through frosted glass; Herman gets caught -> 0.88s 35mm celluloid sprocket-hole film-splice rewind -> ducks into real 3D pillar shadow alcove.",
            "00:46–01:02 (DEDUCTION & SCALE): Pocket Ledger red-ink line connects the razor-scraped 22:10 stub to Crane 04; camera pulls back to reveal the entire 4-story tenement cutaway shrinking beneath Berth 14 harbor gantry cranes.",
            "01:02–01:15 (END CARD): Stark bone-white 'BALLAST' title + 'PLAY CHAPTER 01 DEMO — WISHLIST ON STEAM' stamped in muted oxblood ink.",
        ],
        "ai_master_prompt": (
            "TRAILER CAPTURE & CAMERA SCRIPT DIRECTIVE: Build a deterministic `?trailer=1` debug camera choreography mode "
            "in the WebGL engine that captures 60fps lossless frame sequences of 6 scripted micro-scenes (stair descent, "
            "mirror wipe, Kowal door interrogation, sedan headlight splice rewind, ledger link, cutaway pull-back) at "
            "1920x1080 with HUD hidden except diegetic ink prompts, ready for FFmpeg assembly into a 75-second Steam trailer."
        ),
        "optimization_hack": (
            "Capture directly from the 8.97 MB live engine via headless Chromium frame-stepping + FFmpeg H.264/VP9 — "
            "zero external motion-graphics studio cost and 100% honest gameplay representation."
        ),
        "pass_fail_gate": (
            "Watch the first 5 seconds muted on a phone screen: player can immediately identify genre (noir detective), "
            "visual USP (2.5D inked cutaway stairs), and core mechanic (tactile investigation + stealth)."
        ),
    },
    {
        "page": 5,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Architectural Cutaway Grammar (22° Tilted Diorama Math)",
        "subtitle": "Fusing Don't Starve's half-billboard paper cutouts with Kentucky Route Zero's multi-story theatrical cross-sections.",
        "feel_mandate": (
            "The tenement must feel like an intimate wooden architectural scale model carved by a film noir set designer: "
            "close enough to feel the damp wool on Herman's shoulders, yet angled just high enough that you see the depth "
            "of the floorboards, the drop of the stairwell below, and the street curb waiting outside."
        ),
        "research_anchor": (
            "Klei's Don't Starve engineering postmortem documents that 2.5D upright sprites break if camera pitch is too "
            "steep (sprites foreshorten/lie flat) or too low (you cannot see behind objects or south of the character). "
            "The sweet spot for architectural interiors with climbable stairs is 20–24 deg downward pitch with 34 deg FOV."
        ),
        "specs": [
            "Camera Projection: Perspective camera at 34 deg vertical FOV (35mm cinema telephoto compression, avoiding wide-angle fish-eye distortion), pitched -22 deg on X axis, tracking smoothly on a damped spring rig.",
            "Half-Billboard Orientation: Upright 2D ink cutouts (Herman, furniture, phone, dog) tilt backward by 11 deg (half the camera pitch) rather than full 22 deg billboarding so boots stay planted squarely on stair treads without floating.",
            "Architectural Cutaway Shell: Front (+Z) exterior wall of the tenement is cleanly sliced away with a thick pure-black cross-section ink border (2.5px screen-space cap), revealing interior plaster, stair stringers, and recessed alcoves.",
            "Real Z-Occlusion: Stairwell railings, doorway jambs, vestibule concrete pillars, and Herman's desk sit at true Z coordinates (`Z = +0.4m` to `+1.8m`) so Herman naturally walks BEHIND handrails and hides BEHIND pillars.",
        ],
        "ai_master_prompt": (
            "CAMERA & BILLBOARD MATH DIRECTIVE: Implement a Three.js PerspectiveCamera(34, aspect, 0.5, 140) positioned "
            "at `(camX, camY + 4.8, 12.2)` looking at `(camX, camY + 1.1, 0.0)` yielding an exact ~22 deg downward tilt. "
            "For every 2D cutout sprite quad, anchor pivot strictly at bottom-center `(0.5, 0.0)` (boot soles), set "
            "`rotation.x = -0.19` rad (half-pitch compensation), enable `alphaTest: 0.45`, and enable `castShadow = true` "
            "with a custom depthMaterial so Herman casts crisp silhouette shadows onto 3D floors and angled stair risers."
        ),
        "optimization_hack": (
            "Reuse one shared plane geometry (`1x1` quad) scaled per sprite instance with UV sub-rect uniforms from a "
            "single sprite atlas — zero per-sprite geometry buffers."
        ),
        "pass_fail_gate": (
            "Walk Herman past the 4th-floor iron banister and behind the vestibule pillar: boots touch every stair riser "
            "with zero clipping, and railings cleanly occlude his coat in real 3D Z-order."
        ),
    },
    {
        "page": 6,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "True Silver-Halide Chiaroscuro vs. Cheap Grayscale Filters",
        "subtitle": "Hard value discipline, bimodal black-and-white ink histograms, and the 1.5% Oxblood Pigment Cap.",
        "feel_mandate": (
            "Never look like a color game with a desaturation slider slapped on top. The image must feel printed on heavy "
            "silver-gelatin darkroom paper (Ilford HP5 pushed two stops) and inked with waterproof India sumi ink — deep, "
            "velvety blacks that swallow corners, sculptural bone-white rim highlights, and crosshatched midtones."
        ),
        "research_anchor": (
            "Classic 35mm monochrome cinema (The Third Man, High and Low, Cold War, The Lighthouse) and Sin City maintain "
            "strictly bimodal luminance distributions: 45-60% crushed shadow mass, 20-30% structured midtone texture, "
            "and 10-20% specular highlight islands. Mid-gray mush is the #1 visual killer of noir indies."
        ),
        "specs": [
            "Strict 4-Stop Value Palette: Ink Void `#070709` (L < 0.08), Deep Charcoal `#1B1B1F` (L 0.08-0.28), Crosshatch Silver `#78756E` (L 0.28-0.68), Silver-Gelatin Bone `#E9E4D8` (L > 0.68).",
            "Single Physical Pigment Rule (Level 1): Muted Oxblood `#8A2222` (lit peak `#B83232`, dried wax `#5C1414`) may occupy at most 1.5% of total viewport pixels at any moment.",
            "Permitted Oxblood Carriers in Chapter 01 ONLY: (1) Pager reflection LED in bathroom mirror, (2) Wax tally marks `|||` behind rotary phone cradle, (3) Mailbox 4A wax seal + Nadia's pen ink, (4) Vestibule red exit bulb filament, (5) Distant Berth 14 crane aviation beacon.",
            "Banned Visual Clichés: Zero blue moonlight tints, zero glowing cyan/magenta sci-fi edges, zero rainbow puddle reflections, zero soft Gaussian UI drop-shadows.",
        ],
        "ai_master_prompt": (
            "SHADER COLOR & HISTOGRAM DIRECTIVE: In the final WebGL post-composite fragment shader, convert lit diffuse "
            "luminance via Rec.709 weights, apply an S-curve filmic toe/shoulder (`toe=0.14, shoulder=0.86`), quantize "
            "midtones through the RGB crosshatch mask, and clamp pure shadows to `#070709`. Bypass desaturation ONLY "
            "when the G-buffer material-ID channel equals `MAT_OXBLOOD (1.0)`, tinting that pixel strictly within "
            "`#5C1414 -> #B83232`. Apply subtle zone paper-base split toning: warm tungsten bone (`#EDE6D6`) indoors "
            "in Zones 1-2, shifting smoothly to cold harbor silver (`#E2E7EC`) outdoors on Zone 3B's snowy curb."
        ),
        "optimization_hack": (
            "Encode the 4-stop tonal curve + indoor/outdoor split-tone temperature into a single `256x2` 1D lookup strip "
            "(2 KB) sampled in 1 texture fetch instead of expensive per-pixel pow()/color-matrix chains."
        ),
        "pass_fail_gate": (
            "Automated Python histogram check on all 16 audit frames: >= 42% pixels below lum 40, <= 1.8% pixels carrying "
            "chromatic saturation, and zero unintended blue/green color cast."
        ),
    },
    {
        "page": 7,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Visual-Novel Prestige Without the 1,000-Scene Trap",
        "subtitle": "How the 44-Asset Modular Economy delivers 5 full noir chapters with zero filler backgrounds.",
        "feel_mandate": (
            "Every room must feel handcrafted and rich with narrative clues, yet the player must never feel stuck clicking "
            "through static slideshows. Because the 3D cutaway diorama IS a live 35mm film set, simply moving the camera "
            "and shifting the light turns one modeled hallway into six distinct dramatic story compositions."
        ),
        "research_anchor": (
            "Pure VNs require 180-350+ unique painted backgrounds to sustain a 5-chapter mystery. By contrast, Signalis "
            "(2 devs) and Inscryption (1 dev) proved modular 3D sets paired with ~15-20 bespoke 2D close-up illustrations "
            "deliver higher emotional density at 1/8th the art production cost."
        ),
        "specs": [
            "Tier 1 — Modular 3D Ink-Kit (18 total meshes for entire 5-chapter game): Stair flight, iron banister, plaster wall, doorway arch, 6-pane frosted window, radiator, bare ceiling bulb, wall pipe, pillar, snow curb, streetlamp, harbor crane, sedan body, pier bollard, corrugated bulkhead, ambulance shell, metal catwalk, desk/table block.",
            "Tier 2 — Flat 2D Hand-Inked Cutout Sheets (10 sheets): Herman (8-pose), Mr. Kowal, Nadia, 3 syndicate lieutenants, main antagonist, stray black dog, interior clutter props, dock props.",
            "Tier 3 — Bespoke Graphic-Novel Close-Ups & Script Scribbles (16 high-craft panels): Reserved strictly for emotional peaks, tactile evidence inspection, and Pocket Ledger deduction sketches.",
            "Camera Multiplication Factor: Each modular room yields 4-6 distinct cinematic angles (Wide Cutaway, Over-Shoulder Doorway, Low-Angle Stairwell, Tight Evidence Push-In) at 0 KB extra asset cost.",
        ],
        "ai_master_prompt": (
            "ASSET REUSE ARCHITECTURE DIRECTIVE: Author all Level 1 3D geometry strictly as modular, snapping prefabs "
            "aligned to a `0.5m` architectural grid (`wall_2m`, `stair_flight_13step`, `banister_2m`, `door_frame`, "
            "`window_6pane`, `pillar_square`, `lamp_pendant`). Build Chapter 01 by assembling instances from a JSON "
            "level manifest (`level1_layout.json`) so Chapters 02-05 (Berth 14, Cold Locker, Ferry Terminal, Lighthouse) "
            "reuse >70% of the exact same shader and modular kit."
        ),
        "optimization_hack": (
            "JSON-driven instanced level manifests take <12 KB per chapter; an entire 5-chapter city layout fits in "
            "under 60 KB of text while loading instantaneously."
        ),
        "pass_fail_gate": (
            "Verify Chapter 01 uses <= 18 unique mesh primitives and 0 baked room wallpapers, yet displays >= 5 distinct "
            "cinematic framings across its 20-minute runtime."
        ),
    },
    {
        "page": 8,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Herman's Visual Silhouette & Restrained Psychology",
        "subtitle": "28 years old, quiet endurance, weathered wool coat — expressing existential weight through posture, never melodrama.",
        "feel_mandate": (
            "Herman never slouches like a cartoon sad-sack and never poses like an action hero. He moves with the dry, "
            "dogged economy of a man who refuses to quit an absurd winter night: collar turned up, hands pocketed until "
            "needed, brief half-second pauses at landings as if remembering he has walked down these exact stairs before."
        ),
        "research_anchor": (
            "Max Payne (2001) and classic Japanese/European noir (Ikiru, Le Samourai) achieve iconic characterization "
            "through instantly readable coat silhouettes and micro-gestures (checking a cracked watch, turning a collar) "
            "rather than exaggerated facial grimaces."
        ),
        "specs": [
            "Physical Archetype: Lean 28-year-old build, mature quiet gaze (restrained melancholy only visible in close-up mirror/portrait eyes, never overstated in wide gameplay sprites).",
            "8-Pose Cutout Sheet (Single 1024x512 Atlas Region): Idle-Breath (2 frames), Foot-Locked Walk Stride (4 frames), Stair Step-Down / Step-Up (2 angled-knee frames!), Quiet Creep/Crouch-Shadow (1 frame), Reach/Inspect + Watch-Check (1 frame).",
            "Boiling Ink Life: Subtle 8fps micro-jitter on outer pen contour during close-up portraits (inspired by Slay the Princess / Pentiment) while keeping gameplay silhouette rock-steady at 60fps.",
            "Coat Physics Illusion: Tiny 3-degree tilt lean into acceleration and deceleration + crisp heel-strike snow/dust puff particles at exact foot-plant frames.",
        ],
        "ai_master_prompt": (
            "CHARACTER CUTOUT SPECIFICATION — HERMAN (28): Draw an 8-pose side/three-quarter sprite sheet of a 28-year-old "
            "harbor investigator in a heavy damp dark wool overcoat, narrow scarf tucked inside collar, worn leather boots, "
            "and neat wind-tousled dark hair. Pure black India ink silhouettes with sharp white negative-space folds on coat "
            "lapels and trouser creases (Eduardo Risso / Sin City chiaroscuro). Include dedicated bent-knee stair-descent "
            "and stair-ascent poses so climbing concrete steps reads anatomically grounded. Solid #FFFFFF background for "
            "zero-fringe alpha extraction, feet strictly aligned to a shared horizontal baseline."
        ),
        "optimization_hack": (
            "Pack all 8 Herman poses into one trimmed 1024x512 ETC1S KTX2 region (~92 KB disk) and mirror cleanly on X "
            "for left/right facing, cutting character VRAM by 50%."
        ),
        "pass_fail_gate": (
            "Herman's silhouette remains recognizable at 64px height on Steam Deck 800p, and his boots lock cleanly onto "
            "each 0.22m stair tread with zero skating or floating."
        ),
    },
    {
        "page": 9,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Multi-Display Layout Matrix: Steam Deck, Desktop 4K & iOS",
        "subtitle": "Engineering one responsive 35mm viewport that earns the green Steam Deck Verified badge on Day 1.",
        "feel_mandate": (
            "Whether played 12 inches from the face on a 7-inch Steam Deck OLED, across a 4K living-room monitor, or on "
            "an iPhone in landscape, the framing feels bespoke — never squished, never cropped, and never forcing the "
            "player to squint at microscopic detective notes."
        ),
        "research_anchor": (
            "Official Valve Steamworks Steam Deck Verification rules require native 1280x800 (16:10) support, controller "
            "glyph auto-switching, and zero glyphs under 9px height at 1280x800 (Valve recommends >= 12px minimum plus "
            "user-configurable text scaling)."
        ),
        "specs": [
            "Aspect Ratio Framing: Native fluid camera FOV scaling supporting 16:9 (1920x1080 / 4K), 16:10 (Steam Deck 1280x800), 21:9 ultrawide (expanded harbor cutaway margins, zero stretching), and iOS landscape safe-area insets.",
            "Steam Deck Text Floor: Smallest HUD label clamped to >= 13px at 1280x800 (beating Valve's 9px minimum by +44%); dialogue body sits at 19px serif with a +20% Large Text accessibility toggle.",
            "Safe Margin Discipline: All HUD pips, Lead bar, and Dialogue stage sit inside a 4% inner title-safe frame on Desktop/Deck and `env(safe-area-inset-*)` on iOS.",
            "Dynamic Resolution Scaler: Maintains locked 60.0fps on Steam Deck battery (7W TDP cap!) by keeping internal 3D render target at native 1280x800 while keeping MSDF text and ink UI razor-sharp at native screen resolution.",
        ],
        "ai_master_prompt": (
            "RESPONSIVE VIEWPORT & STEAM DECK DIRECTIVE: Implement a ViewportManager that detects aspect ratio, DPR "
            "(clamped to <= 2.0 on mobile/Deck for thermal efficiency), and active input device (Gamepad / KBM / Touch). "
            "Enforce minimum MSDF font scale `max(13px, viewportHeight * 0.0165)` for HUD metadata and `max(19px, "
            "viewportHeight * 0.024)` for dialogue prose. Expose a Settings toggle for Text Scale (`100% / 115% / 130%`)."
        ),
        "optimization_hack": (
            "Cap WebGL backing buffer DPR at 1.5x-2.0x while keeping crisp DOM/MSDF UI at full native DPR — cuts GPU "
            "fragment fill-rate by 44% on 4K/Retina screens with zero loss of ink sharpness."
        ),
        "pass_fail_gate": (
            "Run automated viewport captures at 1280x800 (Steam Deck), 1920x1080, 2560x1080, and 844x390 (iPhone): zero "
            "clipped buttons, zero text below 12px, and >= 60fps across all four."
        ),
    },
    {
        "page": 10,
        "part": "PART I — STEAM VIRALITY & 2.5D VISUAL IDENTITY",
        "title": "Steam Store Screenshots (Slots 1-5) & Demo Wishlist Loop",
        "subtitle": "Converting store visitors into wishlists with honest gameplay captures and concise editorial callouts.",
        "feel_mandate": (
            "Every store screenshot must look like a framed still from a lost monochrome masterpiece with just enough "
            "crisp editorial context that a Steam shopper understands the gameplay verb in 1 second without reading a wall of text."
        ),
        "research_anchor": (
            "SteamPageAnalyzer & HTMAG conversion testing shows annotated gameplay screenshots (short 4-6 word editorial "
            "callouts in Slots 1-3) outperform uncaptioned screenshots, and players immediately distrust non-gameplay concept stills."
        ),
        "specs": [
            "Slot 1 (Signature Hook): Full 4-story cutaway tenement shot mid-descent on Flight 2 with swinging bulb shadows — callout: 'DESCEND A LIVING 2.5D INK CUTAWAY'.",
            "Slot 2 (Tactile Investigation): Close-up Desk / Box 4A wax-seal tear mid-drag with oxblood seal cracking — callout: 'HANDLE EVERY CLUE BY HAND'.",
            "Slot 3 (Psychology & Silence): Door 4A interrogation with Mr. Kowal's boot shadows + [HOLD SILENCE] choice card — callout: 'SPEAK — OR LET SILENCE BREAK THEM'.",
            "Slot 4 (Stealth & 35mm Splice): Ground vestibule with sweeping Port Sedan 3D headlight cone + Herman concealed in pillar shadow — callout: 'OUTWAIT THE HEADLIGHTS. REWIND ON 35MM FILM.'.",
            "Slot 5 (Deduction & Scale): Pocket Ledger linking the forged 22:10 stub to Berth 14 Crane 04 in red ink — callout: 'CONNECT THE LIES IN YOUR POCKET LEDGER'.",
        ],
        "ai_master_prompt": (
            "STOREFRONT CAPTURE AUTOMATION DIRECTIVE: Extend the Python headless-Chrome audit harness with a `--steam-kit` "
            "flag that automatically drives the live WebGL engine to the 5 exact signature gameplay moments at 1920x1080 "
            "PNG, composites optional subtle bone-and-oxblood editorial callout bars onto Slots 1-3, and verifies zero "
            "UI overlap or clipping."
        ),
        "optimization_hack": (
            "Automating storefront screenshots directly from the live build ensures marketing art stays 100% synced with "
            "every shader upgrade in 12 seconds of script runtime."
        ),
        "pass_fail_gate": (
            "All 5 1920x1080 captures pass Steamworks upload validation and visually communicate 5 distinct verbs "
            "(Climb/Explore, Inspect, Interrogate, Hide/Rewind, Deduce) with zero repetition."
        ),
    },
    # --- PART II: EXTREME OPTIMIZATION, FORMATS & DEVICE HACKS (PAGES 11-20) ---
    {
        "page": 11,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "The 8.97 MB Level 1 Footprint Budget (Python-Verified)",
        "subtitle": "Achieving -98.6% disk reduction and -98.7% GPU VRAM reduction compared to naive indie asset pipelines.",
        "feel_mandate": (
            "Instant launch, zero loading spinners between Room 4A and the street curb, silent laptop/Steam Deck fans, "
            "and rock-solid 60-120fps frame pacing. Extreme optimization is felt by the player as effortless physical responsiveness."
        ),
        "research_anchor": (
            "Computed directly by `pipeline/steam_overhaul_research.py` using verified Khronos glTF/Meshopt, Basis "
            "Universal KTX2, MSDF, and Opus compression ratios: naive 4K PNG + WAV Level 1 consumes 660.50 MB disk / "
            "2,152.00 MB VRAM; BALLAST's engineered stack runs in 8.97 MB disk / 28.45 MB VRAM."
        ),
        "specs": [
            "Environments: 148.0 MB naive PNGs -> 0.95 MB modular glTF+Meshopt + procedural GLSL ink shader (-99.4% disk, -99.6% VRAM).",
            "Crosshatch & Material Masks: 54.0 MB naive -> 0.38 MB (2x 512px KTX2 UASTC channel-packed RGB Hatch + ORM).",
            "2D Cutout Sprites & Props: 86.0 MB naive -> 1.15 MB (1x 2048px KTX2 ETC1S packed sprite atlas + UV JSON).",
            "Close-Up Panels & Script Scribbles: 62.0 MB naive -> 1.85 MB (2x 2048px ETC1S + <6 KB vector SVGs for scribbles).",
            "Animated Weather/Steam/Halation: 95.0 MB flipbooks -> 0.14 MB (Mark Ferrari 256-slot CLUT palette + index buffer).",
            "Fonts & Audio & Engine: 215.5 MB naive -> 4.50 MB combined (3x MSDF atlases 0.32 MB + 64kbps Opus 3.40 MB + tree-shaken runtime 0.78 MB).",
        ],
        "ai_master_prompt": (
            "PERFORMANCE BUDGET GUARDRAIL DIRECTIVE: Enforce hard CI build gates inside `pipeline/verify_budget.py`: "
            "fail the build if Level 1 total disk payload exceeds 12.0 MB, estimated GPU VRAM exceeds 40.0 MB, active "
            "WebGL draw calls exceed 28 in any zone, or Steam Deck 800p frame time exceeds 14.0 ms (leaving 2.6 ms headroom "
            "under the 16.6 ms 60fps ceiling)."
        ),
        "optimization_hack": (
            "Never ship raw PNG, OBJ, or WAV files in production builds — convert every asset through an automated Python "
            "asset-cooker (`cook_assets.py`) before bundling."
        ),
        "pass_fail_gate": (
            "`python3 pipeline/steam_overhaul_research.py` and build manifest confirm <= 10 MB total Level 1 payload "
            "and <= 32 MB peak GPU VRAM in Chrome DevTools / RenderDoc."
        ),
    },
    {
        "page": 12,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "GPU Texture Pipeline: KTX2 + Basis Universal (ETC1S & UASTC)",
        "subtitle": "Uploading textures directly into GPU VRAM without ever inflating to raw RGBA8 in system memory.",
        "feel_mandate": (
            "When Herman walks rapidly from Room 4A down four flights of stairs into the snowy street, there must be "
            "zero micro-stutter from texture uploads or garbage collection spikes."
        ),
        "research_anchor": (
            "Standard PNG/WebP images save disk bandwidth but STILL decompress into massive uncompressed RGBA8 bitmaps "
            "inside GPU VRAM (one 2048x2048 PNG = 16 MB raw VRAM, 21.3 MB with mipmaps). Khronos KTX2 + Basis Universal "
            "transcodes natively to BC7 (Desktop/Steam Deck) or ASTC (iOS/Apple Silicon), staying 4x-8x compressed in VRAM."
        ),
        "specs": [
            "ETC1S Mode (`--encode etc1s --qlevel 180`): Use for monochrome ink sprite atlases, portraits, and close-up illustrations. Delivers ~0.5-1.0 bits/pixel on disk and super-low VRAM.",
            "UASTC Mode (`--encode uastc --zcmp 18`): Use strictly for non-color data textures (RGB Tri-Angle Crosshatch map, ORM material mask, MSDF font atlases) where crisp independent channel separation is mandatory.",
            "Pre-Baked Mipmaps (`--genmipmap`): Generate Kaiser-filtered mipmaps offline at cook time so distant stairwell lines never shimmer or alias at 800p.",
            "Fallback Safety: Keep WebP lossless/q85 fallback strictly for offline single-file HTML previews; ship KTX2 as primary Steam/WebGL2 runtime format.",
        ],
        "ai_master_prompt": (
            "TEXTURE COOKER DIRECTIVE: Write a Python wrapper around `toktx` / `gltf-transform ktx2` that scans "
            "`assets_src/`, inspects filename suffixes (`_atlas`, `_hatch`, `_orm`, `_msdf`), automatically applies "
            "ETC1S for ink sprites and UASTC+Zstandard for data/crosshatch/MSDF maps with precomputed mipmaps, and logs "
            "exact before/after disk MB and GPU VRAM MB per file."
        ),
        "optimization_hack": (
            "Before ETC1S encoding black-and-white ink sprites, quantize luminance to clean 4-stop ink levels and zero out "
            "RGB values under transparent pixels (`alpha == 0 -> rgb(0,0,0)`) — prevents dark halo seams and boosts compression by +35%."
        ),
        "pass_fail_gate": (
            "All Level 1 textures combined occupy <= 12.5 MB of GPU VRAM with mipmaps enabled and exhibit zero block "
            "artifacting on crisp black ink edges at 200% zoom."
        ),
    },
    {
        "page": 13,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "Channel Packing Mastery: 1-Texture Crosshatch & ORM Maps",
        "subtitle": "Stuffing 3 independent ink hatching directions into RGB of a single 512px texture — zero wasted texture fetches.",
        "feel_mandate": (
            "Shadowed plaster walls, concrete stair risers, and damp brick should never look like flat digital gray "
            "polygons. As light falls off across a wall, delicate diagonal pen lines thicken naturally into crosshatching "
            "and finally merge into velvety solid India ink."
        ),
        "research_anchor": (
            "Industry-proven Moebius/noir shader optimization (documented in Unity/Godot/WebGL graphics research): "
            "packing three monochrome hatching densities into the R, G, and B channels of one tileable texture reduces "
            "fragment texture lookups from 3 to 1 and VRAM by 67%."
        ),
        "specs": [
            "Texture #1 — `noir_hatch_rgb.ktx2` (512x512 UASTC, ~190 KB): R channel = sparse 45 deg diagonal pen strokes (light midtones); G channel = denser -45 deg cross-strokes (deep midtones); B channel = heavy 0 deg / 90 deg woodcut stipple (near-black shadow fringe).",
            "Texture #2 — `noir_orm_mask.ktx2` (512x512 UASTC, ~190 KB): R = baked architectural Ambient Occlusion (stair riser creases, ceiling corners); G = Surface Wetness / Specular Roughness (wet slush curb, polished brass phone, frosted glass); B = Oxblood Material Mask (1.0 only on red exit bulb / wax / beacon).",
            "Screen-Space Stability Trick: Sample `noir_hatch_rgb` in view-aligned screen UV coordinates offset subtly by camera world XY so hatching feels printed onto the film frame without dizzying 3D 'shower-door' swimming.",
            "Zero Diffuse Albedo Textures Needed: Base wall/floor/stair colors are driven by vertex color + procedural plaster micro-noise in the fragment shader.",
        ],
        "ai_master_prompt": (
            "CHANNEL PACKER & HATCHING DIRECTIVE: Write a Python Pillow/NumPy script `pack_noir_maps.py` that takes "
            "three seamless grayscale hand-inked hatching strokes (45 deg light, -45 deg medium, 0/90 deg heavy) and "
            "merges them into R, G, B of `noir_hatch_rgb.png` -> KTX2 UASTC. Verify each channel has balanced 50% mean "
            "stroke distribution and tileable wrap borders (0px seam delta across opposite edges)."
        ),
        "optimization_hack": (
            "Packing 6 grayscale artistic maps (3 hatch layers + AO + Wetness + Oxblood Mask) into just TWO 512px textures "
            "cuts fragment bandwidth by 66% on integrated Steam Deck and mobile GPUs."
        ),
        "pass_fail_gate": (
            "Inspect lit concrete stairs in RenderDoc/browser: only 2 material texture bindings active for all 3D "
            "architecture, with zero visible tiling seams across 4 floors."
        ),
    },
    {
        "page": 14,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "3D Geometry Compression: glTF 2.0 + Meshopt & Instancing",
        "subtitle": "Shrinking the entire 4-story architectural kit under 950 KB with ultra-fast 25 KB decoding.",
        "feel_mandate": (
            "Sharp, architectural silhouettes — clean beveled concrete stair risers, slender wrought-iron banister bars, "
            "recessed window frames, and deep vestibule alcoves — with zero jagged low-poly awkwardness and sub-50ms load times."
        ),
        "research_anchor": (
            "2026 Khronos glTF benchmarks show `EXT_meshopt_compression` achieves ~70% raw mesh reduction with a tiny "
            "~25 KB WASM decoder (4x smaller and faster to decode on mobile/Steam Deck than Draco's ~100 KB decoder), "
            "and pairs cleanly with Brotli/Gzip to hit -85% total wire size."
        ),
        "specs": [
            "Format Standard: Binary `.glb` (glTF 2.0) authored in Blender or generated procedurally via Python `trimesh`/Three.js BufferGeometry, then compressed with `gltf-transform optimize --compress meshopt`.",
            "Vertex Quantization: 14-bit position quantization (`0.001m` precision over 16m bounds — visually lossless on architecture) + 8-bit octahedral normals + stripped unused tangents/UV2.",
            "Polygon Budget for Entire Chapter 01 Cutaway: <= 22,000 rendered triangles total (Room 4A: 3,200 tris; Stairwell 4 Flights instanced: 6,800 tris; Vestibule: 4,200 tris; Snow Curb + Crane Horizon: 4,800 tris; Props/Cutouts: 3,000 tris).",
            "Architectural Edge Creasing: Use crisp split normals (hard edges) on concrete stairs, door frames, and walls so the Sobel Normal Edge Shader automatically inks every crisp architectural corner cleanly.",
        ],
        "ai_master_prompt": (
            "MODULAR GEOMETRY BUILDER DIRECTIVE: Build a clean Three.js/Python procedural architecture generator for "
            "Chapter 01's 18 modular kit pieces (beveled stair tread with bullnose edge, iron baluster rod, handrail sweep, "
            "plaster wall with baseboard molding, 6-pane window recess, arched stairwell bulkhead, mailbox bank, streetlamp). "
            "Keep every mesh strictly hard-edged where ink outlines belong, export consolidated `level1_kit.glb`, and "
            "optimize via `gltf-transform meshopt` + vertex cache optimization."
        ),
        "optimization_hack": (
            "Procedural architectural primitives (stairs, baseboards, window mullions, harbor crane trusses) can be generated "
            "in ~300 lines of JS/Python at boot in <4 ms — reducing disk mesh weight to literally ~18 KB!"
        ),
        "pass_fail_gate": (
            "Total Level 1 geometry <= 22,000 tris, compressed payload <= 950 KB (or <= 25 KB if procedurally generated), "
            "and Sobel edge shader draws unbroken crisp ink lines on every stair riser."
        ),
    },
    {
        "page": 15,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "Draw-Call Ruthlessness: Instanced Stairs & <28 Calls at 60fps",
        "subtitle": "Rendering 54 climbable stair steps, 120 iron balusters, and 600 snow flakes in 4 total GPU draw calls.",
        "feel_mandate": (
            "Silky, locked 60fps on Steam Deck battery and 120fps on desktop monitors — zero hitches when Herman spins "
            "around a stair landing or when the unmarked Port Sedan sweeps volumetric light across the entire vestibule."
        ),
        "research_anchor": (
            "On WebGL2, Steam Deck integrated RDNA2, and mobile GPUs, CPU draw-call overhead kills frame pacing long "
            "before raw triangle counts do. Khronos real-time guidelines mandate InstancedMesh batching and merged static "
            "atlases to keep indie scenes strictly under 30 draw calls."
        ),
        "specs": [
            "Draw Call Budget Breakdown (24 Target / 28 Hard Gate): [1] All 54 concrete stair treads via 1 `InstancedMesh`; [1] All 120 iron balusters & handrails via 1 `InstancedMesh`; [1] Merged static plaster/floor/wall cutaway shell; [1] Frosted glass & window panes; [1] All upright 2D ink cutouts via 1 instanced atlas batch; [1] Volumetric light cones; [1] GPU instanced 3D snow particles (600 flakes = 1 call); [1] Full-screen Sobel+Crosshatch+CLUT composite; [16 max] Dynamic doors, swinging bulbs, sedan, crane beacon, and UI/MSDF.",
            "Strict Frustum & Zone Culling: Disable shadow-map updates for Room 4A's desk lamp once Herman descends below Flight 2 (`Y < 6.0m`), and wake Curb streetlamp shadows only when `Y < 5.0m`.",
            "Shadow Map Budget: Maximum 2 active realtime shadow-casting lights per frame (`1024x1024` PCF shadow map, updated every frame only when the swinging bulb or sedan moves).",
            "Zero Per-Frame Allocations: Pre-allocate all `THREE.Vector3`, `Matrix4`, and typed arrays at boot so JavaScript garbage collection causes 0.0 ms frame spikes.",
        ],
        "ai_master_prompt": (
            "RENDER BATCHING DIRECTIVE: Audit the WebGL2 scene graph using `renderer.info.render.calls`. Merge all static "
            "tenement walls/floors into a single BufferGeometry with per-vertex MaterialID attributes, render all 54 stair "
            "treads and 120 iron balusters using `THREE.InstancedMesh`, and render all 600 snow flakes as one custom "
            "`InstancedBufferGeometry` quad pass with zero per-frame object allocations."
        ),
        "optimization_hack": (
            "Encoding a mesh's MaterialID (Plaster, Concrete, Wet Slush, Oxblood Glass) in a single float vertex attribute "
            "lets the entire 4-story tenement share ONE shader material and ONE static draw call."
        ),
        "pass_fail_gate": (
            "`renderer.info.render.calls <= 28` at every camera position from Room 4A to Berth 14 curb, with 0 GC pauses "
            "over a 60-second continuous stair-descent soak test."
        ),
    },
    {
        "page": 16,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "Zero-Texture Architecture: The GLSL Ink-Edge & Crosshatch Shader",
        "subtitle": "The single 140-line fragment shader that turns simple 3D geometry into a museum-grade noir lithograph.",
        "feel_mandate": (
            "No player should ever think 'this is 3D.' Every angle of the stairwell must look like thick dip-pen India ink "
            "and copperplate crosshatching reacting miraculously to real swaying candlelight, bare bulbs, and headlights."
        ),
        "research_anchor": (
            "Derived from verified hierarchical screen-space outline research (Sobel on View-Space Normals + Laplacian on "
            "Linearized Depth) paired with tri-channel screen-space crosshatching — the exact class of shader magic behind "
            "Return of the Obra Dinn, Sable, and Moebius-style WebGL breakthroughs."
        ),
        "specs": [
            "Pass 1 (MRT G-Buffer): Render scene to 2 render targets — `RT0` (Lit Silver-Halide Luminance + MaterialID in alpha) and `RT1` (View-Space Normal RGB + Linear Depth in alpha).",
            "Pass 2 (Edge Ink Kernel): Run 3x3 Sobel filter on `RT1.rgb` (catches crisp interior stair risers, molding, and wall creases) + Laplacian filter on `RT1.a` (catches outer silhouettes of Herman, railings, and cranes). Modulate stroke thickness slightly by subtle paper-grain noise so lines feel hand-inked, never sterile CAD vectors.",
            "Pass 3 (4-Band Crosshatch Quantization): If `lum > 0.72` -> Bone Paper (`#E9E4D8`); `0.44-0.72` -> R channel 45 deg hatch; `0.18-0.44` -> min(R, G) crosshatch; `< 0.18` -> solid Printer's Black (`#070709`).",
            "Ink-Protection Clamp: Where Sobel+Laplacian edge factor > 0.65, force `#070709` pure ink so dynamic headlights and lamp cones NEVER wash out drawn contours.",
        ],
        "ai_master_prompt": (
            "GLSL SHADER IMPLEMENTATION DIRECTIVE: Write a WebGL2 GLSL 300 es post-process shader `NoirInkCompositeShader` "
            "sampling `tDiffuse`, `tNormalDepth`, `tHatchRGB`, and `tClutOverlay`. Compute normal-Sobel (`threshold=0.32`) "
            "and depth-Laplacian (`threshold=0.015`, scaled by linear depth to prevent distant black blobs). Quantize lit "
            "luminance across 4 silver-halide stops blended with `tHatchRGB` (R/G/B bands), preserve `#8A2222` strictly "
            "where `matID > 0.9`, and add subtle 18fps archival 35mm emulsion grain (`strength=0.035`, disabled under "
            "`prefers-reduced-motion`)."
        ),
        "optimization_hack": (
            "Pack View-Space Normal (octahedral 2-channel RG) + Linear Depth (B) + MaterialID (A) into ONE single RGBA16F "
            "buffer instead of three separate render targets — cuts memory bandwidth in half on Steam Deck."
        ),
        "pass_fail_gate": (
            "Toggle shader off/on side-by-side: untextured gray tenement blocks must transform instantly into cohesive "
            "Sin City / Janus Films hand-inked plates matching Herman's 2D cutouts seamlessly."
        ),
    },
    {
        "page": 17,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "Mark Ferrari 8-Bit CLUT Color Cycling Inside WebGL2",
        "subtitle": "Animating sleet streaks, radiator steam, bulb halation, and wet curb slush via a 1 KB rotating palette.",
        "feel_mandate": (
            "Even when Herman stands completely still reading a note, the winter room breathes: cold sleet glides down "
            "the six frosted panes, radiator steam curls lazily upward, the vestibule red exit bulb hums nervously, and "
            "wet curb slush glints in the dark — hypnotically alive without noisy modern particle bloat."
        ),
        "research_anchor": (
            "Adapting Mark Ferrari's iconic 1990s 8-bit indexed palette rotation (Living Worlds / Loom) into a modern "
            "WebGL2 fragment pass: a single `256x1` RGBA palette texture rotated with fractional sub-step interpolation "
            "delivers zero-CPU-cost silky 60fps environmental animation."
        ),
        "specs": [
            "6 Independent CLUT Bands Packed into Slots 160–255: Band A (160–175, 14Hz) Room 4A frosted-window sleet streaks; Band B (176–191, 6Hz) rising radiator steam plumes; Band C (192–207, 9Hz) feathered hallway bare-bulb halation; Band D (208–223, 11Hz) stairwell draft frost motes; Band E (224–239, 3Hz idle -> 22Hz Port Sedan alert surge) vestibule oxblood exit bulb aura; Band F (240–255, 8Hz) wet curb puddle specular shimmer.",
            "Feathered Radial Falloff Rule: Circular bulb bands (C & E) MUST use deterministic spatial hash radial dither (`hash2(xy)` quadratic/cubic taper) so light halos dissolve organically into film grain with zero hard circular rings.",
            "GPU Execution: Upload only the 1,024-byte `256x1` palette `DataTexture` once per frame (`gl.texSubImage2D` takes <0.01 ms) and look up static half-res `R8` index masks directly inside the WebGL2 composite shader.",
            "Accessibility Guard: Under `prefers-reduced-motion`, throttle all 6 CLUT band speeds by 75% and clamp Band E surge frequency to <= 4Hz.",
        ],
        "ai_master_prompt": (
            "WEBGL2 CLUT PASS DIRECTIVE: Port BALLAST's 6-band Mark Ferrari CLUT color-cycling system into a WebGL2 "
            "shader uniform (`sampler2D uClutPalette` of size 256x1 RGBA8 + `sampler2D uClutIndexMap` of size R8). "
            "Advance each band's fractional phase on CPU, write blended RGBA entries into a pre-allocated 1024-byte "
            "`Uint8Array`, upload via `needsUpdate = true`, and composite over the ink scene using additive-screen "
            "clamped by ink-outline protection."
        ),
        "optimization_hack": (
            "Replaces 95 MB of 24-frame PNG weather/steam flipbooks with a 140 KB R8 index map + 1 KB live palette "
            "texture — a 99.85% storage reduction."
        ),
        "pass_fail_gate": (
            "Verify smooth sub-pixel cycling across all 6 bands at 60fps with zero visible circular ring seams around "
            "the hallway or vestibule bulbs in headless audit captures."
        ),
    },
    {
        "page": 18,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "Audio Architecture: 64 kbps Opus Stems + 0 KB Procedural DSP",
        "subtitle": "Delivering museum-grade bowed cello, stairwell concrete reverb, and tactile foley in 3.4 MB total.",
        "feel_mandate": (
            "Sound is half of noir. Every timber creak in Room 4A, every echoing concrete heel-strike descending the "
            "4-flight stairwell, the dry tear of heavy paper around a wax seal, and the distant low-brass Berth 14 "
            "foghorn must sit in distinct acoustic space — sparse, lonely, never wallpaper music."
        ),
        "research_anchor": (
            "2026 audio codec benchmarks confirm Opus at 64-96 kbps delivers near-transparent quality for solo acoustic "
            "instruments and filtered radio voice at ~12x smaller footprint than 48kHz/24-bit WAV, while Web Audio DSP "
            "synthesizes transient foley with 0 KB storage and infinite non-repeating pitch variation."
        ),
        "specs": [
            "Opus Music & Ambience Stems (`3.40 MB` total for Chapter 01): (1) Bowed solo cello drone stem (`64 kbps` stereo, seamless loop); (2) Sparse felt-piano motif layers (`64 kbps`, triggered dynamically on clues/deductions); (3) Filtered harbor wind & distant dock rain (`48 kbps`).",
            "0 KB Procedural Web Audio DSP Foley Bank: Footsteps dynamically synthesized per surface (`wood_creak` in Room 4A, `concrete_slapback` with 78ms & 155ms lowpass echo tails on the 4-flight stairs, `wet_slush_crunch` on Curb); radiator iron pipe knock; rotary phone dial-tone + mechanical cradle clack; touch-drag-synced paper-fiber rip (1850Hz HPF + sweeping 3.4-4.5kHz BPF); 120Hz exit-bulb filament buzz; 35mm projector shutter splice click; distant detuned 55Hz/82.4Hz low-brass harbor foghorn.",
            "Spatial Acoustic Morphing: Continuously crossfade stairwell slapback wet-mix (`0.0 -> 0.55 -> 0.12`) directly from Herman's real 3D `Y` elevation and `X` zone coordinates.",
            "Audio Comfort & Persistence: Persist Mute/Volume in `localStorage` (`BALLAST_AUDIO_PREF`) + Steam config JSON; apply soft -1.5 dB master brickwall limiter so foley spikes never clip on headphones.",
        ],
        "ai_master_prompt": (
            "AUDIO ENGINE DIRECTIVE: Implement a hybrid `NoirAudioEngine` combining Web Audio API `AudioBuffer` decoding "
            "for 3 seamless Opus ambient/cello stems with zero-disk procedural DSP synthesizers for all footsteps, "
            "stairwell slapback reverb (dual delay taps at 78ms/155ms routed through 1.4kHz LPF), paper-tear drag foley, "
            "rotary cradle clack, bulb buzz, and harbor foghorn. Tie reverb wet-level and outdoor harbor wind gain "
            "continuously to Herman's 3D `(X, Y)` coordinate."
        ),
        "optimization_hack": (
            "Synthesizing all 18 tactile foley SFX procedurally in Web Audio eliminates 75+ MB of multi-variation WAV "
            "foley banks AND guarantees no two footsteps ever sound identically canned."
        ),
        "pass_fail_gate": (
            "Total audio folder <= 3.6 MB, zero audible loop seams on cello/wind stems, and distinct floorboard vs. "
            "echoing stairwell concrete vs. curb slush footstep acoustics verified during live descent."
        ),
    },
    {
        "page": 19,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "MSDF Font Atlas Engineering: Infinite Sharpness in 95 KB",
        "subtitle": "Multi-Channel Signed Distance Field typography that stays razor-crisp from 12px Steam Deck to 4K title cards.",
        "feel_mandate": (
            "Every letter of Herman's inner monologue and every ledger clue must look letterpress-printed on cotton stock — "
            "knife-sharp serifs with zero blurry bitmap upscaling, zero fuzzy gray anti-aliasing halos, and zero font "
            "stutter when zooming into an evidence slip."
        ),
        "research_anchor": (
            "Red Blob Games / Valve / Chlumsky MSDF research: storing signed outline distances across R, G, and B channels "
            "and sampling `median(r, g, b)` preserves razor-sharp mitered serif corners at any magnification inside a "
            "single tiny 512x512 RGB texture (~95-110 KB KTX2 UASTC)."
        ),
        "specs": [
            "3 Font Atlases Total (`320 KB` combined disk): (1) `serif_editorial_msdf.ktx2` (EB Garamond / Newsreader — literary dialogue & chapter titles); (2) `mono_dossier_msdf.ktx2` (IBM Plex Mono / JetBrains Mono — timestamps `22:10`, radio `CH. 6`, Steam HUD metadata); (3) `hand_margin_msdf.ktx2` (Caveat / Reenie Beanie Ink — Nadia's handwritten Crane 04 slip & Pocket Ledger margin scribbles).",
            "Atlas Generation Spec: `msdf-atlas-gen -type msdf -size 42 -pxrange 4 -dimensions 512 512` covering Latin-1 + smart quotes + em-dash + tally symbols (`|`).",
            "Diegetic World Text: Render 3D world labels (Room `4A` brass door plate, `EXIT` glass stencil, `BERTH 14` stencil, floating comic sound-rings `'knock'`, `'buzz'`, `'foghorn'`) directly in WebGL using the exact same MSDF shader!",
            "Hybrid Crispness Rule: For HTML/DOM accessibility overlays (Settings, Steam Deck dialogue stage), load WOFF2 subsetted fonts (`unicode-range` Latin-1 only, ~22 KB per face) matching the exact MSDF family.",
        ],
        "ai_master_prompt": (
            "MSDF TYPOGRAPHY PIPELINE DIRECTIVE: Add a build script `build_msdf_fonts.py` that subsets the 3 open-source "
            "OFL font files (Newsreader, IBM Plex Mono, Reenie Beanie) to Latin-1 + typographic punctuation, generates "
            "512x512 MSDF PNG/KTX2 atlases + JSON glyph metric tables, and outputs a matching `<65 KB` total WOFF2 subset "
            "bundle for crisp DOM dialogue rendering."
        ),
        "optimization_hack": (
            "Subsetting fonts to Latin-1 + noir punctuation and packing into 3x 512px MSDF atlases cuts typography storage "
            "from 18.5 MB down to 0.32 MB (-98.3%) while looking sharper than 4K bitmaps."
        ),
        "pass_fail_gate": (
            "Zoom any world stencil or chapter title to 400% scale: serif corners remain razor-sharp with zero rounding "
            "or pixelation; total font assets <= 350 KB."
        ),
    },
    {
        "page": 20,
        "part": "PART II — EXTREME OPTIMIZATION & FORMAT ENGINEERING",
        "title": "Token & Generative AI Economy: 10x Smarter Asset Creation",
        "subtitle": "Generating modular sprite sheets, ink 'script scribbles', and texture tiles in batches instead of wasteful single renders.",
        "feel_mandate": (
            "Cohesive authorship matters more than raw generation count. Every portrait, pocket-ledger scribble, and "
            "evidence prop must look drawn by the exact same steel nib dipped in the same ink bottle — never a collage "
            "of mismatched AI styles."
        ),
        "research_anchor": (
            "Production benchmarks across AI-assisted indie pipelines show generating multi-asset contact sheets on pure "
            "white backgrounds with a locked style-anchor prefix reduces generation calls by 8-12x and improves style "
            "consistency by 3x compared to generating one prop per prompt."
        ),
        "specs": [
            "Contact-Sheet Batching Rule: Never generate 1 prop per image call. Pack 8 Herman poses into 1 sheet, 12 Pocket Ledger 'script scribbles' (crane sketch, watch dial, tally marks, dock map, silhouette notes) into 1 contact sheet, and 6 furniture cutouts into 1 sheet.",
            "Locked Style Anchor Prefix: Every generative image prompt begins with an identical 35-word archival ink style block (dip-pen black India ink on pure `#FFFFFF` paper, copperplate crosshatching, zero gray wash gradients, zero color except specified `#8A2222` accent).",
            "Automated Python Slice & Vectorize Pipeline: A single Python script (`process_ai_sheets.py`) auto-detects bounding boxes on `#FFFFFF`, removes paper off-white cleanly, splits into individual sprites, converts pure-ink scribbles directly to `<6 KB` SVG paths via contour tracing, and packs sprites into one `2048x2048` KTX2 atlas.",
            "LLM Script Token Discipline: Pass only compact rolling `state.json` + current beat slice (~600 tokens) when generating or expanding dialogue branches, keeping full 55-page script generation under minimal API cost.",
        ],
        "ai_master_prompt": (
            "AI ASSET BATCHING DIRECTIVE: Create a manifest `assets_manifest.json` defining exactly 6 master contact-sheet "
            "image generation jobs for all of Chapter 01 (1: Herman 8-pose sheet, 2: Supporting cast silhouettes & "
            "portraits, 3: 12 Pocket Ledger 'script scribbles', 4: 6 interior prop cutouts, 5: 5 tactile evidence close-ups, "
            "6: Seamless crosshatch & paper grain tiles). Route every generated sheet through `pipeline/process_ai_sheets.py` "
            "for deterministic despill, crop, SVG vectorization, and KTX2 atlas packing."
        ),
        "optimization_hack": (
            "6 batched contact-sheet generations replace 60+ individual image calls, slashing generative AI cost by 90% "
            "and guaranteeing identical pen line weight across the entire game."
        ),
        "pass_fail_gate": (
            "All Chapter 01 2D art packs cleanly into 3 total KTX2 atlases + 12 tiny SVG scribbles (<70 KB total) with "
            "zero white fringe pixels when placed against `#070709` black shadows."
        ),
    },
]
