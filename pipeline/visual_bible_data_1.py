"""Authored Pages 01–30 (Parts I–V) of the BALLAST Level 1 Visual Direction Bible.

Every page is a self-contained, deeply technical art-direction & engineering spec
for Chapter 01 (The Room & The Stairs).
"""

PAGES_01_30 = {
    1: {
        "kicker": "PART I · NORTH STAR & MARKET BENCHMARK",
        "core_directive": "BALLAST Level 1 must look unmistakable in a 0.5-second App Store preview: not a retro pixel toy, not a mobile UI skin, and never a desaturated 3D game. It must read as a living, hand-inked 35mm Janus Films print you physically steer with one thumb.",
        "design_principles": [
            {
                "heading": "The 0.5-Second Silhouette Test",
                "detail": "At iPhone thumbnail size (120px wide), Room 4A must immediately communicate three nested planes: pure-black ceiling/wall shadows framing the room, a glowing six-pane frosted window illuminating Herman's wool trenchcoat silhouette, and a single muted oxblood paper edge on the bedside desk."
            },
            {
                "heading": "App Store Top-Chart Craft Lineage",
                "detail": "Synthesize the spatial weight and look-ahead camera of INSIDE, the tactile panel-craft of Gorogoa, the archival editorial reading pleasure of Disco Elysium, and the stark brush-ink chiaroscuro of Sin City and Max Payne (2001)."
            },
            {
                "heading": "Art Carries the Frame First",
                "detail": "At least 88% of the 16:9 viewport stays pure unobstructed artwork during exploration. Chrome retreats to razor-thin 1px archival ink rules outside or flush against the safe-area edges."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Target Canvas Aspect", "value": "16:9 letterboxed 35mm matte (1280×720 logical, 2× Retina DPR)"},
                {"key": "Active Frame Budget", "value": "60 fps locked (< 8.5 ms JS+GPU per frame on iPhone 13+)"},
                {"key": "Unobstructed Art Ratio", "value": ">= 88% viewport area during exploration"},
                {"key": "Visual Accent Discipline", "value": "Monochrome Silver-Halide + 1 physical pigment (#8A2222)"}
            ],
            "implementation_notes": "All visual pipelines target native 2× Retina sharpness with imageSmoothingEnabled controlled selectively: crisp ink edges on sprites, soft atmospheric gradients on practical lamp cones."
        },
        "anti_patterns": [
            "Covering the opening room with floating tutorial modals or arcade D-pad clusters that hide the artwork.",
            "Mixing photorealistic AI portraits with flat vector icons — every pixel must obey one hand-inked material grammar."
        ],
        "executable_prompt": "ACT AS PRINCIPAL ART DIRECTOR FOR AN APPLE DESIGN AWARD NOIR GAME. Design Level 1 (Room 4A, 4th-Floor Landing, Ground Vestibule, Snowbound Curb) as a playable 35mm black-and-white Janus Films graphic novel. Enforce 88%+ unobstructed art ratio, crushed obsidian shadows, razor-sharp hand-inked silhouettes, and strictly one physical accent color: muted oxblood red (#8A2222)."
    },
    2: {
        "kicker": "PART I · TRUE CHIAROSCURO VS. FAKE NOIR",
        "core_directive": "Real noir is NOT a full-color scene with a grayscale filter dropped on top. Real noir is architectural darkness carved by violent, localized pools of practical light — where 40% to 52% of the screen drops cleanly into pure 0% obsidian ink.",
        "design_principles": [
            {
                "heading": "The 40% Obsidian Ink Floor",
                "detail": "A grayscale photo clusters pixels in muddy 35%–70% mid-grays. BALLAST enforces a bimodal value histogram: >= 40% deep ink blacks (#040404–#111110), <= 18% sharp specular highlights (#ECE8DF–#FFFFFF), and disciplined sculpted mid-tones reserved strictly for faces, coats, and floor perspective."
            },
            {
                "heading": "Hard-Edge Shadow Geometry",
                "detail": "Shadows are graphic design elements, not soft ambient occlusion fog. Window mullions, stairwell banisters, and doorframes throw razor-edged diagonal bands across floorboards and plaster walls."
            },
            {
                "heading": "Wet Specular Rim Separation",
                "detail": "Because dark wool blends into dark walls, Herman and key props earn crisp 1.5px–2px rim-light ink strokes strictly on the edge facing the zone's single practical lamp (window, bare bulb, or curb streetlamp)."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Pure Black Coverage", "value": "40%–52% of frame luminance <= L*12 (#040404–#121210)"},
                {"key": "Paper Highlight Ceiling", "value": "12%–18% of frame luminance >= L*85 (#DDD9D0–#F8F6F0)"},
                {"key": "Ambient Fill Cap", "value": "Max 8% flat ambient fill — all readability comes from practical lamps"},
                {"key": "Figure-Ground Contrast", "value": ">= 7:1 silhouette separation between Herman and wall plane"}
            ],
            "implementation_notes": "Reject soft uniform flood lighting during asset generation and shader compositing. Enforce curves with crushed shadows (input 0–28 mapped to 0) and crisp S-curve midtone snap."
        },
        "anti_patterns": [
            "Taking a flat evenly lit scene and applying CSS filter: grayscale(1) — creates lifeless gray oatmeal with zero noir tension.",
            "Using uniform drop-shadows around characters instead of directional shadows cast away from practical light fixtures."
        ],
        "executable_prompt": "ENFORCE TRUE SILVER-HALIDE CHIAROSCURO: Reject flat grayscale filters. Compose every frame with 42% pure black obsidian ink (#050505), hard diagonal shadow beams from a single practical fixture per zone, and crisp 2px rim-light edges separating Herman's wool coat from shadowed walls. Never fill dark corners with ambient gray fog."
    },
    3: {
        "kicker": "PART I · SILVER-HALIDE EMULSION & SPLIT-TONING",
        "core_directive": "True monochrome cinema is never sterile neutral `#808080`. Level 1 transitions physically across two classic 35mm darkroom paper stocks: warm tungsten cream-ivory indoors (`Room 4A` & `4th-Floor Landing`) shifting into cold silver-halide blue-black moonlight on the `Snowbound Curb`.",
        "design_principles": [
            {
                "heading": "Zone-Driven Paper Base Chemistry",
                "detail": "Inside Room 4A and the 4th-floor hall, highlights carry a warm aged-rag undertone (#F2ECE0 with a subtle 8% multiply wash of rgba(255,245,224,0.08)). Once Herman steps through the propped vestibule door onto February snow, the paper base turns cold cyan-silver (rgba(196,216,244,0.13)), making the exterior temperature immediately physical."
            },
            {
                "heading": "Tri-X 400 Film Grain at 22fps",
                "detail": "Never render sterile digital gradients or noisy 60fps TV static. Pre-bake a 256×256 organic Tri-X 400 chloride grain buffer and rotate/offset it at authentic cinema cadence (22–24fps) via screen/overlay blend at 6%–9% opacity."
            },
            {
                "heading": "Halation Around Practical Filaments",
                "detail": "Bright practical lamps (4th-floor bare bulb, curb streetlamp, sweeping sedan headlights) exhibit a delicate optical bloom halation ring — a tight hot core surrounded by a wide, feathered soft veil across floating dust or sleet."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Interior Highlight Paper", "value": "#F2ECE0 (Warm Tungsten Multiply 0.08)"},
                {"key": "Vestibule Transition", "value": "#DCE4EC (Cold Damp Plaster Multiply 0.07)"},
                {"key": "Exterior Snow Curb", "value": "#C4D8F4 (Silver-Halide Moonlight Multiply 0.13)"},
                {"key": "Grain Buffer Cadence", "value": "22 fps tiled 256×256 buffer (<= 0.15ms drawImage)"}
            ],
            "implementation_notes": "Apply tonal multiply passes strictly in screen-space AFTER world lighting and sprites, BEFORE UI chrome and cinema letterbox bars so HUD blacks remain pure #040404."
        },
        "anti_patterns": [
            "Heavy sepia filters or saturated teal-and-orange Hollywood color grading that destroys monochrome discipline.",
            "Re-generating per-pixel Math.random() noise every frame at 1280×720 — wastes mobile battery and feels like digital static."
        ],
        "executable_prompt": "SPLIT-TONE 35MM FILM STOCK SPEC: Render interior zones (Room 4A, 4th-Floor Landing) on warm silver-gelatin ivory paper (#F2ECE0 highlights, #060605 shadows) and exterior Snowbound Curb on cold silver-halide moonlight paper (#D6E3F0 highlights, #040507 shadows). Overlay a pre-baked Tri-X 400 grain tile stepped at 22fps with soft filament halation around bare bulbs."
    },
    4: {
        "kicker": "PART I · SINGLE PHYSICAL PIGMENT LAW",
        "core_directive": "Color in Level 1 is rationed like blood on snow. Only ONE accent hue exists in the entire chapter — dried Oxblood Red (`#8A2222`, specular `#D44A4A`, deep `#4A1010`) — and it is strictly outlawed from appearing on anything that is not physically red in the real world.",
        "design_principles": [
            {
                "heading": "The Five Permitted Physical Red Objects",
                "detail": "In Level 1, oxblood may ONLY inhabit: (1) the red overdue rent notice / razor-scraped registry ink on Herman's bedside desk, (2) the blinking belt pager LED in the mirror, (3) the three wax-pencil tally marks (|||) behind the wall phone cradle, (4) the cracked wax seal & Nadia's handwriting on Box 4A's envelope, and (5) the surging red exit bulb above the vestibule door."
            },
            {
                "heading": "Narrative Signal Through Scarcity",
                "detail": "Because 97% of the screen is strict ink-and-paper monochrome, even a 6px oxblood wax dot or a 2px crimson stealth rim immediately pulls the player's eye across a 6.7-inch iPhone display without needing garish floating arrows."
            },
            {
                "heading": "Desaturated Dried-Pigment Saturation Cap",
                "detail": "Never use electric #FF0000 or neon crimson. Keep HSV saturation capped between 58% and 74% with muted value so the red feels like iron oxide, dried sealing wax, and aged tungsten glass."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Primary Oxblood Base", "value": "#8A2222 (HSV 0°, 75%, 54%)"},
                {"key": "Oxblood Highlight / LED", "value": "#D44A4A (HSV 0°, 65%, 83%)"},
                {"key": "Deep Dried-Wax Shadow", "value": "#4A1010 (HSV 0°, 78%, 29%)"},
                {"key": "Max Screen Coverage", "value": "<= 3.5% total pixels (except red exit bulb alert surge <= 6%)"}
            ],
            "implementation_notes": "HUD interactive affordances inherit the exact same oxblood token (#A42B2B borders, #D44A4A active focus) so UI chrome feels cut from the same ink bottle as the physical props."
        },
        "anti_patterns": [
            "Adding secondary accent colors (cyan rain, amber streetlamps, green UI badges) inside Level 1 — breaks the Sin City / single-pigment discipline.",
            "Using glowing neon red bloom filters that bleed into cyberpunk territory."
        ],
        "executable_prompt": "SINGLE PIGMENT RULE: Restrict 100% of chromatic pixels in Level 1 to dried Oxblood Red (#8A2222 base, #D44A4A highlight, #4A1010 shadow) covering <= 3.5% of the frame. Apply oxblood exclusively to physical story objects (desk notice, pager LED, wax phone marks |||, Box 4A wax seal, vestibule exit bulb) and razor-thin active UI borders."
    },
    5: {
        "kicker": "PART I · INK WEIGHT & NEGATIVE SPACE",
        "core_directive": "Every drawn surface obeys traditional brush-and-nib hierarchy: heavy Sumi brush silhouettes define foreground architecture and Herman's coat, medium dip-pen strokes sculpt mid-ground furniture, and broken hairline cross-hatching dissolves distant crane towers into snow.",
        "design_principles": [
            {
                "heading": "Three-Tier Line Weight Discipline",
                "detail": "Tier 1 (3.0–4.5px solid brush): wall partitions, Herman's outer coat contour, iron bedframe posts, heavy doorway frames. Tier 2 (1.5–2.2px technical nib): floorboards, cracked plaster edges, rotary phone dial, brick seams. Tier 3 (0.7–1.1px broken drybrush): rain streaks, far harbor cranes, frost condensation."
            },
            {
                "heading": "Drybrush Transition Into Solid Black",
                "detail": "Never fade objects into darkness using smooth digital airbrushes alone. Break shadow edges with irregular drybrush bristles and parallel engraving hatches so light feels carved out of woodcut ink."
            },
            {
                "heading": "Negative Space as Psychological Pressure",
                "detail": "Leave upper ceilings, deep stairwell shafts, and the winter harbor sky uncluttered and heavy with black ink. Negative space gives the eye rest and makes Herman's small upright posture feel solitary and relentless."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Foreground Brush Weight", "value": "3.0–4.5 px logical (solid #050505)"},
                {"key": "Midground Nib Weight", "value": "1.5–2.2 px logical (#141412)"},
                {"key": "Background Hairline", "value": "0.7–1.1 px logical (broken strokes, 45%–70% alpha)"},
                {"key": "Hatching Angle Lock", "value": "Consistent 38° / -52° architectural cross-hatch bias"}
            ],
            "implementation_notes": "Procedural Canvas 2D close-up panels (rotary phone, Box 4A envelope, bedside top drawer, speaker portraits) must draw subtle 1px diagonal hatching washes over gradients to match hand-inked stage art."
        },
        "anti_patterns": [
            "Uniform 1px vector outlines across all depths — flattens perspective and reads like Flash clipart.",
            "Over-detailing dark ceiling corners with busy noise that destroys visual hierarchy."
        ],
        "executable_prompt": "INK LINE WEIGHT SPEC: Render Level 1 with strict three-tier pen-and-brush hierarchy — 4px solid Sumi brush for foreground silhouettes and Herman's coat perimeter, 1.8px dip-pen nib for room props and floorboards, and 0.9px broken drybrush hatching for distant Berth 14 cranes. Transition shadows via 38-degree cross-hatching, never smooth digital airbrush fog."
    },
    6: {
        "kicker": "PART I · PRODUCTION SYSTEM LOCK",
        "core_directive": "Lock every AI illustrator, shader engineer, and UI developer to a single canonical Visual Manifesto Prompt so zero stylistic drift occurs between Room 4A, the close-up ink panels, Herman's sprite atlas, and the iOS interface.",
        "design_principles": [
            {
                "heading": "Immutable Visual DNA Header",
                "detail": "Every generation call (image asset, procedural canvas routine, or CSS stylesheet) opens with the exact same 6-line aesthetic anchor: 35mm Janus Films / MUBI monochrome noir, Sin City / Max Payne hand-inked chiaroscuro, 40%+ pure black shadows, warm-interior to cold-curb silver-halide paper shift, and strictly one physical pigment (#8A2222)."
            },
            {
                "heading": "Negative Constraint Enforcement",
                "detail": "Explicitly ban electric sci-fi cyan/magenta glows, anime cel-shading, painterly color splashes, soft HDR bloom, generic arcade HUD buttons, and exaggerated weeping/melancholic facial acting."
            },
            {
                "heading": "Visual Verification Gate",
                "detail": "No asset enters Level 1 until audited at both 1280×800 desktop and 844×390 iPhone landscape for silhouette clarity, 40% black floor, and zero color contamination."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Canonical Palette Lock", "value": "#040404, #141412, #6E6A62, #E8E4DA, #FAF7F0, #8A2222"},
                {"key": "Style Reference Anchors", "value": "The Third Man (1949), High and Low (1963), Sin City, Max Payne (2001), INSIDE"},
                {"key": "Prohibited Color Channels", "value": "Zero neon cyan, zero magenta, zero saturated amber/green"},
                {"key": "Audit Resolution Gates", "value": "1280×800, 844×390 (iPhone Landscape), 390×844 (iPhone Portrait)"}
            ],
            "implementation_notes": "Store this canonical prompt inside pipeline/visual_bible_prompts.py and prepend it automatically to all future Level 1–10 art and code generation tasks."
        },
        "anti_patterns": [
            "Writing ad-hoc visual prompts per asset that drift in stroke thickness, paper tint, or character proportions.",
            "Approving art assets only on a 27-inch monitor without inspecting them at real 6.1-inch iPhone scale."
        ],
        "executable_prompt": "MASTER SYSTEM LOCK — BALLAST LEVEL 1 VISUAL DIRECTION: Hand-inked 35mm monochrome noir graphic-novel game (Janus Films / MUBI cinema restraint meets Max Payne 2001 & Sin City brush-ink chiaroscuro). 42%+ pure obsidian black shadows (#040404), crisp dip-pen linework, Tri-X 400 grain, warm tungsten ivory indoors (#F2ECE0) shifting to cold silver-halide moonlight outdoors (#D6E3F0), and STRICTLY ONE physical accent color: dried Oxblood Red (#8A2222). Zero neon, zero plastic web UI, zero melodrama."
    },
    7: {
        "kicker": "PART II · MARK FERRARI COLOR CYCLING REBORN",
        "core_directive": "To achieve breathtaking, living 60fps environments while using near-zero API tokens and minimal memory, BALLAST revives the most ingenious trick of 1990s computer art: 8-bit Indexed Palette Cycling (CLUT Rotation) — re-engineered for monochrome 35mm noir.",
        "design_principles": [
            {
                "heading": "Why Color Cycling Is Pure Visual Alchemy",
                "detail": "Instead of generating 24 animated sprite sheets for falling rain, swirling sleet, rising steam, flickering bulbs, and shimmering wet asphalt, you paint ONE static 8-bit indexed artwork where every pixel stores a slot index (0–255). At 60fps, the engine simply rotates small ranges of colors inside the tiny 256-entry Look-Up Table (CLUT). Every affected pixel across the entire 1280×720 screen animates simultaneously without changing a single pixel of art."
            },
            {
                "heading": "Why Monochrome Noir Makes CLUT Cycling Even Stronger",
                "detail": "Classic 1990s games had to split 256 slots across grass, sky, skin, and water. Because BALLAST is pure monochrome plus one oxblood accent, we have 160 rich static ink-and-paper tones PLUS 96 dedicated animated cycling slots — producing film-grade subtle luminance motion that looks completely indistinguishable from hand-animated cel cinema!"
            },
            {
                "heading": "Massive Token & Payload Savings",
                "detail": "One indexed stage map (~180 KB compressed PNG) + one 1 KB JSON CLUT table replaces 15+ MB of video loops or dozens of generative AI frame calls — cutting generation token cost by 90%+ while running effortlessly at 60fps on any iPhone."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Total Palette Entries", "value": "256 slots (160 static ink/paper + 96 cycling ramps)"},
                {"key": "Extra Art Frames Needed", "value": "0 frames — 100% environmental motion from 1 indexed layer"},
                {"key": "CLUT Table Size", "value": "1,024 bytes (Uint32Array[256])"},
                {"key": "Per-Frame CPU Cost", "value": "< 0.4 ms on iPhone Safari (ImageData LUT blit or WebGL 1D texture)"}
            ],
            "implementation_notes": "Author environmental motion masks (window sleet streaks, radiator steam ribbons, bulb halation rings, curb puddle sheen) directly as sequential index bands (e.g., 160→175) so rotating the palette array shifts luminance smoothly along exact hand-drawn ink paths."
        },
        "anti_patterns": [
            "Using rainbow or garish 1980s neon palette cycling — our CLUT cycles strictly across delicate silver-halide grays and dried oxblood luminance curves.",
            "Animating every raindrop as hundreds of separate DOM nodes or heavy alpha-blended sprite draws when indexed CLUT ramps handle atmospheric flow natively."
        ],
        "executable_prompt": "IMPLEMENT 8-BIT NOIR CLUT COLOR CYCLING: Represent Level 1's animated atmosphere (window sleet, radiator steam, bare bulb filament flicker, stairwell draft, red exit bulb electrical surge, curb puddle specular reflection) as 6 dedicated sequential index bands inside a 256-entry silver-halide + oxblood Look-Up Table. Animate at 60fps purely by rotating palette entries with smooth fractional cross-fading between adjacent slots."
    },
    8: {
        "kicker": "PART II · EXACT 256-SLOT LEVEL 1 CLUT ARCHITECTURE",
        "core_directive": "Every single slot in Level 1's 256-entry Color Look-Up Table is engineered with mathematical precision: 160 static tonal anchors guarantee crisp ink clarity, while 6 independent cycling ranges drive distinct physical phenomena at different tempos and reverse/ping-pong modes.",
        "design_principles": [
            {
                "heading": "Static Core (Slots 0–159)",
                "detail": "Slots 0–15: Crushed obsidian blacks (#040404–#0E0E0D). Slots 16–127: 112 fine silver-halide midtone steps sculpted with an S-curve for plaster cracks, floorboards, and brick. Slots 128–143: Crisp highlight paper tones (#DFDBD2–#FAF7F0). Slots 144–159: Static dried oxblood tones (#4A1010–#B43434) for fixed props."
            },
            {
                "heading": "Six Independent Animated Cycle Bands (Slots 160–255)",
                "detail": "Band A (160–175, 16 slots, 14Hz forward): Frosted Room 4A window sleet streaks sliding diagonally down the 6 panes. Band B (176–191, 16 slots, 6Hz upward): Cast-iron radiator steam wisps curling smoothly above the coils. Band C (192–207, 16 slots, 9Hz ping-pong): 4th-floor bare hanging bulb filament surge & radial halation breath. Band D (208–223, 16 slots, 11Hz forward): Cold stairwell draft frost drifting past the ajar door. Band E (224–239, 16 slots, dynamic 3Hz→22Hz): Ground vestibule red exit bulb voltage pulse (accelerates automatically during Port Sedan alert!). Band F (240–255, 16 slots, 8Hz forward): Wet snowbound curb asphalt & puddle specular ripples catching streetlamp and headlight beams."
            },
            {
                "heading": "Fractional Sub-Step Blending (Zero 8-Bit Stepping)",
                "detail": "Instead of snapping discrete integers like a 1991 VGA card, linearly interpolate (lerp) each cycling slot between current index i and next index (i+1) using fractional phase (0.0–1.0). The result is silky 60fps cinema motion with zero visible banding."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Band A — Window Sleet", "value": "Slots 160–175 · 14 Hz forward · diagonal streak ramp"},
                {"key": "Band B — Radiator Steam", "value": "Slots 176–191 · 6 Hz upward · soft ivory sine pulse"},
                {"key": "Band C — Hallway Bulb", "value": "Slots 192–207 · 9 Hz ping-pong · warm tungsten flicker"},
                {"key": "Band E — Red Exit Surge", "value": "Slots 224–239 · 3 Hz idle / 22 Hz sedan alert · oxblood core"},
                {"key": "Band F — Curb Puddle", "value": "Slots 240–255 · 8 Hz forward · wet silver-halide shimmer"}
            ],
            "implementation_notes": "Store each cycle band as { start, end, rateHz, mode: 'forward'|'pingpong', phase: 0 }. Multiplying Band E's rateHz by 6.5 during sedanPhase === 'warning' turns the palette engine itself into a gameplay stealth telegraph!"
        },
        "anti_patterns": [
            "Running all cycle bands at the same frequency — makes the whole room throb artificially in unison.",
            "Skipping fractional interpolation on slow steam/bulb bands — causes obvious choppy step artifacts on Retina displays."
        ],
        "executable_prompt": "LEVEL 1 256-SLOT CLUT TABLE: Partition palette indices 0–159 for static silver-halide ink and fixed oxblood props, and indices 160–255 into 6 independent cycling bands (Window Sleet 160–175 @14Hz, Radiator Steam 176–191 @6Hz, Hallway Bulb 192–207 @9Hz ping-pong, Stairwell Draft 208–223 @11Hz, Red Exit Bulb 224–239 @3Hz idle / 22Hz alert, Curb Puddle Specular 240–255 @8Hz). Apply fractional linear blending between adjacent CLUT slots every frame for 60fps cinema smoothness."
    },
    9: {
        "kicker": "PART II · ZERO-DEPENDENCY CLUT RENDERER SPEC",
        "core_directive": "Implement the Color-Cycling Engine in under 90 lines of zero-dependency vanilla JavaScript (Canvas 2D `Uint32Array` buffer OR optional WebGL 1-fragment shader) so it runs seamlessly inside a single self-contained HTML5/iOS WebView bundle with sub-millisecond frame times.",
        "design_principles": [
            {
                "heading": "Dual-Path Rendering: WebGL Shader + Canvas 2D Fallback",
                "detail": "Primary path (WebGL): upload the static indexed stage ONCE as a single `LUMINANCE` / `R8` texture (`uIndexMap`) and upload the tiny 256×1 `RGBA` palette (`uPalette`) each frame (`gl.texSubImage2D` — 1 KB upload!). Fragment shader does a single dependent texture lookup: `gl_FragColor = texture2D(uPalette, vec2(idx, 0.5))`. Zero CPU pixel loops, 0.08ms GPU cost!"
            },
            {
                "heading": "Hybrid Overlay Strategy for Existing High-Res Ink Art",
                "detail": "You do NOT need to degrade crisp high-res JPEG backgrounds to 8-bit! Keep full-resolution hand-inked stages as the base plate, and overlay lightweight half-resolution (`640×360`) transparent CLUT-cycled effect masks (index 0 = transparent, indices 160–255 = cycling sleet/steam/flicker/puddle pixels) composited via `screen` or `lighter` blend."
            },
            {
                "heading": "Dirty-Region & Offscreen Caching",
                "detail": "On Canvas 2D fallback, only iterate pixels inside the active viewport camera slice (`cameraX` to `cameraX + VW`) and write directly into a cached `Uint32Array(imageData.data.buffer)` for 10× faster throughput than per-channel byte writes."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "WebGL Fragment Shader", "value": "6 lines GLSL · 1 KB palette upload/frame · ~0.08 ms GPU"},
                {"key": "Hybrid CLUT Mask Res", "value": "640×360 indexed Uint8Array (230 KB raw, ~18 KB gzipped)"},
                {"key": "Canvas 2D Fallback", "value": "Uint32Array direct ABGR write · ~0.38 ms on iPhone A15+"},
                {"key": "External Libraries", "value": "ZERO (pure browser WebGL / Canvas2D API)"}
            ],
            "implementation_notes": "Using a hybrid transparent CLUT atmospheric overlay over full-res hand-inked stages gives the best of both worlds: Retina 2× pen-and-ink crispness PLUS Mark Ferrari living 60fps palette-cycled rain, steam, flicker, and puddle speculars."
        },
        "anti_patterns": [
            "Quantizing fine 1px cross-hatching into blocky 8-bit dithered JPEGs — destroys Janus Films sharpness.",
            "Calling ctx.fillRect() 40,000 times per frame instead of writing into a single ImageData Uint32Array or WebGL palette texture."
        ],
        "executable_prompt": "CODE SPEC — HYBRID CLUT OVERLAY ENGINE: Preserve full-resolution hand-inked stage backgrounds and composite a lightweight 640×360 indexed Uint8Array atmospheric mask layer (0 = transparent, 160–255 = CLUT cycling bands) via a 6-line WebGL fragment shader (or Uint32Array Canvas2D fallback) updating a 256×1 RGBA palette every frame with fractional interpolation."
    },
    10: {
        "kicker": "PART II · 2D NORMAL & LUMINANCE RELIGHTING TRICK",
        "core_directive": "Pair each static hand-inked stage with a single lightweight procedural luminance/bump pass so swinging bare bulbs, the surging red exit lamp, and sweeping unmarked sedan headlights dynamically sculpt brick, peeling plaster, and wet snow in real time.",
        "design_principles": [
            {
                "heading": "Automatic Height-From-Ink Extraction (Zero Extra Artist Hours)",
                "detail": "At load time, compute a fast Sobel edge/luminance gradient map directly from the hand-inked stage image on an offscreen canvas. Dark ink cracks become recessed crevices; bright plaster ridges catch directional grazing light from moving lamps."
            },
            {
                "heading": "Three Live Practical Lights in Level 1",
                "detail": "Light 1: Swinging 4th-floor bare bulb (pendulum sine sway ±9px, warm tungsten tint). Light 2: Vestibule red exit bulb (stationary, erratic voltage surge radius 92px→156px during sedan alert). Light 3: Unmarked Port Sedan dual headlights (traveling across the vestibule glass from x=2980→2440 with volumetric dust mist)."
            },
            {
                "heading": "Chiaroscuro Multiply + Specular Add Split",
                "detail": "Never wash out black ink strokes with additive light! Apply dynamic light masks with a luminance-clamped `screen` / `soft-light` pass that brightens midtone plaster and rim edges while keeping 0% ink lines razor-black."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Height/Normal Derivation", "value": "One-time boot Sobel pass on 640×360 downscale (< 6 ms once)"},
                {"key": "Dynamic Lights Active", "value": "Max 2 concurrent per viewport frame"},
                {"key": "Ink Protection Clamp", "value": "Preserve pixels with base luminance < 14 at pure ink black"},
                {"key": "Sedan Beam Angle", "value": "-8° downward sweep across propped door panes & floor"}
            ],
            "implementation_notes": "Even without WebGL, pre-baking a high-contrast specular highlight mask (threshold > 155 from stage ink) and drawing it masked inside a radial light cone makes brick mortar and wet ice sparkle realistically when headlights sweep across!"
        },
        "anti_patterns": [
            "Drawing opaque white triangles for headlights that bleach out the hand-inked brick and door frames underneath.",
            "Simulating expensive 3D raytraced shadows when 2D specular-masked light cones + SpriteShadows deliver superior graphic-novel clarity."
        ],
        "executable_prompt": "DYNAMIC INK RELIGHTING SPEC: Extract a one-time boot highlight/specular mask from the hand-inked stage art. Whenever the 4th-floor bulb sways, the red exit bulb surges, or sedan headlights sweep the vestibule glass, clip the specular mask to the moving light cone so brick edges, glass muntins, and wet floorboards catch crisp directional grazing light while deep ink blacks stay completely unbleached."
    },
    11: {
        "kicker": "PART II · FAKE-3D, BILLBOARDS & 5-PLANE PARALLAX",
        "core_directive": "Borrow Mario 64's genius billboard workarounds and Kentucky Route Zero's theatrical depth flats: construct Level 1 as 5 stacked 2.5D depth planes so walking horizontally creates unmistakable physical parallax without a single 3D polygon mesh.",
        "design_principles": [
            {
                "heading": "The 5-Plane Noir Stage Stack",
                "detail": "Plane 0 (0.35× scroll): Far Berth 14 harbor crane silhouettes & winter storm clouds (seen through Room 4A frosted window and beyond the snowbound curb). Plane 1 (0.72× scroll): Mid-distant dockside warehouses & opposing canal tenement roofs. Plane 2 (1.00× scroll): Main playable stage (Room 4A, 4th-Floor Landing, Ground Vestibule, Snowbound Curb) + cast shadows + Herman. Plane 3 (1.18× scroll): Feathered foreground ceiling overhangs, dark room-edge jamb shadows, and stairwell newel silhouettes. Plane 4 (1.38× scroll): Out-of-focus foreground blizzard sleet flakes sweeping rapidly across the lens."
            },
            {
                "heading": "Zero Floating Rectangles Rule",
                "detail": "Foreground parallax elements must NEVER read as flat translucent geometric bars cutting across the middle of a room. Anchor foreground silhouettes strictly to architectural edges (far-left jambs, top rafters, stairwell divider posts) with organic feathered ink edges."
            },
            {
                "heading": "Perspective Floor-Plane Grounding",
                "detail": "Use a per-zone baseline function `getFloorY(x)` (e.g., 656px indoors, 642px raised vestibule concrete slab, smooth 44px threshold step down to 656px snow curb) so Herman's boots physically step down from concrete onto snow."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Plane 0 — Harbor Horizon", "value": "0.35× cameraX parallax · hairline broken ink"},
                {"key": "Plane 1 — Mid Warehouses", "value": "0.72× cameraX parallax · muted silver mist"},
                {"key": "Plane 2 — Playable World", "value": "1.00× cameraX · Herman + interactive props + shadows"},
                {"key": "Plane 3 — Architectural Edge", "value": "1.18× cameraX · feathered dark ink overhangs"},
                {"key": "Plane 4 — Lens Sleet", "value": "1.38× cameraX · blurred large snow bokeh outdoors"}
            ],
            "implementation_notes": "Clipping Plane 0 harbor cranes strictly inside Room 4A's 6 frosted window panes (x=388..502, y=250..420) makes the outside world shift realistically behind the muntins as Herman walks across his room!"
        },
        "anti_patterns": [
            "Rendering the entire scene on 1 flat scrolling JPEG so walking feels like sliding a cutout sticker across wallpaper.",
            "Placing hard-edged semi-transparent vertical bars over central art planes."
        ],
        "executable_prompt": "5-PLANE 2.5D PARALLAX ARCHITECTURE: Separate Level 1 into 5 scroll planes — 0.35x far Berth 14 cranes (clipped inside Room 4A's window panes and open on the curb), 0.72x dockside silhouettes, 1.00x playable hand-inked architecture & Herman with stepped getFloorY(x) baseline, 1.18x feathered architectural ink overhangs, and 1.38x large blurred foreground sleet flakes."
    },
    12: {
        "kicker": "PART II · TOKEN & PAYLOAD BUDGET ENGINEERING",
        "core_directive": "An AAA iOS experience does not require a 2 GB download or burning thousands of generative image tokens. Engineer Level 1 to deliver rich cinematic density inside a razor-lean < 1.8 MB total payload with 100% offline PWA reliability.",
        "design_principles": [
            {
                "heading": "Strict Asset Inventory (Zero Bloat)",
                "detail": "Entire Level 1 ships with: 2 master high-res ink stage plates (~320 KB each), 1 prologue harbor plate (~140 KB), 1 mirror portrait close-up (~120 KB), 1 packed transparent 12-frame Herman ink sprite atlas (~260 KB), 2 lightweight 640×360 CLUT atmospheric masks (~36 KB combined), and 1 app monogram icon (~12 KB). Total visual payload: ~1.25 MB."
            },
            {
                "heading": "Procedural Close-Up Ink Panels & Web Audio",
                "detail": "Interactive tactile close-ups (rotary wall phone with 3 wax marks, wax-sealed Box 4A envelope tear, bedside top drawer watch & 4-round .38 cylinder, speaker portrait plates) and the entire noir audio score (bowed solo cello, felt piano, harbor foghorns, paper tear, footsteps, 35mm film splice) are synthesized procedurally in code — saving 25+ MB of MP3s and dozens of image generations."
            },
            {
                "heading": "Single-Token Asset Reuse Pattern",
                "detail": "Pre-bake Herman's directional shadow masks and binary stealth oxblood-rim silhouettes directly from his sprite atlas at boot on offscreen canvases (0 extra image files, 0 extra tokens)."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Total Level 1 Payload", "value": "<= 1.8 MB uncompressed (<= 1.3 MB gzipped over GitHub Pages)"},
                {"key": "External CDN / Font Calls", "value": "0 (100% offline-capable iOS Home Screen PWA)"},
                {"key": "Audio Asset Bytes", "value": "0 bytes external audio (100% Web Audio procedural synthesis)"},
                {"key": "Boot-to-First-Frame", "value": "< 450 ms on 4G mobile Safari"}
            ],
            "implementation_notes": "Pack Herman's sprite frames into a single horizontal PNG sprite sheet (with exact JSON frame/pivot table) to cut HTTP requests from 12 down to 1 and prevent frame-load pop-in."
        },
        "anti_patterns": [
            "Shipping uncompressed 4K PNG backgrounds (8 MB each) that stall mobile Safari loading.",
            "Generating separate image assets for every animation variation (shadow, stealth outline, lighting tint) instead of deriving them dynamically on GPU/offscreen canvas."
        ],
        "executable_prompt": "ASSET & TOKEN BUDGET LOCK: Deliver complete AAA Level 1 under 1.8 MB total payload using 2 master ink stage plates, 1 packed 12-frame Herman sprite atlas (boot-aligned), 2 lightweight CLUT cycling masks, procedural Canvas2D tactile panels, procedural Web Audio noir score, and zero external URLs or CDN fonts."
    },
    13: {
        "kicker": "PART III · 3,120PX MASTER SPATIAL CHOREOGRAPHY",
        "core_directive": "Level 1 unfolds as a single continuous horizontal emotional arc — moving from warm claustrophobic paralysis inside Room 4A (`x = 0–842`) through cold vertical descent (`x = 842–2375`) out into the vast silver-halide winter harbor (`x = 2375–3120`).",
        "design_principles": [
            {
                "heading": "Spatial Compression & Release",
                "detail": "Room 4A is visually tight (low ceiling, dark left jamb, closed Door 4A at x=842). Stepping onto the 4th-Floor Landing opens vertical stairwell height; descending 4 flights compresses Herman into the low concrete Ground Vestibule stealth trap; pushing past the propped brick finally breaks the frame wide open onto the sweeping cranes of Berth 14."
            },
            {
                "heading": "Sightline Pacing (Every 280px Holds a Visual Hook)",
                "detail": "Never leave an empty dead corridor. Space focal props rhythmically: Iron Bed (x=220) → Radiator & Window (x=435) → Sink Mirror (x=592) → Bedside Desk (x=675) → Door 4A (x=800) → Wall Phone (x=1170) → Stairwell (x=1505) → Box 4A Mail (x=1890) → Shadow Alcove (x=2110) → Street Door (x=2335) → Stray Dog (x=2745) → Berth 14 Horizon (x=2985)."
            },
            {
                "heading": "Architectural Framing Dividers",
                "detail": "Solid 30px–36px pure-black wall cross-sections at x=842 and x=1660 act like comic-book panel gutters right inside the live 2D world — preserving the graphic-novel page rhythm even while walking freely."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Total Playable Width", "value": "3,120 px across 4 distinct lighting/acoustic zones"},
                {"key": "Comic-Gutter Partitions", "value": "x = 842 (30px black wall), x = 1660 (36px stairwell cut)"},
                {"key": "Stepped Floor Baseline", "value": "Room/Landing 656px -> Vestibule Slab 642px -> Curb Snow 656px"},
                {"key": "Interactive Beats", "value": "12 curated spatial beats (~250px average cadence)"}
            ],
            "implementation_notes": "Clamp camera horizontally at the stairwell cut (WALL_2_X = 1660) so the upstairs world and downstairs world never bleed visibly across the 4-flight discontinuity."
        },
        "anti_patterns": [
            "Long featureless hallways requiring 10 seconds of empty walking between interactions.",
            "Showing Ground Floor vestibule simultaneously on screen while Herman is still upstairs on Floor 4."
        ],
        "executable_prompt": "LEVEL 1 SPATIAL BLUEPRINT: Lay out 3,120px across 4 zones divided by comic-gutter architectural cross-sections (x=842, x=1660): Zone 1 Room 4A (0–842, tight warm claustrophobia), Zone 2 4th-Floor Landing (842–1660, vertical stairwell & wall phone), Zone 3A Ground Vestibule (1660–2375, raised concrete slab & stealth recess), Zone 3B Snowbound Curb (2375–3120, wide silver-halide harbor expanse)."
    },
    14: {
        "kicker": "PART III · ZONE 1 — ROOM 4A VISUAL DIRECTION",
        "core_directive": "Room 4A is a psychological portrait before a single line of dialogue appears: damp harbor wallpaper peeling near the plaster ceiling, a narrow iron bed slept strictly on top of the wool covers, radiator steam ghosting across frosted glass, and one oxblood notice squared with obsessive precision on the bedside desk.",
        "design_principles": [
            {
                "heading": "Primary Light Architecture",
                "detail": "A single cold winter light cone enters through the 6-pane frosted window (x=388–502, y=250–420), throwing crisp rectangular floorboard highlights toward Herman's boots while leaving the upper ceiling beams and left bed corner in 45% pure black ink."
            },
            {
                "heading": "CLUT Living Details in Room 4A",
                "detail": "CLUT Band A animates diagonal February sleet strictly clipped behind the 6 frosted panes (zero snow bleeding into the room). CLUT Band B curls faint ivory radiator steam 45px upward from the cast-iron ribs directly across the lower windowpane."
            },
            {
                "heading": "Visual Clue Staging",
                "detail": "The sink mirror displays wet condensation; the bedside desk holds the lone oxblood paper corner (#8A2222) that draws the eye immediately; Door 4A at x=822 glows with a thin 5px strip of warm corridor light underneath where Mr. Kowal's dark boot shadows shift impatiently."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Zone Bounds & Light", "value": "x: 0..842 · Window Practical Light at x=435 (strength 0.32)"},
                {"key": "Paper Tonal Wash", "value": "Warm tungsten ivory multiply rgba(255,245,224,0.08)"},
                {"key": "Window Clip Rect", "value": "x: 388..502, y: 250..420 (CLUT Band A sleet + 0.35x crane parallax)"},
                {"key": "Door 4A Boot Shadow", "value": "x: 822, y: 650 (oscillating boot silhouette over warm threshold crack)"}
            ],
            "implementation_notes": "Spawn Herman at x=295 facing right toward the illuminated window and Door 4A so the composition obeys classical left-to-right comic reading flow."
        },
        "anti_patterns": [
            "Cluttering Room 4A with modern clutter (laptops, neon signs, bookshelves) that ruins the timeless 35mm European/Japanese noir isolation.",
            "Letting window snowflakes spill outside the window muntin clip boundary."
        ],
        "executable_prompt": "ZONE 1 ROOM 4A ART SPEC: Narrow 1930s harbor boardinghouse room (x=0..842). Narrow iron bed with neatly creased blanket on left, 6-pane frosted window center-left with diagonal CLUT sleet behind glass and rising cast-iron radiator steam, cracked wall sink mirror, bedside desk holding one squared oxblood notice, and Door 4A on right with a razor-thin warm light strip beneath the threshold."
    },
    15: {
        "kicker": "PART III · ZONE 2 — 4TH-FLOOR LANDING VISUAL DIRECTION",
        "core_directive": "Stepping outside Door 4A opens vertical space and cold drafts: a single bare filament bulb hangs on twisted cloth wire, swinging subtly in the stairwell draft and driving live pendulum shadow drift across peeling lime plaster and the black Bakelite rotary wall telephone.",
        "design_principles": [
            {
                "heading": "Pendulum Bulb & Living Shadow Drift",
                "detail": "Anchor the bare hanging bulb at x=1155, y=236 with a gentle 0.22Hz pendulum sway (±9px). Bind LIGHT_SOURCES[1].x directly to the swinging bulb so Herman's projected floor shadow slowly sweeps across the landing planks even when he stands completely motionless!"
            },
            {
                "heading": "Peeling Plaster & Stairwell Depth",
                "detail": "Show both the ascending upper banister plunging into pure obsidian darkness and the descending concrete stairwell framing the right boundary (x=1505). Draft frost particles (CLUT Band D) blow softly leftward from the ajar stairwell void."
            },
            {
                "heading": "The Wall Phone as Graphic Focal Anchor",
                "detail": "Render the heavy black Bakelite wall phone (x=1170, y=425) in stark high-contrast silhouette against pale cracked plaster directly beneath the swaying bulb — when it rings twice, concentric crimson comic ink sound-rings ('ring') ripple outward across the wall."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Zone Bounds & Light", "value": "x: 842..1660 · Swinging Bare Bulb x=1155 ±9px, y=236 (strength 0.44)"},
                {"key": "CLUT Cycling Active", "value": "Band C (bulb tungsten filament 9Hz) + Band D (stairwell draft frost 11Hz)"},
                {"key": "Phone Sound Ring", "value": "2× crimson rings r=130px ('ring') on first approach x > 980"},
                {"key": "Floor Surface Audio", "value": "Hollow concrete/timber echo slapback"}
            ],
            "implementation_notes": "Sync bulb cord sway angle visually with the radial halo center so the cord, filament glow, and Herman's floor shadow move as one unified physical pendulum."
        },
        "anti_patterns": [
            "Static lifeless hallway lighting that feels identical to Room 4A's warm window light.",
            "Hiding the stairwell exit too far off-screen without clear architectural leading lines (handrail pointing downward)."
        ],
        "executable_prompt": "ZONE 2 4TH-FLOOR LANDING SPEC: Cracked plaster landing (x=842..1660) lit by a single bare tungsten bulb swinging ±9px on cloth cord at x=1155, y=236. Steep wooden banisters ascend into pure black above and descend right toward x=1505. Mount a heavy black Bakelite rotary telephone on the pale plaster wall beneath the bulb with cold draft frost blowing inward from the stairs."
    },
    16: {
        "kicker": "PART III · 4-FLIGHT STAIRWELL TRANSITION CUT",
        "core_directive": "Descending four floors must feel like a deliberate 35mm Nouvelle Vague / Bresson elliptical film cut — never a cheap fade-to-black loading screen and never an instantaneous jarring teleport.",
        "design_principles": [
            {
                "heading": "Rhythmic 4-Beat Floor Montage (0.90s)",
                "detail": "On entering the stairwell (x > 1545), cut cleanly to matte 35mm black (#040404) with crisp wide-tracked archival floor stamps (`4F → 3F → 2F → G`) illuminating one step per bootfall (0ms, 180ms, 360ms, 540ms) synchronized to four descending concrete footsteps and a low bowed cello C2 swell."
            },
            {
                "heading": "Sensory Anchoring Caption",
                "detail": "Beneath the floor sequence, display one brief italic concrete-sensory line (*'Four concrete flights smelling of boiled cabbage and wet salt.'*) while advancing the narrative clock from `10:45 PM` to `10:49 PM`."
            },
            {
                "heading": "Bidirectional Continuity",
                "detail": "Players can walk back upstairs at any time (G → 2F → 3F → 4F) to re-examine Room 4A's desk or mirror — preserving physical world truth and non-linear detective agency."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Cut Duration", "value": "900 ms total (280ms ink fade-in, 4×180ms step beats, 220ms reveal)"},
                {"key": "Clock Advance", "value": "10:45 PM -> 10:49 PM on first descent"},
                {"key": "Acoustic Cadence", "value": "4× concrete bootfalls with descending pitch resonance + C2 cello"},
                {"key": "Camera Re-Lock", "value": "Instant snap to Zone 3A vestibule floor (x=1745, floorY=642)"}
            ],
            "implementation_notes": "Lock movement input cleanly during the 900ms cut (`stairsBusy = true`) and clear walkTargetX so Herman enters the ground vestibule poised and alert rather than blindly sprinting into the sedan headlights."
        },
        "anti_patterns": [
            "Using a spinning loader icon or generic 'LOADING LEVEL...' text — destroys 35mm film immersion.",
            "Allowing players to accidentally sprint straight through the vestibule into exposure before seeing the ground floor."
        ],
        "executable_prompt": "STAIRWELL MONTAGE SPEC: Implement the 4F-to-G transition as a 900ms 35mm cinema ellipsis cut on pure #040404 matte black: highlight '4F -> 3F -> 2F -> G' sequentially across four 180ms echoing concrete footsteps, advance the clock to 10:49 PM, and drop Herman cleanly onto the raised concrete ground vestibule slab."
    },
    17: {
        "kicker": "PART III · ZONE 3A — GROUND VESTIBULE STEALTH ARENA",
        "core_directive": "The Ground Vestibule is a masterclass in transparent noir stealth readability: one glance tells the player where the danger comes from (the propped glass street door), where the warning lives (the surging red exit bulb overhead), and where safety hides (the deep feathered stairwell recess).",
        "design_principles": [
            {
                "heading": "Binary Stealth Silhouette Clarity",
                "detail": "Adopt Mark of the Ninja's ironclad stealth rule: no ambiguous 50% stealth meters. When Herman steps left of x=2195 into the stairwell shadow recess during the Port Sedan pass, his entire sprite snaps into a dramatic crushed-obsidian silhouette outlined by a crisp 2px oxblood rim — instantly confirming 'CONCEALED' even on a muted phone."
            },
            {
                "heading": "Diegetic Red Exit Bulb Surge Warning",
                "detail": "Mounted right above the propped street door (x=2368, y=195), the red exit bulb pulses slowly at 3Hz while idle. The moment the unmarked sedan crawls into range, CLUT Band E surges to 22Hz erratic filament flicker with a hot rose-white core (r=92→148px), a 120Hz electrical buzz, and a crimson 'buzz' comic sound ring."
            },
            {
                "heading": "Volumetric Headlight Sweep Across Glass",
                "detail": "As the sedan glides past outside, a feathered, diagonal volumetric mist beam sweeps from right to left across the 6 frosted street-door panes and brick floor — catching the specular bump mask on the brick mortar without bleaching out the black ink linework."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Zone Bounds & Slab", "value": "x: 1660..2375 · Raised concrete floorY = 642px"},
                {"key": "Shadow Sanctuary Zone", "value": "x < 2195 (feathered elliptical ink recess at x=2112)"},
                {"key": "Red Exit Bulb Alert", "value": "x=2368, y=195 · radius 92px idle / 148px surge + 120Hz buzz"},
                {"key": "Sedan Sweep Window", "value": "1.8s warning -> 3.1s headlight sweep (0.55–2.5s detection window)"}
            ],
            "implementation_notes": "Stage Box 4A's protruding wax-sealed envelope at x=1890 right beside the shadow alcove so curious players discover the crimson wax envelope naturally before triggering the street-door stealth tension."
        },
        "anti_patterns": [
            "Using hard-edged geometric translucent gray boxes to mark stealth hiding zones.",
            "Punishing caught players with a 'GAME OVER — RETRY' screen instead of the 0.88s 35mm film-splice rewind."
        ],
        "executable_prompt": "ZONE 3A VESTIBULE STEALTH SPEC: Damp concrete vestibule (x=1660..2375, floorY=642) with rusted row of mailboxes (Box 4A showing red-wax envelope at x=1890), deep feathered stairwell shadow recess (x<2195), red caged exit bulb overhead (x=2368, y=195) that surges and buzzes when an unmarked sedan approaches, and a propped-open wood-and-glass street door washed by feathered volumetric headlight mist."
    },
    18: {
        "kicker": "PART III · ZONE 3B — SNOWBOUND CURB & BERTH 14 HORIZON",
        "core_directive": "Pushing past the propped brick into February sleet must feel like inhaling cold harbor air: the film stock shifts cleanly into silver-halide moonlight, foreground blizzard snow sweeps across the lens, wet curb puddles shimmer via CLUT Band F, and the massive Berth 14 gantry cranes tower in broken hairline ink.",
        "design_principles": [
            {
                "heading": "Immediate Thermal & Chromatic Shift",
                "detail": "Within 44px of crossing x=2375, Herman's boots step down 14px onto wet snow (`getFloorY` 642→656), footsteps switch from hollow concrete to crunchy slush with fading black bootprints, wind hiss rises, and the silver-halide moonlight multiply pass cools the highlights."
            },
            {
                "heading": "Living Harbor Scale",
                "detail": "Under the glowing streetlamp (x=2745), a thin black stray dog sits hunched on the curb with slow rhythmic winter breath puffs drifting from its muzzle (x=2712, y=512). Off the distant crane horizon (x=2935, y=318), low detuned 55Hz foghorn fifths roll in paired with a faint distant 'foghorn' ink ring."
            },
            {
                "heading": "Wet Asphalt Specular Puddle Cycling",
                "detail": "CLUT Band F (slots 240–255) subtly animates broken silver specular reflections inside the melted slush puddle beneath the streetlamp — making the street feel freezing, slick, and alive with zero extra sprite draws."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Zone Bounds & Lamp", "value": "x: 2375..3120 · Streetlamp Practical Light at x=2745 (strength 0.46)"},
                {"key": "Snow Depth Layers", "value": "125 midground flakes (1.0x) + 34 blurred foreground flakes (1.38x)"},
                {"key": "Living Details", "value": "Fading snow bootprints + dog muzzle breath (2712,512) + horizon foghorn"},
                {"key": "Berth 14 Exit Trigger", "value": "x > 2940 after dog beat -> cinema letterbox exit walk"}
            ],
            "implementation_notes": "Align LIGHT_SOURCES[3].x strictly to 2745 (directly beneath the drawn lamp head) so Herman's cast snow shadow swings cleanly behind him as he passes under the streetlamp toward the stray dog."
        },
        "anti_patterns": [
            "Drawing uniform round white dots for snow across the whole screen without wind-angle drift or foreground/midground depth separation.",
            "Leaving the curb silent and static once Nadia's radio call finishes."
        ],
        "executable_prompt": "ZONE 3B SNOWBOUND CURB SPEC: Exterior winter harbor street (x=2375..3120, floorY=656) graded in cold silver-halide moonlight. Overhead streetlamp at x=2745 illuminates slick puddle ripples (CLUT Band F) and a hunched black stray dog exhaling pale breath puffs at (2712, 512). Frame towering Berth 14 gantry cranes in broken hairline ink across the far storm horizon with 2-layer diagonal sleet."
    },
    19: {
        "kicker": "PART IV · HERMAN'S VISUAL ARCHETYPE",
        "core_directive": "Herman (28) is NOT an action-hero tank and NOT a weeping caricature of sadness. Visually, he carries the lean, quiet, slightly worn silhouette of a mature clerk who refuses to quit — heavy unbuttoned wool trenchcoat, hands buried deep in coat pockets, dark hair damp with sleet, and shadowed eyes that stay unreadable in the mirror.",
        "design_principles": [
            {
                "heading": "Psychology Over Sad-Face Acting",
                "detail": "Never draw exaggerated frowns, downturned eyebrows, or dramatic tears. Convey relentless quiet exhaustion purely through posture and framing: narrow upright shoulders tucked inside a stiff collar, measured unhurried stride, pausing to glance down at a cracked wristwatch stopped at 10:45."
            },
            {
                "heading": "Iconic Readable Coat Geometry",
                "detail": "At 300px tall on 1280×720 (and ~90px tall on iPhone portrait), Herman's silhouette must remain instantly legible: crisp triangular overcoat flare down to mid-calf, solid ink dress boots, white shirt-collar notch breaking the black coat at the throat, and sharp 2px rim highlight along the brow and shoulder."
            },
            {
                "heading": "Zero Photorealistic Uncanny Mismatch",
                "detail": "Herman's sprite and close-up mirror portrait share the exact same dip-pen cross-hatching and black-ink shadow pools as the room architecture — never composite a smooth photographic face onto an ink drawing."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Logical Sprite Height", "value": "300 px (41.6% of 720px viewport height — cinema medium-wide scale)"},
                {"key": "Proportions", "value": "Realistic 7.5-head mature clerk build (lean, not bulky)"},
                {"key": "Signature Rim Accent", "value": "2px stark paper-white highlight on lamp-facing coat & jaw edge"},
                {"key": "Idle Watch Check", "value": "Triggers after 2.6s stillness (subtle glance at stopped 10:45 wrist)"}
            ],
            "implementation_notes": "Maintain consistent head-to-boot ratio across every frame of the sprite atlas so turning or stepping never causes Herman to shrink or bob unevenly."
        },
        "anti_patterns": [
            "Putting a literal 35mm camera in Herman's hand (the 35mm look is the film aesthetic, not a prop).",
            "Drawing glowing eyes, cartoon stubble, or overly broad superhero shoulders."
        ],
        "executable_prompt": "CHARACTER VISUAL SPEC — HERMAN (28): Hand-inked noir side-profile protagonist, lean mature clerk proportions, heavy dark wool overcoat with upturned collar, hands tucked inside coat pockets, crisp white collar notch, solid black leather boots. Shadowed unreadable eyes; zero exaggerated sad facial expressions. Strong 3px Sumi outer contour with 2px rim highlight along lamp-facing shoulder."
    },
    20: {
        "kicker": "PART IV · 12-FRAME PACKED INK SPRITE ATLAS",
        "core_directive": "Upgrade Herman from loose separate PNGs into a single tightly packed, boot-registered 12-frame monochrome ink sprite atlas (`380×593` per cell, 1 HTTP request) with dedicated creep, turn-pivot, and shadow-alcove poses for true AAA animation fidelity.",
        "design_principles": [
            {
                "heading": "Complete 12-Frame Pose Roster",
                "detail": "F0: Upright idle (coat calm). F1–F6: 6-phase weighted walk cycle (contact, down-absorb, passing, high-point, opposite contact, recover). F7–F8: Quiet creep stride (slight forward crouch, narrowed step). F9: Turn-pivot coat-swing intermediate (eliminates abrupt mirror-flip snapping!). F10: Reach/inspect pose (one hand extended from pocket toward desk/phone/envelope). F11: Quiet idle watch-check (chin dipped slightly toward cracked 10:45 wrist)."
            },
            {
                "heading": "Sub-Pixel Boot-Sole Registration",
                "detail": "Every cell is alpha-cropped and anchored strictly so the lowest boot heel pixel sits at exact `y = cellHeight - 4` and torso centerline sits at `x = cellWidth * 0.50`. Zero floating boots, zero horizontal jitter between walk frames."
            },
            {
                "heading": "Zero Chroma-Key Fringe Pipeline",
                "detail": "Run an automated monochrome ink despill + edge-alpha cleanup pass during atlas packing so zero green/white halo pixels ever contaminate dark obsidian rooms."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Atlas Packing", "value": "12 cells in 4×3 grid · single compressed PNG (~240 KB)"},
                {"key": "Boot Anchor Lock", "value": "Exact pivot (0.50, 0.993) across all 12 frames"},
                {"key": "Derived GPU Masks", "value": "Boot-baked solid-black shadow mask + oxblood stealth rim mask"},
                {"key": "Turn Interpolation", "value": "F9 turn-pivot frame + damped visualFacing scale (-1 <-> +1)"}
            ],
            "implementation_notes": "Keep a JSON frame descriptor beside the atlas so any future outfit variation (e.g., snow-dusted shoulders in Chapter 02) drops in without changing renderer code."
        },
        "anti_patterns": [
            "Using only 3–4 walk frames — produces obvious choppy stop-motion skating across wide rooms.",
            "Instant 1-frame horizontal flip (-1 to +1) on direction reversal without a turn-pivot ease or coat-swing settle."
        ],
        "executable_prompt": "SPRITE ATLAS SPEC: Pack 12 hand-inked transparent monochrome frames of Herman into a single boot-aligned sprite sheet: idle (1), weighted walk cycle (6), stealth creep (2), turn-pivot coat swing (1), inspect reach (1), wristwatch check (1). Register boot soles identically at y=99.3% and run monochrome edge despill for zero fringe against #050505 shadows."
    },
    21: {
        "kicker": "PART IV · FOOT-LOCKED LOCOMOTION PHYSICS",
        "core_directive": "The single fastest way to make a 2D game feel amateur is foot-sliding. Herman's animation phase must NEVER run on a blind wall-clock timer — it must advance strictly by exact world pixels traveled (`stepDist`), paired with snappy inertia, velocity lean, and heel-strike weight absorption.",
        "design_principles": [
            {
                "heading": "Distance-Locked Stride Cadence",
                "detail": "Track `dxMoved = Math.abs(herman.x - prevX)` every frame and accumulate `herman.stepDist += dxMoved`. Advance `animStep` strictly every 34 world pixels (28px when creeping). Whether walking briskly at 232 px/s, creeping at 92 px/s, or decelerating to a halt, Herman's boots lock physically onto floorboards and snow with zero skating."
            },
            {
                "heading": "Responsive Snappy Momentum",
                "detail": "Avoid floaty ice physics. Accelerate with exponential approach `accel = 15.0` (reaching full stride in ~180ms) and decelerate crisply with `decel = 18.0` (planting boots cleanly in ~140ms) so stopping right inside the stairwell shadow alcove feels razor-precise."
            },
            {
                "heading": "Micro-Weight Physics (Lean, Dip & Turn Squash)",
                "detail": "Apply subtle rotational forward lean proportional to velocity (`walkLean = (vx / maxWalk) * 0.034 rad`, ~2°), sinusoidal vertical heel-strike lift (`Math.sin((stepDist / 34) * Math.PI) * 4.2px`), and a brief 2.6% vertical compression (`turnBounce`) on direction reversal so Herman carries unmistakable physical mass."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Walk / Creep Speed", "value": "232 px/s brisk walk · 92 px/s silent creep"},
                {"key": "Accel / Stop Damping", "value": "accel = 15.0/s · stop decel = 18.0/s"},
                {"key": "Stride Lock Distance", "value": "34 world px per walk frame (zero foot-sliding)"},
                {"key": "Body Lean & Bob", "value": "±0.034 rad velocity lean · 4.2 px sinusoidal stride lift"}
            ],
            "implementation_notes": "Trigger surface footstep audio (`wood`, `concrete`, `snow`), heel-strike dust/snow kick puffs, and snow bootprints strictly on exact contact frames (`animStep === 1 || animStep === 4`) so audio and visual footfalls align to the single millisecond."
        },
        "anti_patterns": [
            "Advancing walk frames on a fixed `setInterval` or `dt * 8` timer independent of real horizontal movement.",
            "Sluggish low-acceleration movement that makes tapping left/right feel underwater."
        ],
        "executable_prompt": "LOCOMOTION PHYSICS SPEC: Lock Herman's walk animation strictly to horizontal pixels traveled (advance frame every 34 world px; zero foot-sliding). Use 232 px/s walk / 92 px/s creep with snappy exponential accel=15.0 and stop decel=18.0, ±2-degree velocity forward lean, 4.2px stride arc lift, and turn-pivot squash. Fire surface footsteps and boot particles strictly on contact frames 1 and 4."
    },
    22: {
        "kicker": "PART IV · SECONDARY MOTION & GROUNDING EFFECTS",
        "core_directive": "Secondary physical reactions sell weight far more than extra sprite frames. Every footfall, pause, and cold exhale leaves delicate transient traces in the room and snow — grounding Herman inside the hand-inked world.",
        "design_principles": [
            {
                "heading": "Heel-Strike Surface Kicks",
                "detail": "On wooden floorboards and concrete, each brisk contact frame kicks up 2 subtle dust motes (`rgba(180,175,165,0.26)`) drifting slightly backward with soft gravity. On the Snowbound Curb, each bootfall kicks up 4 crisp white snow-slush flecks (`rgba(245,244,240,0.52)`) and stamps a fading dark bootprint elliptical depression in the slush."
            },
            {
                "heading": "Idle Breathing & Cold-Air Exhale Plumes",
                "detail": "When stationary, apply an almost imperceptible 0.7% ribcage breath scale (`Math.sin(ts * 0.0024) * 0.007`). Once downstairs in the cold vestibule or outside on the snow curb, Herman exhales a soft pale vapor plume every 2.2 seconds drifting upward and downwind from his collar."
            },
            {
                "heading": "Brisk vs. Silent Creep Visual Telegraph",
                "detail": "Walking briskly emits a subtle 42px white-ink acoustic ripple ring at Herman's heel; engaging `CREEP` silences the ring completely — visually teaching players the stealth difference without a single tutorial paragraph."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Snow Bootprint Pool", "value": "Max 26 active depressions, fade rate -0.045 alpha/s"},
                {"key": "Foot-Kick Particles", "value": "2 dust motes indoors / 4 snow kicks outdoors, gravity +38 px/s²"},
                {"key": "Breath Vapor Cadence", "value": "Every 2.2s idle in Zones 3A/3B; expands +9px/s, fades -0.16/s"},
                {"key": "Creep Sound Ring", "value": "Suppressed completely when isCreeping === true"}
            ],
            "implementation_notes": "Cap particle arrays strictly (`< 40` active puffs) and pool/reuse or splice cleanly to guarantee zero garbage-collection stutters on mobile Safari."
        },
        "anti_patterns": [
            "Spawning oversized cartoon smoke clouds behind Herman's feet on every step.",
            "Leaving permanent infinite bootprint arrays that degrade performance over long sessions."
        ],
        "executable_prompt": "SECONDARY MOTION SPEC: Emit subtle heel-strike particles on contact frames (2 dim dust motes indoors, 4 crisp snow flecks + fading dark slush bootprints outdoors). Add 0.7% idle breathing scale and cold vapor breath plumes every 2.2s in cold zones. Suppress heel acoustic rings automatically whenever Herman creeps."
    },
    23: {
        "kicker": "PART IV · PROJECTED CAST SHADOWS & STEALTH RIM",
        "core_directive": "A 2D sprite without a live directional cast shadow always looks pasted onto the screen. Pre-bake black silhouette masks from Herman's sprite atlas at boot and project them dynamically across the floor physically AWAY from each zone's practical light fixture.",
        "design_principles": [
            {
                "heading": "True Away-From-Lamp Projection Matrix",
                "detail": "Because Herman draws upward from his boots (`y: 0 -> -HERMAN_H`), apply affine floor projection `ctx.transform(1, 0, skew, -0.24, 0, 0)` where `skew = clamp(-dxLight / 220, -1.25, 1.25)`. As Herman walks past the 4th-floor swaying bare bulb or curb streetlamp, his long noir shadow swings smoothly across the floorboards directly away from the bulb!"
            },
            {
                "heading": "Soft Contact Occlusion Anchor",
                "detail": "Pair the projected silhouette with a tight radial ground-contact shadow (`ellipse 44×10px`, 68% black center) directly beneath Herman's heels so his boots remain visually glued to the floor even when standing directly beneath a light source."
            },
            {
                "heading": "Binary Shadow-Alcove Stealth Silhouette",
                "detail": "Pre-bake a stealth mask for every sprite frame: crush Herman's interior to 92% obsidian black with a crisp 10px oxblood glow rim (`rgba(178,44,44,0.9)`) and 22% line-art ghosting. Swapping to this mask inside the stairwell shadow recess creates an unforgettable graphic-novel stealth visual."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Shadow Skew Formula", "value": "skew = clamp(-(herman.x - light.x) / 220, -1.25, 1.25)"},
                {"key": "Floor Flatten Factor", "value": "-0.24 vertical projection scale anchored at getFloorY(x) - 2"},
                {"key": "Zone Shadow Opacity", "value": "Room 0.32 · Landing 0.44 · Vestibule 0.38 · Curb 0.46 (0.14 concealed)"},
                {"key": "Stealth Rim Color", "value": "rgba(178, 44, 44, 0.90) · 10px pre-baked contour glow"}
            ],
            "implementation_notes": "Pre-computing `shadowMasks[name]` and `stealthMasks[name]` once during sprite load turns real-time directional shadows into a single cheap `ctx.drawImage()` call per frame."
        },
        "anti_patterns": [
            "Inverting the skew sign (+dxLight instead of -dxLight) — causes shadows to fall impossibly TOWARD the lamp.",
            "Applying live ctx.shadowBlur every frame on Herman's sprite — severely degrades mobile Safari FPS."
        ],
        "executable_prompt": "DIRECTIONAL SHADOW & STEALTH SPEC: Boot-bake solid black silhouette masks and oxblood-rimmed stealth masks for every frame of Herman's atlas. Project directional floor shadows using ctx.transform(1, 0, clamp(-(herman.x - light.x)/220, -1.25, 1.25), -0.24, 0, 0) away from each zone's live practical lamp, paired with a grounded 44x10 contact shadow."
    },
    24: {
        "kicker": "PART IV · SECONDARY CAST PRESENCE WITHOUT BLOAT",
        "core_directive": "Great noir cinema makes unseen characters loom larger than full-body sprites. Represent every supporting presence in Level 1 through sharp, iconic visual synecdoche — saving dozens of animation sheets while sharpening psychological dread.",
        "design_principles": [
            {
                "heading": "Mr. Kowal — Door 4A Boots & Peephole Plate",
                "detail": "Never show Kowal standing awkwardly in Room 4A. Represent him in-world strictly through shifting heavy boot shadows silhouetted across the warm 5px light crack under Door 4A, and in dialogue via a high-contrast dark-wood peephole portrait plate."
            },
            {
                "heading": "Nadia Kowalski — Belt Radio Transceiver & Waveform",
                "detail": "Nadia enters Level 1 as a voice through freezing sleet. Her dialogue portrait renders a crisp hand-inked harbor radio speaker grille with a blinking oxblood `CH. 6` LED and live-styled crimson audio waveform."
            },
            {
                "heading": "The Stray Dog & Unmarked Port Sedan",
                "detail": "The curb stray dog sits baked cleanly into the ink curb stage, brought alive solely by slow pale winter breath puffs rising from its snout (2712, 512) and a dry cough sound ring. The Port Authority sedan never needs a clunky 2D car sprite — its menacing volumetric headlights sweeping across the vestibule glass + tire splash audio feel infinitely scarier."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Extra NPC Sprite Sheets", "value": "0 sheets (100% atmospheric & portrait synecdoche)"},
                {"key": "Kowal Boot Oscillation", "value": "shift = sin(ts * 0.0045) * 10px across Door 4A threshold"},
                {"key": "Stray Dog Snout Origin", "value": "World (2712, 512) · breath every 2.8–3.9s"},
                {"key": "Sedan Visual Presence", "value": "Volumetric mist beam sweeping x=2980 -> 2440 over 3.1s"}
            ],
            "implementation_notes": "Every unseen character still receives a bespoke 188×236 procedural monochrome ink portrait plate inside the Graphic-Novel Dialogue Stage so every conversation feels visually grounded."
        },
        "anti_patterns": [
            "Dropping stiff static NPC mannequins onto the curb just to have someone to stand next to.",
            "Drawing a cartoonish 2D car rolling past the glass when pure volumetric headlights evoke real 35mm cinema dread."
        ],
        "executable_prompt": "SECONDARY CAST VISUAL SPEC: Convey supporting characters through restrained 35mm noir synecdoche rather than extra NPC sprite sheets — Mr. Kowal via shifting threshold boot shadows & Door 4A peephole portrait, Nadia via cracked harbor transceiver portrait & oxblood CH.6 LED, the stray dog via rhythmic muzzle vapor at (2712, 512), and the unmarked sedan solely via sweeping volumetric headlights."
    },
    25: {
        "kicker": "PART V · THE ZERO-PLASTIC UI PRINCIPLE",
        "core_directive": "Nothing shatters an AAA noir mood faster than rounded glossy web buttons, drop-shadow Tailwind cards, or generic mobile HUD overlays. Every pixel of UI in BALLAST must look printed in carbon ink, cut with razor-sharp 0px corners, and bordered by 1.5px archival brass-ivory or oxblood rules.",
        "design_principles": [
            {
                "heading": "Sharp 0px Archival Geometry",
                "detail": "Ban `border-radius` pills on all panels, buttons, dialogue stages, and modals (reserve circles strictly for real physical gauges like the wristwatch dial, revolver chambers, and pager LED). Crisp 90-degree corners echo comic-book panel borders and 1930s harbor registry ledgers."
            },
            {
                "heading": "Tactile Material Palette for Chrome",
                "detail": "UI surfaces use deep archival matte obsidian (`rgba(8, 8, 8, 0.94)`), warm unbleached newsprint ivory borders (`#DDD9D0`), muted ledger-ink secondary borders (`#3D3B36`), and decisive oxblood accent rules (`3px–4px solid #A42B2B`) strictly to mark active focus or narrative urgency."
            },
            {
                "heading": "Context-Aware Auto-Retreat",
                "detail": "Controls and subtitles obey strict mutual exclusion via viewport state classes (`.in-prologue`, `.in-dialogue`, `.in-modal`). The instant a dialogue or close-up panel opens, exploration controls and subtitles dissolve smoothly to 0% opacity — zero competing boxes ever."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Corner Radius Policy", "value": "0px strictly across all HUD chrome, modals & dialogue frames"},
                {"key": "HUD Matte Surface", "value": "rgba(8, 8, 8, 0.93) with 1.5px #3B3934 / #E4E0D7 ink rules"},
                {"key": "Accent Focus Rule", "value": "3px–4px left or top oxblood bar (#A42B2B)"},
                {"key": "State Exclusion Classes", "value": ".in-prologue, .in-dialogue, .in-modal on #viewport"}
            ],
            "implementation_notes": "Hover and active touch states shift border contrast to pure paper white (#FFFFFF) with subtle oxblood wash (#7E1E1E) and 0.96 micro-scale press feedback."
        },
        "anti_patterns": [
            "Using rounded bubbly iOS system blue buttons or frosted glassmorphism blur over hand-inked art.",
            "Leaving exploration captions or walk pads visible underneath an open dialogue panel."
        ],
        "executable_prompt": "ZERO-PLASTIC UI SPEC: Build all UI chrome with strict 0px architectural corners, matte obsidian ink fills (rgba(8,8,8,0.94)), hairline ivory/ash borders, and 3–4px oxblood focus bars. Enforce strict mutual exclusion via .in-prologue / .in-dialogue / .in-modal viewport classes so exploration controls, narration strips, dialogues, and modals never overlap."
    },
    26: {
        "kicker": "PART V · iOS SAFE-ZONE & ONE-THUMB REACHABILITY",
        "core_directive": "Design Level 1 natively for an iPhone held horizontally in two thumbs (844×390 / 852×393) while remaining effortlessly playable vertically in one-handed portrait (390×844) and edge-to-edge on desktop monitors.",
        "design_principles": [
            {
                "heading": "Dynamic Island & Home Indicator Immunity",
                "detail": "Set `viewport-fit=cover` and pad the root shell using `max(8px, env(safe-area-inset-*))`. Never place buttons, leads, or dialogue close icons inside the left/right notch sweep or bottom home-bar swipe zone."
            },
            {
                "heading": "Lower-Corner Thumb Arc Ergonomics",
                "detail": "Place the tactile movement cluster (`‹`, `›`, `CREEP`) in the bottom-left thumb arc and the dynamic Context Action trigger (`EXAMINE · [OBJECT]`) in the bottom-right thumb arc — both hitting Apple HIG's ergonomic reach zone without blocking Herman's waist-to-head sightline."
            },
            {
                "heading": "Side-by-Side Short-Viewport Modals",
                "detail": "Whenever `max-height: 480px` (iPhone landscape), all close-up modals automatically pivot from vertical card layout to a horizontal 56%/44% split (`ink-art` left, `ink-side` text + close button right) with proportional `380×390` virtual-canvas scaling so touch gestures never clip or scroll off-screen."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Safe-Area Padding", "value": "max(8px, env(safe-area-inset-top/right/bottom/left))"},
                {"key": "iPhone Landscape Breakpoint", "value": "@media (max-height: 480px) -> 56/44 side-by-side modal split"},
                {"key": "iPhone Portrait Breakpoint", "value": "@media (max-width: 520px) -> compact 26px rail + whisper bar"},
                {"key": "Touch Action Lock", "value": "touch-action: none on canvas & hold pads (blocks Safari scroll bounce)"}
            ],
            "implementation_notes": "Ship a standalone landscape `manifest.webmanifest` + monochrome oxblood `180×180` Apple touch icon (`ballast_icon.png`) so adding BALLAST to the iOS Home Screen launches true full-screen without Safari URL chrome."
        },
        "anti_patterns": [
            "Using fixed `100vh` instead of `100dvh` on iOS Safari — causes the bottom bar to vanish under Safari's collapsing toolbar.",
            "Blocking portrait phones with an aggressive fullscreen 'ROTATE YOUR PHONE!' lock modal."
        ],
        "executable_prompt": "iOS SAFE-ZONE & ERGONOMICS SPEC: Use 100dvh + viewport-fit=cover + env(safe-area-inset-*) padding. Anchor Walk/Creep pads in the bottom-left thumb arc and dynamic Context Action in the bottom-right arc with touch-action: none. Automatically pivot modals to 56%/44% side-by-side layout under @media (max-height: 480px) with proportional 380x390 virtual canvas scaling."
    },
    27: {
        "kicker": "PART V · TOP CINEMA STRIP & LIVE STORY LEAD",
        "core_directive": "Keep navigation and story direction effortless with a razor-slim 28px matte film header outside the 16:9 canvas: title & live narrative clock on the left, dynamic oxblood Story Lead pill in the center, and single-row Ledger/Audio/Restart actions on the right.",
        "design_principles": [
            {
                "heading": "Live Story Lead Compass",
                "detail": "Players must always feel narrative momentum without immersion-breaking quest arrows. A subtle centered `#lead-pill` (`LEAD · ANSWER KNOCK AT DOOR 4A` → `LEAD · LIFT THE HALLWAY WALL PHONE` → `LEAD · HIDE IN STAIRWELL SHADOW` → `LEAD · WALK PAST TOWARD BERTH 14`) updates dynamically at every milestone and moves neatly to the bottom strip on narrow portrait screens."
            },
            {
                "heading": "Pulsing Red-Ink 'Ready to Link' Indicator",
                "detail": "The instant Herman holds both forged `22:10` documents (`scraped_stub` + `mailbox_envelope`), a subtle 5px oxblood beacon pulses gently inside `Ledger (N)` — wordlessly signaling that a major deduction can now be cross-referenced."
            },
            {
                "heading": "Single-Line No-Wrap Discipline",
                "detail": "Apply `white-space: nowrap` across all header buttons and scale padding cleanly under `@media (max-width: 520px)` so header chrome NEVER wraps into ragged two-line buttons on 390px screens."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Header Height Budget", "value": "28–34 px outside canvas (0 px vertical art loss)"},
                {"key": "Narrative Clock Stamps", "value": "10:45 PM (Room) -> 10:49 PM (Vestibule) -> 10:51 PM (Nadia) -> 10:54 PM (Berth 14)"},
                {"key": "Ready-to-Link Pulse", "value": "5px #D94040 dot, 1.6s ease-in-out opacity 0.35 <-> 1.0"},
                {"key": "Button Wrap Guard", "value": "white-space: nowrap on all .mini-btn elements"}
            ],
            "implementation_notes": "Reserve the live `#zone-pill` badge for wide viewports (`> 860px`) and gracefully collapse it first on phones so the Story Lead and Ledger button retain top priority."
        },
        "anti_patterns": [
            "Floating chunky semi-transparent HUD bars on top of the room's ceiling art when clean 35mm matte letterbox margin exists above the frame.",
            "Showing '0/12 COLLECTIBLES' arcade counters instead of diegetic Ledger & Story Lead cues."
        ],
        "executable_prompt": "TOP CINEMA HEADER SPEC: Place a slim 30px matte header above the 16:9 canvas containing: left title & live narrative clock (10:45 PM -> 10:54 PM), center dynamic oxblood-bordered LEAD indicator, and right single-line nowrap buttons (Ledger with pulsing ready-to-link dot, Audio toggle, Restart). Collapse secondary zone pills cleanly on narrow mobile viewports."
    },
    28: {
        "kicker": "PART V · DIEGETIC AFFORDANCES & CONTEXT ACTION",
        "core_directive": "Eliminate 'pixel hunting' completely without turning the room into a glowing Christmas tree. Combine restrained crimson ink diamond pips in-world with a crisp, unmistakable bottom-right Context Action trigger that illuminates the instant Herman enters reach.",
        "design_principles": [
            {
                "heading": "Three-Stage Proximity Escalation",
                "detail": "Far (> 112px): a quiet 5.5px dark ink diamond bordered in muted oxblood rests subtly on interactive props. Near (< 112px): the diamond blooms to 8px oxblood with white hairline edge, a crisp uppercase ink tag (`DESK & DRAWER`) floats unobstructed IN FRONT of Herman's silhouette, AND the bottom-right `#act-btn` slides up smoothly (`EXAMINE · DESK & DRAWER [E]`)."
            },
            {
                "heading": "Action-Verb Precision",
                "detail": "Tailor the Context Action verb to the physical gesture: `ANSWER · DOOR 4A`, `LIFT · WALL PHONE`, `DESCEND · 4F → G`, `TEAR · BOX 4A MAIL`, `HIDE · SHADOW ALCOVE`, `PUSH · STREET DOOR`, `WALK · BERTH 14` — making every interaction feel tactile and narrative."
            },
            {
                "heading": "Direct Tap Auto-Approach",
                "detail": "Tapping any world object directly from across the room still works seamlessly: Herman emits a crimson floor ripple, walks smoothly into interaction range, and executes the beat automatically upon arrival."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Proximity Trigger Radius", "value": "112 world px (auto-activates #act-btn and object tag)"},
                {"key": "Direct Tap Hit Radius", "value": "62 world px forgiving touch hit-circle around prop center"},
                {"key": "Label Z-Order Rule", "value": "Always rendered AFTER Herman sprite & shadows (zero occlusion)"},
                {"key": "Action Button Entrance", "value": "180ms translateY(6px -> 0) + opacity 0 -> 1"}
            ],
            "implementation_notes": "Hide world diamonds and labels immediately during dialogue, modals, stairwell cuts, and the Berth 14 cinema exit walk so dramatic moments stay 100% pure cinema."
        },
        "anti_patterns": [
            "Drawing interactive labels BEHIND Herman's sprite so his head covers the word 'RADIATOR'.",
            "Requiring exact 10px pixel clicks on a mobile touchscreen without a generous 62px hit circle and dedicated Context Action button."
        ],
        "executable_prompt": "DIEGETIC AFFORDANCE SPEC: Mark interactive objects with subtle 5.5px dark/oxblood ink diamonds at distance. Within 112px, render crisp uppercase tags in front of Herman and illuminate a bottom-right oxblood Context Action button with bespoke physical verbs (ANSWER, LIFT, TEAR, HIDE, EXAMINE) plus 62px forgiving direct-tap auto-walk."
    },
    29: {
        "kicker": "PART V · TACTILE CLOSE-UP GRAPHIC-NOVEL PANELS",
        "core_directive": "Every major inspection in Level 1 transforms the viewport into an intimate tactile comic-book close-up panel — letting the player's finger physically wipe steam, lift a Bakelite handset, tear dried sealing wax, tap a forged ledger stub, or spin a cold four-round revolver cylinder.",
        "design_principles": [
            {
                "heading": "Five Signature Physical Micro-Panels in Level 1",
                "detail": "(1) Sink Mirror: `destination-out` radial steam wiping revealing Herman's shadowed eyes and blinking belt pager LED. (2) Bedside Desk (`Registry Slip` / `Top Drawer` tabs): tap the razor-scraped `10:15 -> 22:10` contradiction, or switch to the drawer to tick the cracked `10:45` wristwatch and spin the 4-round `.38` cylinder on a folded cotton handkerchief. (3) 4th-Floor Wall Phone: drag the receiver upward off the brass hook to expose three oxblood wax tally marks `|||` scratched in plaster. (4) Box 4A Envelope: drag rightward across the cracked oxblood wax seal to tear jagged paper fibers and slide out Nadia's `22:10` Crane 04 slip."
            },
            {
                "heading": "Proportional Virtual-Canvas Scaling",
                "detail": "Render all procedural tactile close-ups inside a centered `380×390` virtual coordinate space (`sc = Math.min(cw/380, ch/390)`) over full-bleed textured ink backgrounds so artwork NEVER clips or squashes whether on a 4:4.2 desktop card or a short 312px-tall iPhone landscape split card."
            },
            {
                "heading": "Clean State Reset Between Modals",
                "detail": "Centralize all mode hiding inside `hideAllModalModes()` (`display: none` on every canvas, tab strip, paper view, and wipe badge) so zero UI fragments ever ghost across panels."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Virtual Canvas Space", "value": "380 × 390 centered proportional scale over full-bleed backdrop"},
                {"key": "Mirror Wipe Threshold", "value": "22 radial destination-out strokes -> pager alert clue"},
                {"key": "Phone Lift / Envelope Tear", "value": "95 px vertical handset drag · 125 px horizontal jagged tear"},
                {"key": "Modal Backdrop Dim", "value": "rgba(4, 4, 4, 0.84) with 2.5px #EAE6DD comic-panel frame"}
            ],
            "implementation_notes": "Pair every tactile threshold with immediate synthesized audio + haptic micro-recoil (paper-fiber rip noise, dead-wire 60Hz hum, watch escapement tick, blued-steel cylinder ratchet click)."
        },
        "anti_patterns": [
            "Replacing physical touch gestures with boring text popups saying 'You look in the mirror and wipe the steam.'",
            "Letting modal text or sliding envelopes clip behind the bottom edge on 390px-tall iPhone landscape screens."
        ],
        "executable_prompt": "TACTILE CLOSE-UP PANEL SPEC: Implement Level 1 inspections as framed graphic-novel close-ups with direct touch manipulation — mirror steam wipe, tabbed desk registry contradiction + top drawer watch/.38 cylinder, upward drag rotary handset revealing wax marks |||, and horizontal drag wax-seal paper tear. Render inside a proportional 380x390 virtual canvas with synchronized procedural sound and haptics."
    },
    30: {
        "kicker": "PART V · POCKET LEDGER & STORY LOG PRINT DESIGN",
        "core_directive": "Herman's Pocket Ledger is a physical investigative instrument, not an inventory grid: styled as unbleached cotton-rag registry paper (`#E8E4DA`) stamped in typewriter monospace with interactive 2-tap red-ink clue linking and a full chronological Story Log tab.",
        "design_principles": [
            {
                "heading": "Obra Dinn / Golden Idol Deduction Clarity",
                "detail": "Inside the `Case Clues` tab, players tap any two logged clues to cross-reference contradictions. Linking `Razor-Scraped Berth 14 Time` (upstairs desk) with `Berth 14 Crane Slip` (downstairs Box 4A) triggers a fountain-pen scratch, low cello swell, and permanent red-ink `CASE DEDUCTION CONFIRMED` stamp — immediately unlocking exclusive story payoffs with Nadia and an altered Berth 14 exit."
            },
            {
                "heading": "Chronological Story Log Reader",
                "detail": "The companion `Story Log` tab archives every dialogue exchange, silent choice, and environmental observation in clean Georgia serif with oxblood speaker headers — letting players re-read the noir narrative at leisure like flipping back through a graphic novel."
            },
            {
                "heading": "Non-Punishing Feedback",
                "detail": "Linking two unrelated clues never penalizes or scolds; it plays a dry watch-tick and offers a restrained clue nudge (*'Compare arrival times and port paperwork.'*)."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Paper Stock & Ink", "value": "#E8E4DA cotton-rag background · #151412 carbon ink · #7A1C1C stamp"},
                {"key": "Clue Linking Pair", "value": "scraped_stub + mailbox_envelope -> caseDeduced = true"},
                {"key": "Story Log Buffer", "value": "Up to 48 deduplicated narrative beats, persisted in localStorage"},
                {"key": "Quick Toggle Key", "value": "Press [N] or tap Ledger (N) from anywhere during exploration"}
            ],
            "implementation_notes": "Persist both `clues` and `storyLog` in defensive try/catch `localStorage` (`BALLAST_CH1_SAVE_V1`) so returning iPhone players keep their complete detective paper trail."
        },
        "anti_patterns": [
            "Using dark neon database tables or RPG grid slots for a 1930s-inspired harbor clerk's pocket notebook.",
            "Letting important spoken lines vanish forever once a dialogue panel closes."
        ],
        "executable_prompt": "POCKET LEDGER & STORY LOG SPEC: Style the Ledger modal as aged cotton-rag paper (#E8E4DA) with carbon-ink rules and two tabs — 'Case Clues' (supporting 2-tap non-punishing red-ink clue linking that confirms the forged 22:10 timestamp deduction) and 'Story Log' (chronological serif transcript of all spoken lines and Room 4A observations)."
    },
}
