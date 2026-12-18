# BALLAST — LEVEL 1 VISUAL DIRECTION & ART-ENGINE MASTER PROMPT BIBLE

> **Scope:** Strictly Level 1 (*Chapter 01: The Room & The Stairs*)  
> **Length:** 60 Structured Pages across 10 Architectural Parts  
> **Target Bar:** Apple Design Award / AAA iOS Store Interactive Graphic Novel  
> **Core Aesthetic:** True 35mm Silver-Halide Chiaroscuro + Single Physical Pigment (`#8A2222`) + Mark Ferrari 8-Bit CLUT Color Cycling

---

## PART I — True Noir vs. Grayscale Filter — Silver-Halide Chiaroscuro Manifesto

### Page 01 / 60 — Apple Design Award Benchmark & Visual North Star
*PART I · NORTH STAR & MARKET BENCHMARK*

**Core Directive:** BALLAST Level 1 must look unmistakable in a 0.5-second App Store preview: not a retro pixel toy, not a mobile UI skin, and never a desaturated 3D game. It must read as a living, hand-inked 35mm Janus Films print you physically steer with one thumb.

#### Visual & Interaction Principles
- **The 0.5-Second Silhouette Test:** At iPhone thumbnail size (120px wide), Room 4A must immediately communicate three nested planes: pure-black ceiling/wall shadows framing the room, a glowing six-pane frosted window illuminating Herman's wool trenchcoat silhouette, and a single muted oxblood paper edge on the bedside desk.
- **App Store Top-Chart Craft Lineage:** Synthesize the spatial weight and look-ahead camera of INSIDE, the tactile panel-craft of Gorogoa, the archival editorial reading pleasure of Disco Elysium, and the stark brush-ink chiaroscuro of Sin City and Max Payne (2001).
- **Art Carries the Frame First:** At least 88% of the 16:9 viewport stays pure unobstructed artwork during exploration. Chrome retreats to razor-thin 1px archival ink rules outside or flush against the safe-area edges.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Target Canvas Aspect | `16:9 letterboxed 35mm matte (1280×720 logical, 2× Retina DPR)` |
| Active Frame Budget | `60 fps locked (< 8.5 ms JS+GPU per frame on iPhone 13+)` |
| Unobstructed Art Ratio | `>= 88% viewport area during exploration` |
| Visual Accent Discipline | `Monochrome Silver-Halide + 1 physical pigment (#8A2222)` |

*Implementation Notes:* All visual pipelines target native 2× Retina sharpness with imageSmoothingEnabled controlled selectively: crisp ink edges on sprites, soft atmospheric gradients on practical lamp cones.

#### Anti-Patterns (Reject on Sight)
- Covering the opening room with floating tutorial modals or arcade D-pad clusters that hide the artwork.
- Mixing photorealistic AI portraits with flat vector icons — every pixel must obey one hand-inked material grammar.

#### Executable Production Prompt
```text
ACT AS PRINCIPAL ART DIRECTOR FOR AN APPLE DESIGN AWARD NOIR GAME. Design Level 1 (Room 4A, 4th-Floor Landing, Ground Vestibule, Snowbound Curb) as a playable 35mm black-and-white Janus Films graphic novel. Enforce 88%+ unobstructed art ratio, crushed obsidian shadows, razor-sharp hand-inked silhouettes, and strictly one physical accent color: muted oxblood red (#8A2222).
```

---

### Page 02 / 60 — Why 'Colored Noir on Top' Fails — The 40% Pure-Black Ink Law
*PART I · TRUE CHIAROSCURO VS. FAKE NOIR*

**Core Directive:** Real noir is NOT a full-color scene with a grayscale filter dropped on top. Real noir is architectural darkness carved by violent, localized pools of practical light — where 40% to 52% of the screen drops cleanly into pure 0% obsidian ink.

#### Visual & Interaction Principles
- **The 40% Obsidian Ink Floor:** A grayscale photo clusters pixels in muddy 35%–70% mid-grays. BALLAST enforces a bimodal value histogram: >= 40% deep ink blacks (#040404–#111110), <= 18% sharp specular highlights (#ECE8DF–#FFFFFF), and disciplined sculpted mid-tones reserved strictly for faces, coats, and floor perspective.
- **Hard-Edge Shadow Geometry:** Shadows are graphic design elements, not soft ambient occlusion fog. Window mullions, stairwell banisters, and doorframes throw razor-edged diagonal bands across floorboards and plaster walls.
- **Wet Specular Rim Separation:** Because dark wool blends into dark walls, Herman and key props earn crisp 1.5px–2px rim-light ink strokes strictly on the edge facing the zone's single practical lamp (window, bare bulb, or curb streetlamp).

#### Technical Specification
| Parameter | Specification |
|---|---|
| Pure Black Coverage | `40%–52% of frame luminance <= L*12 (#040404–#121210)` |
| Paper Highlight Ceiling | `12%–18% of frame luminance >= L*85 (#DDD9D0–#F8F6F0)` |
| Ambient Fill Cap | `Max 8% flat ambient fill — all readability comes from practical lamps` |
| Figure-Ground Contrast | `>= 7:1 silhouette separation between Herman and wall plane` |

*Implementation Notes:* Reject soft uniform flood lighting during asset generation and shader compositing. Enforce curves with crushed shadows (input 0–28 mapped to 0) and crisp S-curve midtone snap.

#### Anti-Patterns (Reject on Sight)
- Taking a flat evenly lit scene and applying CSS filter: grayscale(1) — creates lifeless gray oatmeal with zero noir tension.
- Using uniform drop-shadows around characters instead of directional shadows cast away from practical light fixtures.

#### Executable Production Prompt
```text
ENFORCE TRUE SILVER-HALIDE CHIAROSCURO: Reject flat grayscale filters. Compose every frame with 42% pure black obsidian ink (#050505), hard diagonal shadow beams from a single practical fixture per zone, and crisp 2px rim-light edges separating Herman's wool coat from shadowed walls. Never fill dark corners with ambient gray fog.
```

---

### Page 03 / 60 — Silver-Halide Film Emulsion & Split-Tone Chemistry (Tungsten vs. Moonlight)
*PART I · SILVER-HALIDE EMULSION & SPLIT-TONING*

**Core Directive:** True monochrome cinema is never sterile neutral `#808080`. Level 1 transitions physically across two classic 35mm darkroom paper stocks: warm tungsten cream-ivory indoors (`Room 4A` & `4th-Floor Landing`) shifting into cold silver-halide blue-black moonlight on the `Snowbound Curb`.

#### Visual & Interaction Principles
- **Zone-Driven Paper Base Chemistry:** Inside Room 4A and the 4th-floor hall, highlights carry a warm aged-rag undertone (#F2ECE0 with a subtle 8% multiply wash of rgba(255,245,224,0.08)). Once Herman steps through the propped vestibule door onto February snow, the paper base turns cold cyan-silver (rgba(196,216,244,0.13)), making the exterior temperature immediately physical.
- **Tri-X 400 Film Grain at 22fps:** Never render sterile digital gradients or noisy 60fps TV static. Pre-bake a 256×256 organic Tri-X 400 chloride grain buffer and rotate/offset it at authentic cinema cadence (22–24fps) via screen/overlay blend at 6%–9% opacity.
- **Halation Around Practical Filaments:** Bright practical lamps (4th-floor bare bulb, curb streetlamp, sweeping sedan headlights) exhibit a delicate optical bloom halation ring — a tight hot core surrounded by a wide, feathered soft veil across floating dust or sleet.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Interior Highlight Paper | `#F2ECE0 (Warm Tungsten Multiply 0.08)` |
| Vestibule Transition | `#DCE4EC (Cold Damp Plaster Multiply 0.07)` |
| Exterior Snow Curb | `#C4D8F4 (Silver-Halide Moonlight Multiply 0.13)` |
| Grain Buffer Cadence | `22 fps tiled 256×256 buffer (<= 0.15ms drawImage)` |

*Implementation Notes:* Apply tonal multiply passes strictly in screen-space AFTER world lighting and sprites, BEFORE UI chrome and cinema letterbox bars so HUD blacks remain pure #040404.

#### Anti-Patterns (Reject on Sight)
- Heavy sepia filters or saturated teal-and-orange Hollywood color grading that destroys monochrome discipline.
- Re-generating per-pixel Math.random() noise every frame at 1280×720 — wastes mobile battery and feels like digital static.

#### Executable Production Prompt
```text
SPLIT-TONE 35MM FILM STOCK SPEC: Render interior zones (Room 4A, 4th-Floor Landing) on warm silver-gelatin ivory paper (#F2ECE0 highlights, #060605 shadows) and exterior Snowbound Curb on cold silver-halide moonlight paper (#D6E3F0 highlights, #040507 shadows). Overlay a pre-baked Tri-X 400 grain tile stepped at 22fps with soft filament halation around bare bulbs.
```

---

### Page 04 / 60 — The Single Physical Pigment Law — Oxblood #8A2222 Material Budget
*PART I · SINGLE PHYSICAL PIGMENT LAW*

**Core Directive:** Color in Level 1 is rationed like blood on snow. Only ONE accent hue exists in the entire chapter — dried Oxblood Red (`#8A2222`, specular `#D44A4A`, deep `#4A1010`) — and it is strictly outlawed from appearing on anything that is not physically red in the real world.

#### Visual & Interaction Principles
- **The Five Permitted Physical Red Objects:** In Level 1, oxblood may ONLY inhabit: (1) the red overdue rent notice / razor-scraped registry ink on Herman's bedside desk, (2) the blinking belt pager LED in the mirror, (3) the three wax-pencil tally marks (|||) behind the wall phone cradle, (4) the cracked wax seal & Nadia's handwriting on Box 4A's envelope, and (5) the surging red exit bulb above the vestibule door.
- **Narrative Signal Through Scarcity:** Because 97% of the screen is strict ink-and-paper monochrome, even a 6px oxblood wax dot or a 2px crimson stealth rim immediately pulls the player's eye across a 6.7-inch iPhone display without needing garish floating arrows.
- **Desaturated Dried-Pigment Saturation Cap:** Never use electric #FF0000 or neon crimson. Keep HSV saturation capped between 58% and 74% with muted value so the red feels like iron oxide, dried sealing wax, and aged tungsten glass.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Primary Oxblood Base | `#8A2222 (HSV 0°, 75%, 54%)` |
| Oxblood Highlight / LED | `#D44A4A (HSV 0°, 65%, 83%)` |
| Deep Dried-Wax Shadow | `#4A1010 (HSV 0°, 78%, 29%)` |
| Max Screen Coverage | `<= 3.5% total pixels (except red exit bulb alert surge <= 6%)` |

*Implementation Notes:* HUD interactive affordances inherit the exact same oxblood token (#A42B2B borders, #D44A4A active focus) so UI chrome feels cut from the same ink bottle as the physical props.

#### Anti-Patterns (Reject on Sight)
- Adding secondary accent colors (cyan rain, amber streetlamps, green UI badges) inside Level 1 — breaks the Sin City / single-pigment discipline.
- Using glowing neon red bloom filters that bleed into cyberpunk territory.

#### Executable Production Prompt
```text
SINGLE PIGMENT RULE: Restrict 100% of chromatic pixels in Level 1 to dried Oxblood Red (#8A2222 base, #D44A4A highlight, #4A1010 shadow) covering <= 3.5% of the frame. Apply oxblood exclusively to physical story objects (desk notice, pager LED, wax phone marks |||, Box 4A wax seal, vestibule exit bulb) and razor-thin active UI borders.
```

---

### Page 05 / 60 — Ink Weight Hierarchy, Drybrush Falloff & Negative-Space Composition
*PART I · INK WEIGHT & NEGATIVE SPACE*

**Core Directive:** Every drawn surface obeys traditional brush-and-nib hierarchy: heavy Sumi brush silhouettes define foreground architecture and Herman's coat, medium dip-pen strokes sculpt mid-ground furniture, and broken hairline cross-hatching dissolves distant crane towers into snow.

#### Visual & Interaction Principles
- **Three-Tier Line Weight Discipline:** Tier 1 (3.0–4.5px solid brush): wall partitions, Herman's outer coat contour, iron bedframe posts, heavy doorway frames. Tier 2 (1.5–2.2px technical nib): floorboards, cracked plaster edges, rotary phone dial, brick seams. Tier 3 (0.7–1.1px broken drybrush): rain streaks, far harbor cranes, frost condensation.
- **Drybrush Transition Into Solid Black:** Never fade objects into darkness using smooth digital airbrushes alone. Break shadow edges with irregular drybrush bristles and parallel engraving hatches so light feels carved out of woodcut ink.
- **Negative Space as Psychological Pressure:** Leave upper ceilings, deep stairwell shafts, and the winter harbor sky uncluttered and heavy with black ink. Negative space gives the eye rest and makes Herman's small upright posture feel solitary and relentless.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Foreground Brush Weight | `3.0–4.5 px logical (solid #050505)` |
| Midground Nib Weight | `1.5–2.2 px logical (#141412)` |
| Background Hairline | `0.7–1.1 px logical (broken strokes, 45%–70% alpha)` |
| Hatching Angle Lock | `Consistent 38° / -52° architectural cross-hatch bias` |

*Implementation Notes:* Procedural Canvas 2D close-up panels (rotary phone, Box 4A envelope, bedside top drawer, speaker portraits) must draw subtle 1px diagonal hatching washes over gradients to match hand-inked stage art.

#### Anti-Patterns (Reject on Sight)
- Uniform 1px vector outlines across all depths — flattens perspective and reads like Flash clipart.
- Over-detailing dark ceiling corners with busy noise that destroys visual hierarchy.

#### Executable Production Prompt
```text
INK LINE WEIGHT SPEC: Render Level 1 with strict three-tier pen-and-brush hierarchy — 4px solid Sumi brush for foreground silhouettes and Herman's coat perimeter, 1.8px dip-pen nib for room props and floorboards, and 0.9px broken drybrush hatching for distant Berth 14 cranes. Transition shadows via 38-degree cross-hatching, never smooth digital airbrush fog.
```

---

### Page 06 / 60 — Master Art-Direction System Prompt (Production Lock)
*PART I · PRODUCTION SYSTEM LOCK*

**Core Directive:** Lock every AI illustrator, shader engineer, and UI developer to a single canonical Visual Manifesto Prompt so zero stylistic drift occurs between Room 4A, the close-up ink panels, Herman's sprite atlas, and the iOS interface.

#### Visual & Interaction Principles
- **Immutable Visual DNA Header:** Every generation call (image asset, procedural canvas routine, or CSS stylesheet) opens with the exact same 6-line aesthetic anchor: 35mm Janus Films / MUBI monochrome noir, Sin City / Max Payne hand-inked chiaroscuro, 40%+ pure black shadows, warm-interior to cold-curb silver-halide paper shift, and strictly one physical pigment (#8A2222).
- **Negative Constraint Enforcement:** Explicitly ban electric sci-fi cyan/magenta glows, anime cel-shading, painterly color splashes, soft HDR bloom, generic arcade HUD buttons, and exaggerated weeping/melancholic facial acting.
- **Visual Verification Gate:** No asset enters Level 1 until audited at both 1280×800 desktop and 844×390 iPhone landscape for silhouette clarity, 40% black floor, and zero color contamination.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Canonical Palette Lock | `#040404, #141412, #6E6A62, #E8E4DA, #FAF7F0, #8A2222` |
| Style Reference Anchors | `The Third Man (1949), High and Low (1963), Sin City, Max Payne (2001), INSIDE` |
| Prohibited Color Channels | `Zero neon cyan, zero magenta, zero saturated amber/green` |
| Audit Resolution Gates | `1280×800, 844×390 (iPhone Landscape), 390×844 (iPhone Portrait)` |

*Implementation Notes:* Store this canonical prompt inside pipeline/visual_bible_prompts.py and prepend it automatically to all future Level 1–10 art and code generation tasks.

#### Anti-Patterns (Reject on Sight)
- Writing ad-hoc visual prompts per asset that drift in stroke thickness, paper tint, or character proportions.
- Approving art assets only on a 27-inch monitor without inspecting them at real 6.1-inch iPhone scale.

#### Executable Production Prompt
```text
MASTER SYSTEM LOCK — BALLAST LEVEL 1 VISUAL DIRECTION: Hand-inked 35mm monochrome noir graphic-novel game (Janus Films / MUBI cinema restraint meets Max Payne 2001 & Sin City brush-ink chiaroscuro). 42%+ pure obsidian black shadows (#040404), crisp dip-pen linework, Tri-X 400 grain, warm tungsten ivory indoors (#F2ECE0) shifting to cold silver-halide moonlight outdoors (#D6E3F0), and STRICTLY ONE physical accent color: dried Oxblood Red (#8A2222). Zero neon, zero plastic web UI, zero melodrama.
```

---

## PART II — The Genius Retro Engine — 8-Bit CLUT Color Cycling & Token-Saving Illusions

### Page 07 / 60 — 8-Bit Indexed Palette Cycling (CLUT Rotation) Reborn for Noir
*PART II · MARK FERRARI COLOR CYCLING REBORN*

**Core Directive:** To achieve breathtaking, living 60fps environments while using near-zero API tokens and minimal memory, BALLAST revives the most ingenious trick of 1990s computer art: 8-bit Indexed Palette Cycling (CLUT Rotation) — re-engineered for monochrome 35mm noir.

#### Visual & Interaction Principles
- **Why Color Cycling Is Pure Visual Alchemy:** Instead of generating 24 animated sprite sheets for falling rain, swirling sleet, rising steam, flickering bulbs, and shimmering wet asphalt, you paint ONE static 8-bit indexed artwork where every pixel stores a slot index (0–255). At 60fps, the engine simply rotates small ranges of colors inside the tiny 256-entry Look-Up Table (CLUT). Every affected pixel across the entire 1280×720 screen animates simultaneously without changing a single pixel of art.
- **Why Monochrome Noir Makes CLUT Cycling Even Stronger:** Classic 1990s games had to split 256 slots across grass, sky, skin, and water. Because BALLAST is pure monochrome plus one oxblood accent, we have 160 rich static ink-and-paper tones PLUS 96 dedicated animated cycling slots — producing film-grade subtle luminance motion that looks completely indistinguishable from hand-animated cel cinema!
- **Massive Token & Payload Savings:** One indexed stage map (~180 KB compressed PNG) + one 1 KB JSON CLUT table replaces 15+ MB of video loops or dozens of generative AI frame calls — cutting generation token cost by 90%+ while running effortlessly at 60fps on any iPhone.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Total Palette Entries | `256 slots (160 static ink/paper + 96 cycling ramps)` |
| Extra Art Frames Needed | `0 frames — 100% environmental motion from 1 indexed layer` |
| CLUT Table Size | `1,024 bytes (Uint32Array[256])` |
| Per-Frame CPU Cost | `< 0.4 ms on iPhone Safari (ImageData LUT blit or WebGL 1D texture)` |

*Implementation Notes:* Author environmental motion masks (window sleet streaks, radiator steam ribbons, bulb halation rings, curb puddle sheen) directly as sequential index bands (e.g., 160→175) so rotating the palette array shifts luminance smoothly along exact hand-drawn ink paths.

#### Anti-Patterns (Reject on Sight)
- Using rainbow or garish 1980s neon palette cycling — our CLUT cycles strictly across delicate silver-halide grays and dried oxblood luminance curves.
- Animating every raindrop as hundreds of separate DOM nodes or heavy alpha-blended sprite draws when indexed CLUT ramps handle atmospheric flow natively.

#### Executable Production Prompt
```text
IMPLEMENT 8-BIT NOIR CLUT COLOR CYCLING: Represent Level 1's animated atmosphere (window sleet, radiator steam, bare bulb filament flicker, stairwell draft, red exit bulb electrical surge, curb puddle specular reflection) as 6 dedicated sequential index bands inside a 256-entry silver-halide + oxblood Look-Up Table. Animate at 60fps purely by rotating palette entries with smooth fractional cross-fading between adjacent slots.
```

---

### Page 08 / 60 — Level 1 Exact 256-Slot CLUT Palette Map & Cycle Frequencies
*PART II · EXACT 256-SLOT LEVEL 1 CLUT ARCHITECTURE*

**Core Directive:** Every single slot in Level 1's 256-entry Color Look-Up Table is engineered with mathematical precision: 160 static tonal anchors guarantee crisp ink clarity, while 6 independent cycling ranges drive distinct physical phenomena at different tempos and reverse/ping-pong modes.

#### Visual & Interaction Principles
- **Static Core (Slots 0–159):** Slots 0–15: Crushed obsidian blacks (#040404–#0E0E0D). Slots 16–127: 112 fine silver-halide midtone steps sculpted with an S-curve for plaster cracks, floorboards, and brick. Slots 128–143: Crisp highlight paper tones (#DFDBD2–#FAF7F0). Slots 144–159: Static dried oxblood tones (#4A1010–#B43434) for fixed props.
- **Six Independent Animated Cycle Bands (Slots 160–255):** Band A (160–175, 16 slots, 14Hz forward): Frosted Room 4A window sleet streaks sliding diagonally down the 6 panes. Band B (176–191, 16 slots, 6Hz upward): Cast-iron radiator steam wisps curling smoothly above the coils. Band C (192–207, 16 slots, 9Hz ping-pong): 4th-floor bare hanging bulb filament surge & radial halation breath. Band D (208–223, 16 slots, 11Hz forward): Cold stairwell draft frost drifting past the ajar door. Band E (224–239, 16 slots, dynamic 3Hz→22Hz): Ground vestibule red exit bulb voltage pulse (accelerates automatically during Port Sedan alert!). Band F (240–255, 16 slots, 8Hz forward): Wet snowbound curb asphalt & puddle specular ripples catching streetlamp and headlight beams.
- **Fractional Sub-Step Blending (Zero 8-Bit Stepping):** Instead of snapping discrete integers like a 1991 VGA card, linearly interpolate (lerp) each cycling slot between current index i and next index (i+1) using fractional phase (0.0–1.0). The result is silky 60fps cinema motion with zero visible banding.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Band A — Window Sleet | `Slots 160–175 · 14 Hz forward · diagonal streak ramp` |
| Band B — Radiator Steam | `Slots 176–191 · 6 Hz upward · soft ivory sine pulse` |
| Band C — Hallway Bulb | `Slots 192–207 · 9 Hz ping-pong · warm tungsten flicker` |
| Band E — Red Exit Surge | `Slots 224–239 · 3 Hz idle / 22 Hz sedan alert · oxblood core` |
| Band F — Curb Puddle | `Slots 240–255 · 8 Hz forward · wet silver-halide shimmer` |

*Implementation Notes:* Store each cycle band as { start, end, rateHz, mode: 'forward'|'pingpong', phase: 0 }. Multiplying Band E's rateHz by 6.5 during sedanPhase === 'warning' turns the palette engine itself into a gameplay stealth telegraph!

#### Anti-Patterns (Reject on Sight)
- Running all cycle bands at the same frequency — makes the whole room throb artificially in unison.
- Skipping fractional interpolation on slow steam/bulb bands — causes obvious choppy step artifacts on Retina displays.

#### Executable Production Prompt
```text
LEVEL 1 256-SLOT CLUT TABLE: Partition palette indices 0–159 for static silver-halide ink and fixed oxblood props, and indices 160–255 into 6 independent cycling bands (Window Sleet 160–175 @14Hz, Radiator Steam 176–191 @6Hz, Hallway Bulb 192–207 @9Hz ping-pong, Stairwell Draft 208–223 @11Hz, Red Exit Bulb 224–239 @3Hz idle / 22Hz alert, Curb Puddle Specular 240–255 @8Hz). Apply fractional linear blending between adjacent CLUT slots every frame for 60fps cinema smoothness.
```

---

### Page 09 / 60 — Zero-Dependency Canvas 2D / WebGL CLUT Renderer (< 0.4ms/frame)
*PART II · ZERO-DEPENDENCY CLUT RENDERER SPEC*

**Core Directive:** Implement the Color-Cycling Engine in under 90 lines of zero-dependency vanilla JavaScript (Canvas 2D `Uint32Array` buffer OR optional WebGL 1-fragment shader) so it runs seamlessly inside a single self-contained HTML5/iOS WebView bundle with sub-millisecond frame times.

#### Visual & Interaction Principles
- **Dual-Path Rendering: WebGL Shader + Canvas 2D Fallback:** Primary path (WebGL): upload the static indexed stage ONCE as a single `LUMINANCE` / `R8` texture (`uIndexMap`) and upload the tiny 256×1 `RGBA` palette (`uPalette`) each frame (`gl.texSubImage2D` — 1 KB upload!). Fragment shader does a single dependent texture lookup: `gl_FragColor = texture2D(uPalette, vec2(idx, 0.5))`. Zero CPU pixel loops, 0.08ms GPU cost!
- **Hybrid Overlay Strategy for Existing High-Res Ink Art:** You do NOT need to degrade crisp high-res JPEG backgrounds to 8-bit! Keep full-resolution hand-inked stages as the base plate, and overlay lightweight half-resolution (`640×360`) transparent CLUT-cycled effect masks (index 0 = transparent, indices 160–255 = cycling sleet/steam/flicker/puddle pixels) composited via `screen` or `lighter` blend.
- **Dirty-Region & Offscreen Caching:** On Canvas 2D fallback, only iterate pixels inside the active viewport camera slice (`cameraX` to `cameraX + VW`) and write directly into a cached `Uint32Array(imageData.data.buffer)` for 10× faster throughput than per-channel byte writes.

#### Technical Specification
| Parameter | Specification |
|---|---|
| WebGL Fragment Shader | `6 lines GLSL · 1 KB palette upload/frame · ~0.08 ms GPU` |
| Hybrid CLUT Mask Res | `640×360 indexed Uint8Array (230 KB raw, ~18 KB gzipped)` |
| Canvas 2D Fallback | `Uint32Array direct ABGR write · ~0.38 ms on iPhone A15+` |
| External Libraries | `ZERO (pure browser WebGL / Canvas2D API)` |

*Implementation Notes:* Using a hybrid transparent CLUT atmospheric overlay over full-res hand-inked stages gives the best of both worlds: Retina 2× pen-and-ink crispness PLUS Mark Ferrari living 60fps palette-cycled rain, steam, flicker, and puddle speculars.

#### Anti-Patterns (Reject on Sight)
- Quantizing fine 1px cross-hatching into blocky 8-bit dithered JPEGs — destroys Janus Films sharpness.
- Calling ctx.fillRect() 40,000 times per frame instead of writing into a single ImageData Uint32Array or WebGL palette texture.

#### Executable Production Prompt
```text
CODE SPEC — HYBRID CLUT OVERLAY ENGINE: Preserve full-resolution hand-inked stage backgrounds and composite a lightweight 640×360 indexed Uint8Array atmospheric mask layer (0 = transparent, 160–255 = CLUT cycling bands) via a 6-line WebGL fragment shader (or Uint32Array Canvas2D fallback) updating a 256×1 RGBA palette every frame with fractional interpolation.
```

---

### Page 10 / 60 — 2D Luminance & Normal-Map Dynamic Relighting on Static Ink Art
*PART II · 2D NORMAL & LUMINANCE RELIGHTING TRICK*

**Core Directive:** Pair each static hand-inked stage with a single lightweight procedural luminance/bump pass so swinging bare bulbs, the surging red exit lamp, and sweeping unmarked sedan headlights dynamically sculpt brick, peeling plaster, and wet snow in real time.

#### Visual & Interaction Principles
- **Automatic Height-From-Ink Extraction (Zero Extra Artist Hours):** At load time, compute a fast Sobel edge/luminance gradient map directly from the hand-inked stage image on an offscreen canvas. Dark ink cracks become recessed crevices; bright plaster ridges catch directional grazing light from moving lamps.
- **Three Live Practical Lights in Level 1:** Light 1: Swinging 4th-floor bare bulb (pendulum sine sway ±9px, warm tungsten tint). Light 2: Vestibule red exit bulb (stationary, erratic voltage surge radius 92px→156px during sedan alert). Light 3: Unmarked Port Sedan dual headlights (traveling across the vestibule glass from x=2980→2440 with volumetric dust mist).
- **Chiaroscuro Multiply + Specular Add Split:** Never wash out black ink strokes with additive light! Apply dynamic light masks with a luminance-clamped `screen` / `soft-light` pass that brightens midtone plaster and rim edges while keeping 0% ink lines razor-black.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Height/Normal Derivation | `One-time boot Sobel pass on 640×360 downscale (< 6 ms once)` |
| Dynamic Lights Active | `Max 2 concurrent per viewport frame` |
| Ink Protection Clamp | `Preserve pixels with base luminance < 14 at pure ink black` |
| Sedan Beam Angle | `-8° downward sweep across propped door panes & floor` |

*Implementation Notes:* Even without WebGL, pre-baking a high-contrast specular highlight mask (threshold > 155 from stage ink) and drawing it masked inside a radial light cone makes brick mortar and wet ice sparkle realistically when headlights sweep across!

#### Anti-Patterns (Reject on Sight)
- Drawing opaque white triangles for headlights that bleach out the hand-inked brick and door frames underneath.
- Simulating expensive 3D raytraced shadows when 2D specular-masked light cones + SpriteShadows deliver superior graphic-novel clarity.

#### Executable Production Prompt
```text
DYNAMIC INK RELIGHTING SPEC: Extract a one-time boot highlight/specular mask from the hand-inked stage art. Whenever the 4th-floor bulb sways, the red exit bulb surges, or sedan headlights sweep the vestibule glass, clip the specular mask to the moving light cone so brick edges, glass muntins, and wet floorboards catch crisp directional grazing light while deep ink blacks stay completely unbleached.
```

---

### Page 11 / 60 — Fake-3D Theater Flats, Billboards & 5-Plane Parallax Illusions
*PART II · FAKE-3D, BILLBOARDS & 5-PLANE PARALLAX*

**Core Directive:** Borrow Mario 64's genius billboard workarounds and Kentucky Route Zero's theatrical depth flats: construct Level 1 as 5 stacked 2.5D depth planes so walking horizontally creates unmistakable physical parallax without a single 3D polygon mesh.

#### Visual & Interaction Principles
- **The 5-Plane Noir Stage Stack:** Plane 0 (0.35× scroll): Far Berth 14 harbor crane silhouettes & winter storm clouds (seen through Room 4A frosted window and beyond the snowbound curb). Plane 1 (0.72× scroll): Mid-distant dockside warehouses & opposing canal tenement roofs. Plane 2 (1.00× scroll): Main playable stage (Room 4A, 4th-Floor Landing, Ground Vestibule, Snowbound Curb) + cast shadows + Herman. Plane 3 (1.18× scroll): Feathered foreground ceiling overhangs, dark room-edge jamb shadows, and stairwell newel silhouettes. Plane 4 (1.38× scroll): Out-of-focus foreground blizzard sleet flakes sweeping rapidly across the lens.
- **Zero Floating Rectangles Rule:** Foreground parallax elements must NEVER read as flat translucent geometric bars cutting across the middle of a room. Anchor foreground silhouettes strictly to architectural edges (far-left jambs, top rafters, stairwell divider posts) with organic feathered ink edges.
- **Perspective Floor-Plane Grounding:** Use a per-zone baseline function `getFloorY(x)` (e.g., 656px indoors, 642px raised vestibule concrete slab, smooth 44px threshold step down to 656px snow curb) so Herman's boots physically step down from concrete onto snow.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Plane 0 — Harbor Horizon | `0.35× cameraX parallax · hairline broken ink` |
| Plane 1 — Mid Warehouses | `0.72× cameraX parallax · muted silver mist` |
| Plane 2 — Playable World | `1.00× cameraX · Herman + interactive props + shadows` |
| Plane 3 — Architectural Edge | `1.18× cameraX · feathered dark ink overhangs` |
| Plane 4 — Lens Sleet | `1.38× cameraX · blurred large snow bokeh outdoors` |

*Implementation Notes:* Clipping Plane 0 harbor cranes strictly inside Room 4A's 6 frosted window panes (x=388..502, y=250..420) makes the outside world shift realistically behind the muntins as Herman walks across his room!

#### Anti-Patterns (Reject on Sight)
- Rendering the entire scene on 1 flat scrolling JPEG so walking feels like sliding a cutout sticker across wallpaper.
- Placing hard-edged semi-transparent vertical bars over central art planes.

#### Executable Production Prompt
```text
5-PLANE 2.5D PARALLAX ARCHITECTURE: Separate Level 1 into 5 scroll planes — 0.35x far Berth 14 cranes (clipped inside Room 4A's window panes and open on the curb), 0.72x dockside silhouettes, 1.00x playable hand-inked architecture & Herman with stepped getFloorY(x) baseline, 1.18x feathered architectural ink overhangs, and 1.38x large blurred foreground sleet flakes.
```

---

### Page 12 / 60 — Token & Asset Payload Budget (< 1.8 MB AAA Delivery Spec)
*PART II · TOKEN & PAYLOAD BUDGET ENGINEERING*

**Core Directive:** An AAA iOS experience does not require a 2 GB download or burning thousands of generative image tokens. Engineer Level 1 to deliver rich cinematic density inside a razor-lean < 1.8 MB total payload with 100% offline PWA reliability.

#### Visual & Interaction Principles
- **Strict Asset Inventory (Zero Bloat):** Entire Level 1 ships with: 2 master high-res ink stage plates (~320 KB each), 1 prologue harbor plate (~140 KB), 1 mirror portrait close-up (~120 KB), 1 packed transparent 12-frame Herman ink sprite atlas (~260 KB), 2 lightweight 640×360 CLUT atmospheric masks (~36 KB combined), and 1 app monogram icon (~12 KB). Total visual payload: ~1.25 MB.
- **Procedural Close-Up Ink Panels & Web Audio:** Interactive tactile close-ups (rotary wall phone with 3 wax marks, wax-sealed Box 4A envelope tear, bedside top drawer watch & 4-round .38 cylinder, speaker portrait plates) and the entire noir audio score (bowed solo cello, felt piano, harbor foghorns, paper tear, footsteps, 35mm film splice) are synthesized procedurally in code — saving 25+ MB of MP3s and dozens of image generations.
- **Single-Token Asset Reuse Pattern:** Pre-bake Herman's directional shadow masks and binary stealth oxblood-rim silhouettes directly from his sprite atlas at boot on offscreen canvases (0 extra image files, 0 extra tokens).

#### Technical Specification
| Parameter | Specification |
|---|---|
| Total Level 1 Payload | `<= 1.8 MB uncompressed (<= 1.3 MB gzipped over GitHub Pages)` |
| External CDN / Font Calls | `0 (100% offline-capable iOS Home Screen PWA)` |
| Audio Asset Bytes | `0 bytes external audio (100% Web Audio procedural synthesis)` |
| Boot-to-First-Frame | `< 450 ms on 4G mobile Safari` |

*Implementation Notes:* Pack Herman's sprite frames into a single horizontal PNG sprite sheet (with exact JSON frame/pivot table) to cut HTTP requests from 12 down to 1 and prevent frame-load pop-in.

#### Anti-Patterns (Reject on Sight)
- Shipping uncompressed 4K PNG backgrounds (8 MB each) that stall mobile Safari loading.
- Generating separate image assets for every animation variation (shadow, stealth outline, lighting tint) instead of deriving them dynamically on GPU/offscreen canvas.

#### Executable Production Prompt
```text
ASSET & TOKEN BUDGET LOCK: Deliver complete AAA Level 1 under 1.8 MB total payload using 2 master ink stage plates, 1 packed 12-frame Herman sprite atlas (boot-aligned), 2 lightweight CLUT cycling masks, procedural Canvas2D tactile panels, procedural Web Audio noir score, and zero external URLs or CDN fonts.
```

---

## PART III — Level 1 Spatial Architecture — Zone-by-Zone Visual & Lighting Blueprint

### Page 13 / 60 — 3,120px Master Spatial Choreography & Zone Rhythm Map
*PART III · 3,120PX MASTER SPATIAL CHOREOGRAPHY*

**Core Directive:** Level 1 unfolds as a single continuous horizontal emotional arc — moving from warm claustrophobic paralysis inside Room 4A (`x = 0–842`) through cold vertical descent (`x = 842–2375`) out into the vast silver-halide winter harbor (`x = 2375–3120`).

#### Visual & Interaction Principles
- **Spatial Compression & Release:** Room 4A is visually tight (low ceiling, dark left jamb, closed Door 4A at x=842). Stepping onto the 4th-Floor Landing opens vertical stairwell height; descending 4 flights compresses Herman into the low concrete Ground Vestibule stealth trap; pushing past the propped brick finally breaks the frame wide open onto the sweeping cranes of Berth 14.
- **Sightline Pacing (Every 280px Holds a Visual Hook):** Never leave an empty dead corridor. Space focal props rhythmically: Iron Bed (x=220) → Radiator & Window (x=435) → Sink Mirror (x=592) → Bedside Desk (x=675) → Door 4A (x=800) → Wall Phone (x=1170) → Stairwell (x=1505) → Box 4A Mail (x=1890) → Shadow Alcove (x=2110) → Street Door (x=2335) → Stray Dog (x=2745) → Berth 14 Horizon (x=2985).
- **Architectural Framing Dividers:** Solid 30px–36px pure-black wall cross-sections at x=842 and x=1660 act like comic-book panel gutters right inside the live 2D world — preserving the graphic-novel page rhythm even while walking freely.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Total Playable Width | `3,120 px across 4 distinct lighting/acoustic zones` |
| Comic-Gutter Partitions | `x = 842 (30px black wall), x = 1660 (36px stairwell cut)` |
| Stepped Floor Baseline | `Room/Landing 656px -> Vestibule Slab 642px -> Curb Snow 656px` |
| Interactive Beats | `12 curated spatial beats (~250px average cadence)` |

*Implementation Notes:* Clamp camera horizontally at the stairwell cut (WALL_2_X = 1660) so the upstairs world and downstairs world never bleed visibly across the 4-flight discontinuity.

#### Anti-Patterns (Reject on Sight)
- Long featureless hallways requiring 10 seconds of empty walking between interactions.
- Showing Ground Floor vestibule simultaneously on screen while Herman is still upstairs on Floor 4.

#### Executable Production Prompt
```text
LEVEL 1 SPATIAL BLUEPRINT: Lay out 3,120px across 4 zones divided by comic-gutter architectural cross-sections (x=842, x=1660): Zone 1 Room 4A (0–842, tight warm claustrophobia), Zone 2 4th-Floor Landing (842–1660, vertical stairwell & wall phone), Zone 3A Ground Vestibule (1660–2375, raised concrete slab & stealth recess), Zone 3B Snowbound Curb (2375–3120, wide silver-halide harbor expanse).
```

---

### Page 14 / 60 — Zone 1: Room 4A — Claustrophobic Tungsten & Frosted Mullion Geometry
*PART III · ZONE 1 — ROOM 4A VISUAL DIRECTION*

**Core Directive:** Room 4A is a psychological portrait before a single line of dialogue appears: damp harbor wallpaper peeling near the plaster ceiling, a narrow iron bed slept strictly on top of the wool covers, radiator steam ghosting across frosted glass, and one oxblood notice squared with obsessive precision on the bedside desk.

#### Visual & Interaction Principles
- **Primary Light Architecture:** A single cold winter light cone enters through the 6-pane frosted window (x=388–502, y=250–420), throwing crisp rectangular floorboard highlights toward Herman's boots while leaving the upper ceiling beams and left bed corner in 45% pure black ink.
- **CLUT Living Details in Room 4A:** CLUT Band A animates diagonal February sleet strictly clipped behind the 6 frosted panes (zero snow bleeding into the room). CLUT Band B curls faint ivory radiator steam 45px upward from the cast-iron ribs directly across the lower windowpane.
- **Visual Clue Staging:** The sink mirror displays wet condensation; the bedside desk holds the lone oxblood paper corner (#8A2222) that draws the eye immediately; Door 4A at x=822 glows with a thin 5px strip of warm corridor light underneath where Mr. Kowal's dark boot shadows shift impatiently.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Zone Bounds & Light | `x: 0..842 · Window Practical Light at x=435 (strength 0.32)` |
| Paper Tonal Wash | `Warm tungsten ivory multiply rgba(255,245,224,0.08)` |
| Window Clip Rect | `x: 388..502, y: 250..420 (CLUT Band A sleet + 0.35x crane parallax)` |
| Door 4A Boot Shadow | `x: 822, y: 650 (oscillating boot silhouette over warm threshold crack)` |

*Implementation Notes:* Spawn Herman at x=295 facing right toward the illuminated window and Door 4A so the composition obeys classical left-to-right comic reading flow.

#### Anti-Patterns (Reject on Sight)
- Cluttering Room 4A with modern clutter (laptops, neon signs, bookshelves) that ruins the timeless 35mm European/Japanese noir isolation.
- Letting window snowflakes spill outside the window muntin clip boundary.

#### Executable Production Prompt
```text
ZONE 1 ROOM 4A ART SPEC: Narrow 1930s harbor boardinghouse room (x=0..842). Narrow iron bed with neatly creased blanket on left, 6-pane frosted window center-left with diagonal CLUT sleet behind glass and rising cast-iron radiator steam, cracked wall sink mirror, bedside desk holding one squared oxblood notice, and Door 4A on right with a razor-thin warm light strip beneath the threshold.
```

---

### Page 15 / 60 — Zone 2: 4th-Floor Landing — Swinging Bulb Chiaroscuro & Peeling Plaster
*PART III · ZONE 2 — 4TH-FLOOR LANDING VISUAL DIRECTION*

**Core Directive:** Stepping outside Door 4A opens vertical space and cold drafts: a single bare filament bulb hangs on twisted cloth wire, swinging subtly in the stairwell draft and driving live pendulum shadow drift across peeling lime plaster and the black Bakelite rotary wall telephone.

#### Visual & Interaction Principles
- **Pendulum Bulb & Living Shadow Drift:** Anchor the bare hanging bulb at x=1155, y=236 with a gentle 0.22Hz pendulum sway (±9px). Bind LIGHT_SOURCES[1].x directly to the swinging bulb so Herman's projected floor shadow slowly sweeps across the landing planks even when he stands completely motionless!
- **Peeling Plaster & Stairwell Depth:** Show both the ascending upper banister plunging into pure obsidian darkness and the descending concrete stairwell framing the right boundary (x=1505). Draft frost particles (CLUT Band D) blow softly leftward from the ajar stairwell void.
- **The Wall Phone as Graphic Focal Anchor:** Render the heavy black Bakelite wall phone (x=1170, y=425) in stark high-contrast silhouette against pale cracked plaster directly beneath the swaying bulb — when it rings twice, concentric crimson comic ink sound-rings ('ring') ripple outward across the wall.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Zone Bounds & Light | `x: 842..1660 · Swinging Bare Bulb x=1155 ±9px, y=236 (strength 0.44)` |
| CLUT Cycling Active | `Band C (bulb tungsten filament 9Hz) + Band D (stairwell draft frost 11Hz)` |
| Phone Sound Ring | `2× crimson rings r=130px ('ring') on first approach x > 980` |
| Floor Surface Audio | `Hollow concrete/timber echo slapback` |

*Implementation Notes:* Sync bulb cord sway angle visually with the radial halo center so the cord, filament glow, and Herman's floor shadow move as one unified physical pendulum.

#### Anti-Patterns (Reject on Sight)
- Static lifeless hallway lighting that feels identical to Room 4A's warm window light.
- Hiding the stairwell exit too far off-screen without clear architectural leading lines (handrail pointing downward).

#### Executable Production Prompt
```text
ZONE 2 4TH-FLOOR LANDING SPEC: Cracked plaster landing (x=842..1660) lit by a single bare tungsten bulb swinging ±9px on cloth cord at x=1155, y=236. Steep wooden banisters ascend into pure black above and descend right toward x=1505. Mount a heavy black Bakelite rotary telephone on the pale plaster wall beneath the bulb with cold draft frost blowing inward from the stairs.
```

---

### Page 16 / 60 — Transition Cut: The 4-Flight Concrete Stairwell (4F to G Montage)
*PART III · 4-FLIGHT STAIRWELL TRANSITION CUT*

**Core Directive:** Descending four floors must feel like a deliberate 35mm Nouvelle Vague / Bresson elliptical film cut — never a cheap fade-to-black loading screen and never an instantaneous jarring teleport.

#### Visual & Interaction Principles
- **Rhythmic 4-Beat Floor Montage (0.90s):** On entering the stairwell (x > 1545), cut cleanly to matte 35mm black (#040404) with crisp wide-tracked archival floor stamps (`4F → 3F → 2F → G`) illuminating one step per bootfall (0ms, 180ms, 360ms, 540ms) synchronized to four descending concrete footsteps and a low bowed cello C2 swell.
- **Sensory Anchoring Caption:** Beneath the floor sequence, display one brief italic concrete-sensory line (*'Four concrete flights smelling of boiled cabbage and wet salt.'*) while advancing the narrative clock from `10:45 PM` to `10:49 PM`.
- **Bidirectional Continuity:** Players can walk back upstairs at any time (G → 2F → 3F → 4F) to re-examine Room 4A's desk or mirror — preserving physical world truth and non-linear detective agency.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Cut Duration | `900 ms total (280ms ink fade-in, 4×180ms step beats, 220ms reveal)` |
| Clock Advance | `10:45 PM -> 10:49 PM on first descent` |
| Acoustic Cadence | `4× concrete bootfalls with descending pitch resonance + C2 cello` |
| Camera Re-Lock | `Instant snap to Zone 3A vestibule floor (x=1745, floorY=642)` |

*Implementation Notes:* Lock movement input cleanly during the 900ms cut (`stairsBusy = true`) and clear walkTargetX so Herman enters the ground vestibule poised and alert rather than blindly sprinting into the sedan headlights.

#### Anti-Patterns (Reject on Sight)
- Using a spinning loader icon or generic 'LOADING LEVEL...' text — destroys 35mm film immersion.
- Allowing players to accidentally sprint straight through the vestibule into exposure before seeing the ground floor.

#### Executable Production Prompt
```text
STAIRWELL MONTAGE SPEC: Implement the 4F-to-G transition as a 900ms 35mm cinema ellipsis cut on pure #040404 matte black: highlight '4F -> 3F -> 2F -> G' sequentially across four 180ms echoing concrete footsteps, advance the clock to 10:49 PM, and drop Herman cleanly onto the raised concrete ground vestibule slab.
```

---

### Page 17 / 60 — Zone 3A: Ground Vestibule — Red Exit Bulb Surge & Shadow Sanctuary
*PART III · ZONE 3A — GROUND VESTIBULE STEALTH ARENA*

**Core Directive:** The Ground Vestibule is a masterclass in transparent noir stealth readability: one glance tells the player where the danger comes from (the propped glass street door), where the warning lives (the surging red exit bulb overhead), and where safety hides (the deep feathered stairwell recess).

#### Visual & Interaction Principles
- **Binary Stealth Silhouette Clarity:** Adopt Mark of the Ninja's ironclad stealth rule: no ambiguous 50% stealth meters. When Herman steps left of x=2195 into the stairwell shadow recess during the Port Sedan pass, his entire sprite snaps into a dramatic crushed-obsidian silhouette outlined by a crisp 2px oxblood rim — instantly confirming 'CONCEALED' even on a muted phone.
- **Diegetic Red Exit Bulb Surge Warning:** Mounted right above the propped street door (x=2368, y=195), the red exit bulb pulses slowly at 3Hz while idle. The moment the unmarked sedan crawls into range, CLUT Band E surges to 22Hz erratic filament flicker with a hot rose-white core (r=92→148px), a 120Hz electrical buzz, and a crimson 'buzz' comic sound ring.
- **Volumetric Headlight Sweep Across Glass:** As the sedan glides past outside, a feathered, diagonal volumetric mist beam sweeps from right to left across the 6 frosted street-door panes and brick floor — catching the specular bump mask on the brick mortar without bleaching out the black ink linework.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Zone Bounds & Slab | `x: 1660..2375 · Raised concrete floorY = 642px` |
| Shadow Sanctuary Zone | `x < 2195 (feathered elliptical ink recess at x=2112)` |
| Red Exit Bulb Alert | `x=2368, y=195 · radius 92px idle / 148px surge + 120Hz buzz` |
| Sedan Sweep Window | `1.8s warning -> 3.1s headlight sweep (0.55–2.5s detection window)` |

*Implementation Notes:* Stage Box 4A's protruding wax-sealed envelope at x=1890 right beside the shadow alcove so curious players discover the crimson wax envelope naturally before triggering the street-door stealth tension.

#### Anti-Patterns (Reject on Sight)
- Using hard-edged geometric translucent gray boxes to mark stealth hiding zones.
- Punishing caught players with a 'GAME OVER — RETRY' screen instead of the 0.88s 35mm film-splice rewind.

#### Executable Production Prompt
```text
ZONE 3A VESTIBULE STEALTH SPEC: Damp concrete vestibule (x=1660..2375, floorY=642) with rusted row of mailboxes (Box 4A showing red-wax envelope at x=1890), deep feathered stairwell shadow recess (x<2195), red caged exit bulb overhead (x=2368, y=195) that surges and buzzes when an unmarked sedan approaches, and a propped-open wood-and-glass street door washed by feathered volumetric headlight mist.
```

---

### Page 18 / 60 — Zone 3B: Snowbound Curb — Cold Moonlight, Puddle Specular & Berth 14 Horizon
*PART III · ZONE 3B — SNOWBOUND CURB & BERTH 14 HORIZON*

**Core Directive:** Pushing past the propped brick into February sleet must feel like inhaling cold harbor air: the film stock shifts cleanly into silver-halide moonlight, foreground blizzard snow sweeps across the lens, wet curb puddles shimmer via CLUT Band F, and the massive Berth 14 gantry cranes tower in broken hairline ink.

#### Visual & Interaction Principles
- **Immediate Thermal & Chromatic Shift:** Within 44px of crossing x=2375, Herman's boots step down 14px onto wet snow (`getFloorY` 642→656), footsteps switch from hollow concrete to crunchy slush with fading black bootprints, wind hiss rises, and the silver-halide moonlight multiply pass cools the highlights.
- **Living Harbor Scale:** Under the glowing streetlamp (x=2745), a thin black stray dog sits hunched on the curb with slow rhythmic winter breath puffs drifting from its muzzle (x=2712, y=512). Off the distant crane horizon (x=2935, y=318), low detuned 55Hz foghorn fifths roll in paired with a faint distant 'foghorn' ink ring.
- **Wet Asphalt Specular Puddle Cycling:** CLUT Band F (slots 240–255) subtly animates broken silver specular reflections inside the melted slush puddle beneath the streetlamp — making the street feel freezing, slick, and alive with zero extra sprite draws.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Zone Bounds & Lamp | `x: 2375..3120 · Streetlamp Practical Light at x=2745 (strength 0.46)` |
| Snow Depth Layers | `125 midground flakes (1.0x) + 34 blurred foreground flakes (1.38x)` |
| Living Details | `Fading snow bootprints + dog muzzle breath (2712,512) + horizon foghorn` |
| Berth 14 Exit Trigger | `x > 2940 after dog beat -> cinema letterbox exit walk` |

*Implementation Notes:* Align LIGHT_SOURCES[3].x strictly to 2745 (directly beneath the drawn lamp head) so Herman's cast snow shadow swings cleanly behind him as he passes under the streetlamp toward the stray dog.

#### Anti-Patterns (Reject on Sight)
- Drawing uniform round white dots for snow across the whole screen without wind-angle drift or foreground/midground depth separation.
- Leaving the curb silent and static once Nadia's radio call finishes.

#### Executable Production Prompt
```text
ZONE 3B SNOWBOUND CURB SPEC: Exterior winter harbor street (x=2375..3120, floorY=656) graded in cold silver-halide moonlight. Overhead streetlamp at x=2745 illuminates slick puddle ripples (CLUT Band F) and a hunched black stray dog exhaling pale breath puffs at (2712, 512). Frame towering Berth 14 gantry cranes in broken hairline ink across the far storm horizon with 2-layer diagonal sleet.
```

---

## PART IV — Character Visual Design, Silhouette Psychology & Zero-Slide Locomotion

### Page 19 / 60 — Herman's Visual Archetype — Shadowed Restraint Over Sad-Face Acting
*PART IV · HERMAN'S VISUAL ARCHETYPE*

**Core Directive:** Herman (28) is NOT an action-hero tank and NOT a weeping caricature of sadness. Visually, he carries the lean, quiet, slightly worn silhouette of a mature clerk who refuses to quit — heavy unbuttoned wool trenchcoat, hands buried deep in coat pockets, dark hair damp with sleet, and shadowed eyes that stay unreadable in the mirror.

#### Visual & Interaction Principles
- **Psychology Over Sad-Face Acting:** Never draw exaggerated frowns, downturned eyebrows, or dramatic tears. Convey relentless quiet exhaustion purely through posture and framing: narrow upright shoulders tucked inside a stiff collar, measured unhurried stride, pausing to glance down at a cracked wristwatch stopped at 10:45.
- **Iconic Readable Coat Geometry:** At 300px tall on 1280×720 (and ~90px tall on iPhone portrait), Herman's silhouette must remain instantly legible: crisp triangular overcoat flare down to mid-calf, solid ink dress boots, white shirt-collar notch breaking the black coat at the throat, and sharp 2px rim highlight along the brow and shoulder.
- **Zero Photorealistic Uncanny Mismatch:** Herman's sprite and close-up mirror portrait share the exact same dip-pen cross-hatching and black-ink shadow pools as the room architecture — never composite a smooth photographic face onto an ink drawing.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Logical Sprite Height | `300 px (41.6% of 720px viewport height — cinema medium-wide scale)` |
| Proportions | `Realistic 7.5-head mature clerk build (lean, not bulky)` |
| Signature Rim Accent | `2px stark paper-white highlight on lamp-facing coat & jaw edge` |
| Idle Watch Check | `Triggers after 2.6s stillness (subtle glance at stopped 10:45 wrist)` |

*Implementation Notes:* Maintain consistent head-to-boot ratio across every frame of the sprite atlas so turning or stepping never causes Herman to shrink or bob unevenly.

#### Anti-Patterns (Reject on Sight)
- Putting a literal 35mm camera in Herman's hand (the 35mm look is the film aesthetic, not a prop).
- Drawing glowing eyes, cartoon stubble, or overly broad superhero shoulders.

#### Executable Production Prompt
```text
CHARACTER VISUAL SPEC — HERMAN (28): Hand-inked noir side-profile protagonist, lean mature clerk proportions, heavy dark wool overcoat with upturned collar, hands tucked inside coat pockets, crisp white collar notch, solid black leather boots. Shadowed unreadable eyes; zero exaggerated sad facial expressions. Strong 3px Sumi outer contour with 2px rim highlight along lamp-facing shoulder.
```

---

### Page 20 / 60 — 12-Frame Packed Ink Sprite Atlas & Boot-Origin Registration Spec
*PART IV · 12-FRAME PACKED INK SPRITE ATLAS*

**Core Directive:** Upgrade Herman from loose separate PNGs into a single tightly packed, boot-registered 12-frame monochrome ink sprite atlas (`380×593` per cell, 1 HTTP request) with dedicated creep, turn-pivot, and shadow-alcove poses for true AAA animation fidelity.

#### Visual & Interaction Principles
- **Complete 12-Frame Pose Roster:** F0: Upright idle (coat calm). F1–F6: 6-phase weighted walk cycle (contact, down-absorb, passing, high-point, opposite contact, recover). F7–F8: Quiet creep stride (slight forward crouch, narrowed step). F9: Turn-pivot coat-swing intermediate (eliminates abrupt mirror-flip snapping!). F10: Reach/inspect pose (one hand extended from pocket toward desk/phone/envelope). F11: Quiet idle watch-check (chin dipped slightly toward cracked 10:45 wrist).
- **Sub-Pixel Boot-Sole Registration:** Every cell is alpha-cropped and anchored strictly so the lowest boot heel pixel sits at exact `y = cellHeight - 4` and torso centerline sits at `x = cellWidth * 0.50`. Zero floating boots, zero horizontal jitter between walk frames.
- **Zero Chroma-Key Fringe Pipeline:** Run an automated monochrome ink despill + edge-alpha cleanup pass during atlas packing so zero green/white halo pixels ever contaminate dark obsidian rooms.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Atlas Packing | `12 cells in 4×3 grid · single compressed PNG (~240 KB)` |
| Boot Anchor Lock | `Exact pivot (0.50, 0.993) across all 12 frames` |
| Derived GPU Masks | `Boot-baked solid-black shadow mask + oxblood stealth rim mask` |
| Turn Interpolation | `F9 turn-pivot frame + damped visualFacing scale (-1 <-> +1)` |

*Implementation Notes:* Keep a JSON frame descriptor beside the atlas so any future outfit variation (e.g., snow-dusted shoulders in Chapter 02) drops in without changing renderer code.

#### Anti-Patterns (Reject on Sight)
- Using only 3–4 walk frames — produces obvious choppy stop-motion skating across wide rooms.
- Instant 1-frame horizontal flip (-1 to +1) on direction reversal without a turn-pivot ease or coat-swing settle.

#### Executable Production Prompt
```text
SPRITE ATLAS SPEC: Pack 12 hand-inked transparent monochrome frames of Herman into a single boot-aligned sprite sheet: idle (1), weighted walk cycle (6), stealth creep (2), turn-pivot coat swing (1), inspect reach (1), wristwatch check (1). Register boot soles identically at y=99.3% and run monochrome edge despill for zero fringe against #050505 shadows.
```

---

### Page 21 / 60 — Foot-Locked Locomotion Physics, Acceleration Curves & Weight Dip
*PART IV · FOOT-LOCKED LOCOMOTION PHYSICS*

**Core Directive:** The single fastest way to make a 2D game feel amateur is foot-sliding. Herman's animation phase must NEVER run on a blind wall-clock timer — it must advance strictly by exact world pixels traveled (`stepDist`), paired with snappy inertia, velocity lean, and heel-strike weight absorption.

#### Visual & Interaction Principles
- **Distance-Locked Stride Cadence:** Track `dxMoved = Math.abs(herman.x - prevX)` every frame and accumulate `herman.stepDist += dxMoved`. Advance `animStep` strictly every 34 world pixels (28px when creeping). Whether walking briskly at 232 px/s, creeping at 92 px/s, or decelerating to a halt, Herman's boots lock physically onto floorboards and snow with zero skating.
- **Responsive Snappy Momentum:** Avoid floaty ice physics. Accelerate with exponential approach `accel = 15.0` (reaching full stride in ~180ms) and decelerate crisply with `decel = 18.0` (planting boots cleanly in ~140ms) so stopping right inside the stairwell shadow alcove feels razor-precise.
- **Micro-Weight Physics (Lean, Dip & Turn Squash):** Apply subtle rotational forward lean proportional to velocity (`walkLean = (vx / maxWalk) * 0.034 rad`, ~2°), sinusoidal vertical heel-strike lift (`Math.sin((stepDist / 34) * Math.PI) * 4.2px`), and a brief 2.6% vertical compression (`turnBounce`) on direction reversal so Herman carries unmistakable physical mass.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Walk / Creep Speed | `232 px/s brisk walk · 92 px/s silent creep` |
| Accel / Stop Damping | `accel = 15.0/s · stop decel = 18.0/s` |
| Stride Lock Distance | `34 world px per walk frame (zero foot-sliding)` |
| Body Lean & Bob | `±0.034 rad velocity lean · 4.2 px sinusoidal stride lift` |

*Implementation Notes:* Trigger surface footstep audio (`wood`, `concrete`, `snow`), heel-strike dust/snow kick puffs, and snow bootprints strictly on exact contact frames (`animStep === 1 || animStep === 4`) so audio and visual footfalls align to the single millisecond.

#### Anti-Patterns (Reject on Sight)
- Advancing walk frames on a fixed `setInterval` or `dt * 8` timer independent of real horizontal movement.
- Sluggish low-acceleration movement that makes tapping left/right feel underwater.

#### Executable Production Prompt
```text
LOCOMOTION PHYSICS SPEC: Lock Herman's walk animation strictly to horizontal pixels traveled (advance frame every 34 world px; zero foot-sliding). Use 232 px/s walk / 92 px/s creep with snappy exponential accel=15.0 and stop decel=18.0, ±2-degree velocity forward lean, 4.2px stride arc lift, and turn-pivot squash. Fire surface footsteps and boot particles strictly on contact frames 1 and 4.
```

---

### Page 22 / 60 — Secondary Motion — Coat Hem, Dust/Snow Kicks, Bootprints & Cold Breath
*PART IV · SECONDARY MOTION & GROUNDING EFFECTS*

**Core Directive:** Secondary physical reactions sell weight far more than extra sprite frames. Every footfall, pause, and cold exhale leaves delicate transient traces in the room and snow — grounding Herman inside the hand-inked world.

#### Visual & Interaction Principles
- **Heel-Strike Surface Kicks:** On wooden floorboards and concrete, each brisk contact frame kicks up 2 subtle dust motes (`rgba(180,175,165,0.26)`) drifting slightly backward with soft gravity. On the Snowbound Curb, each bootfall kicks up 4 crisp white snow-slush flecks (`rgba(245,244,240,0.52)`) and stamps a fading dark bootprint elliptical depression in the slush.
- **Idle Breathing & Cold-Air Exhale Plumes:** When stationary, apply an almost imperceptible 0.7% ribcage breath scale (`Math.sin(ts * 0.0024) * 0.007`). Once downstairs in the cold vestibule or outside on the snow curb, Herman exhales a soft pale vapor plume every 2.2 seconds drifting upward and downwind from his collar.
- **Brisk vs. Silent Creep Visual Telegraph:** Walking briskly emits a subtle 42px white-ink acoustic ripple ring at Herman's heel; engaging `CREEP` silences the ring completely — visually teaching players the stealth difference without a single tutorial paragraph.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Snow Bootprint Pool | `Max 26 active depressions, fade rate -0.045 alpha/s` |
| Foot-Kick Particles | `2 dust motes indoors / 4 snow kicks outdoors, gravity +38 px/s²` |
| Breath Vapor Cadence | `Every 2.2s idle in Zones 3A/3B; expands +9px/s, fades -0.16/s` |
| Creep Sound Ring | `Suppressed completely when isCreeping === true` |

*Implementation Notes:* Cap particle arrays strictly (`< 40` active puffs) and pool/reuse or splice cleanly to guarantee zero garbage-collection stutters on mobile Safari.

#### Anti-Patterns (Reject on Sight)
- Spawning oversized cartoon smoke clouds behind Herman's feet on every step.
- Leaving permanent infinite bootprint arrays that degrade performance over long sessions.

#### Executable Production Prompt
```text
SECONDARY MOTION SPEC: Emit subtle heel-strike particles on contact frames (2 dim dust motes indoors, 4 crisp snow flecks + fading dark slush bootprints outdoors). Add 0.7% idle breathing scale and cold vapor breath plumes every 2.2s in cold zones. Suppress heel acoustic rings automatically whenever Herman creeps.
```

---

### Page 23 / 60 — Real-Time Projected Cast Shadows & Binary Stealth Silhouette Rim
*PART IV · PROJECTED CAST SHADOWS & STEALTH RIM*

**Core Directive:** A 2D sprite without a live directional cast shadow always looks pasted onto the screen. Pre-bake black silhouette masks from Herman's sprite atlas at boot and project them dynamically across the floor physically AWAY from each zone's practical light fixture.

#### Visual & Interaction Principles
- **True Away-From-Lamp Projection Matrix:** Because Herman draws upward from his boots (`y: 0 -> -HERMAN_H`), apply affine floor projection `ctx.transform(1, 0, skew, -0.24, 0, 0)` where `skew = clamp(-dxLight / 220, -1.25, 1.25)`. As Herman walks past the 4th-floor swaying bare bulb or curb streetlamp, his long noir shadow swings smoothly across the floorboards directly away from the bulb!
- **Soft Contact Occlusion Anchor:** Pair the projected silhouette with a tight radial ground-contact shadow (`ellipse 44×10px`, 68% black center) directly beneath Herman's heels so his boots remain visually glued to the floor even when standing directly beneath a light source.
- **Binary Shadow-Alcove Stealth Silhouette:** Pre-bake a stealth mask for every sprite frame: crush Herman's interior to 92% obsidian black with a crisp 10px oxblood glow rim (`rgba(178,44,44,0.9)`) and 22% line-art ghosting. Swapping to this mask inside the stairwell shadow recess creates an unforgettable graphic-novel stealth visual.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Shadow Skew Formula | `skew = clamp(-(herman.x - light.x) / 220, -1.25, 1.25)` |
| Floor Flatten Factor | `-0.24 vertical projection scale anchored at getFloorY(x) - 2` |
| Zone Shadow Opacity | `Room 0.32 · Landing 0.44 · Vestibule 0.38 · Curb 0.46 (0.14 concealed)` |
| Stealth Rim Color | `rgba(178, 44, 44, 0.90) · 10px pre-baked contour glow` |

*Implementation Notes:* Pre-computing `shadowMasks[name]` and `stealthMasks[name]` once during sprite load turns real-time directional shadows into a single cheap `ctx.drawImage()` call per frame.

#### Anti-Patterns (Reject on Sight)
- Inverting the skew sign (+dxLight instead of -dxLight) — causes shadows to fall impossibly TOWARD the lamp.
- Applying live ctx.shadowBlur every frame on Herman's sprite — severely degrades mobile Safari FPS.

#### Executable Production Prompt
```text
DIRECTIONAL SHADOW & STEALTH SPEC: Boot-bake solid black silhouette masks and oxblood-rimmed stealth masks for every frame of Herman's atlas. Project directional floor shadows using ctx.transform(1, 0, clamp(-(herman.x - light.x)/220, -1.25, 1.25), -0.24, 0, 0) away from each zone's live practical lamp, paired with a grounded 44x10 contact shadow.
```

---

### Page 24 / 60 — Secondary Cast Visual Presence Without Sprite Bloat (Kowal, Nadia, Dog, Sedan)
*PART IV · SECONDARY CAST PRESENCE WITHOUT BLOAT*

**Core Directive:** Great noir cinema makes unseen characters loom larger than full-body sprites. Represent every supporting presence in Level 1 through sharp, iconic visual synecdoche — saving dozens of animation sheets while sharpening psychological dread.

#### Visual & Interaction Principles
- **Mr. Kowal — Door 4A Boots & Peephole Plate:** Never show Kowal standing awkwardly in Room 4A. Represent him in-world strictly through shifting heavy boot shadows silhouetted across the warm 5px light crack under Door 4A, and in dialogue via a high-contrast dark-wood peephole portrait plate.
- **Nadia Kowalski — Belt Radio Transceiver & Waveform:** Nadia enters Level 1 as a voice through freezing sleet. Her dialogue portrait renders a crisp hand-inked harbor radio speaker grille with a blinking oxblood `CH. 6` LED and live-styled crimson audio waveform.
- **The Stray Dog & Unmarked Port Sedan:** The curb stray dog sits baked cleanly into the ink curb stage, brought alive solely by slow pale winter breath puffs rising from its snout (2712, 512) and a dry cough sound ring. The Port Authority sedan never needs a clunky 2D car sprite — its menacing volumetric headlights sweeping across the vestibule glass + tire splash audio feel infinitely scarier.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Extra NPC Sprite Sheets | `0 sheets (100% atmospheric & portrait synecdoche)` |
| Kowal Boot Oscillation | `shift = sin(ts * 0.0045) * 10px across Door 4A threshold` |
| Stray Dog Snout Origin | `World (2712, 512) · breath every 2.8–3.9s` |
| Sedan Visual Presence | `Volumetric mist beam sweeping x=2980 -> 2440 over 3.1s` |

*Implementation Notes:* Every unseen character still receives a bespoke 188×236 procedural monochrome ink portrait plate inside the Graphic-Novel Dialogue Stage so every conversation feels visually grounded.

#### Anti-Patterns (Reject on Sight)
- Dropping stiff static NPC mannequins onto the curb just to have someone to stand next to.
- Drawing a cartoonish 2D car rolling past the glass when pure volumetric headlights evoke real 35mm cinema dread.

#### Executable Production Prompt
```text
SECONDARY CAST VISUAL SPEC: Convey supporting characters through restrained 35mm noir synecdoche rather than extra NPC sprite sheets — Mr. Kowal via shifting threshold boot shadows & Door 4A peephole portrait, Nadia via cracked harbor transceiver portrait & oxblood CH.6 LED, the stray dog via rhythmic muzzle vapor at (2712, 512), and the unmarked sedan solely via sweeping volumetric headlights.
```

---

## PART V — AAA iOS UI Architecture, Chrome Economy & Diegetic HUD

### Page 25 / 60 — The Zero-Plastic UI Principle — Archival Ink & Brass Chrome Language
*PART V · THE ZERO-PLASTIC UI PRINCIPLE*

**Core Directive:** Nothing shatters an AAA noir mood faster than rounded glossy web buttons, drop-shadow Tailwind cards, or generic mobile HUD overlays. Every pixel of UI in BALLAST must look printed in carbon ink, cut with razor-sharp 0px corners, and bordered by 1.5px archival brass-ivory or oxblood rules.

#### Visual & Interaction Principles
- **Sharp 0px Archival Geometry:** Ban `border-radius` pills on all panels, buttons, dialogue stages, and modals (reserve circles strictly for real physical gauges like the wristwatch dial, revolver chambers, and pager LED). Crisp 90-degree corners echo comic-book panel borders and 1930s harbor registry ledgers.
- **Tactile Material Palette for Chrome:** UI surfaces use deep archival matte obsidian (`rgba(8, 8, 8, 0.94)`), warm unbleached newsprint ivory borders (`#DDD9D0`), muted ledger-ink secondary borders (`#3D3B36`), and decisive oxblood accent rules (`3px–4px solid #A42B2B`) strictly to mark active focus or narrative urgency.
- **Context-Aware Auto-Retreat:** Controls and subtitles obey strict mutual exclusion via viewport state classes (`.in-prologue`, `.in-dialogue`, `.in-modal`). The instant a dialogue or close-up panel opens, exploration controls and subtitles dissolve smoothly to 0% opacity — zero competing boxes ever.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Corner Radius Policy | `0px strictly across all HUD chrome, modals & dialogue frames` |
| HUD Matte Surface | `rgba(8, 8, 8, 0.93) with 1.5px #3B3934 / #E4E0D7 ink rules` |
| Accent Focus Rule | `3px–4px left or top oxblood bar (#A42B2B)` |
| State Exclusion Classes | `.in-prologue, .in-dialogue, .in-modal on #viewport` |

*Implementation Notes:* Hover and active touch states shift border contrast to pure paper white (#FFFFFF) with subtle oxblood wash (#7E1E1E) and 0.96 micro-scale press feedback.

#### Anti-Patterns (Reject on Sight)
- Using rounded bubbly iOS system blue buttons or frosted glassmorphism blur over hand-inked art.
- Leaving exploration captions or walk pads visible underneath an open dialogue panel.

#### Executable Production Prompt
```text
ZERO-PLASTIC UI SPEC: Build all UI chrome with strict 0px architectural corners, matte obsidian ink fills (rgba(8,8,8,0.94)), hairline ivory/ash borders, and 3–4px oxblood focus bars. Enforce strict mutual exclusion via .in-prologue / .in-dialogue / .in-modal viewport classes so exploration controls, narration strips, dialogues, and modals never overlap.
```

---

### Page 26 / 60 — iOS Safe-Zone, Dynamic Island & One-Thumb Reachability Blueprint
*PART V · iOS SAFE-ZONE & ONE-THUMB REACHABILITY*

**Core Directive:** Design Level 1 natively for an iPhone held horizontally in two thumbs (844×390 / 852×393) while remaining effortlessly playable vertically in one-handed portrait (390×844) and edge-to-edge on desktop monitors.

#### Visual & Interaction Principles
- **Dynamic Island & Home Indicator Immunity:** Set `viewport-fit=cover` and pad the root shell using `max(8px, env(safe-area-inset-*))`. Never place buttons, leads, or dialogue close icons inside the left/right notch sweep or bottom home-bar swipe zone.
- **Lower-Corner Thumb Arc Ergonomics:** Place the tactile movement cluster (`‹`, `›`, `CREEP`) in the bottom-left thumb arc and the dynamic Context Action trigger (`EXAMINE · [OBJECT]`) in the bottom-right thumb arc — both hitting Apple HIG's ergonomic reach zone without blocking Herman's waist-to-head sightline.
- **Side-by-Side Short-Viewport Modals:** Whenever `max-height: 480px` (iPhone landscape), all close-up modals automatically pivot from vertical card layout to a horizontal 56%/44% split (`ink-art` left, `ink-side` text + close button right) with proportional `380×390` virtual-canvas scaling so touch gestures never clip or scroll off-screen.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Safe-Area Padding | `max(8px, env(safe-area-inset-top/right/bottom/left))` |
| iPhone Landscape Breakpoint | `@media (max-height: 480px) -> 56/44 side-by-side modal split` |
| iPhone Portrait Breakpoint | `@media (max-width: 520px) -> compact 26px rail + whisper bar` |
| Touch Action Lock | `touch-action: none on canvas & hold pads (blocks Safari scroll bounce)` |

*Implementation Notes:* Ship a standalone landscape `manifest.webmanifest` + monochrome oxblood `180×180` Apple touch icon (`ballast_icon.png`) so adding BALLAST to the iOS Home Screen launches true full-screen without Safari URL chrome.

#### Anti-Patterns (Reject on Sight)
- Using fixed `100vh` instead of `100dvh` on iOS Safari — causes the bottom bar to vanish under Safari's collapsing toolbar.
- Blocking portrait phones with an aggressive fullscreen 'ROTATE YOUR PHONE!' lock modal.

#### Executable Production Prompt
```text
iOS SAFE-ZONE & ERGONOMICS SPEC: Use 100dvh + viewport-fit=cover + env(safe-area-inset-*) padding. Anchor Walk/Creep pads in the bottom-left thumb arc and dynamic Context Action in the bottom-right arc with touch-action: none. Automatically pivot modals to 56%/44% side-by-side layout under @media (max-height: 480px) with proportional 380x390 virtual canvas scaling.
```

---

### Page 27 / 60 — Top Cinema Strip, Timecode & Live Story Lead Indicator
*PART V · TOP CINEMA STRIP & LIVE STORY LEAD*

**Core Directive:** Keep navigation and story direction effortless with a razor-slim 28px matte film header outside the 16:9 canvas: title & live narrative clock on the left, dynamic oxblood Story Lead pill in the center, and single-row Ledger/Audio/Restart actions on the right.

#### Visual & Interaction Principles
- **Live Story Lead Compass:** Players must always feel narrative momentum without immersion-breaking quest arrows. A subtle centered `#lead-pill` (`LEAD · ANSWER KNOCK AT DOOR 4A` → `LEAD · LIFT THE HALLWAY WALL PHONE` → `LEAD · HIDE IN STAIRWELL SHADOW` → `LEAD · WALK PAST TOWARD BERTH 14`) updates dynamically at every milestone and moves neatly to the bottom strip on narrow portrait screens.
- **Pulsing Red-Ink 'Ready to Link' Indicator:** The instant Herman holds both forged `22:10` documents (`scraped_stub` + `mailbox_envelope`), a subtle 5px oxblood beacon pulses gently inside `Ledger (N)` — wordlessly signaling that a major deduction can now be cross-referenced.
- **Single-Line No-Wrap Discipline:** Apply `white-space: nowrap` across all header buttons and scale padding cleanly under `@media (max-width: 520px)` so header chrome NEVER wraps into ragged two-line buttons on 390px screens.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Header Height Budget | `28–34 px outside canvas (0 px vertical art loss)` |
| Narrative Clock Stamps | `10:45 PM (Room) -> 10:49 PM (Vestibule) -> 10:51 PM (Nadia) -> 10:54 PM (Berth 14)` |
| Ready-to-Link Pulse | `5px #D94040 dot, 1.6s ease-in-out opacity 0.35 <-> 1.0` |
| Button Wrap Guard | `white-space: nowrap on all .mini-btn elements` |

*Implementation Notes:* Reserve the live `#zone-pill` badge for wide viewports (`> 860px`) and gracefully collapse it first on phones so the Story Lead and Ledger button retain top priority.

#### Anti-Patterns (Reject on Sight)
- Floating chunky semi-transparent HUD bars on top of the room's ceiling art when clean 35mm matte letterbox margin exists above the frame.
- Showing '0/12 COLLECTIBLES' arcade counters instead of diegetic Ledger & Story Lead cues.

#### Executable Production Prompt
```text
TOP CINEMA HEADER SPEC: Place a slim 30px matte header above the 16:9 canvas containing: left title & live narrative clock (10:45 PM -> 10:54 PM), center dynamic oxblood-bordered LEAD indicator, and right single-line nowrap buttons (Ledger with pulsing ready-to-link dot, Audio toggle, Restart). Collapse secondary zone pills cleanly on narrow mobile viewports.
```

---

### Page 28 / 60 — Diegetic World Affordances & Contextual Action Trigger Grammar
*PART V · DIEGETIC AFFORDANCES & CONTEXT ACTION*

**Core Directive:** Eliminate 'pixel hunting' completely without turning the room into a glowing Christmas tree. Combine restrained crimson ink diamond pips in-world with a crisp, unmistakable bottom-right Context Action trigger that illuminates the instant Herman enters reach.

#### Visual & Interaction Principles
- **Three-Stage Proximity Escalation:** Far (> 112px): a quiet 5.5px dark ink diamond bordered in muted oxblood rests subtly on interactive props. Near (< 112px): the diamond blooms to 8px oxblood with white hairline edge, a crisp uppercase ink tag (`DESK & DRAWER`) floats unobstructed IN FRONT of Herman's silhouette, AND the bottom-right `#act-btn` slides up smoothly (`EXAMINE · DESK & DRAWER [E]`).
- **Action-Verb Precision:** Tailor the Context Action verb to the physical gesture: `ANSWER · DOOR 4A`, `LIFT · WALL PHONE`, `DESCEND · 4F → G`, `TEAR · BOX 4A MAIL`, `HIDE · SHADOW ALCOVE`, `PUSH · STREET DOOR`, `WALK · BERTH 14` — making every interaction feel tactile and narrative.
- **Direct Tap Auto-Approach:** Tapping any world object directly from across the room still works seamlessly: Herman emits a crimson floor ripple, walks smoothly into interaction range, and executes the beat automatically upon arrival.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Proximity Trigger Radius | `112 world px (auto-activates #act-btn and object tag)` |
| Direct Tap Hit Radius | `62 world px forgiving touch hit-circle around prop center` |
| Label Z-Order Rule | `Always rendered AFTER Herman sprite & shadows (zero occlusion)` |
| Action Button Entrance | `180ms translateY(6px -> 0) + opacity 0 -> 1` |

*Implementation Notes:* Hide world diamonds and labels immediately during dialogue, modals, stairwell cuts, and the Berth 14 cinema exit walk so dramatic moments stay 100% pure cinema.

#### Anti-Patterns (Reject on Sight)
- Drawing interactive labels BEHIND Herman's sprite so his head covers the word 'RADIATOR'.
- Requiring exact 10px pixel clicks on a mobile touchscreen without a generous 62px hit circle and dedicated Context Action button.

#### Executable Production Prompt
```text
DIEGETIC AFFORDANCE SPEC: Mark interactive objects with subtle 5.5px dark/oxblood ink diamonds at distance. Within 112px, render crisp uppercase tags in front of Herman and illuminate a bottom-right oxblood Context Action button with bespoke physical verbs (ANSWER, LIFT, TEAR, HIDE, EXAMINE) plus 62px forgiving direct-tap auto-walk.
```

---

### Page 29 / 60 — Tactile Close-Up Modals as Full Graphic-Novel Panels (iPhone Landscape)
*PART V · TACTILE CLOSE-UP GRAPHIC-NOVEL PANELS*

**Core Directive:** Every major inspection in Level 1 transforms the viewport into an intimate tactile comic-book close-up panel — letting the player's finger physically wipe steam, lift a Bakelite handset, tear dried sealing wax, tap a forged ledger stub, or spin a cold four-round revolver cylinder.

#### Visual & Interaction Principles
- **Five Signature Physical Micro-Panels in Level 1:** (1) Sink Mirror: `destination-out` radial steam wiping revealing Herman's shadowed eyes and blinking belt pager LED. (2) Bedside Desk (`Registry Slip` / `Top Drawer` tabs): tap the razor-scraped `10:15 -> 22:10` contradiction, or switch to the drawer to tick the cracked `10:45` wristwatch and spin the 4-round `.38` cylinder on a folded cotton handkerchief. (3) 4th-Floor Wall Phone: drag the receiver upward off the brass hook to expose three oxblood wax tally marks `|||` scratched in plaster. (4) Box 4A Envelope: drag rightward across the cracked oxblood wax seal to tear jagged paper fibers and slide out Nadia's `22:10` Crane 04 slip.
- **Proportional Virtual-Canvas Scaling:** Render all procedural tactile close-ups inside a centered `380×390` virtual coordinate space (`sc = Math.min(cw/380, ch/390)`) over full-bleed textured ink backgrounds so artwork NEVER clips or squashes whether on a 4:4.2 desktop card or a short 312px-tall iPhone landscape split card.
- **Clean State Reset Between Modals:** Centralize all mode hiding inside `hideAllModalModes()` (`display: none` on every canvas, tab strip, paper view, and wipe badge) so zero UI fragments ever ghost across panels.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Virtual Canvas Space | `380 × 390 centered proportional scale over full-bleed backdrop` |
| Mirror Wipe Threshold | `22 radial destination-out strokes -> pager alert clue` |
| Phone Lift / Envelope Tear | `95 px vertical handset drag · 125 px horizontal jagged tear` |
| Modal Backdrop Dim | `rgba(4, 4, 4, 0.84) with 2.5px #EAE6DD comic-panel frame` |

*Implementation Notes:* Pair every tactile threshold with immediate synthesized audio + haptic micro-recoil (paper-fiber rip noise, dead-wire 60Hz hum, watch escapement tick, blued-steel cylinder ratchet click).

#### Anti-Patterns (Reject on Sight)
- Replacing physical touch gestures with boring text popups saying 'You look in the mirror and wipe the steam.'
- Letting modal text or sliding envelopes clip behind the bottom edge on 390px-tall iPhone landscape screens.

#### Executable Production Prompt
```text
TACTILE CLOSE-UP PANEL SPEC: Implement Level 1 inspections as framed graphic-novel close-ups with direct touch manipulation — mirror steam wipe, tabbed desk registry contradiction + top drawer watch/.38 cylinder, upward drag rotary handset revealing wax marks |||, and horizontal drag wax-seal paper tear. Render inside a proportional 380x390 virtual canvas with synchronized procedural sound and haptics.
```

---

### Page 30 / 60 — Pocket Ledger & Story Log — Cotton-Rag Paper & Red-Ink Clue Linking
*PART V · POCKET LEDGER & STORY LOG PRINT DESIGN*

**Core Directive:** Herman's Pocket Ledger is a physical investigative instrument, not an inventory grid: styled as unbleached cotton-rag registry paper (`#E8E4DA`) stamped in typewriter monospace with interactive 2-tap red-ink clue linking and a full chronological Story Log tab.

#### Visual & Interaction Principles
- **Obra Dinn / Golden Idol Deduction Clarity:** Inside the `Case Clues` tab, players tap any two logged clues to cross-reference contradictions. Linking `Razor-Scraped Berth 14 Time` (upstairs desk) with `Berth 14 Crane Slip` (downstairs Box 4A) triggers a fountain-pen scratch, low cello swell, and permanent red-ink `CASE DEDUCTION CONFIRMED` stamp — immediately unlocking exclusive story payoffs with Nadia and an altered Berth 14 exit.
- **Chronological Story Log Reader:** The companion `Story Log` tab archives every dialogue exchange, silent choice, and environmental observation in clean Georgia serif with oxblood speaker headers — letting players re-read the noir narrative at leisure like flipping back through a graphic novel.
- **Non-Punishing Feedback:** Linking two unrelated clues never penalizes or scolds; it plays a dry watch-tick and offers a restrained clue nudge (*'Compare arrival times and port paperwork.'*).

#### Technical Specification
| Parameter | Specification |
|---|---|
| Paper Stock & Ink | `#E8E4DA cotton-rag background · #151412 carbon ink · #7A1C1C stamp` |
| Clue Linking Pair | `scraped_stub + mailbox_envelope -> caseDeduced = true` |
| Story Log Buffer | `Up to 48 deduplicated narrative beats, persisted in localStorage` |
| Quick Toggle Key | `Press [N] or tap Ledger (N) from anywhere during exploration` |

*Implementation Notes:* Persist both `clues` and `storyLog` in defensive try/catch `localStorage` (`BALLAST_CH1_SAVE_V1`) so returning iPhone players keep their complete detective paper trail.

#### Anti-Patterns (Reject on Sight)
- Using dark neon database tables or RPG grid slots for a 1930s-inspired harbor clerk's pocket notebook.
- Letting important spoken lines vanish forever once a dialogue panel closes.

#### Executable Production Prompt
```text
POCKET LEDGER & STORY LOG SPEC: Style the Ledger modal as aged cotton-rag paper (#E8E4DA) with carbon-ink rules and two tabs — 'Case Clues' (supporting 2-tap non-punishing red-ink clue linking that confirms the forged 22:10 timestamp deduction) and 'Story Log' (chronological serif transcript of all spoken lines and Room 4A observations).
```

---

## PART VI — Typography, Editorial Hierarchy & Graphic-Novel Readability

### Page 31 / 60 — Zero-CDN 3-Voice Editorial Font Pairing (Literary Serif, Archival Sans, Registry Mono)
*PART VI · ZERO-CDN 3-VOICE EDITORIAL FONT STACK*

**Core Directive:** Typography IS half of the graphic-novel aesthetic. Pair three distinct native editorial voices — Literary Book Serif for spoken dialogue and Herman's voice, Wide-Tracked Archival Sans for timecodes and HUD stamps, and Mechanical Monospace for physical harbor registry paperwork — with zero external font downloads.

#### Visual & Interaction Principles
- **Voice 1 — Literary Serif (Georgia / New York / Baskerville):** Used exclusively for spoken lines, Herman's inner voice, reply choices, and the Cold-Open Prologue. High x-height and crisp bracketed serifs feel printed in a 1960s Criterion booklet and stay effortless to read at 14px–17px on Retina iPhones.
- **Voice 2 — Archival Geometric Sans (-apple-system / Helvetica Neue):** Used strictly uppercase with generous tracking (`1.7px–3.5px`) for cinema timecodes (`10:45 PM`), speaker headers (`NADIA KOWALSKI · BELT RADIO CH. 6`), Story Leads, and 35mm splice warnings.
- **Voice 3 — Registry Typewriter Monospace (Courier New):** Reserved exclusively for physical in-world paperwork inside the Desk Registry Slip, Pocket Ledger clues, and Berth 14 crane stamps — creating immediate tactile separation between lived speech and cold bureaucracy.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Dialogue / Story Font | `Georgia, "Times New Roman", serif (zero FOUT/network delay)` |
| HUD / Stamp Font | `-apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif` |
| Paperwork Font | `"Courier New", Courier, monospace (10.5–11px dark carbon)` |
| External Font Requests | `0 (instant first-paint, 100% offline iOS PWA safe)` |

*Implementation Notes:* Keep optical letter-spacing tight (`0px`) on Georgia body prose so words flow smoothly, while opening letter-spacing (`1.8px–3.5px`) strictly on all-caps Sans labels.

#### Anti-Patterns (Reject on Sight)
- Using kitschy 'detective comic' display fonts or distressed grunge typefaces that wreck legibility on 6-inch phone screens.
- Loading Google Fonts over HTTPS when the game must pass zero-external-URL offline PWA audits.

#### Executable Production Prompt
```text
EDITORIAL FONT STACK SPEC: Use zero external web fonts. Assign Georgia serif exclusively to dialogue, narration, and player choices; uppercase wide-tracked (-apple-system / Helvetica Neue, 1.8–3.2px tracking) to HUD chrome, speaker plates, and Story Leads; and Courier New monospace strictly to physical registry paperwork and Pocket Ledger clue stamps.
```

---

### Page 32 / 60 — Responsive Type Scale, Optical Measure & WCAG AAA Contrast Spec
*PART VI · RESPONSIVE TYPE SCALE & WCAG AAA CONTRAST*

**Core Directive:** Every word of story must be readable in a glance on a moving train in bright daylight or a dark bedroom at midnight. Enforce WCAG AAA contrast (`>= 12:1`), comfortable 45–68 character line lengths, and dedicated responsive breakpoints across desktop, iPhone landscape, and iPhone portrait.

#### Visual & Interaction Principles
- **No Squinting — Generous Reading Sizes:** Dialogue prose renders at `16.5px / 1.58` on desktop (`14px / 1.44` iPhone landscape, `12.5px / 1.42` narrow portrait). Reply choices render at `14px` desktop (`12.2px` landscape) with crisp uppercase choice tags (`[1] INTERRUPT`, `[2] PRESS HER`, `[3] HOLD SILENCE`). Bottom cinema subtitles render at `15px / 1.52`.
- **Warm Ivory on Deep Matte Obsidian (Zero Halation Burn):** Pure `#FFFFFF` on `#000000` causes astigmatic eye-halation during dark-room reading. Set primary story text to warm archival ivory `#FAF7F0` on `#080808` (contrast ratio `18.3:1` — well above WCAG AAA `7:1` while staying soft on the eyes).
- **Optimal 55-Character Measure:** Constrain the dialogue text column inside `min(94%, 800px)` minus the 94px left portrait plate so prose wraps cleanly at 52–68 characters per line — never sprawling edge-to-edge across ultrawide monitors.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Primary Prose Contrast | `#FAF7F0 on #080808 (18.3:1 WCAG AAA)` |
| Speaker Header Contrast | `#D44A4A on #080808 (5.1:1 crisp oxblood accent)` |
| Dialogue Size Ladder | `16.5px desktop -> 14px iPhone landscape -> 12.5px portrait` |
| Line Measure Target | `52–68 characters per line (leading 1.52–1.58)` |

*Implementation Notes:* Use explicit dark backing (`rgba(8, 8, 8, 0.96)`) behind all dialogue and subtitle boxes so bright white snow on the Snowbound Curb NEVER bleeds through behind light text.

#### Anti-Patterns (Reject on Sight)
- Printing light gray `#777` text over transparent backgrounds on top of bright snow art.
- Cramming 11px body dialogue into tiny modal boxes that force players to squint on phones.

#### Executable Production Prompt
```text
TYPOGRAPHY & CONTRAST SPEC: Render dialogue prose in #FAF7F0 warm ivory on rgba(8,8,8,0.96) matte obsidian (18.3:1 contrast) at 16.5px/1.58 desktop, 14px/1.44 iPhone landscape, and 12.5px/1.42 portrait. Constrain line length to 52–68 characters and never let bright snow or window art lower text contrast.
```

---

### Page 33 / 60 — Graphic-Novel Dialogue Stage & Monochrome Speaker Portrait Framing
*PART VI · GRAPHIC-NOVEL DIALOGUE STAGE & PORTRAITS*

**Core Directive:** Dialogue is the beating heart of BALLAST — elevate it from a floating web popup into a dramatic lower-third graphic-novel panel anchored by a monochrome speaker portrait plate, clean choice grid, and simultaneous 35mm cinema letterbox push-in.

#### Visual & Interaction Principles
- **Asymmetric Portrait-Left Framing:** Anchor a crisp `94×118px` monochrome ink portrait canvas on the left (`68×86px` iPhone landscape; auto-collapsed under `< 480px` narrow portrait to maximize prose width) with a 4px oxblood corner tab and subtle radial lens vignette. Herman displays his shadowed mirror gaze; Kowal displays Door 4A's brass peephole and light crack; Wall Phone displays the Bakelite receiver and `|||` wax marks; Nadia displays the cracked harbor radio grille.
- **Zero Competing UI Layers:** Opening `#dialogue-box` toggles `.in-dialogue` on `#viewport`, smoothly fading out bottom subtitles, walk pads, and world labels while pushing the 35mm camera gently in (`1.0x -> 1.055x`) with soft 16px cinema letterbox bars.
- **Multi-Turn Graphic-Novel Rhythm:** Every major character encounter runs 2–3 dramatic beats (`SCENE 1 / 3 -> SCENE 2 / 3 -> SCENE 3 / 3`) so conversations breathe, escalate, react dynamically to your tone or clues, and reveal genuine investigative leads.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Dialogue Panel Width | `min(94%, 800px) anchored bottom: 16px (8px landscape)` |
| Portrait Plate Canvas | `188×236 Retina backing (94×118 CSS desktop, 68×86 landscape)` |
| Choice Grid Layout | `auto-fit minmax(220px, 1fr) desktop · 2-col landscape · 1-col portrait` |
| Cinema Framing Hook | `Simultaneous 1.055× focal zoom + 16px black letterbox bars` |

*Implementation Notes:* Color-code choice intent subtly via border grammar: standard measured replies use `#4D4A43` ash ink, sharp interruptions/deductions use `#A42E2E` oxblood, and silence choices use dashed `#6B675E` borders.

#### Anti-Patterns (Reject on Sight)
- Leaving the top-left exploration tutorial caption visible while a dialogue box opens below it.
- Writing 1-line throwaway NPC barks instead of reactive multi-beat dramatic scenes.

#### Executable Production Prompt
```text
GRAPHIC-NOVEL DIALOGUE STAGE SPEC: Build a lower-third cinema dialogue panel (min(94%, 800px)) featuring a left-anchored 94x118 Retina monochrome portrait canvas, uppercase oxblood speaker & beat-counter header, generous serif prose, and a clean bordered choice grid distinguishing measured, interrupt/deduction (oxblood), and silence (dashed) replies. Auto-hide all exploration HUD while open.
```

---

### Page 34 / 60 — Typewriter Ink-Cadence Reveal & Zero-Rush Reading Ergonomics
*PART VI · TYPEWRITER INK-CADENCE & ZERO-RUSH READING*

**Core Directive:** Players must NEVER have a sentence ripped off the screen before they finish reading. Replace stressful auto-expiring timers with a crisp typewriter ink-cadence reveal that waits patiently for player choice — with instant 1-tap or Spacebar reveal for fast readers.

#### Visual & Interaction Principles
- **52 Chars/Sec Rhythmic Ink Reveal:** Reveal dialogue characters smoothly at ~52 chars/sec (~2.2 seconds for a sharp 20-word noir line) so prose arrives with measured spoken weight rather than dumping a cold wall of text instantaneously.
- **Instant Skip Without Accidental Pick:** Tapping the dialogue line, clicking any choice button while typing, or pressing `Space`/`Enter` completes the full sentence immediately (`finishDialogueTyping()`) WITHOUT accidentally firing a choice on the first tap — preventing accidental misclicks on mobile touchscreens.
- **Zero Auto-Dismiss Stress:** Keep choice buttons softly dimmed (`opacity: 0.45`) only during the 1.5s–2s typing reveal, then snap to crisp 100% contrast and wait indefinitely until the player decides. Reading noir should feel meditative and tense by craft, never frantic by countdown.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Typewriter Velocity | `52 characters / second (auto-instant in headless audit mode)` |
| Accidental-Click Guard | `First click/key during typing finishes text; second selects` |
| Auto-Close Timer | `NONE (100% player-paced reading)` |
| Keyboard Quick Picks | `Keys [1]–[4] select choices; [Space]/[Enter] skips reveal` |

*Implementation Notes:* Every line displayed in dialogue or bottom subtitles is automatically archived via `recordStory(speaker, text)` into the Ledger's `Story Log` tab so players can revisit any clue-heavy line later.

#### Anti-Patterns (Reject on Sight)
- Using a 7-second countdown bar that auto-closes dialogue while a phone user is still reading the second sentence.
- Playing loud mechanical typewriter clacks on every single character — grows irritating within 10 seconds.

#### Executable Production Prompt
```text
PLAYER-PACED TYPEWRITER SPEC: Reveal dialogue prose at 52 chars/sec with zero auto-expiring countdowns. Protect players from accidental mis-taps by having the first tap/Space during typing finish the sentence cleanly before choice selection activates. Archive every spoken beat and player choice automatically into the Ledger Story Log.
```

---

### Page 35 / 60 — Silence as Visual & Typographic Grammar ([HOLD SILENCE] Choreography)
*PART VI · SILENCE AS VISUAL & TYPOGRAPHIC GRAMMAR*

**Core Directive:** In pure European and Japanese noir, saying nothing is the sharpest weapon in the room. Make `[HOLD SILENCE]` an iconic, visually distinct typographic and audio-visual ritual rather than an accidental timeout.

#### Visual & Interaction Principles
- **Dashed-Border Silence Card Grammar:** Whenever silence can rattle an interlocutor (Mr. Kowal through Door 4A, listening to Crane 04's winch bell on the Dead Wire, letting winter wind cross Nadia's mic), render an explicit dashed-border option (`border-style: dashed; border-color: #6B675E`) labeled `[HOLD SILENCE]` — signaling restraint visually.
- **Sensory Reward for Restraint:** Choosing silence triggers a low solo cello sustain (`C2 65.41Hz`), slightly deepens the 35mm letterbox vignette, and unlocks exclusive character slips (Kowal admitting Katja's brass tag/red wax in Box 4A; catching Crane 04's winch clang on the hallway phone; earning Nadia's quiet trust).
- **Dossier Psychological Reflection:** Track Herman's conversational posture (`INTERRUPTED`, `QUIET REPLY`, `KEPT SILENCE`, `22:10 DEDUCTION`) and print it cleanly in the Chapter 01 End Dossier — rewarding distinct psychological playstyles without cheesy morality meters.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Silence Card Style | `1.5px dashed #6B675E -> hover solid #EAE6DD on #262522` |
| Acoustic Signature | `Solo bowed cello sustain (65.41 Hz / 73.42 Hz, 4.4s decay)` |
| Story Log Notation | `HERMAN: (Holds silence.)` |
| Exclusive Clues Unlocked | `Canal House Envelope Reveal · Crane 04 Winch Bell Audio` |

*Implementation Notes:* Never label silence as 'Passive' or 'Weak' — frame it in sharp concrete phrasing (*'Say nothing. Let the quiet press on them.'* or *'Hold the earpiece tight and listen to the background noise.'*).

#### Anti-Patterns (Reject on Sight)
- Using Paragon/Renegade blue-and-red morality bars.
- Making silence a dead-end empty response instead of an active psychological pressure tactic.

#### Executable Production Prompt
```text
SILENCE GRAMMAR SPEC: Present silence as an intentional, dashed-border choice card ([HOLD SILENCE]) across major Level 1 conversations. Pair silence picks with a low solo bowed cello sustain and reward restraint with exclusive psychological reveals and environmental clues.
```

---

### Page 36 / 60 — Diegetic Onomatopoeia & Visual Sound-Ring Typography for Muted Play
*PART VI · DIEGETIC ONOMATOPOEIA & VISUAL SOUND RINGS*

**Core Directive:** Over 60% of iOS mobile sessions happen on silent/muted phones. Borrow Mark of the Ninja's and Sin City's graphic sound language: every crucial sound ripples visibly across the ink canvas as concentric expanding rings paired with crisp italic serif comic cues.

#### Visual & Interaction Principles
- **Dual-Color Acoustic Classification:** Neutral environmental sounds emit crisp paper-white double ink rings (`rgba(236,232,224,0.72)`): brisk footsteps (r=42px, no text), radiator `'clank'` (r=95px), iron bed `'creak'` (r=76px), distant harbor `'foghorn'` off Berth 14 cranes (r=175px). Narrative alerts & threats emit bold 2.1px oxblood crimson rings (`rgba(196,46,46,0.85)`): Door 4A `'knock'`, hallway wall phone `'ring'`, and vestibule red exit bulb `'buzz'`.
- **Graphic-Novel Italic Cue Tags:** Anchor the lowercase italic Georgia word (`knock`, `ring`, `buzz`, `foghorn`, `creak`) neatly on the upper-right arc of the expanding ring inside a razor-tight matte obsidian pill (`rgba(8,8,8,0.82)`) so it stays 100% legible over bright plaster or snow.
- **Zero Audio Dependency:** Fire `emitSoundRing()` BEFORE checking `if (!soundOn) return;` inside every audio function so muted players still FEEL the two hallway rings, the exit-bulb buzz warning, and the distant harbor foghorn!

#### Technical Specification
| Parameter | Specification |
|---|---|
| Ring Expansion Rate | `maxR × 1.45 px/s · dual concentric ring (1.0× and 0.66×)` |
| Neutral vs Alert Ink | `Paper ivory 1.25px vs Oxblood #C42E2E 2.1px` |
| Typography Tag | `italic 600 11px Georgia on rgba(8,8,8,0.82) backing` |
| Muted Play Parity | `100% of stealth & story audio cues mirrored visually` |

*Implementation Notes:* Keep maximum concurrent sound rings <= 8 and fade alpha smoothly to 0 as radius reaches maxR so the frame never feels cluttered like an arcade bullet-hell.

#### Anti-Patterns (Reject on Sight)
- Oversized yellow comic-book 'BAM!!' / 'KRAAK!!' bursts that break mature European noir tone.
- Gating visual sound rings behind `if (soundOn)` — defeats accessibility for muted iPhone users.

#### Executable Production Prompt
```text
DIEGETIC SOUND-RING SPEC: Emit concentric ink rings with small lowercase italic Georgia tags ('knock', 'ring', 'buzz', 'clank', 'creak', 'foghorn') directly from world sound origins — ivory for ambience, 2.1px oxblood for threats/story alerts — firing unconditionally even when mobile audio is muted.
```

---

## PART VII — Interaction Design, One-Way Clicks, User Interference & Accessibility

### Page 37 / 60 — Multi-Modal Control Unity — Hold Pads, Direct Floor Tether & Keyboard
*PART VII · MULTI-MODAL iOS & DESKTOP CONTROL UNITY*

**Core Directive:** Controls must feel immediately unmistakable on second zero without forcing the user to pick a control mode. Unify tactile on-screen Hold Pads, Direct Floor Tap/Drag-Pace Tether, and Desktop Keyboard into one frictionless locomotion layer.

#### Visual & Interaction Principles
- **Three Effortless Input Paths Working Together:** (1) Hold-to-Walk Pads (`‹`, `›`, `CREEP` bottom-left) + Dynamic Context Action (`EXAMINE [E]` bottom-right) for instant video-game thumb control. (2) Direct Floor Tap & Drag-Pace Tether anywhere on the canvas (tap near = creep quietly; tap/drag far = brisk walk; tap any object = auto-walk & interact, visualized by a hairline dashed floor tether). (3) Desktop Keyboard (`A/D` or `←/→`, `Shift` creep, `E`/`Space` interact, `N` Ledger, `1–4` dialogue).
- **Instant Input Priority Handoff:** Pressing a directional pad or keyboard arrow immediately cancels any active `walkTargetX` auto-walk so Herman never fights the player's thumb. Releasing a pad stops Herman smoothly within 140ms.
- **Pointer-Capture & Edge-Release Safety:** Bind `pointerup`, `pointerleave`, `pointercancel`, and global `window.pointerup` cleanup on hold buttons so sliding a thumb off the screen edge NEVER leaves Herman stuck walking forever.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Hold Pad Minimum Size | `44×38 px desktop/landscape · 28×26 px narrow portrait` |
| Direct Drag Creep Zone | `Drag distance < 105 px from Herman -> silent creep (92 px/s)` |
| Floor Ripple Feedback | `Ivory elliptical ink ripple on floor tap; crimson ripple on object tap` |
| Keyboard Map | `A/D/Arrows move · Shift creep · E/Space act · N Ledger · 1–4 reply` |

*Implementation Notes:* Stop event propagation (`e.stopPropagation()`) on all `#game-controls` buttons so tapping `‹`, `›`, or `EXAMINE` never accidentally triggers a canvas floor tap underneath.

#### Anti-Patterns (Reject on Sight)
- Forcing players to use ONLY tap-to-walk (feels passive like a point-and-click slideshow) OR ONLY tiny arcade buttons.
- Failing to clear held movement flags when a dialogue or modal opens (causes Herman to walk during cutscenes).

#### Executable Production Prompt
```text
MULTI-MODAL CONTROL SPEC: Unify bottom-left translucent ‹ / › hold pads + CREEP toggle, bottom-right dynamic Context Action button, direct canvas tap/drag-pace floor tether with elliptical ink ripples, and full A/D/Shift/E/N/1-4 keyboard support. Cancel auto-walk immediately on manual input and bind pointercancel/window pointerup to prevent stuck movement.
```

---

### Page 38 / 60 — One-Way Clicks, Irreversible Thresholds & Tactile Story Gravity
*PART VII · ONE-WAY CLICKS, THRESHOLDS & STORY GRAVITY*

**Core Directive:** Interactive graphic novels earn dramatic weight through deliberate 'one-way clicks' — irreversible tactile thresholds where committing an action physically alters the world, permanently changes a prop, or locks a narrative branch without ever creating frustrating soft-locks.

#### Visual & Interaction Principles
- **Physical Irreversibility on Key Props:** Once Herman tears open the oxblood wax seal on Box 4A's envelope, the seal stays visibly torn and Nadia's slip remains pulled out on future inspections. Once Herman clears steam off the mirror, the wiped glass stays clear. Once Herman confirms the `22:10` deduction in red ink, the red stamp stays inked permanently in the Ledger.
- **Threshold Commit Points With Clear Telegraphing:** Walking right past Door 4A (x > 815) commits the Mr. Kowal confrontation. Stepping past the propped street door onto the curb commits Nadia's Belt Radio dispatch. Walking past the coughing stray dog beyond x > 2940 commits the Chapter 01 Berth 14 cinema exit walk.
- **No-Soft-Lock Safety Invariant:** One-way narrative clicks NEVER break completion. Whether Herman interrupts Kowal, stays silent, skips optional Room 4A props, or links the `22:10` slips before reaching the curb, Level 1 ALWAYS resolves cleanly into a tailored Berth 14 finale reflecting what he uncovered.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Irreversible World States | `mirrorCleared, landlordDone, phoneStoryDone, envOpened, caseDeduced, nadiaCalled` |
| Commit Visual Feedback | `Micro-recoil pulse + haptic tap + instant autosave to localStorage` |
| Soft-Lock Risk | `0% (bidirectional stairwell + guaranteed Berth 14 path)` |
| Choice Permanence | `Logged in Chapter 01 End Dossier & carried into Chapter 02 save` |

*Implementation Notes:* Trigger `saveProgress()` immediately at every one-way milestone so closing Safari mid-chapter preserves irreversible world changes accurately.

#### Anti-Patterns (Reject on Sight)
- Adding 'Are you sure you want to tear this envelope? [Yes] [No]' confirmation popups that destroy noir immersion.
- Resetting torn envelopes or wiped mirrors back to untouched state every time the player re-opens them.

#### Executable Production Prompt
```text
ONE-WAY CLICK & COMMIT SPEC: Design key Level 1 actions (wiping the mirror, tearing Box 4A's wax seal, linking the 22:10 red-ink deduction, confronting Kowal, stepping onto the snow curb) as permanent, irreversible physical state changes persisted immediately to localStorage — reinforced by haptic recoil and audio cues, with zero immersion-breaking confirmation popups and zero soft-locks.
```

---

### Page 39 / 60 — User Interference Mechanics — Interrupting, Wiping, Lifting, Tearing & Spinning
*PART VII · USER INTERFERENCE & TACTILE AGENCY*

**Core Directive:** Differentiate BALLAST from passive visual novels by letting the user physically INTERFERE with moments in progress — interrupting speakers mid-sentence, physically manipulating props with drag gestures, timing stealth concealment against live headlights, and cross-referencing contradictions.

#### Visual & Interaction Principles
- **Conversational Interference (Interrupt vs. Silence):** Let Herman cut directly across Mr. Kowal's threat or Nadia's banter with oxblood-bordered `[INTERRUPT]` options, press for buried details, confront Nadia with a player-assembled `[22:10 DEDUCTION]`, or exert cold `[HOLD SILENCE]` pressure.
- **Direct-Manipulation Tactile Gestures:** Every Zone 1–3 close-up demands a distinct physical hand gesture rather than repetitive 'Next' clicks: circular/sweeping finger rub (Mirror Steam), precise tap-to-flag contradiction (Desk Registry Slip), dual discrete mechanical taps (Top Drawer Watch & `.38` Cylinder spin), vertical upward lift (Wall Phone Receiver), and horizontal tear drag (Box 4A Wax Seal).
- **Spatial Stealth Interference:** In the Ground Vestibule, the environment actively intrudes on Herman: the red bulb surges and an unmarked sedan sweeps the glass — forcing the player to physically pull Herman left into the stairwell shadow before the headlight cone crosses x=2195.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Distinct Interaction Verbs | `7 verbs: Walk/Creep, Wipe, Flag, Spin/Tick, Lift, Tear, Link Clues, Shadow Hide` |
| Gesture Variety Rule | `No two consecutive close-up props repeat the exact same touch gesture` |
| Sedan Detection Window | `herman.x >= 2195 during sedanTimer 0.55s–2.50s` |
| Deduction Payoff Hook | `Player-linked 22:10 pair unlocks exclusive Nadia option + Berth 14 coal steps` |

*Implementation Notes:* Always display a minimal 4-word diegetic gesture prompt inside tactile panels (`▲ DRAG HANDSET UP`, `DRAG RIGHT TO TEAR SEAL →`) that fades cleanly away the moment the user starts dragging.

#### Anti-Patterns (Reject on Sight)
- Repeating identical 'Click OK to inspect' modal dialogs for every object in the room.
- Hiding interactive drag affordances with zero visual cue on mobile touchscreens.

#### Executable Production Prompt
```text
USER INTERFERENCE SPEC: Ensure every major Level 1 beat features a distinct tactile or narrative interference mechanic — conversational interruption vs silence, finger steam-wipe, document contradiction tap, .38 cylinder spin, upward handset drag, horizontal wax-seal tear, 2-tap clue linking, and real-time shadow concealment during the headlight sweep.
```

---

### Page 40 / 60 — Zero-Friction Failure — The 0.88s 35mm Celluloid Film-Splice Rewind
*PART VII · ZERO-FRICTION 35MM FILM-SPLICE REWIND*

**Core Directive:** Getting caught in the unmarked sedan's headlights must NEVER dump the player onto an immersion-breaking 'YOU DIED / GAME OVER' menu. Instead, splice the 35mm celluloid strip backward in 0.88 seconds — turning failure itself into a haunting Katana-ZERO-style déjà vu motif.

#### Visual & Interaction Principles
- **Authentic 35mm Archival Celluloid VFX (Zero Neon Glitch):** Reject clichés like RGB chromatic-aberration VHS static. For 0.88 seconds, render black cinema film-gate borders with rapidly scrolling white sprocket perforations (56px wide left/right), a 2-frame overexposed negative emulsion flash (`0.52s–0.72s`), 6 jittering vertical cellulose emulsion scratches, a crisp centered oxblood stamp (`◀◀ 35MM SPLICE — REWINDING`), and a mechanical projector shutter snap.
- **Instant Spatial Reset (Zero Tedious Backtracking):** At the 420ms midpoint flash, quietly reset Herman 270px back to the safe vestibule threshold (`x = 1835`), re-arm `sedanPhase = 'warning'` (`timer = 0.2s`), and drop one dry inner-voice nudge: *'Not like that. Pull back into the stairwell shadow until the headlights clear the glass.'*
- **Thematic Reinforcement:** Because Herman already feels this winter night has happened before, the 35mm film-splice rewind fuses game mechanics directly into psychological narrative.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Total Rewind Duration | `880 ms (420ms snap-back midpoint · zero loading screen)` |
| Sprocket Perforation Spec | `56px matte black rails · 26×18px ivory holes scrolling 900px/s` |
| Negative Emulsion Flash | `rgba(240, 238, 232, 0.38) window 0.52s–0.72s` |
| Haptic + Audio Signature | `3.2px micro-recoil + 28ms vibrate + mechanical shutter splice sound` |

*Implementation Notes:* Respect `@media (prefers-reduced-motion: reduce)` by skipping the bright negative flash and scrolling sprocket flicker while retaining a clean 500ms matte cross-fade back to x=1835.

#### Anti-Patterns (Reject on Sight)
- Using rainbow RGB VHS glitch shaders — visually clashes with 1930s–60s 35mm monochrome cinema.
- Sending caught players all the way back to Room 4A or forcing a slow menu reload.

#### Executable Production Prompt
```text
35MM SPLICE REWIND SPEC: When Herman is exposed in the vestibule headlight beam, execute a 0.88s 35mm celluloid rewind (scrolling ivory sprocket rails, brief negative emulsion flash, vertical emulsion scratches, projector click, 28ms haptic tap) that snaps Herman seamlessly back to x=1835 with zero Game Over menu.
```

---

### Page 41 / 60 — iOS Haptic Choreography Matrix (CoreHaptics & Web Vibration Fallback)
*PART VII · iOS HAPTIC CHOREOGRAPHY MATRIX*

**Core Directive:** On an iOS flagship device, haptics are the invisible tactile bridge between ink and fingertips. Map every distinct physical material in Level 1 to a restrained, authentic haptic impulse (CoreHaptics when wrapped natively in WKWebView/Swift, graceful `navigator.vibrate` + visual micro-recoil fallback in mobile Safari).

#### Visual & Interaction Principles
- **Material-Specific Tactile Signatures:** Never spam heavy buzzes on every tap. Assign whisper-light precision pulses: Watch Escapement Tick (`sharpness 0.9, intensity 0.25, 8ms`), Revolver Cylinder Ratchet (`sharpness 0.85, intensity 0.45, 14ms`), Wax-Seal Paper Rip (`continuous textured flutter 12ms per fiber snap`), Door 4A Knuckle Knock (`3× medium thuds 18ms`), Fountain-Pen Clue Deduction (`smooth double-pulse`), and 35mm Film Splice (`heavy mechanical snap 28ms + 3.2px screen recoil`).
- **Visual Micro-Recoil Parity for Non-Haptic Devices:** Because desktop browsers and iOS Safari limit Web Vibration API, mirror key heavy impacts (cylinder click, paper tear peak, film splice, door knock) with an ultra-subtle damped camera micro-recoil (`1.2px–3.2px` decaying via `Math.exp(-dt * 16)`) disabled automatically under `prefers-reduced-motion`.
- **Native Swift WKWebView Haptic Bridge Hook:** Route all haptic calls through one tiny wrapper `triggerPulse(amp, ms, style)` that posts cleanly to `window.webkit?.messageHandlers?.haptic?.postMessage(style)` whenever packaged inside an iOS App Store wrapper — making native CoreHaptics plug-and-play!

#### Technical Specification
| Parameter | Specification |
|---|---|
| Light Mechanical (Watch) | `UIImpactFeedbackGenerator(.light) / 8ms · recoil 0.4px` |
| Crisp Steel (.38 Cylinder) | `UIImpactFeedbackGenerator(.medium) / 14ms · recoil 1.4px` |
| Organic Tear (Box 4A) | `3× transient fiber snaps / 12ms each · recoil 1.2px` |
| Heavy Splice / Knock | `UIImpactFeedbackGenerator(.heavy) / 28ms · recoil 3.2px` |

*Implementation Notes:* Guard all vibration calls in `try { if (navigator.vibrate) ... } catch (_) {}` so strict Safari privacy policies never throw runtime exceptions.

#### Anti-Patterns (Reject on Sight)
- Vibrating the phone on every single footstep — drains battery and numbs tactile impact.
- Violent 12px arcade explosions/screen-shake on subtle noir beats.

#### Executable Production Prompt
```text
HAPTIC CHOREOGRAPHY SPEC: Route all tactile impacts through a unified triggerPulse(amp, ms, style) helper bridging optional native iOS WKWebView CoreHaptics, navigator.vibrate fallback, and subtle damped visual micro-recoil (0.4–3.2px, honoring prefers-reduced-motion) tuned specifically to watch ticks, .38 clicks, wax paper snaps, door knocks, and 35mm splices.
```

---

### Page 42 / 60 — Universal User Access — Portrait Grace, Reduced Motion & 44pt Touch Targets
*PART VII · UNIVERSAL USER ACCESS & PORTRAIT GRACE*

**Core Directive:** Top-charting Apple Design Award games never lock out players for holding their phone vertically, turning off sound, preferring reduced motion, or navigating by keyboard. Bake universal user access directly into Level 1's visual architecture.

#### Visual & Interaction Principles
- **WCAG 1.3.4 Portrait Grace (Zero Orientation Lock):** Never trap vertical phone users behind a blocking 'Turn Phone Sideways' wall. Render the full playable 16:9 game cleanly in portrait with single-row header buttons, compact 26px touch controls, and a sleek, non-blocking, dismissible monochrome whisper bar beneath the canvas (`↻ ROTATE FOR 35MM WIDESCREEN [×]`) that auto-hides in landscape and desktop.
- **Full `prefers-reduced-motion` Compliance:** Detect `window.matchMedia('(prefers-reduced-motion: reduce)')` in both CSS and JS: disable Prologue Ken Burns zoom, suppress camera micro-recoil & 35mm negative flashes, and slow erratic bulb flicker to calm steady illumination — preserving 100% of the noir mood with zero motion sickness.
- **Complete Keyboard, Muted & High-Readability Parity:** Every single feature (Prologue advance, walking, creeping, inspecting, dialogue typing skip, choices 1–4, Ledger toggle, modal close via `Esc`) works 100% via keyboard, touch, or mouse; every critical audio cue is mirrored via diegetic comic sound rings; and all prose exceeds WCAG AAA contrast.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Orientation Policy | `WCAG 1.3.4 compliant — playable in portrait + landscape, dismissible hint` |
| Reduced Motion Gate | `@media (prefers-reduced-motion: reduce) + JS matchMedia guard` |
| Audio Independence | `100% of stealth & story sound cues mirrored via visual sound rings` |
| Touch Target Ergonomics | `Generous 44×38pt landscape controls + 62px forgiving world hit-circles` |

*Implementation Notes:* Include proper `aria-label` attributes on icon-only controls (`‹`, `›`, `×`), `role='status' aria-live='polite'` on non-blocking notifications, and defensive `localStorage` autosave so users can pause/resume across short sessions.

#### Anti-Patterns (Reject on Sight)
- Blocking vertical mobile users with an undismissable rotate overlay.
- Ignoring `prefers-reduced-motion` during rapid headlight flashes or film-splice rewinds.

#### Executable Production Prompt
```text
ACCESSIBILITY & USER ACCESS SPEC: Guarantee WCAG 1.3.4 orientation freedom (playable portrait with dismissible monochrome rotate whisper bar, auto-hidden in landscape), full prefers-reduced-motion support across CSS & Canvas VFX, 100% muted-play parity via diegetic sound rings, WCAG AAA dialogue contrast, and full keyboard/touch/mouse control.
```

---

## PART VIII — Camera Choreography, Graphics Motion & 35mm Cinematography

### Page 43 / 60 — The 35mm Prime Lens Grammar — Horizon Lock & Architectural Framing
*PART VIII · THE 35MM PRIME LENS GRAMMAR*

**Core Directive:** Never move the camera like a jittery arcade platformer. Treat the 16:9 viewport as an actual 35mm European/Japanese cinema prime lens mounted on a heavy studio dolly: locked eye-level horizon, disciplined headroom, calm momentum, and composed negative space.

#### Visual & Interaction Principles
- **Eye-Level Horizon & Classical Rule-of-Thirds:** Lock the camera vertically (`y = 0..720`) so floorboards stay rock-steady and architectural verticals never warp or tilt. Keep Herman resting slightly off-center (`46%` horizontally plus look-ahead) so the space he walks INTO holds the dominant two-thirds of the frame.
- **Architectural Framing Inside the Frame:** Use Room 4A's tall doorframe, the 4th-floor stairwell railing, and the propped vestibule doorway as natural Ozu / Kurosawa sub-frames — letting Herman walk cleanly through dark foreground portals into bright light pools.
- **Restraint Over Gimbal Fireworks:** No Dutch angles, no whip-pans, no springy zoom-bounces on clicks. Every single camera shift earns its keep emotionally: gliding ahead of Herman's curiosity, leaning quietly closer during intimate confrontations, and opening wide on the snowbound harbor.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Virtual Focal Feel | `35mm–40mm spherical prime (flat verticals, deep depth separation)` |
| Horizontal Framing Bias | `Herman anchored at 0.46×VW + directional look-ahead` |
| Vertical Camera Axis | `Locked horizon (zero nausea-inducing vertical bob)` |
| Matte Border Frame | `1.5px #282724 archival cinema frame around 16:9 viewport` |

*Implementation Notes:* Never let `cameraX` expose blank canvas outside `[0, STAGE_A_W - VW]` upstairs or `[WALL_2_X, WORLD_W - VW]` downstairs — even when `camZoom` pushes in to `1.055x`!

#### Anti-Patterns (Reject on Sight)
- Center-locking Herman rigidly at 50% of the screen so the background jerks instantly on every tap.
- Adding vertical jump/bob oscillation to the camera itself.

#### Executable Production Prompt
```text
35MM PRIME LENS CAMERA SPEC: Treat the 16:9 viewport as a studio dolly 35mm prime lens with locked vertical horizon, 0.46x horizontal framing bias, zero jittery arcade zooms, and strict mathematical edge clamping so no black gaps ever leak at zone walls.
```

---

### Page 44 / 60 — Spring-Damped Look-Ahead Camera, Deadzones & Zone Partition Clamps
*PART VIII · SPRING-DAMPED LOOK-AHEAD & ZONE CLAMPS*

**Core Directive:** A responsive look-ahead camera makes a 2D side-scroller immediately feel like an AAA console title: as Herman walks right, the dolly glides smoothly ahead so threats, ringing phones, and Berth 14 cranes enter frame BEFORE he reaches them.

#### Visual & Interaction Principles
- **Velocity-Scaled Directional Look-Ahead:** Compute `lookAhead = herman.facing * (Math.abs(herman.vx) > 25 ? 105 : 42)`. While walking briskly, the camera opens 105px of forward sightline ahead of Herman; when he pauses to inspect a prop, it relaxes gently back to 42px so the room settles calmly around him.
- **Exponential Frame-Rate-Independent Damping:** Follow `targetCam` with smooth exponential damping `cameraX += (targetCam - cameraX) * Math.min(1, dt * 5.2)` — identical buttery feel at 60Hz iPhone, 120Hz ProMotion iPad, or 144Hz desktop monitors.
- **Hard Discontinuity Clamps Across Floors:** Upstairs (`herman.x < WALL_2_X`) clamps strictly inside `[0, STAGE_A_W - VW]`. Downstairs (`herman.x >= WALL_2_X`) clamps strictly inside `[WALL_2_X, WORLD_W - VW]`. This preserves complete illusion of a multi-story building inside one single continuous coordinate engine.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Moving Look-Ahead | `±105 world px in Herman's walking direction` |
| Idle Settle Look-Ahead | `±42 world px in Herman's facing direction` |
| Camera Damping Factor | `dt × 5.2 exponential smooth follow (60Hz/120Hz invariant)` |
| Floor Clamp Ranges | `Upstairs [0..380] · Downstairs [1660..1840]` |

*Implementation Notes:* Snap `cameraX` directly (no lerp sweep) ONLY on hard cinema cuts: stairwell 4F→G arrival, 35mm splice rewind reset, and session resume from `localStorage`.

#### Anti-Patterns (Reject on Sight)
- Using fixed per-frame `cameraX += (target - cameraX) * 0.08` without multiplying by `dt` — runs twice as fast on 120Hz iPhone ProMotion displays!
- Letting the camera pan continuously across the 4F→G wall divider.

#### Executable Production Prompt
```text
LOOK-AHEAD CAMERA SPEC: Drive cameraX with frame-rate-independent exponential damping (dt * 5.2) toward herman.x - 0.46*VW + velocity-scaled lookAhead (±105px moving, ±42px idle), hard-clamped per floor across WALL_2_X so upstairs and downstairs remain visually sealed.
```

---

### Page 45 / 60 — Restrained Focal Push-In (1.0x to 1.055x) & Soft Matte Letterbox Bars
*PART VIII · RESTRAINED FOCAL PUSH-IN & LETTERBOX BARS*

**Core Directive:** Mark emotional intimacy and narrative turns with an almost subconscious 35mm focal push-in (`1.0x -> 1.055x`) paired with soft 16px cinema matte letterbox bars — turning every dialogue confrontation and the Berth 14 finale into a true widescreen movie frame.

#### Visual & Interaction Principles
- **Three-Tier Optical Zoom States:** Exploration (`1.000x`, 0px bars): full open architectural canvas. Quiet Intimate Lingering (`1.032x`, 0px bars): when Herman pauses still within 95px of Door 4A, the Wall Phone, or the Stray Dog, the lens leans subtly 3.2% closer. Dialogue & Berth 14 Exit Walk (`1.055x`, 16px top/bottom matte bars): locks into full theatrical 2.05:1 cinema framing.
- **Edge-Locked Eye-Line Pivot:** Center the zoom transform cleanly near Herman's upper torso/eye-line (`camPivotX = clamp(herman.x - cameraX, 220, VW - 220)`, `camPivotY = clamp(hy - HERMAN_H*0.52, 220, VH - 180)`) and convert touch/click coordinates back through the inverse zoom transform inside `screenToWorld()` so clicking objects stays pixel-exact even while zoomed!
- **Velvet Damping (Never Snappy):** Ease `camZoom` at `dt * 2.2` and `letterboxH` at `dt * 3.0` so the player feels the room tighten emotionally before they even consciously notice the bars.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Zoom Tiers | `1.000x explore · 1.032x intimate linger · 1.055x dialogue/exit` |
| Cinema Letterbox Bars | `0px explore -> 16px top & bottom #050505 during dialogue/finale` |
| Zoom & Bar Easing | `camZoom dt*2.2 · letterboxH dt*3.0 · pivot dt*2.6` |
| Inverse Touch Transform | `sx = camPivotX + (rawX - camPivotX) / camZoom` |

*Implementation Notes:* Always call `ctx.restore()` to exit the zoom matrix BEFORE drawing screen-space tonal grades, cinema letterbox bars, vignette, and 22fps film grain.

#### Anti-Patterns (Reject on Sight)
- Zooming 1.4x into raster ink art — blurs hand-drawn linework and crops out the room context.
- Forgetting inverse zoom coordinate mapping in pointer events — makes object taps miss when slightly zoomed.

#### Executable Production Prompt
```text
FOCAL PUSH-IN & LETTERBOX SPEC: Smoothly damp camZoom (1.0x explore -> 1.032x quiet linger -> 1.055x dialogue & Berth 14 exit) around Herman's clamped eye-line pivot alongside 16px #050505 matte letterbox bars. Apply exact inverse zoom mapping inside screenToWorld() and draw grain/bars strictly in unzoomed screen space.
```

---

### Page 46 / 60 — Motion Curve & Timing Bible (Cubic-Bezier & Exponential Decay Reference)
*PART VIII · MOTION CURVE & TIMING BIBLE*

**Core Directive:** Every UI panel, ink ripple, Ken Burns drift, and character pivot must share one unified physical temperament: crisp, weighted, zero bouncy cartoon overshoots, and decisive exponential settling.

#### Visual & Interaction Principles
- **Ban Elastic & Spring-Bounce Overshoots:** Elastic bounce curves (`cubic-bezier(0.34, 1.56, 0.64, 1)`) belong in casual puzzle games, never in dark noir. Use decisive architectural deceleration (`cubic-bezier(0.22, 1, 0.36, 1)`) so dialogue panels, Context Action buttons, and ink cards arrive crisply and stop dead with paper weight.
- **Calibrated Duration Ladder:** Micro-feedback (button press / hover / Context Action): `140ms–180ms`. Dialogue & Modal Reveal: `250ms–300ms`. Narration Strip Fade: `350ms`. 35mm Prologue Transition: `450ms–800ms`. Ken Burns Slow Focal Push: `12,000ms ease-out` (`scale 1.0 -> 1.075`).
- **Exponential Decay Physics for Canvas Motion:** Drive all real-time canvas animations (`vx`, `visualFacing`, `cameraX`, `camZoom`, `recoilAmp`) using `dt`-scaled exponential decay so motion remains identically weighted across 60Hz and 120Hz displays.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Primary UI Easing | `cubic-bezier(0.22, 1, 0.36, 1) (crisp ease-out, 0 overshoot)` |
| Action Button Entrance | `180 ms translateY(6px -> 0) + opacity` |
| Dialogue Stage Reveal | `250 ms translateY(18px -> 0) + opacity` |
| Ken Burns Prologue Push | `12,000 ms ease-out scale(1.0 -> 1.075) translate(-1%, -1.4%)` |

*Implementation Notes:* Only animate GPU-composited CSS properties (`transform`, `opacity`) — never animate `top`, `left`, `width`, or `height` on overlays so mobile Safari stays locked at 60fps.

#### Anti-Patterns (Reject on Sight)
- Using playful bouncy spring animations on dialogue cards or Ledger drawers.
- Animating `height` or `margin-top` on mobile overlays — triggers costly layout reflows every frame.

#### Executable Production Prompt
```text
MOTION CURVE BIBLE: Restrict all UI transitions to GPU-composited transform/opacity using crisp ease-out deceleration (cubic-bezier(0.22, 1, 0.36, 1)) with zero bouncy overshoots: 160ms button feedback, 250ms dialogue/modal entrance, 12s GPU Ken Burns prologue push, and dt-scaled exponential decay for all canvas physics.
```

---

### Page 47 / 60 — 60fps Mobile Frame-Budget & Layered Micro-Motion Allocation
*PART VIII · 60FPS MOBILE FRAME-BUDGET ALLOCATION*

**Core Directive:** Visual poetry dies immediately if an iPhone drops to 24fps or heats up in two minutes. Partition every 16.6ms frame into a strict, measurable GPU/CPU rendering budget so Level 1 glides at locked 60fps even on older mobile hardware.

#### Visual & Interaction Principles
- **Hard 8.5ms Render Ceiling (50% Thermal Headroom):** Budget every 60fps frame tightly: Base stage blit (`0.9ms`) + Hybrid CLUT atmospheric palette cycle (`0.4ms`) + Practical lamps & directional shadow blit (`1.1ms`) + Herman sprite & particles (`0.8ms`) + Parallax snow & sound rings (`0.9ms`) + Screen-space tonal multiply, vignette & cached 22fps grain (`1.4ms`) = `~5.5ms` typical, leaving massive thermal headroom on iOS.
- **Zero Per-Frame Allocations & Pre-Baked Offscreen Caches:** Pre-allocate snow arrays, grain buffers, shadow masks, and stealth masks once at boot. Never call `document.createElement('canvas')`, `new Image()`, or heavy `ctx.shadowBlur` inside `requestAnimationFrame`.
- **Smart Off-Screen Culling:** Skip drawing Room 4A window snow & radiator steam whenever `cameraX >= WALL_1_X`; skip hallway draft frost outside Zone 2; skip foreground curb snow whenever `cameraX + VW < STREET_X - 40`.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Target Frame Time | `<= 8.5 ms JS+Canvas (60 fps locked on iPhone 12+ Safari)` |
| Max Active Particles | `125 mid snow + 34 fg snow + 28 win snow + 28 draft + <= 40 puffs` |
| Grain Buffer Refresh | `Throttled strictly to 45 ms intervals (~22 fps)` |
| Delta-Time Safety Clamp | `dt = Math.min(0.05, (ts - lastTs) / 1000) (tab-switch safe)` |

*Implementation Notes:* Pause audio scheduling and save state cleanly on `visibilitychange === 'hidden'` and `pagehide` so backgrounded Safari tabs consume zero CPU.

#### Anti-Patterns (Reject on Sight)
- Applying live CSS `backdrop-filter: blur(20px)` across fullscreen overlays over an active 60fps canvas on mobile Safari.
- Drawing all 3 zones' particles even when off-screen.

#### Executable Production Prompt
```text
60FPS FRAME BUDGET SPEC: Maintain <= 8.5ms frame time on mobile Safari via boot-cached offscreen shadow/stealth/grain buffers, 22fps throttled grain updates, strict viewport frustum culling per zone, zero per-frame DOM/canvas allocations, and dt <= 0.05s clamping.
```

---

### Page 48 / 60 — Cold-Open Ken Burns Prologue & Berth 14 Exit-Walk Cinema Pacing
*PART VIII · PROLOGUE & BERTH 14 FINALE CINEMA PACING*

**Core Directive:** Bookend Level 1 like a prestige Criterion release: open with a haunting 3-panel Ken Burns montage that establishes the crime, the lost coat hook, and the two hallway rings — and close with a playable letterboxed walk into the Berth 14 crane blizzard leading into an archival Case Dossier.

#### Visual & Interaction Principles
- **3-Panel Ken Burns Cold-Open Prologue:** Each panel sits framed inside a stark 2px ivory border with radial 35mm emulsion vignette, slowly pushing `1.0 -> 1.075` over 12s with a gentle opacity cross-fade on advance, accompanied by bowed solo cello chords (`D2 -> C2 -> Bb1`) and the first double hallway ring on Panel 3. Returning players see a live oxblood `Resume [Zone]` button right alongside `Begin With Cello & Sound`.
- **Playable Berth 14 Cinema Exit Walk:** Rather than cutting abruptly to a title card when Herman meets the stray dog, let the player walk past x > 2940: cinema letterbox bars descend smoothly, the lens pushes to `1.055x`, a deep `Bb1` cello bow swells, and Herman walks deliberately into the crane shadows while tailored closing prose reflects whether he deduced the forged `22:10` coal-steps bypass.
- **Archival Chapter 01 Dossier End Card:** Fade cleanly to pure obsidian (`#050505`) presenting wide-tracked `BALLAST`, an oxblood divider bar, dynamic closing prose, a crisp 2×2 Dossier grid (`NOTES LOGGED`, `CASE DEDUCTION`, `DOOR 4A (KOWAL)`, `BELT RADIO (NADIA)`), `Play Chapter 01 Again`, and direct access to the novel PDF.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Prologue Frame Ratio | `16:9 · height min(48%, 310px) · Ken Burns 12s ease-out` |
| Exit Walk Duration | `2,100 ms playable letterbox walk -> 1,000ms dossier fade` |
| Dynamic End Prose | `2 bespoke variants (Coal Steps 22:10 Deduction vs Standard Gate)` |
| Session Resume UX | `Auto-detects BALLAST_CH1_SAVE_V1 -> live Resume pill on Prologue` |

*Implementation Notes:* Ensure the Prologue fits 100% cleanly without scrolling on both 1280×800 desktop and 844×390 iPhone landscape (`height: min(48%, 310px); aspect-ratio: 16 / 9;`).

#### Anti-Patterns (Reject on Sight)
- Forcing returning players to replay the entire prologue every time they refresh Safari.
- Cutting abruptly to a scoreboard with 'POINTS: 450 / S-RANK!' — completely shatters MUBI noir tone.

#### Executable Production Prompt
```text
PROLOGUE & FINALE PACING SPEC: Bookend Level 1 with a 3-panel Ken Burns 35mm prologue (12s slow focal drift, radial emulsion vignette, solo cello progression, live Resume button when saved state exists) and a 2.1s letterboxed Berth 14 exit walk into a stark obsidian Chapter 01 Dossier tracking clues, red-ink deduction, and dialogue choices.
```

---

## PART IX — Visual Storytelling Architecture & Environmental Narrative

### Page 49 / 60 — Environmental Storytelling — Every Room 4A Prop as Silent Biography
*PART IX · ENVIRONMENTAL STORYTELLING WITHOUT EXPOSITION*

**Core Directive:** Every object inside Room 4A and the boardinghouse tells Herman's biography without a single paragraph of backstory dump. Visual props speak through physical wear, habits, and quiet contradictions.

#### Visual & Interaction Principles
- **Room 4A's Five Silent Biographical Details:** (1) Iron Bed: wool blanket creased along one narrow outer edge, shoes lined neatly beside the iron frame — he hasn't slept under covers since the Helga inquiry closed. (2) Radiator: rusty cast-iron knocking twice, fogging the glass without warming the room. (3) Sink Mirror: condensation hiding everything except shadowed eyes and a blinking red belt pager. (4) Bedside Desk: an overdue rent notice squared obsessively parallel to the desk edge next to a razor-scraped `10:15 -> 22:10` manifest. (5) Top Drawer: a cracked wristwatch frozen at `10:45` resting beside a cold blued-steel `.38` cylinder holding strictly 4 brass rounds and 2 empty chambers on a folded cotton handkerchief.
- **Concrete Sensory Economy (< 28 Words):** Every environmental caption stays lean, tangible, and concrete — wet wool, boiled cabbage, dry salt, rusted iron, cracked crystal — never abstract psychological lectures.
- **Rewarding Curiosity Without Padding:** Optional environmental beats (Iron Bed, Radiator, Top Drawer) deepen character psychology and atmosphere without cluttering the mandatory mystery chain.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Caption Word Cap | `<= 28 words per environmental beat (sharp concrete nouns)` |
| Mandatory vs Optional | `5 core story beats + 7 deep investigative/atmospheric beats` |
| Prop Consistency Rule | `All time props lock to 10:45 PM at start, advancing chronologically` |
| Clue Quality Bar | `Every logged Ledger clue directly anchors a mystery thread` |

*Implementation Notes:* Keep all environmental prose free of overt philosophical/ideological labels — let Herman's relentless habit of squaring paper edges and walking into sleet express his temperament visually.

#### Anti-Patterns (Reject on Sight)
- Writing long 120-word exposition walls explaining Herman's teenage years or personal philosophy.
- Adding generic filler props ('Just a dusty chair. Nothing here.').

#### Executable Production Prompt
```text
ENVIRONMENTAL STORYTELLING SPEC: Express Herman's interior history strictly through concrete Room 4A physical details (single crease on top of wool bedcovers, obsessively squared red overdue notice, cracked 10:45 watch, 4-of-6 loaded .38 cylinder on cotton handkerchief, razor-scraped 22:10 manifest). Keep every observation under 28 concrete sensory words.
```

---

### Page 50 / 60 — Visual Motif Continuity & Déjà Vu Rhymes (Wax |||, Two Rings, Red LED)
*PART IX · VISUAL MOTIF CONTINUITY & DÉJÀ VU RHYMES*

**Core Directive:** Build an uncanny, hypnotic sense that this winter night has already swelled once before by threading subtle geometric and chromatic rhymes across all four zones of Level 1.

#### Visual & Interaction Principles
- **The Four Recurring Level 1 Visual Rhymes:** (1) The Red Point of Tension: Belt Pager LED in Mirror -> Oxblood Wax Tally Marks `|||` behind Wall Phone -> Oxblood Wax Seal on Box 4A -> Surging Red Exit Bulb over Street Door -> Oxblood CH.6 Radio LED. (2) The Number Two / Three Cadence: Two clean phone rings before dead air; two empty chambers in the `.38`; three wax marks for three winters; three frozen men aboard *MV Orla*. (3) The Frozen Threshold: Frosted Room 4A window -> Draft frost in Landing -> Brick propping open the winter door -> Slush curb beneath Berth 14 cranes. (4) The Coughing Stray Dog: Same thin black silhouette and dry cough from three winters ago.
- **Subtlety Over Heavy-Handed Symbolism:** Never underline these motifs with glowing arrows or narrator explanations ('Just like my fractured psyche...'). Let the player's own eye feel the echo as the red exit bulb mirrors the belt pager.
- **Visual Continuity Across Media:** Ensure the `|||` tally marks, cracked watch crystal, and red wax seal match visually across world art, close-up canvases, and dialogue portrait plates.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Chromatic Motif Thread | `5 sequential oxblood focal anchors from Room 4A to Curb` |
| Temporal Motif | `10:45 cracked watch · 22:10 forged logs · 3 winters (|||)` |
| Spatial Rhyme | `Window glass -> Peephole -> Street door glass -> Crane horizon` |
| Dialogue Portrait Sync | `Phone portrait echoes exact ||| oxblood tally geometry` |

*Implementation Notes:* Reference the exact same `#8A2222 / #D44A4A` pigment values across every recurring motif so subconscious visual cohesion holds across all 4 zones.

#### Anti-Patterns (Reject on Sight)
- Over-explaining visual metaphors inside narration boxes.
- Changing prop details between world stage art and close-up modal renders.

#### Executable Production Prompt
```text
VISUAL MOTIF CONTINUITY SPEC: Thread five subtle oxblood visual rhymes across Level 1 (belt pager LED -> wall-phone wax marks ||| -> Box 4A wax seal -> surging red exit bulb -> Nadia's CH.6 radio LED) alongside recurring glass thresholds and the 10:45 / 22:10 time motif, never over-explained in prose.
```

---

### Page 51 / 60 — Visual Tension Curve Across Level 1's 10-Minute Arc
*PART IX · VISUAL TENSION CURVE ACROSS 10 MINUTES*

**Core Directive:** Choreograph Level 1's brightness, spatial width, camera zoom, palette temperature, and CLUT cycling speed as a single ascending musical score from quiet tungsten stillness to freezing harbor momentum.

#### Visual & Interaction Principles
- **Act I (Minutes 0–3 · Room 4A): Warm Claustrophobia:** Warm ivory multiply wash, tight room walls, slow CLUT Band B steam (6Hz), calm felt piano single notes. Tension rises gently when Mr. Kowal's boot shadows appear under Door 4A and the camera leans in `1.055x` for the 3-turn confrontation.
- **Act II (Minutes 3–6 · Landing & Vestibule): Vertical Exposure & Stealth Spike:** Cooler plaster tones, swinging bare bulb shifting Herman's shadow, crimson phone sound rings, dead-wire warning voice, rhythmic 4F→G concrete descent, then PEAK visual spike: red exit bulb surging at 22Hz + sweeping headlights + binary obsidian/oxblood stealth silhouette.
- **Act III (Minutes 6–10 · Snowbound Curb): Cold Expanse & Resolve:** Sudden architectural release onto the wide silver-halide snow street, layered blizzard sleet, Nadia's 3-turn radio exchange, distant foghorn rings, stray dog's quiet breath, and the letterboxed Berth 14 exit walk.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Tonal Progression | `Warm Tungsten -> Damp Neutral -> Surging Oxblood Alert -> Cold Moonlight` |
| CLUT Energy Curve | `6Hz calm steam -> 9Hz bulb sway -> 22Hz red surge -> 8Hz wide curb sleet` |
| Spatial Framing Arc | `Tight Box -> Vertical Shaft -> Stealth Trap -> Open Harbor Horizon` |
| Target First-Play Runtime | `7–10 minutes of rich, unhurried exploration and dialogue` |

*Implementation Notes:* Ensure no two adjacent zones share identical lighting temperature or primary vertical geometry so progression feels physically rewarding.

#### Anti-Patterns (Reject on Sight)
- Flat unchanging visual energy from minute 1 to minute 10.
- Triggering the stealth spike inside Room 4A before establishing quiet noir atmosphere.

#### Executable Production Prompt
```text
VISUAL TENSION ARC SPEC: Escalate Level 1 visually across three movements — Act I warm tungsten claustrophobia in Room 4A, Act II swinging-bulb stairwell tension peaking in the 22Hz red exit bulb & volumetric headlight stealth trap, and Act III sudden cold silver-halide release onto the snowbound curb facing Berth 14's gantry cranes.
```

---

### Page 52 / 60 — Visual Payoffs for Player Deduction (Red-Ink Confirmation & Berth 14 Shift)
*PART IX · VISUAL PAYOFFS FOR PLAYER DEDUCTION*

**Core Directive:** When a player spots a real contradiction and links it in their Pocket Ledger, the game must celebrate their intelligence visibly across UI, dialogue, and the chapter finale — never bury deductions in silent hidden variables.

#### Visual & Interaction Principles
- **The Four-Step Visual Payoff Chain:** (1) Discovery: once Herman logs both `scraped_stub` (Desk) and `mailbox_envelope` (Box 4A), a subtle crimson dot begins pulsing on `Ledger (N)`. (2) Confirmation: tapping both clues inside the Ledger draws a bold red-ink `CASE DEDUCTION CONFIRMED` stamp box with fountain-pen scratch audio and low cello swell. (3) Dialogue Unlock: Nadia's Belt Radio opens an exclusive top-slot oxblood card `[1] 22:10 DEDUCTION` revealing the unguarded coal steps behind Crane 04. (4) Finale Rewrite: both the Berth 14 exit walk subtitle and Chapter 01 End Dossier update dynamically (`CONFIRMED (22:10)` in oxblood ink).
- **Zero-Spoiler Organic Guidance:** Never flash a tutorial popup saying 'OPEN YOUR LEDGER NOW TO LINK CLUES!'. The pulsing 5px oxblood beacon on `Ledger` plus the clean ledger header `LINK CLUES` lets observant players feel like genuine detectives.
- **Carry-Forward State Hook for Chapter 02:** Persist `caseDeduced`, `landlordStyle`, and `nadiaStyle` inside the chapter state object so Chapter 02 (Berth 14 & The Ambulance) immediately opens on either the main sentry gate or the unguarded coal steps.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Trigger Pair | `scraped_stub (Room 4A Desk) + mailbox_envelope (Vestibule Box 4A)` |
| HUD Signal | `5px #D94040 pulse dot on Ledger button (auto-clears once deduced)` |
| Dialogue Payoff | `Unlocks exclusive [1] 22:10 DEDUCTION card in Nadia Turn 1` |
| Dossier Payoff | `Red-ink CONFIRMED (22:10) stamp + rewritten Berth 14 closing prose` |

*Implementation Notes:* Verify both the standard path and deduced path visually in the automated audit (`?open=nadia&deduced=1`).

#### Anti-Patterns (Reject on Sight)
- Rewarding detective work only with an invisible '+10 XP' toast.
- Spoiling the deduction automatically without letting the player make the 2-tap connection themselves.

#### Executable Production Prompt
```text
DEDUCTION PAYOFF SPEC: Reward cross-referencing Room 4A's scraped 22:10 desk stub with Box 4A's 22:10 crane slip through a 4-stage visual chain: pulsing oxblood Ledger beacon -> red-ink CASE DEDUCTION CONFIRMED stamp -> exclusive oxblood [22:10 DEDUCTION] dialogue option with Nadia -> rewritten Berth 14 coal-steps exit walk and Dossier.
```

---

### Page 53 / 60 — Audio-Visual Synchronization Map (Cello, Felt Piano, Foghorn & Silence)
*PART IX · AUDIO-VISUAL SYNCHRONIZATION MAP*

**Core Directive:** Sound in a 35mm noir game is half the lighting. Synchronize procedural Web Audio directly to visual cues — bowed solo cello for psychological weight, sparse muted felt piano for realizations, mechanical physical Foley for touch gestures, and brave pockets of near-silence.

#### Visual & Interaction Principles
- **Procedural Chamber Score (Zero Looped Elevator Muzak):** Never loop a generic 30-second jazz saxophone track. Run a sparse generative ambient scheduler (every 18–29 seconds) bowing a single low cello harmonic (`D2 73.42Hz`, `C2 65.41Hz`, `Bb1 58.27Hz`, `F2 87.31Hz`) occasionally answered 1.1s later by a single muted felt-piano resonance — leaving generous silent room tone between notes.
- **Spatialized Outdoor Harbor Soundscape:** As Herman approaches and crosses the street door (`x > STREET_X - 180`), smoothly cross-fade winter wind hiss (`0.012 -> 0.055`), unlock distant detuned low-brass harbor foghorns (`55Hz / 55.45Hz + 82.41Hz fifth` paired with horizon `'foghorn'` ink rings), and mix cold iron anchor-chain creaks.
- **1-to-1 Mechanical Foley Lock:** Every tactile motion triggers bespoke synthesized Foley on the exact visual frame: surface footsteps (`wood`/`concrete`/`snow`), radiator knocks, spring bed creak, 120Hz exit-bulb buzz, dead-wire 60Hz hum, jagged paper-fiber tear noise, watch escapement tick, `.38` cylinder ratchet click, and fountain-pen scratch.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Ambient Score Interval | `18–29s sparse cello + optional 1.1s felt piano answer` |
| Harbor Foghorn Synth | `55.0 + 55.45 Hz detuned sawtooth + 82.41 Hz fifth triangle (4.8s)` |
| Wind Gain Spatial Ramp | `Room 0.012 -> Vestibule 0.028 -> Snow Curb 0.055 (0.25s tau)` |
| iOS Audio Unlock | `Clean AudioContext.resume() on first Prologue/Sound user gesture` |

*Implementation Notes:* Persist the user's `Audio: On/Off` preference politely and ensure first-tap Prologue launch unlocks iOS Safari Web Audio seamlessly without glitches.

#### Anti-Patterns (Reject on Sight)
- Playing continuous cliché smoky-bar jazz saxophone loops over a freezing Nordic/European winter boardinghouse.
- Leaving Web Audio unlocked or throwing console warnings before first user interaction on iOS Safari.

#### Executable Production Prompt
```text
AUDIO-VISUAL SYNERGY SPEC: Synthesize 100% of Level 1 sound via Web Audio with zero external audio files — sparse generative solo bowed cello + muted felt piano every 18–29s, spatially ramped winter wind + detuned 55Hz harbor foghorns outdoors, and frame-locked tactile Foley (surface footsteps, 120Hz bulb buzz, paper-fiber tear, .38 cylinder click, 35mm splice snap).
```

---

### Page 54 / 60 — Anti-Cliché Visual & Prose Guardrails (Forbidden Tropes Checklist)
*PART IX · ANTI-CLICHÉ VISUAL & PROSE GUARDRAILS*

**Core Directive:** What you ruthlessly cut defines prestige art more than what you add. Enforce an automated zero-tolerance guardrail list banning cheap AI noir clichés, neon cyberpunk contamination, and amateur game-UI crutches.

#### Visual & Interaction Principles
- **Forbidden Visual Tropes:** OUTLAWED: neon magenta/cyan rain streaks, floating holographic quest markers, glossy rounded web buttons, VHS RGB chromatic glitches, fedoras & tommy-gun cartoon mobsters, exaggerated weeping character portraits, glowing green health bars, and flat grayscale filters slapped onto evenly lit scenes.
- **Forbidden Prose & Ideological Labels:** OUTLAWED phrases (enforced in automated script validators): 'neon-drenched', 'concrete jungle', 'demons of his past', 'the city never sleeps', 'a web of lies', 'little did he know', 'shadows danced', 'cold steel', 'symphony of violence', 'deafening silence'. Also strictly forbid overt philosophical/ideological name-dropping ('Faustian', 'Kafkaesque', 'Nietzschean', 'existential', 'nihilism') — express relentless absurd endurance purely through concrete behavior.
- **The MUBI / Janus Films Litmus Test:** Before keeping any line, prop, or UI effect, ask: 'Would this survive in a 1963 Akira Kurosawa / Carol Reed / Jean-Pierre Melville film frame?' If it feels noisy, corny, or mobile-gamey, cut it immediately.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Banned Cliché Validator | `Automated regex scan in pipeline compile & CI check (0 allowed)` |
| Forbidden UI Widgets | `0 XP bars, 0 star ratings, 0 floating arrows, 0 rounded pills` |
| Prose Discipline | `Concrete sensory nouns; zero melodramatic speechifying` |
| External URL Check | `0 http:// or https:// strings permitted in index.html` |

*Implementation Notes:* Run the cliché and zero-external-URL checks automatically inside `pipeline/audit_level1.py` and `pipeline/compile_visual_bible.py` so regressions fail loudly before deployment.

#### Anti-Patterns (Reject on Sight)
- Sneaking in 'neon-lit' or 'shadows danced' during rapid iteration passes.
- Adding gamified 'CLUE FOUND +50 PTS!' popups that destroy cinematic stillness.

#### Executable Production Prompt
```text
ANTI-CLICHE GUARDRAIL SPEC: Reject all neon/cyberpunk color bleed, VHS RGB glitches, fedora clichés, melodramatic crying faces, arcade score popups, overt ideological labels, and banned AI noir clichés ('neon-drenched', 'concrete jungle', 'shadows danced', 'cold steel', 'web of lies'). Every frame and sentence must pass the 35mm Janus Films restraint test.
```

---

## PART X — Production Implementation Prompts, QA Rubric & Level 1 Rebuild Roadmap

### Page 55 / 60 — Executable Prompt #1 — Generating & CLUT-Indexing Level 1 Ink Stages
*PART X · EXECUTABLE PROMPT #1 — CLUT-INDEXED INK STAGES*

**Core Directive:** Use this self-contained production prompt and Python quantization workflow whenever generating or upgrading Level 1's two master wide stage plates (`Stage A: Room 4A + Landing`, `Stage B: Vestibule + Snowbound Curb`) and their companion CLUT color-cycling effect masks.

#### Visual & Interaction Principles
- **Stage Generation Prompt Formula:** Lock 16:9 side-view architectural cutaway perspective, true orthographic horizontal floor line (`y = 656px` / `642px`), 42%+ crushed pure black shadows, heavy Sumi brush partitions at exact comic-gutter coordinates (`x=842`, `x=1660`), crisp dip-pen plaster/brick/wood linework, zero characters inside the stage plate, and strictly one muted oxblood spot per zone.
- **Companion CLUT Atmospheric Mask Authoring:** Generate a paired `640×360` indexed `Uint8Array` mask (`stageA_clut.bin`, `stageB_clut.bin`) where `0` = transparent and sequential index bands paint exact hand-crafted paths for window sleet (`160–175`), radiator steam (`176–191`), bare bulb halation (`192–207`), stairwell draft (`208–223`), red exit bulb surge (`224–239`), and wet curb puddle ripples (`240–255`).
- **Boot Specular-Mask Extraction:** Derive the dynamic relighting specular highlight layer automatically at boot via a 15-line luminance-threshold offscreen canvas pass — zero extra image files required.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Stage A Resolution | `1660 × 720 (Room 4A 0..842 + 4th-Floor Landing 842..1660)` |
| Stage B Resolution | `1460 × 720 (Ground Vestibule 0..715 + Snowbound Curb 715..1460)` |
| CLUT Mask Format | `640 × 360 indexed 8-bit PNG/Uint8Array (~18 KB gzipped each)` |
| Character Cleanliness | `0 foreground people baked in (stray dog baked at x=2745 curb only)` |

*Implementation Notes:* Always verify exact pixel alignment of props (`x=220` Bed, `435` Radiator/Window, `592` Mirror, `675` Desk, `800` Door 4A, `1170` Phone, `1890` Box 4A, `2368` Red Bulb, `2745` Streetlamp) immediately after updating stage plates.

#### Anti-Patterns (Reject on Sight)
- Generating perspective fish-eye rooms where floorboards slope steeply — makes side-scrolling boots float awkwardly.
- Baking Herman into the static room background image.

#### Executable Production Prompt
```text
PROMPT #1 — MASTER STAGE ART + CLUT MASK: Generate a side-view 2D architectural cutaway ink stage for BALLAST Level 1 (1660x720 Stage A: Room 4A & 4th-Floor Landing; 1460x720 Stage B: Ground Vestibule & Snowbound Curb). Pure 35mm black-and-white Sin City / Max Payne brush-and-nib chiaroscuro, flat horizontal walk floor baseline, >=42% pure #050505 black ink shadows, strictly muted oxblood (#8A2222) on the desk notice, Box 4A wax seal, and vestibule exit bulb ONLY. Zero protagonist inside the plate. Pair with a 640x360 indexed CLUT atmospheric mask encoding Bands A–F (slots 160–255).
```

---

### Page 56 / 60 — Executable Prompt #2 — Generating & Packing Herman's 12-Frame Ink Atlas
*PART X · EXECUTABLE PROMPT #2 — 12-FRAME HERMAN INK ATLAS*

**Core Directive:** Use this production prompt and Python packing pipeline to generate, despill, boot-register, and pack Herman's upgraded 12-frame ink sprite atlas into one single zero-fringe PNG with automatic boot-baked shadow and stealth masks.

#### Visual & Interaction Principles
- **Consistent Character Sheet Prompting:** Generate on a solid flat chromakey-free stark white (`#FFFFFF`) or solid mid-gray matte backdrop in strict matching side-profile orthographic scale: lean 28-year-old harbor clerk in heavy dark wool overcoat, upturned collar, hands in pockets, dark damp hair, crisp white shirt notch, leather boots, stark 3px Sumi outer contour and 2px shoulder rim-light.
- **Automated Python Atlas Packing & Registration:** Use Pillow (`PIL`) to segment each cell, run monochrome ink despill (clamping RGB channels strictly to grayscale `L` so zero colored fringe ever leaks), align every pose's lowest boot heel pixel to `y = 589` inside a `380×593` cell, center torso mass at `x = 190`, and output one 4×3 atlas PNG + JSON frame map.
- **Zero-Cost Derived Masks:** At game boot in JS, slice each cell onto tiny offscreen canvases to synthesize solid `#050505` directional floor shadow masks and crushed-obsidian + 10px oxblood-rim stealth masks automatically.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Atlas Layout | `4 cols × 3 rows (12 poses × 380×593px) -> 1 packed PNG` |
| Poses Included | `Idle, 6-frame Walk, 2-frame Creep, Turn-Pivot, Reach, Watch-Check` |
| Monochrome Despill | `Strict R=G=B luminance clamp + crisp alpha threshold >= 18` |
| Boot Heel Lock | `Exact y = cellH - 4 across all 12 frames (0px vertical jitter)` |

*Implementation Notes:* Validate every frame by overlaying all 12 cells at 30% alpha in a single debug PNG — boot soles and crown heights must align cleanly within ±3px.

#### Anti-Patterns (Reject on Sight)
- Using AI background removal that leaves fuzzy 3px white or green fringes around black trenchcoat edges.
- Allowing Herman's coat length or head size to change between Idle and Walk frames.

#### Executable Production Prompt
```text
PROMPT #2 — HERMAN 12-FRAME INK ATLAS: Generate a cohesive orthographic side-profile monochrome ink sprite sheet of Herman (28, lean mature clerk, dark wool overcoat, hands in pockets, shadowed eyes, leather dress boots, Max Payne / Sin City brush-ink linework, 3px solid outer contour) across 12 frames: Idle, 6-step weighted Walk, 2-step Creep, Turn-Pivot coat swing, Reach/Inspect, and 10:45 Watch-Check. Post-process via Python Pillow with strict grayscale despill and identical y=99.3% boot-sole registration.
```

---

### Page 57 / 60 — Executable Prompt #3 — Zero-Dependency CLUT + Normal-Map 60fps Renderer
*PART X · EXECUTABLE PROMPT #3 — CLUT + LIGHTING RENDERER*

**Core Directive:** Use this architectural code prompt to build the rebuilt Level 1 rendering core: combining full-res hand-inked stages, Mark Ferrari 8-bit CLUT palette cycling, specular dynamic lamp relighting, 5-plane parallax, and zero-slide locomotion inside a single zero-dependency engine.

#### Visual & Interaction Principles
- **Exact 10-Layer Render Stack Order:** 1. Camera world transform (recoil + clamped focal push-in). 2. Plane 0/1 far parallax cranes (clipped inside Room 4A window & open on curb). 3. Full-res Hand-Inked Stage A/B. 4. Hybrid 640×360 CLUT Palette-Cycled Atmospheric Overlay (Bands A–F with fractional interpolation). 5. Specular-masked dynamic lamp cones (swinging bare bulb, surging red exit bulb, sweeping headlights). 6. Ground contact shadow + away-from-lamp directional silhouette shadow. 7. Boot-locked Herman sprite (velocity lean, stride arc, turn squash, stealth mask) + heel-strike dust/snow kicks + breath. 8. Feathered architectural edge parallax + 1.38x foreground lens sleet. 9. Diegetic sound rings & unobstructed object tags. 10. Screen-space per-zone silver-halide split-tone multiply, 16px cinema letterbox bars, radial lens vignette, 22fps Tri-X grain, and 35mm splice overlay.
- **Sub-Millisecond CLUT Engine:** Implement WebGL dependent-texture CLUT lookup (`uIndexMap` + 256×1 `uPalette`) with automatic seamless fallback to `Uint32Array` Canvas 2D buffer blitting if WebGL context is unavailable.
- **Strict 60fps & Reduced-Motion Invariants:** Clamp `dt <= 0.05`, cull off-screen zone effects, cache all masks at boot, and honor `prefers-reduced-motion` across flicker, flashes, and camera recoil.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Render Stack Layers | `10 strictly ordered world-space & screen-space cinema passes` |
| CLUT Cycle Speed | `6 independent bands · fractional lerp · < 0.4ms/frame` |
| Locomotion Math | `stepDist += dxMoved; advance stride every 34 world px` |
| Dependencies | `0 external JS/CSS libraries (100% vanilla HTML5)` |

*Implementation Notes:* Keep the entire renderer cleanly modularized inside one self-contained `index.html` (or 3 clean local ES modules bundled cleanly) so GitHub Pages and iOS WKWebView deploy identically with zero build-tool fragility.

#### Anti-Patterns (Reject on Sight)
- Drawing UI text inside the zoomed world-space transform so HUD fonts blur or shift during focal push-ins.
- Pulling in 3 MB Three.js or PixiJS bundles for a crisp 2.5D ink renderer that runs faster in 400 lines of native Canvas/WebGL.

#### Executable Production Prompt
```text
PROMPT #3 — 60FPS CLUT + NOIR RENDERER: Build a zero-dependency HTML5 Canvas/WebGL renderer executing the 10-layer BALLAST cinema stack: 5-plane 2.5D parallax, full-res hand-inked stages, a 256-slot Mark Ferrari CLUT color-cycling atmospheric overlay (Bands A–F with fractional blending), specular-masked dynamic lamp & headlight relighting, directional SpriteShadows, foot-locked 12-frame Herman locomotion with heel-strike particles, diegetic sound rings, silver-halide split-tone grading, and 22fps Tri-X grain under an 8.5ms mobile frame budget.
```

---

### Page 58 / 60 — Executable Prompt #4 — AAA iOS HUD, Dialogue Stage & Haptic/Audio Engine
*PART X · EXECUTABLE PROMPT #4 — AAA iOS UI, DIALOGUE & AUDIO*

**Core Directive:** Use this production prompt to build the complete Apple Design Award iOS interface layer: zero-plastic archival chrome, portrait-framed player-paced multi-turn dialogues, tactile close-up panels, Ledger + Story Log, CoreHaptics bridge, and procedural chamber Web Audio.

#### Visual & Interaction Principles
- **Complete UI & Control Architecture:** Top 30px matte cinema header (Title, live clock, oxblood `LEAD`, `Ledger (N)` with pulsing ready-to-link dot, `Audio`, `Restart`); bottom-center readable serif narration strip (auto-hidden in dialogue/modals); tactile bottom-left `‹` / `›` / `CREEP` hold pads + bottom-right dynamic oxblood `Context Action [E]` button; direct floor tap/drag tether; and non-blocking dismissible portrait rotate whisper bar.
- **Readable Multi-Turn Graphic-Novel Dialogue Stage:** Lower-third matte ink panel with left Retina monochrome speaker portrait plate, `16.5px` Georgia serif typewriter reveal (52 chars/sec, instant tap/Space finish, zero rushed auto-dismiss), clear bordered choice grid including dashed `[HOLD SILENCE]` cards, automatic archival into `Ledger -> Story Log`, and deep 2–3 turn scenes for Room 4A Intro, Mr. Kowal, Dead-Wire Wall Phone, and Nadia Kowalski.
- **Tactile Panels, Haptics & Procedural Noir Score:** Proportional `380×390` side-by-side iPhone landscape modals (Mirror Wipe, Desk Slip + Top Drawer, Rotary Wall Phone, Box 4A Envelope Tear, Pocket Ledger), unified `triggerPulse()` CoreHaptics/vibration/recoil bridge, defensive `localStorage` autosave, and 100% procedural bowed cello, felt piano, harbor foghorn, and Foley Web Audio.

#### Technical Specification
| Parameter | Specification |
|---|---|
| Viewport Safe Areas | `100dvh + viewport-fit=cover + env(safe-area-inset-*)` |
| Dialogue Readability | `18.3:1 WCAG AAA contrast · 0 auto-close timers` |
| Multi-Turn Scenes | `Room 4A (2) · Kowal (3) · Wall Phone (2) · Nadia (3)` |
| Offline Persistence | `Defensive try/catch localStorage autosave + Prologue Resume` |

*Implementation Notes:* Keep all UI rules 100% local CSS with 0px archival corners, zero external font/CDN URLs, and full `prefers-reduced-motion` + keyboard parity.

#### Anti-Patterns (Reject on Sight)
- Rushing players out of dialogue with a short countdown bar.
- Leaving exploration captions, walk pads, and dialogues overlapping on the same screen.

#### Executable Production Prompt
```text
PROMPT #4 — AAA iOS UI, DIALOGUE & AUDIO: Implement BALLAST's zero-plastic archival iOS interface (0px corners, env(safe-area-inset-*), top LEAD header, tactile ‹/›/CREEP pads + dynamic Context Action button, non-blocking portrait whisper bar), player-paced portrait-framed multi-turn graphic-novel dialogue stage (52 chars/sec typewriter, zero auto-dismiss, explicit dashed [HOLD SILENCE] cards), proportional 380x390 tactile close-up panels, Ledger + Story Log with 2-tap red-ink clue linking, CoreHaptics bridge, and 100% procedural Web Audio chamber noir score.
```

---

### Page 59 / 60 — 12-State Automated Visual Self-Audit & Apple Design Award QA Rubric
*PART X · 12-STATE VISUAL AUDIT & APPLE DESIGN QA RUBRIC*

**Core Directive:** Never ship visual upgrades blind. Expand the automated headless Chrome visual & runtime auditor (`pipeline/audit_level1.py`) to verify 12 deterministic game states across desktop, iPhone landscape, and iPhone portrait — plus automated checks for JS syntax, zero external URLs, CLUT cycle integrity, and WCAG contrast.

#### Visual & Interaction Principles
- **The 12 Mandatory Visual Audit Captures:** 1. Desktop Ken Burns Prologue (1280×800). 2. iPhone Landscape Prologue (844×390). 3. Room 4A Exploration + CLUT Window Sleet/Steam + Controls (1280×800). 4. Room 4A Mid-Stride Walking + Boot Dust + Cast Shadow (1280×800). 5. 4th-Floor Landing Swinging Bulb + Phone Sound Ring (1280×800). 6. Ground Vestibule Stealth Concealed + Surging Red Bulb + Buzz Ring (1280×800). 7. Snowbound Curb Silver-Halide + Foghorn + Puddle CLUT + Dog Breath (1280×800). 8. Desktop Nadia 3-Turn Graphic-Novel Dialogue + Portrait (1280×800). 9. iPhone Landscape Kowal Dialogue + Peephole Portrait (844×390). 10. iPhone Landscape Side-by-Side Drawer/Envelope Modal (844×390). 11. Pocket Ledger Confirmed Red-Ink Deduction & Story Log (1280×800). 12. iPhone Portrait Room 4A + Controls + Non-Blocking Whisper Bar (390×844).
- **Human Visual Inspection Gate:** Passing script exit code 0 is NOT enough — visually inspect every newly touched screenshot to verify: zero clipped text, zero floating parallax bars, zero modal badge bleed, correct away-from-lamp shadow direction, and 40%+ pure-black noir balance.
- **Apple Design Award Polish Checklist:** Score every release across 6 gates: Visual Unity (ink consistency), Atmospheric Depth (CLUT + parallax + grain), Locomotion Weight (zero foot-sliding), Reading Comfort (WCAG AAA, zero rush), Tactile Agency (7 distinct verbs), and Mobile Ergonomics (safe areas + portrait grace + < 1.8 MB payload).

#### Technical Specification
| Parameter | Specification |
|---|---|
| Automated Audit States | `12 headless Chrome PNG captures across 3 device viewports` |
| Static Code Checks | `node --check JS syntax · 0 missing assets · 0 external URLs · 0 banned clichés` |
| Performance Verification | `< 8.5ms frame time · < 1.8 MB total payload` |
| Visual Inspection Rule | `Every changed state visually verified before git push` |

*Implementation Notes:* Use `?skip=1` query hooks (setting `_isAuditMode = true` and hiding `#prologue` immediately with `display:none`) so automated captures never pollute user `localStorage` and never show mid-fade prologue ghosts.

#### Anti-Patterns (Reject on Sight)
- Shipping CSS or Canvas edits without inspecting actual mobile landscape (844×390) and mobile portrait (390×844) renders.
- Allowing even a single external CDN URL or SVG xmlns string to slip into offline-first HTML.

#### Executable Production Prompt
```text
12-STATE QA AUDIT SPEC: Run an automated headless Chrome visual and runtime auditor capturing 12 deterministic states across 1280x800, 844x390, and 390x844 (Prologue, Room 4A, Mid-Stride Walk, Landing Phone, Vestibule Stealth, Snowbound Curb, Desktop & Mobile Dialogues, Tactile Modal, Confirmed Ledger, Portrait UX), verifying JS syntax, zero missing assets, zero external URLs, zero banned clichés, and human visual inspection before every deploy.
```

---

### Page 60 / 60 — Level 1 Full Rebuild Execution Blueprint & Creative Sign-Off Gate
*PART X · LEVEL 1 FULL REBUILD EXECUTION ROADMAP*

**Core Directive:** This 60-page Bible is now the binding visual and technical contract for rebuilding BALLAST Level 1 into a flagship iOS noir interactive graphic novel. Execute the rebuild cleanly across 5 verifiable phases once you approve this direction.

#### Visual & Interaction Principles
- **Phase 1 — Hybrid 8-Bit CLUT Color-Cycling & Dynamic Specular Engine:** Build the 256-slot silver-halide + oxblood CLUT cycling engine (`Bands A–F` with fractional sub-step blending) + boot-extracted specular highlight mask for live swinging-bulb, surging red exit bulb, and sweeping headlight relighting across Stage A and Stage B.
- **Phase 2 — 12-Frame Packed Herman Ink Atlas & 5-Plane Parallax Polish:** Upgrade Herman's sprites into one packed boot-registered 12-frame atlas (adding dedicated creep and turn-pivot coat-swing frames) and clip Plane 0 Berth 14 crane silhouettes inside Room 4A's frosted window panes for true multi-plane depth.
- **Phase 3–5 — Editorial UI Polish, Tactile Micro-Details & 12-State Audit Launch:** Refine archival 0px chrome, speaker portrait live subtle breathing/waveform animation, persistent Audio preference in `localStorage`, stairwell acoustic slapback reverb, complete 12-state headless visual QA pass, and push live to GitHub Pages (plus ready-to-wrap iOS WKWebView/CoreHaptics project structure).

#### Technical Specification
| Parameter | Specification |
|---|---|
| Phase 1 Deliverable | `Live 6-band 256-slot CLUT color cycling + specular dynamic relighting` |
| Phase 2 Deliverable | `Packed 12-frame Herman atlas + true 5-plane window/curb parallax` |
| Phase 3 Deliverable | `Animated dialogue portraits + persistent audio + stairwell reverb` |
| Phase 4–5 Deliverable | `12-state visual audit green + live GitHub Pages deployment` |

*Implementation Notes:* Every phase preserves 100% backward compatibility with `BALLAST_CH1_SAVE_V1`, stays strictly under the 1.8 MB payload cap, and passes all anti-cliché and zero-external-URL checks.

#### Anti-Patterns (Reject on Sight)
- Jumping straight into Chapter 02 before Level 1 establishes an unforgettable Apple Design Award visual and interactive benchmark.
- Rewriting working physics or story systems from scratch instead of upgrading modularly against this 60-page spec.

#### Executable Production Prompt
```text
SIGN-OFF EXECUTION GATE — REBUILD LEVEL 1 TO BIBLE SPEC: Following all 60 pages of the BALLAST Level 1 Visual Direction Bible, execute Phase 1 (256-slot Mark Ferrari CLUT color-cycling atmospheric engine + specular dynamic ink relighting), Phase 2 (12-frame packed boot-registered Herman atlas + 5-plane window/curb parallax), Phase 3 (live portrait animations + stairwell acoustic reverb + persistent audio), and Phase 4–5 (12-state visual self-audit across desktop/iPhone landscape/portrait + live deployment).
```

---
