"""
BALLAST — Level 1 Steam-Trending Master Prompt Bible: Pages 21 to 40.
Part III (P21-P30): Typography, UI/UX, Controls, Stair Physics & Game Feel
Part IV  (P31-P40): Spatial Tenement Map & Moment-by-Moment Walkthrough (Zones 1 & 2)
"""

from typing import Dict, List

PAGES_21_40: List[Dict[str, object]] = [
    # --- PART III: TYPOGRAPHY, UI/UX, CONTROLS & GAME-FEEL MICRO-CRAFT (PAGES 21-30) ---
    {
        "page": 21,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "Editorial Font Architecture: How Every Typeface Should Feel",
        "subtitle": "Open-source Steam-safe font pairing that evokes Criterion subtitles, police ledgers, and wet fountain-pen notes.",
        "feel_mandate": (
            "Typography in BALLAST is never generic 'game UI.' Dialogue must read like a cold European paperback printed "
            "in 1962; timestamps and radio frequencies must feel like mechanical harbor teletype; handwritten clues must "
            "feel scribbled in a freezing stairwell with cold fingers."
        ),
        "research_anchor": (
            "Pentiment and Disco Elysium proved typography itself carries half the emotional atmosphere of narrative games. "
            "Using SIL Open Font License (OFL) typefaces eliminates commercial Steam licensing fees ($0) while enabling "
            "legal MSDF baking and Latin-1 WOFF2 subsetting."
        ),
        "specs": [
            "Voice 1 — Literary Narrative & Dialogue (`Newsreader` / `EB Garamond`, OFL): High-contrast old-style editorial serif with crisp italic emphasis for Herman's unspoken internal thoughts. Tracking `+0.01em`, leading `1.48`.",
            "Voice 2 — Police Dossier, Radio & HUD Telemetry (`IBM Plex Mono`, OFL): Architectural grotesque monospace for `22:10`, `CH. 6`, `4F LANDING`, `LEAD:`, and gamepad/key glyphs (`[E]`, `[A]`, `[LB]`). Uppercase tracked `+0.14em`.",
            "Voice 3 — Evidence Marginalia & 'Script Scribbles' (`Reenie Beanie` / custom inked SVG glyphs, OFL): Tilted -4 deg, rendered in dried oxblood `#8A2222` or graphite `#3A3835` exclusively on physical paper clues (Nadia's Crane 04 slip, Herman's Pocket Ledger links).",
            "Strict Font Restraint: Never exceed 3 typefaces anywhere in the engine; never apply rainbow gradients, outer drop glows, or bold comic-book bubble fonts.",
        ],
        "ai_master_prompt": (
            "TYPOGRAPHY SYSTEM DIRECTIVE: Configure CSS/MSDF design tokens `--font-serif` (Newsreader, Georgia fallback), "
            "`--font-mono` (IBM Plex Mono, monospace fallback), and `--font-hand` (Reenie Beanie / SVG ink strokes). "
            "Style internal monologue in italic serif `#CFC9BC`, spoken dialogue in regular bone `#F1ECE0` with smart "
            "typographic quotes, and mechanical dossier timestamps in tracked uppercase mono `#9E988C`."
        ),
        "optimization_hack": (
            "Three OFL fonts subsetted to 110 glyphs each compress into 62 KB total WOFF2 + 320 KB MSDF atlases — zero "
            "external Google Fonts HTTP requests (strictly 100% offline Steam/iOS build)."
        ),
        "pass_fail_gate": (
            "Display a dialogue scene, a Ledger deduction, and a HUD prompt simultaneously: all 3 typographic voices are "
            "immediately distinguishable by role without any color-coding needed."
        ),
    },
    {
        "page": 22,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "Steam Deck & 4K Legibility Laws (Zero Squinting Guarantee)",
        "subtitle": "Enforcing Valve's Steam Deck Verified minimums, optimal 46-56 character reading measure, and contrast discipline.",
        "feel_mandate": (
            "Reading must feel effortless and cinematic — never fatiguing. A player curled up on a couch with a Steam Deck "
            "at midnight must absorb every line of noir prose in one fluid eye sweep without leaning closer to the screen."
        ),
        "research_anchor": (
            "Valve Steamworks Compatibility Review rejects Verified status if ANY glyph drops below 9px at 1280x800 and "
            "recommends >= 12px. Editorial typography standards (Bringhurst) confirm 45-60 characters per line maximizes "
            "reading comprehension speed and reduces eye return-sweep fatigue."
        ),
        "specs": [
            "Steam Deck 1280x800 Lock: HUD floor `13px`, Choice cards `17px`, Dialogue body `19px`, Chapter Title `34px`, Measure capped at `52 ch`.",
            "Desktop 1080p / 4K Scaling: Fluid `clamp()` + viewport-height scaling (`24px` body at 1080p -> `48px` body at 4K) so text never shrinks into tiny ants on 4K monitors.",
            "WCAG AAA Contrast Lock: Dialogue bone `#F1ECE0` sits over a `94%` opaque printer's black ink matte (`#070709`) yielding an `18.1:1` contrast ratio — completely immune to bright snow or headlight glare behind the box.",
            "User Text-Size Slider: Instant live toggle (`Standard 100%` / `Large 115%` / `Cinema 130%`) stored in user preferences and immediately respected by Steam Deck Verified reviewers.",
        ],
        "ai_master_prompt": (
            "LEGIBILITY GUARDRAIL DIRECTIVE: Implement responsive root scaling and a `textScale` multiplier (`1.0`, "
            "`1.15`, `1.30`) across the Dialogue Stage, Pocket Ledger, and world interaction pills. Enforce `max-width: "
            "54ch` on all narrative prose blocks and `>= 13px` computed font-size on every interactive label at 1280x800."
        ),
        "optimization_hack": (
            "Scaling typography via CSS custom properties (`--type-scale`) and a single MSDF shader uniform requires 0 "
            "extra font files and 0 bitmap re-rasterization across all resolutions."
        ),
        "pass_fail_gate": (
            "Automated Playwright/Chrome DOM audit at 1280x800 checks every visible text node: `0` elements under `12.5px` "
            "computed height and `0` horizontal text overflows at `130%` text scale."
        ),
    },
    {
        "page": 23,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "The Graphic-Novel Dialogue Stage & [HOLD SILENCE] Mechanics",
        "subtitle": "Portrait-framed cinema lower-third, rhythmic ink-cadence reveal, zero rushed timers, and silence as a weapon.",
        "feel_mandate": (
            "Conversations should feel like high-stakes scenes from Chinatown or a Melville thriller — taut, weighted, "
            "and unhurried. Choosing to say nothing while an uneasy landlord shifts his boots outside Door 4A must feel "
            "just as active and electric as interrupting him."
        ),
        "research_anchor": (
            "Playtesting Iteration 9->10 proved auto-dismissing dialogue timers ruin literary noir immersion, whereas "
            "Katana ZERO / Oxenfree / Disco Elysium's explicit silence choices turn passive reading into tense psychological play."
        ),
        "specs": [
            "Layout Geometry: Lower-third horizontal ink plate (`#070709` @ 94% alpha, crisp 1px `#E9E4D8` hairlines, 16px cinema matte letterbox bars top & bottom) anchoring a 112x112px live-animated monochrome speaker portrait on the left.",
            "Typewriter Ink Cadence: 52 chars/sec base reveal with natural punctuation micro-pauses (`+110ms` comma, `+240ms` period/em-dash) + faint dry nib/paper tick audio; single Space / A / Tap instantly completes the line; second press advances.",
            "Zero Rushed Auto-Dismiss: Narrative beats NEVER vanish before the player advances them. Only optional ambient environmental mutters (e.g. stepping into snow) use a soft non-blocking top whisper bar.",
            "Explicit `[HOLD SILENCE]` Card: Styled with a dashed oxblood-tinted hairline border (`1px dashed rgba(184,50,50,0.65)`) and subtle countdown cadence bar only during timed interruption beats (e.g., Kowal knocking) — choosing silence triggers unique psychological reactions, never a 'miss' state.",
        ],
        "ai_master_prompt": (
            "DIALOGUE STAGE DIRECTIVE: Build a state-driven `DialogueStage` controller supporting multi-turn branching "
            "trees, live 60fps portrait animation hooks (`herman`, `kowal_door`, `wall_phone`, `nadia_radio`), instant "
            "skip-to-end on first confirm press, 1/2/3 keyboard & D-pad choice selection, explicit dashed `[HOLD SILENCE]` "
            "cards, and automatic chronological archival into the Pocket Ledger's `Story Log` tab."
        ),
        "optimization_hack": (
            "Animate live speaker portraits procedurally on a tiny `128x128` offscreen canvas / WebGL quad (shifting boot "
            "shadow, radio waveform, trembling phone wire) — 0 MB video files and 60fps reactivity."
        ),
        "pass_fail_gate": (
            "Verify every multi-turn scene in Chapter 01 (Room 4A intro, Kowal 3-turn, Phone 2-turn, Nadia 3-turn) can "
            "be played completely via Gamepad only, Keyboard only, Mouse only, or Touch only with zero soft-locks."
        ),
    },
    {
        "page": 24,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "Unified Input Craft: Gamepad, Mouse/Keyboard & Touch",
        "subtitle": "Instant glyph hot-swapping, tactile left-stick stair steering, click-to-walk pathing, and thumb-friendly iOS pads.",
        "feel_mandate": (
            "Whether steering Herman down the 4th-floor stairs with a Steam Deck thumbstick, clicking a landing with a "
            "mouse, or dragging on a touchscreen, Herman must respond immediately on Frame 1 with zero input mushiness "
            "and zero confusing control prompts."
        ),
        "research_anchor": (
            "Steam Deck Verified and top-rated PC narrative indies (Signalis, Disco Elysium, Pentiment) eliminate friction "
            "by auto-detecting the last input event and hot-swapping all on-screen prompts between Xbox/Deck glyphs, "
            "PlayStation glyphs, Keyboard keys, and Touch affordances in real time."
        ),
        "specs": [
            "Gamepad / Steam Deck Mapping: Left Stick / D-Pad = smooth analog walk + automatic stair flight ascent/descent; `A` = Interact / Confirm / Advance; `B` = Back / Close Modal / Hold Silence; `LB` / `L2` = Quiet Creep (halves stride noise & footsteps); `Y` = Open Pocket Ledger; `Right Stick` = Tactile wipe/tear/spin cursor inside close-up inspection panels!",
            "Mouse & Keyboard Mapping: `A/D` or `W/S` (up/down stairs) = Direct movement; `Shift` = Creep; `E` / `Space` = Interact; `N` / `Tab` = Pocket Ledger; `1/2/3` = Dialogue Quick-Pick; Direct Left-Click on any floor/stair landing = smart A* waypoint walk-to-point + interact.",
            "Touch / iOS Companion Mapping: Direct floor/stair tap-to-walk + crisp bottom-left hold pads (`‹` / `›` + `CREEP`) + bottom-right dynamic oxblood Context Action pill (`EXAMINE / DESCEND / HIDE`). Direct finger drag on mirror steam, wax seal, rotary cradle, and `.38` cylinder.",
            "Deadzone & Input Buffering: `0.16` radial analog deadzone, `120ms` interact input buffer so tapping `A`/`E` one step before reaching a doorway triggers smoothly upon arrival.",
        ],
        "ai_master_prompt": (
            "UNIFIED INPUT MANAGER DIRECTIVE: Build `InputManager` listening to `keydown`, `pointerdown`, and "
            "`navigator.getGamepads()` polling inside `requestAnimationFrame`. Emit normalized abstract actions "
            "(`moveX`, `moveStair`, `creep`, `interact`, `cancel`, `ledger`, `choiceIndex`, `tactileDragVec`) and hot-swap "
            "all HUD glyph badges cleanly between `STEAM_DECK`, `KBM`, and `TOUCH` without layout jitter."
        ),
        "optimization_hack": (
            "Draw all gamepad button glyphs (`A`, `B`, `Y`, `LB`, `RS`) and keycaps as tiny inline SVG paths (<2 KB "
            "total) instead of PNG icon packs — razor-sharp at 4K and instant dark/light inversion."
        ),
        "pass_fail_gate": (
            "Plug in a controller (or simulate Gamepad API), move mouse, then touch screen: all prompts switch glyphs "
            "within 1 frame, and every tactile close-up puzzle (mirror, wax seal, phone, `.38`) is completable on gamepad."
        ),
    },
    {
        "page": 25,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "Foot-Locked Locomotion, Weight & Real Climbable Stair Physics",
        "subtitle": "Zero foot-sliding, tactile 0.22m stair-riser stepping, heel-strike snow puffs, and authentic body weight.",
        "feel_mandate": (
            "Walking down four concrete flights of winter stairs shouldn't feel like gliding along a diagonal ramp. "
            "Every single stair tread must have a subtle rhythmic drop, a distinct concrete boot-tap, and a slight "
            "forward lean of Herman's wool coat — making descent feel physical, lonely, and weighty."
        ),
        "research_anchor": (
            "Game-feel studies (Steve Swink, Inside, Signalis) show foot-locked stride animation (advancing walk frames "
            "strictly by real world distance traveled, not elapsed time) eliminates 'ice-skating' immediately and makes "
            "2D sprites inside 3D environments feel physically bolted to the floor."
        ),
        "specs": [
            "Continuous 3D Nav-Spline (`getElevationAndZ(pathDist)`): Maps Herman's linear progress through Room 4A (`Y=12.0m`), Landing (`Y=12.0m`), and 4 Zigzag Stair Flights (`54` discrete steps, riser `0.22m`, tread `0.30m`, alternating Z depth between back flight `Z=-1.1m` and front flight `Z=+0.7m`!) down to Vestibule (`Y=0.0m`) and Curb (`Y=-0.35m`).",
            "Quantized Step Cadence on Stairs: Smoothly blends linear slope (`70%`) with crisp step-riser settle (`30%` eased step curve) so Herman visibly places his boot onto each concrete tread rather than floating on a smooth slide.",
            "Foot-Locked Stride Math: Advance walk-cycle phase strictly by `deltaDistance / strideLength` (`0.68m` normal walk, `0.42m` creep, `0.30m` per stair tread). Trigger procedural footstep audio + tiny dust/snow kick particle on exact heel-strike phases (`0.25` and `0.75`).",
            "Turn Weight & Inertial Settle: Exponential velocity smoothing (`accel 14 m/s²`, `decel 18 m/s²`), subtle 3 deg forward coat lean when accelerating, and a 90ms turn-pivot settle when reversing direction.",
        ],
        "ai_master_prompt": (
            "CLIMBABLE STAIR LOCOMOTION DIRECTIVE: Implement a 3D piecewise nav-path for Chapter 01 containing flat room "
            "segments, 3 mid-landing switchbacks (where Herman turns 180 deg around the central stairwell post and swaps "
            "from `Z=-1.1m` behind the banister to `Z=+0.7m` in front!), and 54 physical stair treads (`0.22m` rise / "
            "`0.30m` run). Switch Herman automatically to his bent-knee stair sprite poses while on flights, lock frame "
            "advancement to distance traveled, and fire surface-specific footstep audio + reverb per step."
        ),
        "optimization_hack": (
            "Represent the entire 4-story cutaway walk-mesh as a 14-node piecewise mathematical spline (<400 bytes JS) "
            "instead of heavy runtime 3D physics colliders — zero physics engine bloat and 100% deterministic stair contact."
        ),
        "pass_fail_gate": (
            "Slow-motion 15fps capture of Herman descending Flight 1 -> Switchback -> Flight 2: boots land squarely on "
            "treads, Herman visibly passes behind the foreground handrail on back flights, and zero sliding occurs."
        ),
    },
    {
        "page": 26,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "The 35mm Virtual Camera Director (Lenses, Elevation & Cuts)",
        "subtitle": "Look-ahead spring damping, vertical stairwell tracking, slow 35mm->58mm dialogue push-in, and matte letterboxing.",
        "feel_mandate": (
            "The camera should behave like an invisible cinematographer on a dolly track (Gordon Willis / Kazuo Miyagawa) — "
            "quietly anticipating where Herman is looking, gliding vertically alongside the tenement stairwell as he "
            "descends, and tightening gently into a 58mm portrait lens the moment a conversation or memory begins."
        ),
        "research_anchor": (
            "European/Japanese 35mm cinema avoids jittery handheld shakes in favor of weighted dolly pans, strict headroom "
            "composition, and subtle focal push-ins (1.0x -> 1.12x) that heighten intimacy during psychological dialogue."
        ),
        "specs": [
            "Exploration Rig: Damped critically-balanced spring tracking `(hermanX + lookAheadX, hermanY + 1.15m)` with `±1.4m` look-ahead bias in movement direction and clamped cutaway bounds so the camera never exposes unmodeled black void outside the tenement edges.",
            "Stairwell Vertical Choreography: As Herman descends `Y=12.0m -> 0.0m`, smoothly widen camera distance slightly (`Z=12.2m -> 13.4m`) so the player feels the dizzying multi-story vertical drop of the tenement cutaway.",
            "Dialogue & Inspection Push-In: Smooth 650ms `cubic-bezier(0.22, 1, 0.36, 1)` focal dolly from `34 deg FOV` (`~35mm` equiv) to `24 deg FOV` (`~58mm` equiv) centered on Herman's eye-line, simultaneously sliding in 16px archival cinema matte letterbox bars.",
            "Restrained Impact Micro-Recoil: Tiny damped camera kick (`<= 0.08m`, 140ms) strictly on heavy physical beats (Kowal's fist knock on Door 4A, rotary cradle slam, wax-seal snap, 35mm film splice) — disabled under `prefers-reduced-motion`.",
        ],
        "ai_master_prompt": (
            "CAMERA DIRECTOR DIRECTIVE: Build `CinemaCameraDirector` wrapping Three.js `PerspectiveCamera` with 4 named "
            "modes: `EXPLORE_ROOM`, `EXPLORE_STAIRWELL`, `DIALOGUE_PUSHIN`, and `HORIZON_WALKOFF` (slow pull-back on "
            "Zone 3B snow curb framing Herman tiny against Berth 14 gantry cranes). Use frame-rate-independent exponential "
            "damping (`1 - Math.exp(-lambda * dt)`) so camera glide feels identical at 60Hz, 120Hz, and 144Hz."
        ),
        "optimization_hack": (
            "Frame-rate-independent analytic damping requires 6 floating-point operations per frame and eliminates all "
            "high-refresh-rate desktop monitor jitter."
        ),
        "pass_fail_gate": (
            "Test at both 60fps and 120fps: identical camera pan duration, zero edge clipping past tenement bounds, and "
            "smooth 650ms lens push-in on entering Mr. Kowal's dialogue."
        ),
    },
    {
        "page": 27,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "Diegetic Affordances, Comic Sound Rings & Zero-Neon UI",
        "subtitle": "Communicating interactables, stealth acoustics, and off-screen threats cleanly without glowing video-game clutter.",
        "feel_mandate": (
            "Never break the 35mm print spell with bouncing yellow exclamation marks or glowing neon outlines. An "
            "interactive object should quietly invite touch via a crisp silver-ink rim catchlight and a restrained "
            "editorial pill; sounds in the building ripple visually like inked Max Payne / Mark of the Ninja rings."
        ),
        "research_anchor": (
            "Mark of the Ninja demonstrated that diegetic comic sound rings make stealth and environmental storytelling "
            "100% readable even when muted on handhelds (Steam Deck / iPhone) while doubling as signature graphic-novel style."
        ),
        "specs": [
            "Proximity Interactable Signifier: When Herman enters `1.6m` radius of an interactive object, apply a crisp bone-white ink edge highlight + fade in a minimal dark-ink floating pill (`[E] WIPE MIRROR`, `[A] LIFT PHONE`) using `cubic-bezier(0.22, 1, 0.36, 1)` easing.",
            "Diegetic Comic Sound Rings (World-Space MSDF + Ink Arc): Concentric crisp bone-white ink arcs radiating from exact 3D sound origin (`knock · knock` at Door 4A, `ping` at Radiator, `ring · ring` at 4F Phone, crimson `buzz` at surging Vestibule Exit Bulb, distant horizon `foghorn` off Berth 14).",
            "Binary Stealth Readability (Vestibule Pillar Alcove): Stepping behind the 3D concrete vestibule pillar crushes Herman's cutout to pure solid India ink silhouette with a razor-thin 1.5px oxblood rim-line and switches the Context Pill to `CONCEALED` — zero ambiguous stealth meters.",
            "Restrained Persistent HUD: Strictly 1 slender top editorial bar showing Current Location (`4F STAIRWELL`), active 1-line `LEAD` whisper, `[Y] LEDGER` (with subtle pulsing oxblood dot ONLY when 2 unlinked clues are ready to deduce!), and Mute/Settings icons.",
        ],
        "ai_master_prompt": (
            "DIEGETIC AFFORDANCE DIRECTIVE: Implement world-to-screen projected MSDF ink sound-rings (`emitSoundRing(vec3, "
            "label, isOxblood, radiusMeters)`) and proximity context pills with automatic collision avoidance so labels "
            "never overlap Herman's head or each other. Implement binary shadow-alcove shader override when Herman enters "
            "the Zone 3A pillar stealth volume."
        ),
        "optimization_hack": (
            "Render all sound-ring arcs and proximity markers in one lightweight batched 2D/MSDF overlay canvas over WebGL "
            "using pooled ring objects (zero allocations, <0.2 ms frame time)."
        ),
        "pass_fail_gate": (
            "Play Chapter 01 completely muted from start to finish: player can effortlessly detect Kowal's knock, the "
            "4F phone ring, the surging red bulb alert before the sedan arrives, and concealed pillar stealth state."
        ),
    },
    {
        "page": 28,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "The Pocket Ledger & 2-Tap Red-Ink Deduction System",
        "subtitle": "Separating exploration from noir deduction — hand-inked 'script scribbles', margin notes, and reactive payoffs.",
        "feel_mandate": (
            "Opening Herman's Pocket Ledger (`[Y]` / `[N]`) must feel like flipping open a damp, leather-bound pocket "
            "notebook under a streetlamp: textured bone stock, Herman's dry fountain-pen notes, small ink scribbles of "
            "objects he has seen, and the crisp physical scratch of drawing an oxblood red line between two lies."
        ),
        "research_anchor": (
            "Return of the Obra Dinn and Case of the Golden Idol proved detective games thrive when clues sit in a "
            "tactile physical book that trusts the player to connect contradictions themselves — and immediately rewards "
            "valid links with real narrative consequences."
        ),
        "specs": [
            "Three Clean Ledger Tabs: (1) `CASE NOTES` (Clue cards with tiny SVG hand-inked 'script scribbles' + 2-tap / 2-click red-ink linking); (2) `STORY LOG` (chronological noir transcript of all dialogue exchanges & silence choices); (3) `DOSSIER` (Chapter 01 progress, clues uncovered, 35mm splices).",
            "The Chapter 01 Signature Deduction: Linking `[Razor-Scraped 22:10 Registry Stub]` (from Room 4A desk) + `[Nadia's Berth 14 Crane 04 Slip]` (torn from Box 4A wax envelope) draws an animated wet oxblood fountain-pen ink line across the page with procedural pen-scratch audio and stamps `CONTRADICTION LOGGED: FORGED 22:10 TIMELINE`.",
            "Zero Punishing Fail-States: Linking two unrelated clues produces a dry one-line Herman margin thought ('No — those two don't touch.') with zero penalty or game-over noise.",
            "Reactive Gameplay Payoff: Confirming the 22:10 contradiction unlocks an exclusive `[1] 22:10 DEDUCTION` branch during Nadia's Zone 3B Belt Radio conversation, revealing the unguarded coal steps behind Crane 04 and dynamically rewriting the Berth 14 walk-off prose!",
        ],
        "ai_master_prompt": (
            "POCKET LEDGER UI DIRECTIVE: Build a physical paper-spread modal (`PocketLedger`) styled as an open two-page "
            "cream-and-ink notebook (`#EBE4D4` paper, `#141312` India ink rulings, `#8A2222` red-ink deduction strokes). "
            "Embed lightweight inline SVG 'script scribbles' beside each clue entry (a cracked watch face, 3 vertical "
            "tally scratches, a harbor crane silhouette, a torn wax seal). Support smooth gamepad focus navigation and "
            "animated SVG `stroke-dashoffset` red-ink connecting lines with Web Audio fountain-pen scratch synthesis."
        ),
        "optimization_hack": (
            "All 12 Pocket Ledger 'script scribbles' are pure inline monochrome SVG paths totaling <48 KB uncompressed "
            "(<14 KB Brotli) — infinitely sharp at 4K with zero PNG memory cost."
        ),
        "pass_fail_gate": (
            "Collect both 22:10 clues -> verify subtle pulsing oxblood dot appears on `[Y] LEDGER` -> open Ledger -> "
            "link the two clues -> verify red-ink stroke animates cleanly and unlocks Nadia's exclusive coal-steps dialogue."
        ),
    },
    {
        "page": 29,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "The 0.88s 35mm Celluloid Film-Splice Rewind",
        "subtitle": "Zero-friction stealth retry loop reinforcing Herman's recurring-night déjà vu without modern glitch clichés.",
        "feel_mandate": (
            "Getting caught in the unmarked Port Authority sedan's sweeping headlights must NOT dump you onto a generic "
            "'YOU DIED / RETRY' menu. Instead, reality mechanically snaps backward like a 35mm archival film reel jumping "
            "a splice — 880 milliseconds of rushing sprocket perforations, vertical emulsion scratches, and a hard projector "
            "shutter clack — dropping Herman smoothly back at the bottom stair landing, already ready to duck."
        ),
        "research_anchor": (
            "Katana ZERO proved sub-second diegetic retries turn tense stealth beats into thrilling rhythm loops rather "
            "than frustration, while replacing digital VHS/RGB-split glitches with physical 35mm celluloid artifacts keeps "
            "the Janus Films monochrome illusion 100% intact."
        ),
        "specs": [
            "Exact 880ms Timeline: `0–90ms` Bright 2-frame silver-halide negative exposure flash + sharp mechanical projector clack; `90–680ms` High-speed vertical scrolling white 35mm film sprocket perforations along left/right frame borders + vertical silver emulsion hairlines + reverse-pitched cello scrape + camera zipping Herman cleanly back to the stairwell foot (`X=22.8m`); `680–880ms` Crisp shutter-gate lock-in + subtle whisper (`'You've stood here before.'` on splice #1, silent on subsequent splices).",
            "Psychological Lore Integration: The Chapter 01 Dossier tracks `35mm Splices` silently as part of Herman's existential déjà vu — never scolding the player with a 'deaths' counter.",
            "Reduced-Motion Safety Guard: Under `prefers-reduced-motion`, replace the 2-frame negative flash and fast sprocket scroll with a clean 450ms crossfade to black + gentle mechanical shutter click.",
            "Zero State Loss: Rewinding resets ONLY the sedan headlight sweep phase and Herman's vestibule position — clues, wax envelope, and ledger deductions stay permanently kept!",
        ],
        "ai_master_prompt": (
            "35MM FILM-SPLICE VFX DIRECTIVE: Implement `triggerFilmSpliceRewind()` as a GPU post-process uniform block "
            "(`uSpliceProgress 0..1`, `uReducedMotion`) rendering authentic 35mm Academy-ratio sprocket perforations along "
            "left/right margins, vertical hairline emulsion scratches, subtle frame-gate vertical jitter, and brief negative "
            "inversion synced precisely to a procedural Web Audio projector-shutter + reverse-cello cue over 880ms."
        ),
        "optimization_hack": (
            "Generate all sprocket holes, frame-gate bars, and scratches mathematically inside 25 lines of GLSL fragment "
            "math — 0 KB video or sprite-sheet memory."
        ),
        "pass_fail_gate": (
            "Step intentionally into the Port Sedan's headlight cone -> verify splice completes in 0.88s, Herman regains "
            "control immediately behind the stairwell foot with all clues preserved, and reduced-motion swaps to safe fade."
        ),
    },
    {
        "page": 30,
        "part": "PART III — TYPOGRAPHY, UI, CONTROLS & GAME FEEL",
        "title": "Accessibility, Instant Autosave & Steam Cloud Readiness",
        "subtitle": "Thoughtful comfort toggles, defensive persistence, and frictionless resume from any room or stair landing.",
        "feel_mandate": (
            "An arthouse noir game should feel unforgiving in atmosphere, NEVER hostile in usability. Closing the Steam "
            "Deck mid-stairwell and reopening it a day later must drop Herman back on that exact landing with his exact "
            "clues, audio volume, and text scale intact."
        ),
        "research_anchor": (
            "Top-reviewed Steam narrative games consistently earn 'Overwhelmingly Positive' reviews when they pair bold "
            "visual style with clean accessibility toggles (Reduced Motion, High-Contrast Ink, Text Scale, Instant Auto-Skip "
            "Typewriter) and bulletproof crash-safe autosaving."
        ),
        "specs": [
            "Comfort & Accessibility Menu (Accessible via `Esc` / `Start`): (1) `Text Scale` (`100% / 115% / 130%`); (2) `Reduced Motion` (calms CLUT speeds 75%, removes camera recoil, replaces 35mm splice flash with fade, locks swinging bulb to gentle drift); (3) `Instant Text Reveal` (disables typewriter delay for fast readers); (4) `High-Contrast Ink UI` (forces 100% opaque `#070709` panels and bolder `#FFFFFF` outlines); (5) `Audio Mix` (Master, Music, Foley sliders persisted in `BALLAST_AUDIO_PREF`).",
            "Milestone + Exit Autosave: Serialize compact JSON state (<2 KB: exact 3D `(X, Y, Z)` path distance, clues, ledger links, dialogue flags, splices) on every beat milestone, `visibilitychange`, and clean quit — compatible with both Steam Cloud file sync and browser `localStorage`.",
            "One-Click Prologue Resume: Returning players see a prominent `RESUME NIGHT (4F STAIRWELL)` button beside `NEW NIGHT` directly on the opening monochrome frame.",
            "Haptics Discipline: Dual-motor Steam Deck / DualSense rumble + iOS WKWebView CoreHaptics bridge tuned strictly to subtle low-amplitude mechanical taps (stair step, knock, watch crown tick, wax seal pop).",
        ],
        "ai_master_prompt": (
            "PERSISTENCE & ACCESSIBILITY DIRECTIVE: Build `SaveManager` (versioned schema `ballast_ch1_v2`, try/catch safe "
            "with Steam Cloud JSON file export hook) and `AccessibilityConfig` driving live shader uniforms (`uReducedMotion`, "
            "`uHighContrast`), CSS `--type-scale`, and haptic/rumble intensity scaling."
        ),
        "optimization_hack": (
            "Entire chapter save state fits in <1.8 KB UTF-8 JSON — instant synchronous write with zero frame hitch."
        ),
        "pass_fail_gate": (
            "Quit mid-way down Flight 3 with 3 clues collected and Text Scale at 130% -> relaunch -> hit Resume -> verify "
            "Herman spawns cleanly on Flight 3 with exact clues, audio state, and 130% typography preserved."
        ),
    },
    # --- PART IV: SPATIAL BLUEPRINT & MOMENT-BY-MOMENT WALKTHROUGH: ZONES 1 & 2 (PAGES 31-40) ---
    {
        "page": 31,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Master 4-Story Cutaway Tenement Coordinate Map (X, Y, Z)",
        "subtitle": "How Room 4A, the 4th-floor landing, 4 zigzag stair flights, vestibule, and snowy curb interlock in 3D space.",
        "feel_mandate": (
            "The building itself is a character — tall, narrow, cold, and claustrophobic upstairs, opening steadily into "
            "the vast frozen expanse of Berth 14's harbor cranes as Herman descends toward the street."
        ),
        "research_anchor": (
            "Architectural cutaway staging (Kentucky Route Zero, Fritz Lang's M, Parasite's vertical class blocking) uses "
            "literal downward vertical travel to build mounting dread: leaving the locked safety of Floor 4 means stepping "
            "into the port syndicate's territory at street level."
        ),
        "specs": [
            "Coordinate Origin `(0, 0, 0)`: Ground-floor southwest corner of tenement. `+X` = East toward Berth 14 harbor (`0m -> 42.0m`); `+Y` = Vertical elevation (`-0.35m` street curb up to `+15.2m` Room 4A ceiling); `+Z` = Depth toward camera (`-2.0m` rear plaster wall to `+2.2m` front cutaway plane).",
            "Zone 1 — Room 4A (`X: 0.0 -> 9.0m`, `Y: 12.0m`): Bathroom Mirror Alcove (`X=1.1m`), Unmade Iron Bed (`X=3.2m`), Hissing Cast-Iron Radiator under 6-Pane Frosted Window (`X=5.0m`), Writing Desk + Top Drawer (`X=6.9m`), Locked Chain Door 4A (`X=8.8m`).",
            "Zone 2A — 4th-Floor Landing (`X: 9.0 -> 14.5m`, `Y: 12.0m`): Swinging 40W ceiling bare bulb (`X=11.4m, Y=14.6m`), Wall-Mounted Rotary Telephone with hidden `|||` wax marks (`X=12.6m, Z=-1.6m`), Top Stair Gate (`X=14.5m`).",
            "Zone 2B — 4-Flight Zigzag Concrete Stairwell (`X: 14.5 -> 22.5m`, `Y: 12.0m -> 0.0m`): 4 connected flights of 13-14 steps each (`0.22m` riser, `0.30m` tread) zigzagging between rear wall (`Z=-1.2m`, behind iron railing) and front cutaway (`Z=+0.7m`, in front of stairwell post), with a caged stairwell lamp casting sweeping bars.",
            "Zone 3A & 3B — Ground Vestibule (`X: 22.5 -> 29.5m, Y: 0.0m`) & Snowbound Curb (`X: 29.5 -> 42.0m, Y: -0.35m`): Concrete Pillar Shadow Alcove (`X=24.2m, Z=+0.9m`), Mailbox Bank + Box 4A (`X=26.6m`), Frosted Street Door (`X=29.2m`) with surging Red Exit Bulb overhead, Stray Black Dog (`X=34.5m`), and distant Berth 14 Gantry Cranes (`X=55m, Z=-28m`).",
        ],
        "ai_master_prompt": (
            "LEVEL 1 SPATIAL MANIFEST DIRECTIVE: Encode the exact XYZ coordinates above into `level1_layout.json` driving "
            "the procedural WebGL2 cutaway builder, nav-spline stair waypoints, practical 3D point/spot lights, and spatial "
            "audio reverb zones so code, camera framing, and narrative beats share one single source of truth."
        ),
        "optimization_hack": (
            "Driving architecture, lighting, stairs, and audio zones from one 11 KB `level1_layout.json` prevents magic-number "
            "drift and makes building Chapters 02-05 pure data authoring."
        ),
        "pass_fail_gate": (
            "Pull camera back in debug overview mode: Room 4A sits visibly 12 meters directly above the Ground Vestibule, "
            "connected by 4 continuous climbable stair flights with zero gaps or floating geometry."
        ),
    },
    {
        "page": 32,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Beat 00 — Cold-Open 35mm Prologue (00:00–00:35)",
        "subtitle": "Three stark Ken Burns ink frames, bowed solo cello, 3-beat progress pips, and zero exposition bloat.",
        "feel_mandate": (
            "Quiet, austere, instantly unforgettable — like the opening 30 seconds of a 1960s Janus Films restoration. "
            "Three still hand-inked plates drifting imperceptibly closer on 35mm grain establish winter, the harbor, and "
            "Herman's sense that this night has happened before — then dissolve cleanly right into live playable Room 4A."
        ),
        "research_anchor": (
            "Steam demo analytics show players drop off if opening cutscenes exceed 45 seconds or feel unskippable. "
            "Keeping the cold open to 3 crisp, tap-advanceable plates (~25-35s total) with a clean `Skip` affordance "
            "delivers arthouse prestige without delaying gameplay."
        ),
        "specs": [
            "Frame 1 (Harbor Crane Mist): Slow 1.0x -> 1.07x Ken Burns focal push across a distant Berth 14 gantry crane vanishing into sleet. Caption (<= 20 words): `'Eleven minutes past ten. The harbor freezes from the pilings inward, the same way it did last winter.'`",
            "Frame 2 (The Cracked Watch & Coat): Tight close-up on damp wool cuff and a wristwatch glass cracked cleanly across 10:45. Caption: `'A man does not stay awake for three nights waiting for a miracle. He waits for an error.'`",
            "Frame 3 (Room 4A Window): Six frosted panes vibrating softly against harbor wind; one tiny oxblood reflection blinks in the corner glass. Caption: `'Room 4A. Someone is already on the fourth-floor landing.'`",
            "UI Polish: Three minimal bone-white progress pips (`• • •`) at bottom-center, `RESUME NIGHT` button if save exists, crisp `[SPACE / A] ADVANCE` whisper, and seamless cross-dissolve directly into Herman standing in live 3D Room 4A.",
        ],
        "ai_master_prompt": (
            "PROLOGUE SEQUENCE DIRECTIVE: Render the 3-plate cold open using GPU-composited slow focal drift (`scale 1.0 -> "
            "1.07` over 12s, static under `prefers-reduced-motion`), radial 35mm lens vignette, bowed cello entry on Frame 1, "
            "soft radiator knock preview on Frame 3, and instant advance/skip on gamepad `A`, `Space`, or click."
        ),
        "optimization_hack": (
            "Re-use live 3D camera macro snapshots or 3 compressed ETC1S plates (`~180 KB` total) instead of shipping a "
            "25 MB MP4 intro video."
        ),
        "pass_fail_gate": (
            "Prologue loads in <150ms, transitions to playable Room 4A with zero black flash or ghosting overlay, and "
            "supports instant skip via `?skip=1` or user input."
        ),
    },
    {
        "page": 33,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Zone 1: Room 4A — Establishing Space, Window Cranes & Opening Beat",
        "subtitle": "Y = 12.0m — Damp wool, radiator steam, six frosted panes looking out to Berth 14's far crane silhouettes.",
        "feel_mandate": (
            "Small, lived-in, cold enough to see your own breath near the window. Room 4A must immediately teach the "
            "player everything about BALLAST without a single tutorial popup: move left/right in real 3D depth, notice "
            "the distant crane beacon moving in parallax outside the frosted panes, and feel the radiator ping."
        ),
        "research_anchor": (
            "Silent-tutorial spatial design (Inside, Kentucky Route Zero): place the player between two intriguing tactile "
            "objects (Steamed Mirror left, Desk Slip right) with Door 4A visibly pulsing from Kowal's knock at the east edge."
        ),
        "specs": [
            "Room 4A Spatial Beats (`X: 0.0 -> 9.0m, Y: 12.0m`): Herman spawns at `X=3.8m, Z=0.0m` facing the frosted window. Plane 0 distant Berth 14 gantry cranes (`0.35x` parallax) with a faint pulsing oxblood aviation beacon sit strictly clipped outside the 6 frosted window panes behind CLUT Band A diagonal sleet.",
            "Living Environmental Loops: CLUT Band B rising radiator steam (`X=5.0m`), occasional dry iron pipe `'ping'` ink ring every 11-16s, faint desk-lamp warm tungsten pool illuminating scattered registry papers.",
            "2-Turn Opening Inner Beat (Non-Blocking / Fast-Advance): Establishes why Herman is still dressed in his wet coat — the Helga closure file on his desk has a razor-scraped timestamp, and his belt pager just buzzed once.",
            "Active Objective Lead (`HUD Top`): `'Inspect Room 4A — check the mirror, the desk slip, or answer Door 4A.'`",
        ],
        "ai_master_prompt": (
            "ROOM 4A SCENE BUILD DIRECTIVE: Construct Zone 1 (`X 0..9m, Y 12m, Z -2..2m`) with wood-plank floor normals "
            "(subtle creak sound on steps), recessed 6-pane frosted window opening onto deep harbor fog + distant Plane 0 "
            "crane truss mesh + oxblood beacon point, cast-iron radiator prop with CLUT Band B steam overlay, unmade iron "
            "bed, desk cutout + warm tungsten spot light, and heavy Chain-Bolted Door 4A at `X=8.8m`."
        ),
        "optimization_hack": (
            "Render the distant Berth 14 cranes as 1 simple 32-triangle silhouette truss placed at `Z=-28m` — real "
            "3D perspective gives effortless organic parallax through the 6 window panes at 0 extra code cost."
        ),
        "pass_fail_gate": (
            "Walk Herman from `X=1.0m` to `X=8.0m` inside Room 4A: distant cranes shift visibly across the 6 window "
            "mullions, radiator steam drifts cleanly behind Herman's coat, and wood floorboards creak softly."
        ),
    },
    {
        "page": 34,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Interaction 1.1 — The Steamed Bathroom Mirror (Tactile Wipe)",
        "subtitle": "Wiping real condensation away to reveal Herman's quiet shadowed eyes and the single oxblood pager reflection.",
        "feel_mandate": (
            "Intimate, cold, slightly unsettling. Rather than clicking 'Look at Mirror' and reading a popup sentence, the "
            "player physically scrubs cold condensation off the glass with mouse drag, finger, or gamepad Right Stick — "
            "watching Herman's calm, tired eyes emerge from the mist while a tiny oxblood LED blinks behind his shoulder."
        ),
        "research_anchor": (
            "Tactile micro-interactions in the opening 60 seconds (Florence, Papers Please, Inscryption) anchor emotional "
            "investment 3x stronger than passive text clicks."
        ),
        "specs": [
            "Camera Transition: Smooth 550ms focal push-in toward `X=1.1m` alcove -> crisp framed vertical silver-halide Mirror Close-Up Panel (`380x420` virtual canvas proportionally scaled to Steam Deck/4K/iOS).",
            "Wipe Physics & Audio: Alpha-erase mask brushed with organic damp-palm feathered dab + subtle wet-glass squeak Web Audio bandpass sweep modulated by drag velocity. Gamepad Right Stick smoothly drives a soft ink fingertip reticle.",
            "Reveal Threshold (`>= 42%` condensation cleared): Triggers subtle micro-pulse haptic + quiet 1-line Herman reflection (under 24 words) spotting the blinking oxblood pager light on the sink shelf behind him, logging `[Mirror Pager Blink — 22:10]` into the Pocket Ledger.",
            "Exit Friction: Clean `[B / ESC / DONE]` button always visible; wiping is rewarding and tactile, never tediously requiring 100% pixel clearance.",
        ],
        "ai_master_prompt": (
            "MIRROR WIPE MECHANIC DIRECTIVE: Build the Bathroom Mirror close-up panel with dual-layer rendering: base "
            "hand-inked Herman portrait (restrained 28yo eyes in heavy top-lid shadow, single pulsing `#8A2222` pager "
            "reflection over right shoulder) covered by a procedural damp-frost offscreen mask cleared via pointer/stick "
            "strokes. Track cleared pixel ratio across the central face+shoulder ROI and fire the beat automatically at 42%."
        ),
        "optimization_hack": (
            "Compute fog-clearance percentage on a downsampled `32x32` bitmask grid instead of scanning full canvas "
            "pixels — takes <0.02 ms per drag move."
        ),
        "pass_fail_gate": (
            "Player clears center of mirror via mouse, touch, or gamepad stick in 2-4 strokes; wet-glass audio responds "
            "smoothly to speed; beat logs cleanly without trapping the player."
        ),
    },
    {
        "page": 35,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Interaction 1.2 — The Iron Bed & Wet Wool Coat (Optional Quiet Beat)",
        "subtitle": "Grounded psychological detail for observant players — zero clue bloat, pure literary atmosphere.",
        "feel_mandate": (
            "Dry, unsentimental, human. Tapping the unmade iron bed shouldn't award 'XP' or a shiny key; it offers one "
            "terse, concrete sensory memory (a rust-stained spring creaking under a damp coat slept in since the Helga "
            "case closed) that makes Room 4A feel inhabited by a real 28-year-old man who never unpacks."
        ),
        "research_anchor": (
            "Disco Elysium and Kentucky Route Zero earn deep literary cult followings through quiet optional inspectables "
            "that respect the player's curiosity without stuffing the inventory with junk."
        ),
        "specs": [
            "Location: `X=3.2m, Z=-0.7m, Y=12.0m` inside Room 4A.",
            "Interaction Feel: No full-screen modal needed — triggers a gentle 250ms slight camera lean-in, procedural rusty iron bed-spring creak Web Audio cue + faint `'creak'` comic sound ring, and one tight italic monologue card (<= 22 words).",
            "Anti-Bloat Rule: Does NOT add unnecessary clutter to the Pocket Ledger Clue-Linking tab; records cleanly as an atmospheric line in the `Story Log`.",
            "Re-Inspect Variation: Interacting a second time yields a shorter 7-word dry line ('Still damp. Sleep can wait until dawn.') so repetition feels authored, never robotic.",
        ],
        "ai_master_prompt": (
            "IRON BED ENVIRONMENTAL BEAT DIRECTIVE: Wire `obj_iron_bed` at `(3.2, 12.0, -0.7)` to fire a non-modal "
            "focused monologue beat with procedural metallic spring-creak DSP synthesis (pitch-swept FM sine + spring "
            "rattle noise burst) and distinct first-inspect vs. repeat-inspect prose lines."
        ),
        "optimization_hack": (
            "Uses zero additional textures or modals — pure scene prop + 18 lines of DSP audio + 2 JSON text lines."
        ),
        "pass_fail_gate": (
            "Player can skip the Iron Bed entirely without blocking progression, or inspect it for immediate tactile "
            "audio + literary payoff."
        ),
    },
    {
        "page": 36,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Interaction 1.3 — The Desk: Razor-Scraped Slip & Top Drawer",
        "subtitle": "Two tactile tabs in one close-up: spotting the forged 22:10 harbor timestamp and inspecting the cracked 10:45 watch & .38.",
        "feel_mandate": (
            "Tactile, forensic, and weighted with steel and paper. On the blotter sits a damp harbor registry stub where "
            "someone physically scraped out a digit with a razor blade; pulling open the wooden top drawer reveals a "
            "wristwatch frozen at 10:45 beside a cold 4-round `.38` snub-nose resting on a folded cotton handkerchief."
        ),
        "research_anchor": (
            "Signalis and Return of the Obra Dinn show players love physically manipulating personal artifacts — spinning "
            "a revolver cylinder or tapping a watch crown makes an investigator's quiet readiness tangible without forcing "
            "arcade shootouts in Chapter 01."
        ),
        "specs": [
            "Tab 1 — `REGISTRY SLIP`: High-contrast ink close-up of Berth 14 Dock Slip #409. Moving the loupe/cursor over the ink smudge at `22:10` reveals razor-thinned paper fibers and an underlined `22:10` mismatch -> tap/click to circle in dry ink and log Clue #1: `[Razor-Scraped 22:10 Stub]`.",
            "Tab 2 — `TOP DRAWER` (Slide wooden drawer open with dry wood-on-wood scrape audio): Contains two tactile objects on folded white cotton — (a) Cracked wristwatch stopped at `10:45` (tap crown for faint jammed escapement tick + brief déjà vu line); (b) Cold `.38` revolver with 4 brass rims visible (drag/flick to spin cylinder with crisp 4-click steel ratchet audio — Herman checks the chambers and leaves it pocketed, establishing grounded restraint).",
            "No Arcade Gunplay Trap: Herman carries weight and capability without turning Chapter 01 into a shooting gallery; checking the `.38` is pure psychological characterization.",
            "Responsive Split Layout: On Steam Deck 800p / iPhone landscape, draw the tactile inspection canvas cleanly on the left (`55%`) and concise crisp editorial controls/notes on the right (`45%`).",
        ],
        "ai_master_prompt": (
            "DESK & TOP DRAWER CLOSE-UP DIRECTIVE: Build a dual-tab tactile inspection panel (`REGISTRY SLIP` / `TOP DRAWER`) "
            "with procedural wooden drawer slide sound, razor-scrape hotspot highlight at `22:10`, interactive cracked "
            "watch crown click, and physics-damped `.38` cylinder rotation driven by pointer drag or gamepad Right Stick "
            "with synchronized metallic pawl-click Web Audio ticks."
        ),
        "optimization_hack": (
            "Compose the Registry Slip, Watch dial, and `.38` cylinder from crisp vector canvas paths + 1 shared paper-grain "
            "tile — under 45 KB total yet infinitely sharp at 4K."
        ),
        "pass_fail_gate": (
            "Inspecting `22:10` logs Clue #1 cleanly; sliding to Top Drawer lets player both tap the watch crown and spin "
            "the `.38` cylinder with damped angular momentum and exact click-per-chamber audio."
        ),
    },
    {
        "page": 37,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Interaction 1.4 — Door 4A & Mr. Kowal's Boots (3-Turn Interrogation)",
        "subtitle": "Heavy knocks, shifting boot shadows under the door crack, and a tense 3-turn exchange where silence speaks loudest.",
        "feel_mandate": (
            "Claustrophobic tension through an inch-wide door crack. You never see Mr. Kowal's full face — only his "
            "wet leather boots shifting uneasily in the sliver of hallway light under Door 4A, and the brass peephole "
            "glinting when he leans in to mention the man in the harbor coat asking about Herman's mail."
        ),
        "research_anchor": (
            "Alfred Hitchcock & Max Payne tension principle: withholding an NPC's full face while animating concrete "
            "physical tells (shifting boot shadows, heavy breathing, muffled knock cadence) doubles suspense at 1/5th the "
            "character animation cost."
        ),
        "specs": [
            "Approach Trigger (`X >= 7.6m`): Heavy double knuckle-knock (`knock · knock`) spawns a crisp bone-white comic sound ring at Door 4A + tiny 0.05m camera micro-recoil + animated boot silhouettes shuffling under the 3D doorframe light slit.",
            "3-Turn Branching Interrogation: (Turn 1) Kowal demands back rent & drops that a stranger in a salt-crusted harbor coat paid cash to ask if Herman was home. Choices: `[1] Press him on the harbor coat`, `[2] Lie about leaving town`, `[3] [HOLD SILENCE]`. (Turn 2) Holding silence makes Kowal nervous — he admits the stranger lingered by Mailbox 4A and left an envelope sealed in red wax. (Turn 3) Final parting warning about a black sedan idling across the slushy street -> unlocks Door 4A chain latch (`clack-slide` metallic audio).",
            "Live Animated Doorway Portrait: 112x112px monochrome portrait frame shows the sliver of floor beneath Door 4A with Kowal's wet boots subtly shifting weight whenever he hesitates or lies.",
            "Consequence Tracking: Whether Herman spoke, lied, or held silence is recorded in `state.json` and alters both Nadia's radio reaction and the Chapter 01 Dossier summary.",
        ],
        "ai_master_prompt": (
            "DOOR 4A INTERROGATION DIRECTIVE: Implement the 3-turn Mr. Kowal dialogue tree at `X=8.8m`, paired with a "
            "live 60fps doorway-crack portrait canvas (animated shifting boot shadows + peephole glint), heavy wood-door "
            "knock DSP audio, explicit dashed `[HOLD SILENCE]` choices on Turns 1 and 2, and a physical 3D hinged Door 4A "
            "mesh that swings smoothly inward (`0 -> 78 deg`) with brass chain-unlatch foley once Kowal leaves."
        ),
        "optimization_hack": (
            "Animated boot silhouettes beneath a door crack + live procedural portrait require 0 full-body NPC rigging "
            "while creating the most memorable interrogation frame in Chapter 01."
        ),
        "pass_fail_gate": (
            "Verify all 3 dialogue turns + `[HOLD SILENCE]` path complete cleanly, Door 4A physically swings open in 3D "
            "space, and Herman can walk seamlessly through the open threshold onto the 4th-floor landing."
        ),
    },
    {
        "page": 38,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Zone 2A: The 4th-Floor Landing & Swinging Bare Bulb",
        "subtitle": "Y = 12.0m — Crossing the threshold into cold draft frost, real pendulum light cones, and cast banister shadows.",
        "feel_mandate": (
            "Stepping out of Room 4A should bring an immediate temperature drop. The warm tungsten glow of Herman's desk "
            "falls behind him; ahead sits a narrow, echoing plaster corridor lit by one naked 40W bulb swinging gently "
            "in the stairwell draft, raking long black iron-banister bars across the floor and Herman's wool coat."
        ),
        "research_anchor": (
            "Dynamic real-time moving shadows (Inside, Inscryption, The Third Man) instantly tell the player's eye this "
            "is a living 3D space rather than a painted 2D backdrop."
        ),
        "specs": [
            "Threshold Transition (`X=9.0m, Y=12.0m`): Acoustic crossfade smoothly introduces `0.28` concrete stairwell slapback reverb + cold low stairwell draft hum; CLUT Band D draft frost motes drift horizontally from the open stairwell shaft.",
            "Swinging Bare Bulb Rig (`X=11.4m, Y=14.6m, Z=0.0m`): Real 3D pendulum point/spot light oscillating gently (`±5.5 deg`, 4.8s period, calmed under `prefers-reduced-motion`) with a feathered CLUT Band C halation aura and live shadow map projecting crisp moving banister shadows across Herman's cutout.",
            "Environmental Storytelling: Damp wet bootprints left by Mr. Kowal's stranger lead right past the wall phone and vanish down the first flight of stairs.",
            "Audio Hook: As Herman passes `X=10.8m`, the wall-mounted rotary telephone ahead gives two sharp metallic rings (`ring · ring` comic sound rings) — then cuts dead before the third ring.",
        ],
        "ai_master_prompt": (
            "4F LANDING LIGHTING DIRECTIVE: Place a real shadow-casting Three.js SpotLight mounted to a softly swinging "
            "cord mesh at `(11.4, 14.6, 0.0)` pointing down through the stairwell railing geometry. Enable real-time shadow "
            "projection onto Herman's upright paper cutout and landing floor, paired with CLUT Band C feathered radial "
            "halation and Band D drifting frost motes."
        ),
        "optimization_hack": (
            "Share ONE single `1024x1024` shadow map across the 4F hanging bulb and stairwell cage lamp, smoothly handing "
            "ownership as Herman descends past `Y=7.5m`."
        ),
        "pass_fail_gate": (
            "Stand Herman at `X=11.5m`: shadows cast by Herman and the stairwell banister visibly sway in opposite phase "
            "to the hanging bulb cord at locked 60fps."
        ),
    },
    {
        "page": 39,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Interaction 2.1 — The Rotary Wall Telephone & Hidden `|||` Tally",
        "subtitle": "Drag-to-lift Bakelite cradle revealing 3 oxblood wax scratches and an anonymous dead-wire warning from Berth 14.",
        "feel_mandate": (
            "Uncanny and physical. Lifting the heavy black Bakelite receiver off its cradle physically uncovers something "
            "nobody noticed behind it: three short vertical marks (`|||`) scratched into the damp plaster in dried red wax. "
            "On the line, beneath 60Hz dead-wire hum and a faint harbor crane winch bell, a quiet voice asks why Herman is late."
        ),
        "research_anchor": (
            "Environmental discovery through physical manipulation (lifting an object to see what was hidden underneath) "
            "delivers one of the highest 'aha!' dopamine moments in detective games."
        ),
        "specs": [
            "Tactile Lift Mechanic: Close-up vertical Bakelite rotary phone panel. Player drags the curved handset upward (mouse, touch, or gamepad Right Stick up) against subtle cord weight -> at `>= 65%` lift, mechanical cradle switch snaps (`clack-ting!` Web Audio) revealing three jagged oxblood wax tally marks (`|||`) carved into the plaster directly behind the receiver!",
            "2-Turn Dead-Wire Caller Scene: Live animated portrait shows a trembling 60Hz copper wire vibrating behind `|||`. Background audio subtly carries Berth 14 Crane 04's iron winch bell! Caller delivers a terse warning ('The harbor shift changed at 22:10, Herman. Don't take the lighted street.') -> Choices: `[1] 'Who gave you this floor number?'`, `[2] 'I hear Crane 04's winch behind you.'`, `[3] [HOLD SILENCE]`.",
            "Clue Payoff: Logs `[Wall Phone ||| Wax Tally]` + `[Crane Winch on Dead Line]` into Pocket Ledger; choosing `[2]` forces the caller to hang up sharply (`click — flat dial tone`), confirming the call came directly from Berth 14.",
            "Cradle Set-Down: Hanging up snaps the receiver cleanly back with heavy Bakelite clunk and returns smoothly to the 4F landing.",
        ],
        "ai_master_prompt": (
            "ROTARY WALL PHONE DIRECTIVE: Build the tactile drag-to-lift rotary telephone inspection panel (`380x420` "
            "scaled). As handset Y-offset rises, progressively unmask the three `#8A2222` wax tally scratches behind the "
            "cradle with crisp plaster crosshatching, fire the mechanical cradle switch snap at 65%, and launch the 2-turn "
            "dead-wire dialogue layered with subtle filtered 60Hz hum + distant iron winch bell audio."
        ),
        "optimization_hack": (
            "Procedural Bakelite rotary dial + coiled cord catenary curve + wax tally strokes render in pure canvas/WebGL "
            "vectors (<12 KB code) with 60fps cord physics."
        ),
        "pass_fail_gate": (
            "Lift handset via mouse drag, touch, and gamepad stick -> verify `|||` marks stay cleanly hidden until lifted, "
            "reveal sharply in oxblood `#8A2222`, and zero ghost badges linger after closing."
        ),
    },
    {
        "page": 40,
        "part": "PART IV — SPATIAL MAP & WALKTHROUGH (ZONES 1 & 2)",
        "title": "Zone 2B: Physically Climbing Down the 4-Flight Concrete Stairwell",
        "subtitle": "Y = 12.0m -> 0.0m — The signature trailer set-piece: 54 real 3D stair steps, zigzag Z-depth, and echoing footsteps.",
        "feel_mandate": (
            "THIS is the moment that blows away flat 2D side-scrollers and convinces every Steam player they are playing "
            "a million-dollar indie gem. No teleport, no fade-to-black: Herman steps onto Flight 4, physically descends "
            "step-by-step past wrought-iron balusters, pivots smoothly at each switchback landing, passes BEHIND foreground "
            "railings on rear flights and IN FRONT on near flights, as echoing footsteps reverberate down four cold stories."
        ),
        "research_anchor": (
            "Directly fulfills the core spatial overhaul demand ('You see stairs? It should be able to actually climb them "
            "— Don't Starve Together meets cutaway 3D'). Real multi-flight stair traversal creates unforgettable spatial "
            "memory and serves as Frame 0–3 of the Steam storefront trailer."
        ),
        "specs": [
            "4 Connected Zigzag Flights (`54` Instanced Concrete Steps): Flight 4 (`Y 12.0->9.0m`, `Z=+0.7m` foreground right-going), Switchback 3F (`X=21.2m, Y=9.0m`, 180 deg pivot), Flight 3 (`Y 9.0->6.0m`, `Z=-1.2m` rear left-going BEHIND the iron banister!), Switchback 2F (`X=15.4m, Y=6.0m`, cracked hallway window showing falling snow outside), Flight 2 (`Y 6.0->3.0m`, `Z=+0.7m`), Switchback 1F (`X=21.2m, Y=3.0m`, first faint red glow rising from the vestibule below!), Flight 1 (`Y 3.0->0.0m`, `Z=-0.4m` descending straight into Ground Vestibule).",
            "Bi-Directional Freedom: Player can walk DOWN or climb back UP any flight seamlessly using Left/Right or Up/Down input — zero invisible one-way doors locking them out.",
            "Cinematic Elevation Framing: Camera glides smoothly downward along `Y`, slightly widening distance (`Z=13.4m`) so the player sees two full flights above and below simultaneously; Sobel outlines ink every single concrete tread edge and iron baluster bar.",
            "Acoustic & Psychological Escalation: Concrete footsteps echo with dual slapback taps (`78ms` & `155ms`); passing the 2F cracked window lets harbor wind hiss louder; reaching 1F Switchback introduces the faint `120Hz` electrical hum of the red vestibule exit bulb below.",
        ],
        "ai_master_prompt": (
            "CLIMBABLE 4-FLIGHT STAIRWELL DIRECTIVE: Construct the continuous 4-flight zigzag concrete stairwell connecting "
            "`(14.5, 12.0, 0.7)` to `(22.5, 0.0, 0.0)` using 1 `InstancedMesh` for all 54 beveled treads (`0.22m` rise, "
            "`0.30m` run) and 1 `InstancedMesh` for all 120 wrought-iron balusters. Bind Herman's locomotion to the "
            "bidirectional stairwell spline with quantized tread-settle motion, bent-knee stair sprites, automatic Z-layer "
            "switching behind/in-front of railings on alternating flights, and concrete slapback echo per step."
        ),
        "optimization_hack": (
            "54 concrete steps + 120 iron balusters = ONLY 2 GPU draw calls total via `THREE.InstancedMesh`, using <6 KB "
            "of instance transform matrices."
        ),
        "pass_fail_gate": (
            "Walk Herman continuously from Room 4A (`Y=12.0m`) down all 4 flights to Vestibule (`Y=0.0m`) and climb back "
            "up 1 flight: zero teleport fades, smooth Z-occlusion behind railings on Flight 3, locked 60fps throughout."
        ),
    },
]
