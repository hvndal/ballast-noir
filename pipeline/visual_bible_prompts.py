"""Master Visual Direction & Art-Engine Prompt definitions for BALLAST Level 1.

Designed to power a resumable 60-page AAA iOS Visual Direction Bible focused
strictly on Level 1 (Chapter 01: The Room & The Stairs), emphasizing:
- True Silver-Halide Noir chiaroscuro (NOT a grayscale filter on flat art)
- 8-bit Mark Ferrari CLUT Color Cycling for living 60fps scenes with minimal tokens
- AAA iOS App Store UI, typography, locomotion, one-way clicks, user interference,
  accessibility, 35mm camera choreography, and concrete implementation prompts.
"""

BANNED_CLICHES = [
    "neon-drenched",
    "concrete jungle",
    "demons of his past",
    "the city never sleeps",
    "a web of lies",
    "little did he know",
    "shadows danced",
    "cold steel",
    "symphony of violence",
    "deafening silence",
    "cyberpunk neon",
]

VISUAL_DIRECTOR_SYSTEM_PROMPT = """You are the Principal Art Director, Creative Technologist, and iOS Design Lead
for BALLAST — an Apple Design Award-caliber interactive graphic-novel noir game.

Your single mandate is to author deeply technical, concrete, studio-ready visual
direction and engineering specifications for LEVEL 1 ONLY (Chapter 01: The Room & The Stairs).

NON-NEGOTIABLE STANDARDS:
1. TRUE NOIR, NOT GRAYSCALE FILTER: Design around crushed 0% obsidian blacks (40%+ of frame),
   hard geometric light pools, wet specular rim highlights, silver-halide Tri-X 400 grain,
   and ONE physical accent pigment (Oxblood Red #8A2222) restricted to physical objects.
2. RETRO-GENIUS EFFICIENCY: Leverage 8-bit Indexed Palette Cycling (Mark Ferrari CLUT rotation),
   2D normal/luminance relighting masks, multi-plane theater-flat parallax, and packed sprite
   atlases so Level 1 feels like a living 60fps AAA film while staying ultra-lean on tokens & assets.
3. CONCRETE ENGINEERING DEPTH: Every page MUST include exact pixel dimensions, hex ramps,
   timing curves, state rules, iOS HIG touch ergonomics, and an executable AI/Art/Code prompt
   snippet ready for direct production use.
4. ZERO GENERIC FLUFF OR BANNED CLICHES: Never use melodramatic pulp clichés or vague buzzwords.
   Write with the crisp precision of a Criterion/Janus Films cinematographer paired with a
   senior Metal/WebGL graphics engineer.
5. STRICT JSON OUTPUT when called via API mode.
"""

PARTS = [
    {
        "part": 1,
        "roman": "I",
        "title": "True Noir vs. Grayscale Filter — Silver-Halide Chiaroscuro Manifesto",
        "focus": "Why authentic noir is architectural shadow & light geometry rather than a B&W tint, establishing the 40% obsidian black budget, silver-halide split-toning, ink weight hierarchy, and the single physical Oxblood Red pigment rule.",
        "pages": [
            (1, "Apple Design Award Benchmark & Visual North Star", "diagram_north_star"),
            (2, "Why 'Colored Noir on Top' Fails — The 40% Pure-Black Ink Law", "diagram_value_histogram"),
            (3, "Silver-Halide Film Emulsion & Split-Tone Chemistry (Tungsten vs. Moonlight)", "diagram_split_tone"),
            (4, "The Single Physical Pigment Law — Oxblood #8A2222 Material Budget", None),
            (5, "Ink Weight Hierarchy, Drybrush Falloff & Negative-Space Composition", None),
            (6, "Master Art-Direction System Prompt (Production Lock)", None),
        ],
    },
    {
        "part": 2,
        "roman": "II",
        "title": "The Genius Retro Engine — 8-Bit CLUT Color Cycling & Token-Saving Illusions",
        "focus": "Adapting Mark Ferrari's legendary 1990s indexed palette cycling to monochrome 35mm noir so rain, radiator steam, bulb flicker, red exit surges, and wet puddle reflections animate at 60fps from ONE static image with zero extra sprite frames or API tokens.",
        "pages": [
            (7, "8-Bit Indexed Palette Cycling (CLUT Rotation) Reborn for Noir", None),
            (8, "Level 1 Exact 256-Slot CLUT Palette Map & Cycle Frequencies", "diagram_clut_palette"),
            (9, "Zero-Dependency Canvas 2D / WebGL CLUT Renderer (< 0.4ms/frame)", None),
            (10, "2D Luminance & Normal-Map Dynamic Relighting on Static Ink Art", None),
            (11, "Fake-3D Theater Flats, Billboards & 5-Plane Parallax Illusions", "diagram_parallax"),
            (12, "Token & Asset Payload Budget (< 1.8 MB AAA Delivery Spec)", None),
        ],
    },
    {
        "part": 3,
        "roman": "III",
        "title": "Level 1 Spatial Architecture — Zone-by-Zone Visual & Lighting Blueprint",
        "focus": "Complete architectural framing, light-cone geometry, practical lamp placement, surface textures, and horizon transitions across the 3,120px Level 1 journey.",
        "pages": [
            (13, "3,120px Master Spatial Choreography & Zone Rhythm Map", "diagram_level1_map"),
            (14, "Zone 1: Room 4A — Claustrophobic Tungsten & Frosted Mullion Geometry", None),
            (15, "Zone 2: 4th-Floor Landing — Swinging Bulb Chiaroscuro & Peeling Plaster", None),
            (16, "Transition Cut: The 4-Flight Concrete Stairwell (4F to G Montage)", None),
            (17, "Zone 3A: Ground Vestibule — Red Exit Bulb Surge & Shadow Sanctuary", None),
            (18, "Zone 3B: Snowbound Curb — Cold Moonlight, Puddle Specular & Berth 14 Horizon", None),
        ],
    },
    {
        "part": 4,
        "roman": "IV",
        "title": "Character Visual Design, Silhouette Psychology & Zero-Slide Locomotion",
        "focus": "Making Herman feel like a weighted, grounded, playable film protagonist through silhouette economy, boot-locked stride math, secondary motion, and directional cast shadows.",
        "pages": [
            (19, "Herman's Visual Archetype — Shadowed Restraint Over Sad-Face Acting", None),
            (20, "12-Frame Packed Ink Sprite Atlas & Boot-Origin Registration Spec", None),
            (21, "Foot-Locked Locomotion Physics, Acceleration Curves & Weight Dip", None),
            (22, "Secondary Motion — Coat Hem, Dust/Snow Kicks, Bootprints & Cold Breath", None),
            (23, "Real-Time Projected Cast Shadows & Binary Stealth Silhouette Rim", None),
            (24, "Secondary Cast Visual Presence Without Sprite Bloat (Kowal, Nadia, Dog, Sedan)", None),
        ],
    },
    {
        "part": 5,
        "roman": "V",
        "title": "AAA iOS UI Architecture, Chrome Economy & Diegetic HUD",
        "focus": "Replacing generic web buttons with archival paper, brass hairline rules, Dynamic Island safe-zone discipline, diegetic world callouts, and tactile close-up graphic-novel panels.",
        "pages": [
            (25, "The Zero-Plastic UI Principle — Archival Ink & Brass Chrome Language", None),
            (26, "iOS Safe-Zone, Dynamic Island & One-Thumb Reachability Blueprint", "diagram_ios_safezone"),
            (27, "Top Cinema Strip, Timecode & Live Story Lead Indicator", None),
            (28, "Diegetic World Affordances & Contextual Action Trigger Grammar", None),
            (29, "Tactile Close-Up Modals as Full Graphic-Novel Panels (iPhone Landscape)", None),
            (30, "Pocket Ledger & Story Log — Cotton-Rag Paper & Red-Ink Clue Linking", None),
        ],
    },
    {
        "part": 6,
        "roman": "VI",
        "title": "Typography, Editorial Hierarchy & Graphic-Novel Readability",
        "focus": "Designing effortless, zero-strain reading across iPhone portrait, iPhone landscape, and desktop using a 3-voice native editorial type stack, generous spacing, and player-paced dialogue cadence.",
        "pages": [
            (31, "Zero-CDN 3-Voice Editorial Font Pairing (Literary Serif, Archival Sans, Registry Mono)", None),
            (32, "Responsive Type Scale, Optical Measure & WCAG AAA Contrast Spec", None),
            (33, "Graphic-Novel Dialogue Stage & Monochrome Speaker Portrait Framing", None),
            (34, "Typewriter Ink-Cadence Reveal & Zero-Rush Reading Ergonomics", None),
            (35, "Silence as Visual & Typographic Grammar ([HOLD SILENCE] Choreography)", None),
            (36, "Diegetic Onomatopoeia & Visual Sound-Ring Typography for Muted Play", None),
        ],
    },
    {
        "part": 7,
        "roman": "VII",
        "title": "Interaction Design, One-Way Clicks, User Interference & Accessibility",
        "focus": "Multi-modal controls, irreversible tactile commit moments, player interruption/interference mechanics, thematic 35mm failure recovery, CoreHaptics signatures, and universal user access.",
        "pages": [
            (37, "Multi-Modal Control Unity — Hold Pads, Direct Floor Tether & Keyboard", None),
            (38, "One-Way Clicks, Irreversible Thresholds & Tactile Story Gravity", None),
            (39, "User Interference Mechanics — Interrupting, Wiping, Lifting, Tearing & Spinning", None),
            (40, "Zero-Friction Failure — The 0.88s 35mm Celluloid Film-Splice Rewind", None),
            (41, "iOS Haptic Choreography Matrix (CoreHaptics & Web Vibration Fallback)", None),
            (42, "Universal User Access — Portrait Grace, Reduced Motion & 44pt Touch Targets", None),
        ],
    },
    {
        "part": 8,
        "roman": "VIII",
        "title": "Camera Choreography, Graphics Motion & 35mm Cinematography",
        "focus": "Treating the 2D viewport as an authentic 35mm Janus Films prime lens with spring-damped look-ahead, restrained focal push-ins, disciplined easing curves, and strict 60fps budgets.",
        "pages": [
            (43, "The 35mm Prime Lens Grammar — Horizon Lock & Architectural Framing", None),
            (44, "Spring-Damped Look-Ahead Camera, Deadzones & Zone Partition Clamps", None),
            (45, "Restrained Focal Push-In (1.0x to 1.055x) & Soft Matte Letterbox Bars", None),
            (46, "Motion Curve & Timing Bible (Cubic-Bezier & Exponential Decay Reference)", "diagram_motion_curves"),
            (47, "60fps Mobile Frame-Budget & Layered Micro-Motion Allocation", None),
            (48, "Cold-Open Ken Burns Prologue & Berth 14 Exit-Walk Cinema Pacing", None),
        ],
    },
    {
        "part": 9,
        "roman": "IX",
        "title": "Visual Storytelling Architecture & Environmental Narrative",
        "focus": "Letting objects, lighting shifts, recurring visual rhymes, and sound-visual choreography carry emotional weight without over-explaining.",
        "pages": [
            (49, "Environmental Storytelling — Every Room 4A Prop as Silent Biography", None),
            (50, "Visual Motif Continuity & Déjà Vu Rhymes (Wax |||, Two Rings, Red LED)", None),
            (51, "Visual Tension Curve Across Level 1's 10-Minute Arc", None),
            (52, "Visual Payoffs for Player Deduction (Red-Ink Confirmation & Berth 14 Shift)", None),
            (53, "Audio-Visual Synchronization Map (Cello, Felt Piano, Foghorn & Silence)", None),
            (54, "Anti-Cliché Visual & Prose Guardrails (Forbidden Tropes Checklist)", None),
        ],
    },
    {
        "part": 10,
        "roman": "X",
        "title": "Production Implementation Prompts, QA Rubric & Level 1 Rebuild Roadmap",
        "focus": "Ready-to-execute prompt specifications for asset generation, CLUT palette quantization, renderer architecture, UI implementation, and a 12-state automated visual QA gate.",
        "pages": [
            (55, "Executable Prompt #1 — Generating & CLUT-Indexing Level 1 Ink Stages", None),
            (56, "Executable Prompt #2 — Generating & Packing Herman's 12-Frame Ink Atlas", None),
            (57, "Executable Prompt #3 — Zero-Dependency CLUT + Normal-Map 60fps Renderer", None),
            (58, "Executable Prompt #4 — AAA iOS HUD, Dialogue Stage & Haptic/Audio Engine", None),
            (59, "12-State Automated Visual Self-Audit & Apple Design Award QA Rubric", None),
            (60, "Level 1 Full Rebuild Execution Blueprint & Creative Sign-Off Gate", None),
        ],
    },
]


def build_page_api_prompt(part_meta: dict, page_num: int, page_title: str) -> str:
    """Build an OpenAI-compatible user prompt for generating one page of the 60-page Bible."""
    return f"""Author Page {page_num:02d} of 60 of the BALLAST Level 1 Visual Direction & Art-Engine Bible.

PART {part_meta['roman']}: {part_meta['title']}
PART FOCUS: {part_meta['focus']}
PAGE {page_num:02d} TITLE: {page_title}

Return ONLY valid JSON with this exact schema:
{{
  "page_number": {page_num},
  "part_roman": "{part_meta['roman']}",
  "part_title": "{part_meta['title']}",
  "title": "{page_title}",
  "kicker": "Short uppercase editorial tag",
  "core_directive": "2-3 sentence authoritative art-direction mandate for this page.",
  "design_principles": [
    {{"heading": "Principle Name", "detail": "Concrete 2-3 sentence specification with exact pixels/hex/timing."}}
  ],
  "technical_spec": {{
    "metrics": [{{"key": "Parameter", "value": "Exact value or formula"}}],
    "implementation_notes": "Concrete Canvas 2D / WebGL / CSS / iOS HIG architecture notes."
  }},
  "anti_patterns": ["Specific mistake to reject and why"],
  "executable_prompt": "A self-contained, ready-to-paste production prompt block that enforces this page's visual rules."
}}
Avoid all banned clichés: {', '.join(BANNED_CLICHES)}.
"""
