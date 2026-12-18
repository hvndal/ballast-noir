"""Authored Pages 31–60 (Parts VI–X) of the BALLAST Level 1 Visual Direction Bible.

Covers Editorial Typography & Readability, Interactions / One-Way Clicks /
User Interference / Accessibility, 35mm Camera Choreography & Motion Curves,
Visual Storytelling, and Executable Production Prompts + QA Roadmap.
"""

PAGES_31_60 = {
    31: {
        "kicker": "PART VI · ZERO-CDN 3-VOICE EDITORIAL FONT STACK",
        "core_directive": "Typography IS half of the graphic-novel aesthetic. Pair three distinct native editorial voices — Literary Book Serif for spoken dialogue and Herman's voice, Wide-Tracked Archival Sans for timecodes and HUD stamps, and Mechanical Monospace for physical harbor registry paperwork — with zero external font downloads.",
        "design_principles": [
            {
                "heading": "Voice 1 — Literary Serif (Georgia / New York / Baskerville)",
                "detail": "Used exclusively for spoken lines, Herman's inner voice, reply choices, and the Cold-Open Prologue. High x-height and crisp bracketed serifs feel printed in a 1960s Criterion booklet and stay effortless to read at 14px–17px on Retina iPhones."
            },
            {
                "heading": "Voice 2 — Archival Geometric Sans (-apple-system / Helvetica Neue)",
                "detail": "Used strictly uppercase with generous tracking (`1.7px–3.5px`) for cinema timecodes (`10:45 PM`), speaker headers (`NADIA KOWALSKI · BELT RADIO CH. 6`), Story Leads, and 35mm splice warnings."
            },
            {
                "heading": "Voice 3 — Registry Typewriter Monospace (Courier New)",
                "detail": "Reserved exclusively for physical in-world paperwork inside the Desk Registry Slip, Pocket Ledger clues, and Berth 14 crane stamps — creating immediate tactile separation between lived speech and cold bureaucracy."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Dialogue / Story Font", "value": 'Georgia, "Times New Roman", serif (zero FOUT/network delay)'},
                {"key": "HUD / Stamp Font", "value": '-apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif'},
                {"key": "Paperwork Font", "value": '"Courier New", Courier, monospace (10.5–11px dark carbon)'},
                {"key": "External Font Requests", "value": "0 (instant first-paint, 100% offline iOS PWA safe)"}
            ],
            "implementation_notes": "Keep optical letter-spacing tight (`0px`) on Georgia body prose so words flow smoothly, while opening letter-spacing (`1.8px–3.5px`) strictly on all-caps Sans labels."
        },
        "anti_patterns": [
            "Using kitschy 'detective comic' display fonts or distressed grunge typefaces that wreck legibility on 6-inch phone screens.",
            "Loading Google Fonts over HTTPS when the game must pass zero-external-URL offline PWA audits."
        ],
        "executable_prompt": "EDITORIAL FONT STACK SPEC: Use zero external web fonts. Assign Georgia serif exclusively to dialogue, narration, and player choices; uppercase wide-tracked (-apple-system / Helvetica Neue, 1.8–3.2px tracking) to HUD chrome, speaker plates, and Story Leads; and Courier New monospace strictly to physical registry paperwork and Pocket Ledger clue stamps."
    },
    32: {
        "kicker": "PART VI · RESPONSIVE TYPE SCALE & WCAG AAA CONTRAST",
        "core_directive": "Every word of story must be readable in a glance on a moving train in bright daylight or a dark bedroom at midnight. Enforce WCAG AAA contrast (`>= 12:1`), comfortable 45–68 character line lengths, and dedicated responsive breakpoints across desktop, iPhone landscape, and iPhone portrait.",
        "design_principles": [
            {
                "heading": "No Squinting — Generous Reading Sizes",
                "detail": "Dialogue prose renders at `16.5px / 1.58` on desktop (`14px / 1.44` iPhone landscape, `12.5px / 1.42` narrow portrait). Reply choices render at `14px` desktop (`12.2px` landscape) with crisp uppercase choice tags (`[1] INTERRUPT`, `[2] PRESS HER`, `[3] HOLD SILENCE`). Bottom cinema subtitles render at `15px / 1.52`."
            },
            {
                "heading": "Warm Ivory on Deep Matte Obsidian (Zero Halation Burn)",
                "detail": "Pure `#FFFFFF` on `#000000` causes astigmatic eye-halation during dark-room reading. Set primary story text to warm archival ivory `#FAF7F0` on `#080808` (contrast ratio `18.3:1` — well above WCAG AAA `7:1` while staying soft on the eyes)."
            },
            {
                "heading": "Optimal 55-Character Measure",
                "detail": "Constrain the dialogue text column inside `min(94%, 800px)` minus the 94px left portrait plate so prose wraps cleanly at 52–68 characters per line — never sprawling edge-to-edge across ultrawide monitors."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Primary Prose Contrast", "value": "#FAF7F0 on #080808 (18.3:1 WCAG AAA)"},
                {"key": "Speaker Header Contrast", "value": "#D44A4A on #080808 (5.1:1 crisp oxblood accent)"},
                {"key": "Dialogue Size Ladder", "value": "16.5px desktop -> 14px iPhone landscape -> 12.5px portrait"},
                {"key": "Line Measure Target", "value": "52–68 characters per line (leading 1.52–1.58)"}
            ],
            "implementation_notes": "Use explicit dark backing (`rgba(8, 8, 8, 0.96)`) behind all dialogue and subtitle boxes so bright white snow on the Snowbound Curb NEVER bleeds through behind light text."
        },
        "anti_patterns": [
            "Printing light gray `#777` text over transparent backgrounds on top of bright snow art.",
            "Cramming 11px body dialogue into tiny modal boxes that force players to squint on phones."
        ],
        "executable_prompt": "TYPOGRAPHY & CONTRAST SPEC: Render dialogue prose in #FAF7F0 warm ivory on rgba(8,8,8,0.96) matte obsidian (18.3:1 contrast) at 16.5px/1.58 desktop, 14px/1.44 iPhone landscape, and 12.5px/1.42 portrait. Constrain line length to 52–68 characters and never let bright snow or window art lower text contrast."
    },
    33: {
        "kicker": "PART VI · GRAPHIC-NOVEL DIALOGUE STAGE & PORTRAITS",
        "core_directive": "Dialogue is the beating heart of BALLAST — elevate it from a floating web popup into a dramatic lower-third graphic-novel panel anchored by a monochrome speaker portrait plate, clean choice grid, and simultaneous 35mm cinema letterbox push-in.",
        "design_principles": [
            {
                "heading": "Asymmetric Portrait-Left Framing",
                "detail": "Anchor a crisp `94×118px` monochrome ink portrait canvas on the left (`68×86px` iPhone landscape; auto-collapsed under `< 480px` narrow portrait to maximize prose width) with a 4px oxblood corner tab and subtle radial lens vignette. Herman displays his shadowed mirror gaze; Kowal displays Door 4A's brass peephole and light crack; Wall Phone displays the Bakelite receiver and `|||` wax marks; Nadia displays the cracked harbor radio grille."
            },
            {
                "heading": "Zero Competing UI Layers",
                "detail": "Opening `#dialogue-box` toggles `.in-dialogue` on `#viewport`, smoothly fading out bottom subtitles, walk pads, and world labels while pushing the 35mm camera gently in (`1.0x -> 1.055x`) with soft 16px cinema letterbox bars."
            },
            {
                "heading": "Multi-Turn Graphic-Novel Rhythm",
                "detail": "Every major character encounter runs 2–3 dramatic beats (`SCENE 1 / 3 -> SCENE 2 / 3 -> SCENE 3 / 3`) so conversations breathe, escalate, react dynamically to your tone or clues, and reveal genuine investigative leads."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Dialogue Panel Width", "value": "min(94%, 800px) anchored bottom: 16px (8px landscape)"},
                {"key": "Portrait Plate Canvas", "value": "188×236 Retina backing (94×118 CSS desktop, 68×86 landscape)"},
                {"key": "Choice Grid Layout", "value": "auto-fit minmax(220px, 1fr) desktop · 2-col landscape · 1-col portrait"},
                {"key": "Cinema Framing Hook", "value": "Simultaneous 1.055× focal zoom + 16px black letterbox bars"}
            ],
            "implementation_notes": "Color-code choice intent subtly via border grammar: standard measured replies use `#4D4A43` ash ink, sharp interruptions/deductions use `#A42E2E` oxblood, and silence choices use dashed `#6B675E` borders."
        },
        "anti_patterns": [
            "Leaving the top-left exploration tutorial caption visible while a dialogue box opens below it.",
            "Writing 1-line throwaway NPC barks instead of reactive multi-beat dramatic scenes."
        ],
        "executable_prompt": "GRAPHIC-NOVEL DIALOGUE STAGE SPEC: Build a lower-third cinema dialogue panel (min(94%, 800px)) featuring a left-anchored 94x118 Retina monochrome portrait canvas, uppercase oxblood speaker & beat-counter header, generous serif prose, and a clean bordered choice grid distinguishing measured, interrupt/deduction (oxblood), and silence (dashed) replies. Auto-hide all exploration HUD while open."
    },
    34: {
        "kicker": "PART VI · TYPEWRITER INK-CADENCE & ZERO-RUSH READING",
        "core_directive": "Players must NEVER have a sentence ripped off the screen before they finish reading. Replace stressful auto-expiring timers with a crisp typewriter ink-cadence reveal that waits patiently for player choice — with instant 1-tap or Spacebar reveal for fast readers.",
        "design_principles": [
            {
                "heading": "52 Chars/Sec Rhythmic Ink Reveal",
                "detail": "Reveal dialogue characters smoothly at ~52 chars/sec (~2.2 seconds for a sharp 20-word noir line) so prose arrives with measured spoken weight rather than dumping a cold wall of text instantaneously."
            },
            {
                "heading": "Instant Skip Without Accidental Pick",
                "detail": "Tapping the dialogue line, clicking any choice button while typing, or pressing `Space`/`Enter` completes the full sentence immediately (`finishDialogueTyping()`) WITHOUT accidentally firing a choice on the first tap — preventing accidental misclicks on mobile touchscreens."
            },
            {
                "heading": "Zero Auto-Dismiss Stress",
                "detail": "Keep choice buttons softly dimmed (`opacity: 0.45`) only during the 1.5s–2s typing reveal, then snap to crisp 100% contrast and wait indefinitely until the player decides. Reading noir should feel meditative and tense by craft, never frantic by countdown."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Typewriter Velocity", "value": "52 characters / second (auto-instant in headless audit mode)"},
                {"key": "Accidental-Click Guard", "value": "First click/key during typing finishes text; second selects"},
                {"key": "Auto-Close Timer", "value": "NONE (100% player-paced reading)"},
                {"key": "Keyboard Quick Picks", "value": "Keys [1]–[4] select choices; [Space]/[Enter] skips reveal"}
            ],
            "implementation_notes": "Every line displayed in dialogue or bottom subtitles is automatically archived via `recordStory(speaker, text)` into the Ledger's `Story Log` tab so players can revisit any clue-heavy line later."
        },
        "anti_patterns": [
            "Using a 7-second countdown bar that auto-closes dialogue while a phone user is still reading the second sentence.",
            "Playing loud mechanical typewriter clacks on every single character — grows irritating within 10 seconds."
        ],
        "executable_prompt": "PLAYER-PACED TYPEWRITER SPEC: Reveal dialogue prose at 52 chars/sec with zero auto-expiring countdowns. Protect players from accidental mis-taps by having the first tap/Space during typing finish the sentence cleanly before choice selection activates. Archive every spoken beat and player choice automatically into the Ledger Story Log."
    },
    35: {
        "kicker": "PART VI · SILENCE AS VISUAL & TYPOGRAPHIC GRAMMAR",
        "core_directive": "In pure European and Japanese noir, saying nothing is the sharpest weapon in the room. Make `[HOLD SILENCE]` an iconic, visually distinct typographic and audio-visual ritual rather than an accidental timeout.",
        "design_principles": [
            {
                "heading": "Dashed-Border Silence Card Grammar",
                "detail": "Whenever silence can rattle an interlocutor (Mr. Kowal through Door 4A, listening to Crane 04's winch bell on the Dead Wire, letting winter wind cross Nadia's mic), render an explicit dashed-border option (`border-style: dashed; border-color: #6B675E`) labeled `[HOLD SILENCE]` — signaling restraint visually."
            },
            {
                "heading": "Sensory Reward for Restraint",
                "detail": "Choosing silence triggers a low solo cello sustain (`C2 65.41Hz`), slightly deepens the 35mm letterbox vignette, and unlocks exclusive character slips (Kowal admitting Katja's brass tag/red wax in Box 4A; catching Crane 04's winch clang on the hallway phone; earning Nadia's quiet trust)."
            },
            {
                "heading": "Dossier Psychological Reflection",
                "detail": "Track Herman's conversational posture (`INTERRUPTED`, `QUIET REPLY`, `KEPT SILENCE`, `22:10 DEDUCTION`) and print it cleanly in the Chapter 01 End Dossier — rewarding distinct psychological playstyles without cheesy morality meters."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Silence Card Style", "value": "1.5px dashed #6B675E -> hover solid #EAE6DD on #262522"},
                {"key": "Acoustic Signature", "value": "Solo bowed cello sustain (65.41 Hz / 73.42 Hz, 4.4s decay)"},
                {"key": "Story Log Notation", "value": "HERMAN: (Holds silence.)"},
                {"key": "Exclusive Clues Unlocked", "value": "Canal House Envelope Reveal · Crane 04 Winch Bell Audio"}
            ],
            "implementation_notes": "Never label silence as 'Passive' or 'Weak' — frame it in sharp concrete phrasing (*'Say nothing. Let the quiet press on them.'* or *'Hold the earpiece tight and listen to the background noise.'*)."
        },
        "anti_patterns": [
            "Using Paragon/Renegade blue-and-red morality bars.",
            "Making silence a dead-end empty response instead of an active psychological pressure tactic."
        ],
        "executable_prompt": "SILENCE GRAMMAR SPEC: Present silence as an intentional, dashed-border choice card ([HOLD SILENCE]) across major Level 1 conversations. Pair silence picks with a low solo bowed cello sustain and reward restraint with exclusive psychological reveals and environmental clues."
    },
    36: {
        "kicker": "PART VI · DIEGETIC ONOMATOPOEIA & VISUAL SOUND RINGS",
        "core_directive": "Over 60% of iOS mobile sessions happen on silent/muted phones. Borrow Mark of the Ninja's and Sin City's graphic sound language: every crucial sound ripples visibly across the ink canvas as concentric expanding rings paired with crisp italic serif comic cues.",
        "design_principles": [
            {
                "heading": "Dual-Color Acoustic Classification",
                "detail": "Neutral environmental sounds emit crisp paper-white double ink rings (`rgba(236,232,224,0.72)`): brisk footsteps (r=42px, no text), radiator `'clank'` (r=95px), iron bed `'creak'` (r=76px), distant harbor `'foghorn'` off Berth 14 cranes (r=175px). Narrative alerts & threats emit bold 2.1px oxblood crimson rings (`rgba(196,46,46,0.85)`): Door 4A `'knock'`, hallway wall phone `'ring'`, and vestibule red exit bulb `'buzz'`."
            },
            {
                "heading": "Graphic-Novel Italic Cue Tags",
                "detail": "Anchor the lowercase italic Georgia word (`knock`, `ring`, `buzz`, `foghorn`, `creak`) neatly on the upper-right arc of the expanding ring inside a razor-tight matte obsidian pill (`rgba(8,8,8,0.82)`) so it stays 100% legible over bright plaster or snow."
            },
            {
                "heading": "Zero Audio Dependency",
                "detail": "Fire `emitSoundRing()` BEFORE checking `if (!soundOn) return;` inside every audio function so muted players still FEEL the two hallway rings, the exit-bulb buzz warning, and the distant harbor foghorn!"
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Ring Expansion Rate", "value": "maxR × 1.45 px/s · dual concentric ring (1.0× and 0.66×)"},
                {"key": "Neutral vs Alert Ink", "value": "Paper ivory 1.25px vs Oxblood #C42E2E 2.1px"},
                {"key": "Typography Tag", "value": "italic 600 11px Georgia on rgba(8,8,8,0.82) backing"},
                {"key": "Muted Play Parity", "value": "100% of stealth & story audio cues mirrored visually"}
            ],
            "implementation_notes": "Keep maximum concurrent sound rings <= 8 and fade alpha smoothly to 0 as radius reaches maxR so the frame never feels cluttered like an arcade bullet-hell."
        },
        "anti_patterns": [
            "Oversized yellow comic-book 'BAM!!' / 'KRAAK!!' bursts that break mature European noir tone.",
            "Gating visual sound rings behind `if (soundOn)` — defeats accessibility for muted iPhone users."
        ],
        "executable_prompt": "DIEGETIC SOUND-RING SPEC: Emit concentric ink rings with small lowercase italic Georgia tags ('knock', 'ring', 'buzz', 'clank', 'creak', 'foghorn') directly from world sound origins — ivory for ambience, 2.1px oxblood for threats/story alerts — firing unconditionally even when mobile audio is muted."
    },
    37: {
        "kicker": "PART VII · MULTI-MODAL iOS & DESKTOP CONTROL UNITY",
        "core_directive": "Controls must feel immediately unmistakable on second zero without forcing the user to pick a control mode. Unify tactile on-screen Hold Pads, Direct Floor Tap/Drag-Pace Tether, and Desktop Keyboard into one frictionless locomotion layer.",
        "design_principles": [
            {
                "heading": "Three Effortless Input Paths Working Together",
                "detail": "(1) Hold-to-Walk Pads (`‹`, `›`, `CREEP` bottom-left) + Dynamic Context Action (`EXAMINE [E]` bottom-right) for instant video-game thumb control. (2) Direct Floor Tap & Drag-Pace Tether anywhere on the canvas (tap near = creep quietly; tap/drag far = brisk walk; tap any object = auto-walk & interact, visualized by a hairline dashed floor tether). (3) Desktop Keyboard (`A/D` or `←/→`, `Shift` creep, `E`/`Space` interact, `N` Ledger, `1–4` dialogue)."
            },
            {
                "heading": "Instant Input Priority Handoff",
                "detail": "Pressing a directional pad or keyboard arrow immediately cancels any active `walkTargetX` auto-walk so Herman never fights the player's thumb. Releasing a pad stops Herman smoothly within 140ms."
            },
            {
                "heading": "Pointer-Capture & Edge-Release Safety",
                "detail": "Bind `pointerup`, `pointerleave`, `pointercancel`, and global `window.pointerup` cleanup on hold buttons so sliding a thumb off the screen edge NEVER leaves Herman stuck walking forever."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Hold Pad Minimum Size", "value": "44×38 px desktop/landscape · 28×26 px narrow portrait"},
                {"key": "Direct Drag Creep Zone", "value": "Drag distance < 105 px from Herman -> silent creep (92 px/s)"},
                {"key": "Floor Ripple Feedback", "value": "Ivory elliptical ink ripple on floor tap; crimson ripple on object tap"},
                {"key": "Keyboard Map", "value": "A/D/Arrows move · Shift creep · E/Space act · N Ledger · 1–4 reply"}
            ],
            "implementation_notes": "Stop event propagation (`e.stopPropagation()`) on all `#game-controls` buttons so tapping `‹`, `›`, or `EXAMINE` never accidentally triggers a canvas floor tap underneath."
        },
        "anti_patterns": [
            "Forcing players to use ONLY tap-to-walk (feels passive like a point-and-click slideshow) OR ONLY tiny arcade buttons.",
            "Failing to clear held movement flags when a dialogue or modal opens (causes Herman to walk during cutscenes)."
        ],
        "executable_prompt": "MULTI-MODAL CONTROL SPEC: Unify bottom-left translucent ‹ / › hold pads + CREEP toggle, bottom-right dynamic Context Action button, direct canvas tap/drag-pace floor tether with elliptical ink ripples, and full A/D/Shift/E/N/1-4 keyboard support. Cancel auto-walk immediately on manual input and bind pointercancel/window pointerup to prevent stuck movement."
    },
    38: {
        "kicker": "PART VII · ONE-WAY CLICKS, THRESHOLDS & STORY GRAVITY",
        "core_directive": "Interactive graphic novels earn dramatic weight through deliberate 'one-way clicks' — irreversible tactile thresholds where committing an action physically alters the world, permanently changes a prop, or locks a narrative branch without ever creating frustrating soft-locks.",
        "design_principles": [
            {
                "heading": "Physical Irreversibility on Key Props",
                "detail": "Once Herman tears open the oxblood wax seal on Box 4A's envelope, the seal stays visibly torn and Nadia's slip remains pulled out on future inspections. Once Herman clears steam off the mirror, the wiped glass stays clear. Once Herman confirms the `22:10` deduction in red ink, the red stamp stays inked permanently in the Ledger."
            },
            {
                "heading": "Threshold Commit Points With Clear Telegraphing",
                "detail": "Walking right past Door 4A (x > 815) commits the Mr. Kowal confrontation. Stepping past the propped street door onto the curb commits Nadia's Belt Radio dispatch. Walking past the coughing stray dog beyond x > 2940 commits the Chapter 01 Berth 14 cinema exit walk."
            },
            {
                "heading": "No-Soft-Lock Safety Invariant",
                "detail": "One-way narrative clicks NEVER break completion. Whether Herman interrupts Kowal, stays silent, skips optional Room 4A props, or links the `22:10` slips before reaching the curb, Level 1 ALWAYS resolves cleanly into a tailored Berth 14 finale reflecting what he uncovered."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Irreversible World States", "value": "mirrorCleared, landlordDone, phoneStoryDone, envOpened, caseDeduced, nadiaCalled"},
                {"key": "Commit Visual Feedback", "value": "Micro-recoil pulse + haptic tap + instant autosave to localStorage"},
                {"key": "Soft-Lock Risk", "value": "0% (bidirectional stairwell + guaranteed Berth 14 path)"},
                {"key": "Choice Permanence", "value": "Logged in Chapter 01 End Dossier & carried into Chapter 02 save"}
            ],
            "implementation_notes": "Trigger `saveProgress()` immediately at every one-way milestone so closing Safari mid-chapter preserves irreversible world changes accurately."
        },
        "anti_patterns": [
            "Adding 'Are you sure you want to tear this envelope? [Yes] [No]' confirmation popups that destroy noir immersion.",
            "Resetting torn envelopes or wiped mirrors back to untouched state every time the player re-opens them."
        ],
        "executable_prompt": "ONE-WAY CLICK & COMMIT SPEC: Design key Level 1 actions (wiping the mirror, tearing Box 4A's wax seal, linking the 22:10 red-ink deduction, confronting Kowal, stepping onto the snow curb) as permanent, irreversible physical state changes persisted immediately to localStorage — reinforced by haptic recoil and audio cues, with zero immersion-breaking confirmation popups and zero soft-locks."
    },
    39: {
        "kicker": "PART VII · USER INTERFERENCE & TACTILE AGENCY",
        "core_directive": "Differentiate BALLAST from passive visual novels by letting the user physically INTERFERE with moments in progress — interrupting speakers mid-sentence, physically manipulating props with drag gestures, timing stealth concealment against live headlights, and cross-referencing contradictions.",
        "design_principles": [
            {
                "heading": "Conversational Interference (Interrupt vs. Silence)",
                "detail": "Let Herman cut directly across Mr. Kowal's threat or Nadia's banter with oxblood-bordered `[INTERRUPT]` options, press for buried details, confront Nadia with a player-assembled `[22:10 DEDUCTION]`, or exert cold `[HOLD SILENCE]` pressure."
            },
            {
                "heading": "Direct-Manipulation Tactile Gestures",
                "detail": "Every Zone 1–3 close-up demands a distinct physical hand gesture rather than repetitive 'Next' clicks: circular/sweeping finger rub (Mirror Steam), precise tap-to-flag contradiction (Desk Registry Slip), dual discrete mechanical taps (Top Drawer Watch & `.38` Cylinder spin), vertical upward lift (Wall Phone Receiver), and horizontal tear drag (Box 4A Wax Seal)."
            },
            {
                "heading": "Spatial Stealth Interference",
                "detail": "In the Ground Vestibule, the environment actively intrudes on Herman: the red bulb surges and an unmarked sedan sweeps the glass — forcing the player to physically pull Herman left into the stairwell shadow before the headlight cone crosses x=2195."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Distinct Interaction Verbs", "value": "7 verbs: Walk/Creep, Wipe, Flag, Spin/Tick, Lift, Tear, Link Clues, Shadow Hide"},
                {"key": "Gesture Variety Rule", "value": "No two consecutive close-up props repeat the exact same touch gesture"},
                {"key": "Sedan Detection Window", "value": "herman.x >= 2195 during sedanTimer 0.55s–2.50s"},
                {"key": "Deduction Payoff Hook", "value": "Player-linked 22:10 pair unlocks exclusive Nadia option + Berth 14 coal steps"}
            ],
            "implementation_notes": "Always display a minimal 4-word diegetic gesture prompt inside tactile panels (`▲ DRAG HANDSET UP`, `DRAG RIGHT TO TEAR SEAL →`) that fades cleanly away the moment the user starts dragging."
        },
        "anti_patterns": [
            "Repeating identical 'Click OK to inspect' modal dialogs for every object in the room.",
            "Hiding interactive drag affordances with zero visual cue on mobile touchscreens."
        ],
        "executable_prompt": "USER INTERFERENCE SPEC: Ensure every major Level 1 beat features a distinct tactile or narrative interference mechanic — conversational interruption vs silence, finger steam-wipe, document contradiction tap, .38 cylinder spin, upward handset drag, horizontal wax-seal tear, 2-tap clue linking, and real-time shadow concealment during the headlight sweep."
    },
    40: {
        "kicker": "PART VII · ZERO-FRICTION 35MM FILM-SPLICE REWIND",
        "core_directive": "Getting caught in the unmarked sedan's headlights must NEVER dump the player onto an immersion-breaking 'YOU DIED / GAME OVER' menu. Instead, splice the 35mm celluloid strip backward in 0.88 seconds — turning failure itself into a haunting Katana-ZERO-style déjà vu motif.",
        "design_principles": [
            {
                "heading": "Authentic 35mm Archival Celluloid VFX (Zero Neon Glitch)",
                "detail": "Reject clichés like RGB chromatic-aberration VHS static. For 0.88 seconds, render black cinema film-gate borders with rapidly scrolling white sprocket perforations (56px wide left/right), a 2-frame overexposed negative emulsion flash (`0.52s–0.72s`), 6 jittering vertical cellulose emulsion scratches, a crisp centered oxblood stamp (`◀◀ 35MM SPLICE — REWINDING`), and a mechanical projector shutter snap."
            },
            {
                "heading": "Instant Spatial Reset (Zero Tedious Backtracking)",
                "detail": "At the 420ms midpoint flash, quietly reset Herman 270px back to the safe vestibule threshold (`x = 1835`), re-arm `sedanPhase = 'warning'` (`timer = 0.2s`), and drop one dry inner-voice nudge: *'Not like that. Pull back into the stairwell shadow until the headlights clear the glass.'*"
            },
            {
                "heading": "Thematic Reinforcement",
                "detail": "Because Herman already feels this winter night has happened before, the 35mm film-splice rewind fuses game mechanics directly into psychological narrative."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Total Rewind Duration", "value": "880 ms (420ms snap-back midpoint · zero loading screen)"},
                {"key": "Sprocket Perforation Spec", "value": "56px matte black rails · 26×18px ivory holes scrolling 900px/s"},
                {"key": "Negative Emulsion Flash", "value": "rgba(240, 238, 232, 0.38) window 0.52s–0.72s"},
                {"key": "Haptic + Audio Signature", "value": "3.2px micro-recoil + 28ms vibrate + mechanical shutter splice sound"}
            ],
            "implementation_notes": "Respect `@media (prefers-reduced-motion: reduce)` by skipping the bright negative flash and scrolling sprocket flicker while retaining a clean 500ms matte cross-fade back to x=1835."
        },
        "anti_patterns": [
            "Using rainbow RGB VHS glitch shaders — visually clashes with 1930s–60s 35mm monochrome cinema.",
            "Sending caught players all the way back to Room 4A or forcing a slow menu reload."
        ],
        "executable_prompt": "35MM SPLICE REWIND SPEC: When Herman is exposed in the vestibule headlight beam, execute a 0.88s 35mm celluloid rewind (scrolling ivory sprocket rails, brief negative emulsion flash, vertical emulsion scratches, projector click, 28ms haptic tap) that snaps Herman seamlessly back to x=1835 with zero Game Over menu."
    },
    41: {
        "kicker": "PART VII · iOS HAPTIC CHOREOGRAPHY MATRIX",
        "core_directive": "On an iOS flagship device, haptics are the invisible tactile bridge between ink and fingertips. Map every distinct physical material in Level 1 to a restrained, authentic haptic impulse (CoreHaptics when wrapped natively in WKWebView/Swift, graceful `navigator.vibrate` + visual micro-recoil fallback in mobile Safari).",
        "design_principles": [
            {
                "heading": "Material-Specific Tactile Signatures",
                "detail": "Never spam heavy buzzes on every tap. Assign whisper-light precision pulses: Watch Escapement Tick (`sharpness 0.9, intensity 0.25, 8ms`), Revolver Cylinder Ratchet (`sharpness 0.85, intensity 0.45, 14ms`), Wax-Seal Paper Rip (`continuous textured flutter 12ms per fiber snap`), Door 4A Knuckle Knock (`3× medium thuds 18ms`), Fountain-Pen Clue Deduction (`smooth double-pulse`), and 35mm Film Splice (`heavy mechanical snap 28ms + 3.2px screen recoil`)."
            },
            {
                "heading": "Visual Micro-Recoil Parity for Non-Haptic Devices",
                "detail": "Because desktop browsers and iOS Safari limit Web Vibration API, mirror key heavy impacts (cylinder click, paper tear peak, film splice, door knock) with an ultra-subtle damped camera micro-recoil (`1.2px–3.2px` decaying via `Math.exp(-dt * 16)`) disabled automatically under `prefers-reduced-motion`."
            },
            {
                "heading": "Native Swift WKWebView Haptic Bridge Hook",
                "detail": "Route all haptic calls through one tiny wrapper `triggerPulse(amp, ms, style)` that posts cleanly to `window.webkit?.messageHandlers?.haptic?.postMessage(style)` whenever packaged inside an iOS App Store wrapper — making native CoreHaptics plug-and-play!"
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Light Mechanical (Watch)", "value": "UIImpactFeedbackGenerator(.light) / 8ms · recoil 0.4px"},
                {"key": "Crisp Steel (.38 Cylinder)", "value": "UIImpactFeedbackGenerator(.medium) / 14ms · recoil 1.4px"},
                {"key": "Organic Tear (Box 4A)", "value": "3× transient fiber snaps / 12ms each · recoil 1.2px"},
                {"key": "Heavy Splice / Knock", "value": "UIImpactFeedbackGenerator(.heavy) / 28ms · recoil 3.2px"}
            ],
            "implementation_notes": "Guard all vibration calls in `try { if (navigator.vibrate) ... } catch (_) {}` so strict Safari privacy policies never throw runtime exceptions."
        },
        "anti_patterns": [
            "Vibrating the phone on every single footstep — drains battery and numbs tactile impact.",
            "Violent 12px arcade explosions/screen-shake on subtle noir beats."
        ],
        "executable_prompt": "HAPTIC CHOREOGRAPHY SPEC: Route all tactile impacts through a unified triggerPulse(amp, ms, style) helper bridging optional native iOS WKWebView CoreHaptics, navigator.vibrate fallback, and subtle damped visual micro-recoil (0.4–3.2px, honoring prefers-reduced-motion) tuned specifically to watch ticks, .38 clicks, wax paper snaps, door knocks, and 35mm splices."
    },
    42: {
        "kicker": "PART VII · UNIVERSAL USER ACCESS & PORTRAIT GRACE",
        "core_directive": "Top-charting Apple Design Award games never lock out players for holding their phone vertically, turning off sound, preferring reduced motion, or navigating by keyboard. Bake universal user access directly into Level 1's visual architecture.",
        "design_principles": [
            {
                "heading": "WCAG 1.3.4 Portrait Grace (Zero Orientation Lock)",
                "detail": "Never trap vertical phone users behind a blocking 'Turn Phone Sideways' wall. Render the full playable 16:9 game cleanly in portrait with single-row header buttons, compact 26px touch controls, and a sleek, non-blocking, dismissible monochrome whisper bar beneath the canvas (`↻ ROTATE FOR 35MM WIDESCREEN [×]`) that auto-hides in landscape and desktop."
            },
            {
                "heading": "Full `prefers-reduced-motion` Compliance",
                "detail": "Detect `window.matchMedia('(prefers-reduced-motion: reduce)')` in both CSS and JS: disable Prologue Ken Burns zoom, suppress camera micro-recoil & 35mm negative flashes, and slow erratic bulb flicker to calm steady illumination — preserving 100% of the noir mood with zero motion sickness."
            },
            {
                "heading": "Complete Keyboard, Muted & High-Readability Parity",
                "detail": "Every single feature (Prologue advance, walking, creeping, inspecting, dialogue typing skip, choices 1–4, Ledger toggle, modal close via `Esc`) works 100% via keyboard, touch, or mouse; every critical audio cue is mirrored via diegetic comic sound rings; and all prose exceeds WCAG AAA contrast."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Orientation Policy", "value": "WCAG 1.3.4 compliant — playable in portrait + landscape, dismissible hint"},
                {"key": "Reduced Motion Gate", "value": "@media (prefers-reduced-motion: reduce) + JS matchMedia guard"},
                {"key": "Audio Independence", "value": "100% of stealth & story sound cues mirrored via visual sound rings"},
                {"key": "Touch Target Ergonomics", "value": "Generous 44×38pt landscape controls + 62px forgiving world hit-circles"}
            ],
            "implementation_notes": "Include proper `aria-label` attributes on icon-only controls (`‹`, `›`, `×`), `role='status' aria-live='polite'` on non-blocking notifications, and defensive `localStorage` autosave so users can pause/resume across short sessions."
        },
        "anti_patterns": [
            "Blocking vertical mobile users with an undismissable rotate overlay.",
            "Ignoring `prefers-reduced-motion` during rapid headlight flashes or film-splice rewinds."
        ],
        "executable_prompt": "ACCESSIBILITY & USER ACCESS SPEC: Guarantee WCAG 1.3.4 orientation freedom (playable portrait with dismissible monochrome rotate whisper bar, auto-hidden in landscape), full prefers-reduced-motion support across CSS & Canvas VFX, 100% muted-play parity via diegetic sound rings, WCAG AAA dialogue contrast, and full keyboard/touch/mouse control."
    },
    43: {
        "kicker": "PART VIII · THE 35MM PRIME LENS GRAMMAR",
        "core_directive": "Never move the camera like a jittery arcade platformer. Treat the 16:9 viewport as an actual 35mm European/Japanese cinema prime lens mounted on a heavy studio dolly: locked eye-level horizon, disciplined headroom, calm momentum, and composed negative space.",
        "design_principles": [
            {
                "heading": "Eye-Level Horizon & Classical Rule-of-Thirds",
                "detail": "Lock the camera vertically (`y = 0..720`) so floorboards stay rock-steady and architectural verticals never warp or tilt. Keep Herman resting slightly off-center (`46%` horizontally plus look-ahead) so the space he walks INTO holds the dominant two-thirds of the frame."
            },
            {
                "heading": "Architectural Framing Inside the Frame",
                "detail": "Use Room 4A's tall doorframe, the 4th-floor stairwell railing, and the propped vestibule doorway as natural Ozu / Kurosawa sub-frames — letting Herman walk cleanly through dark foreground portals into bright light pools."
            },
            {
                "heading": "Restraint Over Gimbal Fireworks",
                "detail": "No Dutch angles, no whip-pans, no springy zoom-bounces on clicks. Every single camera shift earns its keep emotionally: gliding ahead of Herman's curiosity, leaning quietly closer during intimate confrontations, and opening wide on the snowbound harbor."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Virtual Focal Feel", "value": "35mm–40mm spherical prime (flat verticals, deep depth separation)"},
                {"key": "Horizontal Framing Bias", "value": "Herman anchored at 0.46×VW + directional look-ahead"},
                {"key": "Vertical Camera Axis", "value": "Locked horizon (zero nausea-inducing vertical bob)"},
                {"key": "Matte Border Frame", "value": "1.5px #282724 archival cinema frame around 16:9 viewport"}
            ],
            "implementation_notes": "Never let `cameraX` expose blank canvas outside `[0, STAGE_A_W - VW]` upstairs or `[WALL_2_X, WORLD_W - VW]` downstairs — even when `camZoom` pushes in to `1.055x`!"
        },
        "anti_patterns": [
            "Center-locking Herman rigidly at 50% of the screen so the background jerks instantly on every tap.",
            "Adding vertical jump/bob oscillation to the camera itself."
        ],
        "executable_prompt": "35MM PRIME LENS CAMERA SPEC: Treat the 16:9 viewport as a studio dolly 35mm prime lens with locked vertical horizon, 0.46x horizontal framing bias, zero jittery arcade zooms, and strict mathematical edge clamping so no black gaps ever leak at zone walls."
    },
    44: {
        "kicker": "PART VIII · SPRING-DAMPED LOOK-AHEAD & ZONE CLAMPS",
        "core_directive": "A responsive look-ahead camera makes a 2D side-scroller immediately feel like an AAA console title: as Herman walks right, the dolly glides smoothly ahead so threats, ringing phones, and Berth 14 cranes enter frame BEFORE he reaches them.",
        "design_principles": [
            {
                "heading": "Velocity-Scaled Directional Look-Ahead",
                "detail": "Compute `lookAhead = herman.facing * (Math.abs(herman.vx) > 25 ? 105 : 42)`. While walking briskly, the camera opens 105px of forward sightline ahead of Herman; when he pauses to inspect a prop, it relaxes gently back to 42px so the room settles calmly around him."
            },
            {
                "heading": "Exponential Frame-Rate-Independent Damping",
                "detail": "Follow `targetCam` with smooth exponential damping `cameraX += (targetCam - cameraX) * Math.min(1, dt * 5.2)` — identical buttery feel at 60Hz iPhone, 120Hz ProMotion iPad, or 144Hz desktop monitors."
            },
            {
                "heading": "Hard Discontinuity Clamps Across Floors",
                "detail": "Upstairs (`herman.x < WALL_2_X`) clamps strictly inside `[0, STAGE_A_W - VW]`. Downstairs (`herman.x >= WALL_2_X`) clamps strictly inside `[WALL_2_X, WORLD_W - VW]`. This preserves complete illusion of a multi-story building inside one single continuous coordinate engine."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Moving Look-Ahead", "value": "±105 world px in Herman's walking direction"},
                {"key": "Idle Settle Look-Ahead", "value": "±42 world px in Herman's facing direction"},
                {"key": "Camera Damping Factor", "value": "dt × 5.2 exponential smooth follow (60Hz/120Hz invariant)"},
                {"key": "Floor Clamp Ranges", "value": "Upstairs [0..380] · Downstairs [1660..1840]"}
            ],
            "implementation_notes": "Snap `cameraX` directly (no lerp sweep) ONLY on hard cinema cuts: stairwell 4F→G arrival, 35mm splice rewind reset, and session resume from `localStorage`."
        },
        "anti_patterns": [
            "Using fixed per-frame `cameraX += (target - cameraX) * 0.08` without multiplying by `dt` — runs twice as fast on 120Hz iPhone ProMotion displays!",
            "Letting the camera pan continuously across the 4F→G wall divider."
        ],
        "executable_prompt": "LOOK-AHEAD CAMERA SPEC: Drive cameraX with frame-rate-independent exponential damping (dt * 5.2) toward herman.x - 0.46*VW + velocity-scaled lookAhead (±105px moving, ±42px idle), hard-clamped per floor across WALL_2_X so upstairs and downstairs remain visually sealed."
    },
    45: {
        "kicker": "PART VIII · RESTRAINED FOCAL PUSH-IN & LETTERBOX BARS",
        "core_directive": "Mark emotional intimacy and narrative turns with an almost subconscious 35mm focal push-in (`1.0x -> 1.055x`) paired with soft 16px cinema matte letterbox bars — turning every dialogue confrontation and the Berth 14 finale into a true widescreen movie frame.",
        "design_principles": [
            {
                "heading": "Three-Tier Optical Zoom States",
                "detail": "Exploration (`1.000x`, 0px bars): full open architectural canvas. Quiet Intimate Lingering (`1.032x`, 0px bars): when Herman pauses still within 95px of Door 4A, the Wall Phone, or the Stray Dog, the lens leans subtly 3.2% closer. Dialogue & Berth 14 Exit Walk (`1.055x`, 16px top/bottom matte bars): locks into full theatrical 2.05:1 cinema framing."
            },
            {
                "heading": "Edge-Locked Eye-Line Pivot",
                "detail": "Center the zoom transform cleanly near Herman's upper torso/eye-line (`camPivotX = clamp(herman.x - cameraX, 220, VW - 220)`, `camPivotY = clamp(hy - HERMAN_H*0.52, 220, VH - 180)`) and convert touch/click coordinates back through the inverse zoom transform inside `screenToWorld()` so clicking objects stays pixel-exact even while zoomed!"
            },
            {
                "heading": "Velvet Damping (Never Snappy)",
                "detail": "Ease `camZoom` at `dt * 2.2` and `letterboxH` at `dt * 3.0` so the player feels the room tighten emotionally before they even consciously notice the bars."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Zoom Tiers", "value": "1.000x explore · 1.032x intimate linger · 1.055x dialogue/exit"},
                {"key": "Cinema Letterbox Bars", "value": "0px explore -> 16px top & bottom #050505 during dialogue/finale"},
                {"key": "Zoom & Bar Easing", "value": "camZoom dt*2.2 · letterboxH dt*3.0 · pivot dt*2.6"},
                {"key": "Inverse Touch Transform", "value": "sx = camPivotX + (rawX - camPivotX) / camZoom"}
            ],
            "implementation_notes": "Always call `ctx.restore()` to exit the zoom matrix BEFORE drawing screen-space tonal grades, cinema letterbox bars, vignette, and 22fps film grain."
        },
        "anti_patterns": [
            "Zooming 1.4x into raster ink art — blurs hand-drawn linework and crops out the room context.",
            "Forgetting inverse zoom coordinate mapping in pointer events — makes object taps miss when slightly zoomed."
        ],
        "executable_prompt": "FOCAL PUSH-IN & LETTERBOX SPEC: Smoothly damp camZoom (1.0x explore -> 1.032x quiet linger -> 1.055x dialogue & Berth 14 exit) around Herman's clamped eye-line pivot alongside 16px #050505 matte letterbox bars. Apply exact inverse zoom mapping inside screenToWorld() and draw grain/bars strictly in unzoomed screen space."
    },
    46: {
        "kicker": "PART VIII · MOTION CURVE & TIMING BIBLE",
        "core_directive": "Every UI panel, ink ripple, Ken Burns drift, and character pivot must share one unified physical temperament: crisp, weighted, zero bouncy cartoon overshoots, and decisive exponential settling.",
        "design_principles": [
            {
                "heading": "Ban Elastic & Spring-Bounce Overshoots",
                "detail": "Elastic bounce curves (`cubic-bezier(0.34, 1.56, 0.64, 1)`) belong in casual puzzle games, never in dark noir. Use decisive architectural deceleration (`cubic-bezier(0.22, 1, 0.36, 1)`) so dialogue panels, Context Action buttons, and ink cards arrive crisply and stop dead with paper weight."
            },
            {
                "heading": "Calibrated Duration Ladder",
                "detail": "Micro-feedback (button press / hover / Context Action): `140ms–180ms`. Dialogue & Modal Reveal: `250ms–300ms`. Narration Strip Fade: `350ms`. 35mm Prologue Transition: `450ms–800ms`. Ken Burns Slow Focal Push: `12,000ms ease-out` (`scale 1.0 -> 1.075`)."
            },
            {
                "heading": "Exponential Decay Physics for Canvas Motion",
                "detail": "Drive all real-time canvas animations (`vx`, `visualFacing`, `cameraX`, `camZoom`, `recoilAmp`) using `dt`-scaled exponential decay so motion remains identically weighted across 60Hz and 120Hz displays."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Primary UI Easing", "value": "cubic-bezier(0.22, 1, 0.36, 1) (crisp ease-out, 0 overshoot)"},
                {"key": "Action Button Entrance", "value": "180 ms translateY(6px -> 0) + opacity"},
                {"key": "Dialogue Stage Reveal", "value": "250 ms translateY(18px -> 0) + opacity"},
                {"key": "Ken Burns Prologue Push", "value": "12,000 ms ease-out scale(1.0 -> 1.075) translate(-1%, -1.4%)"}
            ],
            "implementation_notes": "Only animate GPU-composited CSS properties (`transform`, `opacity`) — never animate `top`, `left`, `width`, or `height` on overlays so mobile Safari stays locked at 60fps."
        },
        "anti_patterns": [
            "Using playful bouncy spring animations on dialogue cards or Ledger drawers.",
            "Animating `height` or `margin-top` on mobile overlays — triggers costly layout reflows every frame."
        ],
        "executable_prompt": "MOTION CURVE BIBLE: Restrict all UI transitions to GPU-composited transform/opacity using crisp ease-out deceleration (cubic-bezier(0.22, 1, 0.36, 1)) with zero bouncy overshoots: 160ms button feedback, 250ms dialogue/modal entrance, 12s GPU Ken Burns prologue push, and dt-scaled exponential decay for all canvas physics."
    },
    47: {
        "kicker": "PART VIII · 60FPS MOBILE FRAME-BUDGET ALLOCATION",
        "core_directive": "Visual poetry dies immediately if an iPhone drops to 24fps or heats up in two minutes. Partition every 16.6ms frame into a strict, measurable GPU/CPU rendering budget so Level 1 glides at locked 60fps even on older mobile hardware.",
        "design_principles": [
            {
                "heading": "Hard 8.5ms Render Ceiling (50% Thermal Headroom)",
                "detail": "Budget every 60fps frame tightly: Base stage blit (`0.9ms`) + Hybrid CLUT atmospheric palette cycle (`0.4ms`) + Practical lamps & directional shadow blit (`1.1ms`) + Herman sprite & particles (`0.8ms`) + Parallax snow & sound rings (`0.9ms`) + Screen-space tonal multiply, vignette & cached 22fps grain (`1.4ms`) = `~5.5ms` typical, leaving massive thermal headroom on iOS."
            },
            {
                "heading": "Zero Per-Frame Allocations & Pre-Baked Offscreen Caches",
                "detail": "Pre-allocate snow arrays, grain buffers, shadow masks, and stealth masks once at boot. Never call `document.createElement('canvas')`, `new Image()`, or heavy `ctx.shadowBlur` inside `requestAnimationFrame`."
            },
            {
                "heading": "Smart Off-Screen Culling",
                "detail": "Skip drawing Room 4A window snow & radiator steam whenever `cameraX >= WALL_1_X`; skip hallway draft frost outside Zone 2; skip foreground curb snow whenever `cameraX + VW < STREET_X - 40`."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Target Frame Time", "value": "<= 8.5 ms JS+Canvas (60 fps locked on iPhone 12+ Safari)"},
                {"key": "Max Active Particles", "value": "125 mid snow + 34 fg snow + 28 win snow + 28 draft + <= 40 puffs"},
                {"key": "Grain Buffer Refresh", "value": "Throttled strictly to 45 ms intervals (~22 fps)"},
                {"key": "Delta-Time Safety Clamp", "value": "dt = Math.min(0.05, (ts - lastTs) / 1000) (tab-switch safe)"}
            ],
            "implementation_notes": "Pause audio scheduling and save state cleanly on `visibilitychange === 'hidden'` and `pagehide` so backgrounded Safari tabs consume zero CPU."
        },
        "anti_patterns": [
            "Applying live CSS `backdrop-filter: blur(20px)` across fullscreen overlays over an active 60fps canvas on mobile Safari.",
            "Drawing all 3 zones' particles even when off-screen."
        ],
        "executable_prompt": "60FPS FRAME BUDGET SPEC: Maintain <= 8.5ms frame time on mobile Safari via boot-cached offscreen shadow/stealth/grain buffers, 22fps throttled grain updates, strict viewport frustum culling per zone, zero per-frame DOM/canvas allocations, and dt <= 0.05s clamping."
    },
    48: {
        "kicker": "PART VIII · PROLOGUE & BERTH 14 FINALE CINEMA PACING",
        "core_directive": "Bookend Level 1 like a prestige Criterion release: open with a haunting 3-panel Ken Burns montage that establishes the crime, the lost coat hook, and the two hallway rings — and close with a playable letterboxed walk into the Berth 14 crane blizzard leading into an archival Case Dossier.",
        "design_principles": [
            {
                "heading": "3-Panel Ken Burns Cold-Open Prologue",
                "detail": "Each panel sits framed inside a stark 2px ivory border with radial 35mm emulsion vignette, slowly pushing `1.0 -> 1.075` over 12s with a gentle opacity cross-fade on advance, accompanied by bowed solo cello chords (`D2 -> C2 -> Bb1`) and the first double hallway ring on Panel 3. Returning players see a live oxblood `Resume [Zone]` button right alongside `Begin With Cello & Sound`."
            },
            {
                "heading": "Playable Berth 14 Cinema Exit Walk",
                "detail": "Rather than cutting abruptly to a title card when Herman meets the stray dog, let the player walk past x > 2940: cinema letterbox bars descend smoothly, the lens pushes to `1.055x`, a deep `Bb1` cello bow swells, and Herman walks deliberately into the crane shadows while tailored closing prose reflects whether he deduced the forged `22:10` coal-steps bypass."
            },
            {
                "heading": "Archival Chapter 01 Dossier End Card",
                "detail": "Fade cleanly to pure obsidian (`#050505`) presenting wide-tracked `BALLAST`, an oxblood divider bar, dynamic closing prose, a crisp 2×2 Dossier grid (`NOTES LOGGED`, `CASE DEDUCTION`, `DOOR 4A (KOWAL)`, `BELT RADIO (NADIA)`), `Play Chapter 01 Again`, and direct access to the novel PDF."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Prologue Frame Ratio", "value": "16:9 · height min(48%, 310px) · Ken Burns 12s ease-out"},
                {"key": "Exit Walk Duration", "value": "2,100 ms playable letterbox walk -> 1,000ms dossier fade"},
                {"key": "Dynamic End Prose", "value": "2 bespoke variants (Coal Steps 22:10 Deduction vs Standard Gate)"},
                {"key": "Session Resume UX", "value": "Auto-detects BALLAST_CH1_SAVE_V1 -> live Resume pill on Prologue"}
            ],
            "implementation_notes": "Ensure the Prologue fits 100% cleanly without scrolling on both 1280×800 desktop and 844×390 iPhone landscape (`height: min(48%, 310px); aspect-ratio: 16 / 9;`)."
        },
        "anti_patterns": [
            "Forcing returning players to replay the entire prologue every time they refresh Safari.",
            "Cutting abruptly to a scoreboard with 'POINTS: 450 / S-RANK!' — completely shatters MUBI noir tone."
        ],
        "executable_prompt": "PROLOGUE & FINALE PACING SPEC: Bookend Level 1 with a 3-panel Ken Burns 35mm prologue (12s slow focal drift, radial emulsion vignette, solo cello progression, live Resume button when saved state exists) and a 2.1s letterboxed Berth 14 exit walk into a stark obsidian Chapter 01 Dossier tracking clues, red-ink deduction, and dialogue choices."
    },
    49: {
        "kicker": "PART IX · ENVIRONMENTAL STORYTELLING WITHOUT EXPOSITION",
        "core_directive": "Every object inside Room 4A and the boardinghouse tells Herman's biography without a single paragraph of backstory dump. Visual props speak through physical wear, habits, and quiet contradictions.",
        "design_principles": [
            {
                "heading": "Room 4A's Five Silent Biographical Details",
                "detail": "(1) Iron Bed: wool blanket creased along one narrow outer edge, shoes lined neatly beside the iron frame — he hasn't slept under covers since the Helga inquiry closed. (2) Radiator: rusty cast-iron knocking twice, fogging the glass without warming the room. (3) Sink Mirror: condensation hiding everything except shadowed eyes and a blinking red belt pager. (4) Bedside Desk: an overdue rent notice squared obsessively parallel to the desk edge next to a razor-scraped `10:15 -> 22:10` manifest. (5) Top Drawer: a cracked wristwatch frozen at `10:45` resting beside a cold blued-steel `.38` cylinder holding strictly 4 brass rounds and 2 empty chambers on a folded cotton handkerchief."
            },
            {
                "heading": "Concrete Sensory Economy (< 28 Words)",
                "detail": "Every environmental caption stays lean, tangible, and concrete — wet wool, boiled cabbage, dry salt, rusted iron, cracked crystal — never abstract psychological lectures."
            },
            {
                "heading": "Rewarding Curiosity Without Padding",
                "detail": "Optional environmental beats (Iron Bed, Radiator, Top Drawer) deepen character psychology and atmosphere without cluttering the mandatory mystery chain."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Caption Word Cap", "value": "<= 28 words per environmental beat (sharp concrete nouns)"},
                {"key": "Mandatory vs Optional", "value": "5 core story beats + 7 deep investigative/atmospheric beats"},
                {"key": "Prop Consistency Rule", "value": "All time props lock to 10:45 PM at start, advancing chronologically"},
                {"key": "Clue Quality Bar", "value": "Every logged Ledger clue directly anchors a mystery thread"}
            ],
            "implementation_notes": "Keep all environmental prose free of overt philosophical/ideological labels — let Herman's relentless habit of squaring paper edges and walking into sleet express his temperament visually."
        },
        "anti_patterns": [
            "Writing long 120-word exposition walls explaining Herman's teenage years or personal philosophy.",
            "Adding generic filler props ('Just a dusty chair. Nothing here.')."
        ],
        "executable_prompt": "ENVIRONMENTAL STORYTELLING SPEC: Express Herman's interior history strictly through concrete Room 4A physical details (single crease on top of wool bedcovers, obsessively squared red overdue notice, cracked 10:45 watch, 4-of-6 loaded .38 cylinder on cotton handkerchief, razor-scraped 22:10 manifest). Keep every observation under 28 concrete sensory words."
    },
    50: {
        "kicker": "PART IX · VISUAL MOTIF CONTINUITY & DÉJÀ VU RHYMES",
        "core_directive": "Build an uncanny, hypnotic sense that this winter night has already swelled once before by threading subtle geometric and chromatic rhymes across all four zones of Level 1.",
        "design_principles": [
            {
                "heading": "The Four Recurring Level 1 Visual Rhymes",
                "detail": "(1) The Red Point of Tension: Belt Pager LED in Mirror -> Oxblood Wax Tally Marks `|||` behind Wall Phone -> Oxblood Wax Seal on Box 4A -> Surging Red Exit Bulb over Street Door -> Oxblood CH.6 Radio LED. (2) The Number Two / Three Cadence: Two clean phone rings before dead air; two empty chambers in the `.38`; three wax marks for three winters; three frozen men aboard *MV Orla*. (3) The Frozen Threshold: Frosted Room 4A window -> Draft frost in Landing -> Brick propping open the winter door -> Slush curb beneath Berth 14 cranes. (4) The Coughing Stray Dog: Same thin black silhouette and dry cough from three winters ago."
            },
            {
                "heading": "Subtlety Over Heavy-Handed Symbolism",
                "detail": "Never underline these motifs with glowing arrows or narrator explanations ('Just like my fractured psyche...'). Let the player's own eye feel the echo as the red exit bulb mirrors the belt pager."
            },
            {
                "heading": "Visual Continuity Across Media",
                "detail": "Ensure the `|||` tally marks, cracked watch crystal, and red wax seal match visually across world art, close-up canvases, and dialogue portrait plates."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Chromatic Motif Thread", "value": "5 sequential oxblood focal anchors from Room 4A to Curb"},
                {"key": "Temporal Motif", "value": "10:45 cracked watch · 22:10 forged logs · 3 winters (|||)"},
                {"key": "Spatial Rhyme", "value": "Window glass -> Peephole -> Street door glass -> Crane horizon"},
                {"key": "Dialogue Portrait Sync", "value": "Phone portrait echoes exact ||| oxblood tally geometry"}
            ],
            "implementation_notes": "Reference the exact same `#8A2222 / #D44A4A` pigment values across every recurring motif so subconscious visual cohesion holds across all 4 zones."
        },
        "anti_patterns": [
            "Over-explaining visual metaphors inside narration boxes.",
            "Changing prop details between world stage art and close-up modal renders."
        ],
        "executable_prompt": "VISUAL MOTIF CONTINUITY SPEC: Thread five subtle oxblood visual rhymes across Level 1 (belt pager LED -> wall-phone wax marks ||| -> Box 4A wax seal -> surging red exit bulb -> Nadia's CH.6 radio LED) alongside recurring glass thresholds and the 10:45 / 22:10 time motif, never over-explained in prose."
    },
    51: {
        "kicker": "PART IX · VISUAL TENSION CURVE ACROSS 10 MINUTES",
        "core_directive": "Choreograph Level 1's brightness, spatial width, camera zoom, palette temperature, and CLUT cycling speed as a single ascending musical score from quiet tungsten stillness to freezing harbor momentum.",
        "design_principles": [
            {
                "heading": "Act I (Minutes 0–3 · Room 4A): Warm Claustrophobia",
                "detail": "Warm ivory multiply wash, tight room walls, slow CLUT Band B steam (6Hz), calm felt piano single notes. Tension rises gently when Mr. Kowal's boot shadows appear under Door 4A and the camera leans in `1.055x` for the 3-turn confrontation."
            },
            {
                "heading": "Act II (Minutes 3–6 · Landing & Vestibule): Vertical Exposure & Stealth Spike",
                "detail": "Cooler plaster tones, swinging bare bulb shifting Herman's shadow, crimson phone sound rings, dead-wire warning voice, rhythmic 4F→G concrete descent, then PEAK visual spike: red exit bulb surging at 22Hz + sweeping headlights + binary obsidian/oxblood stealth silhouette."
            },
            {
                "heading": "Act III (Minutes 6–10 · Snowbound Curb): Cold Expanse & Resolve",
                "detail": "Sudden architectural release onto the wide silver-halide snow street, layered blizzard sleet, Nadia's 3-turn radio exchange, distant foghorn rings, stray dog's quiet breath, and the letterboxed Berth 14 exit walk."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Tonal Progression", "value": "Warm Tungsten -> Damp Neutral -> Surging Oxblood Alert -> Cold Moonlight"},
                {"key": "CLUT Energy Curve", "value": "6Hz calm steam -> 9Hz bulb sway -> 22Hz red surge -> 8Hz wide curb sleet"},
                {"key": "Spatial Framing Arc", "value": "Tight Box -> Vertical Shaft -> Stealth Trap -> Open Harbor Horizon"},
                {"key": "Target First-Play Runtime", "value": "7–10 minutes of rich, unhurried exploration and dialogue"}
            ],
            "implementation_notes": "Ensure no two adjacent zones share identical lighting temperature or primary vertical geometry so progression feels physically rewarding."
        },
        "anti_patterns": [
            "Flat unchanging visual energy from minute 1 to minute 10.",
            "Triggering the stealth spike inside Room 4A before establishing quiet noir atmosphere."
        ],
        "executable_prompt": "VISUAL TENSION ARC SPEC: Escalate Level 1 visually across three movements — Act I warm tungsten claustrophobia in Room 4A, Act II swinging-bulb stairwell tension peaking in the 22Hz red exit bulb & volumetric headlight stealth trap, and Act III sudden cold silver-halide release onto the snowbound curb facing Berth 14's gantry cranes."
    },
    52: {
        "kicker": "PART IX · VISUAL PAYOFFS FOR PLAYER DEDUCTION",
        "core_directive": "When a player spots a real contradiction and links it in their Pocket Ledger, the game must celebrate their intelligence visibly across UI, dialogue, and the chapter finale — never bury deductions in silent hidden variables.",
        "design_principles": [
            {
                "heading": "The Four-Step Visual Payoff Chain",
                "detail": "(1) Discovery: once Herman logs both `scraped_stub` (Desk) and `mailbox_envelope` (Box 4A), a subtle crimson dot begins pulsing on `Ledger (N)`. (2) Confirmation: tapping both clues inside the Ledger draws a bold red-ink `CASE DEDUCTION CONFIRMED` stamp box with fountain-pen scratch audio and low cello swell. (3) Dialogue Unlock: Nadia's Belt Radio opens an exclusive top-slot oxblood card `[1] 22:10 DEDUCTION` revealing the unguarded coal steps behind Crane 04. (4) Finale Rewrite: both the Berth 14 exit walk subtitle and Chapter 01 End Dossier update dynamically (`CONFIRMED (22:10)` in oxblood ink)."
            },
            {
                "heading": "Zero-Spoiler Organic Guidance",
                "detail": "Never flash a tutorial popup saying 'OPEN YOUR LEDGER NOW TO LINK CLUES!'. The pulsing 5px oxblood beacon on `Ledger` plus the clean ledger header `LINK CLUES` lets observant players feel like genuine detectives."
            },
            {
                "heading": "Carry-Forward State Hook for Chapter 02",
                "detail": "Persist `caseDeduced`, `landlordStyle`, and `nadiaStyle` inside the chapter state object so Chapter 02 (Berth 14 & The Ambulance) immediately opens on either the main sentry gate or the unguarded coal steps."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Trigger Pair", "value": "scraped_stub (Room 4A Desk) + mailbox_envelope (Vestibule Box 4A)"},
                {"key": "HUD Signal", "value": "5px #D94040 pulse dot on Ledger button (auto-clears once deduced)"},
                {"key": "Dialogue Payoff", "value": "Unlocks exclusive [1] 22:10 DEDUCTION card in Nadia Turn 1"},
                {"key": "Dossier Payoff", "value": "Red-ink CONFIRMED (22:10) stamp + rewritten Berth 14 closing prose"}
            ],
            "implementation_notes": "Verify both the standard path and deduced path visually in the automated audit (`?open=nadia&deduced=1`)."
        },
        "anti_patterns": [
            "Rewarding detective work only with an invisible '+10 XP' toast.",
            "Spoiling the deduction automatically without letting the player make the 2-tap connection themselves."
        ],
        "executable_prompt": "DEDUCTION PAYOFF SPEC: Reward cross-referencing Room 4A's scraped 22:10 desk stub with Box 4A's 22:10 crane slip through a 4-stage visual chain: pulsing oxblood Ledger beacon -> red-ink CASE DEDUCTION CONFIRMED stamp -> exclusive oxblood [22:10 DEDUCTION] dialogue option with Nadia -> rewritten Berth 14 coal-steps exit walk and Dossier."
    },
    53: {
        "kicker": "PART IX · AUDIO-VISUAL SYNCHRONIZATION MAP",
        "core_directive": "Sound in a 35mm noir game is half the lighting. Synchronize procedural Web Audio directly to visual cues — bowed solo cello for psychological weight, sparse muted felt piano for realizations, mechanical physical Foley for touch gestures, and brave pockets of near-silence.",
        "design_principles": [
            {
                "heading": "Procedural Chamber Score (Zero Looped Elevator Muzak)",
                "detail": "Never loop a generic 30-second jazz saxophone track. Run a sparse generative ambient scheduler (every 18–29 seconds) bowing a single low cello harmonic (`D2 73.42Hz`, `C2 65.41Hz`, `Bb1 58.27Hz`, `F2 87.31Hz`) occasionally answered 1.1s later by a single muted felt-piano resonance — leaving generous silent room tone between notes."
            },
            {
                "heading": "Spatialized Outdoor Harbor Soundscape",
                "detail": "As Herman approaches and crosses the street door (`x > STREET_X - 180`), smoothly cross-fade winter wind hiss (`0.012 -> 0.055`), unlock distant detuned low-brass harbor foghorns (`55Hz / 55.45Hz + 82.41Hz fifth` paired with horizon `'foghorn'` ink rings), and mix cold iron anchor-chain creaks."
            },
            {
                "heading": "1-to-1 Mechanical Foley Lock",
                "detail": "Every tactile motion triggers bespoke synthesized Foley on the exact visual frame: surface footsteps (`wood`/`concrete`/`snow`), radiator knocks, spring bed creak, 120Hz exit-bulb buzz, dead-wire 60Hz hum, jagged paper-fiber tear noise, watch escapement tick, `.38` cylinder ratchet click, and fountain-pen scratch."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Ambient Score Interval", "value": "18–29s sparse cello + optional 1.1s felt piano answer"},
                {"key": "Harbor Foghorn Synth", "value": "55.0 + 55.45 Hz detuned sawtooth + 82.41 Hz fifth triangle (4.8s)"},
                {"key": "Wind Gain Spatial Ramp", "value": "Room 0.012 -> Vestibule 0.028 -> Snow Curb 0.055 (0.25s tau)"},
                {"key": "iOS Audio Unlock", "value": "Clean AudioContext.resume() on first Prologue/Sound user gesture"}
            ],
            "implementation_notes": "Persist the user's `Audio: On/Off` preference politely and ensure first-tap Prologue launch unlocks iOS Safari Web Audio seamlessly without glitches."
        },
        "anti_patterns": [
            "Playing continuous cliché smoky-bar jazz saxophone loops over a freezing Nordic/European winter boardinghouse.",
            "Leaving Web Audio unlocked or throwing console warnings before first user interaction on iOS Safari."
        ],
        "executable_prompt": "AUDIO-VISUAL SYNERGY SPEC: Synthesize 100% of Level 1 sound via Web Audio with zero external audio files — sparse generative solo bowed cello + muted felt piano every 18–29s, spatially ramped winter wind + detuned 55Hz harbor foghorns outdoors, and frame-locked tactile Foley (surface footsteps, 120Hz bulb buzz, paper-fiber tear, .38 cylinder click, 35mm splice snap)."
    },
    54: {
        "kicker": "PART IX · ANTI-CLICHÉ VISUAL & PROSE GUARDRAILS",
        "core_directive": "What you ruthlessly cut defines prestige art more than what you add. Enforce an automated zero-tolerance guardrail list banning cheap AI noir clichés, neon cyberpunk contamination, and amateur game-UI crutches.",
        "design_principles": [
            {
                "heading": "Forbidden Visual Tropes",
                "detail": "OUTLAWED: neon magenta/cyan rain streaks, floating holographic quest markers, glossy rounded web buttons, VHS RGB chromatic glitches, fedoras & tommy-gun cartoon mobsters, exaggerated weeping character portraits, glowing green health bars, and flat grayscale filters slapped onto evenly lit scenes."
            },
            {
                "heading": "Forbidden Prose & Ideological Labels",
                "detail": "OUTLAWED phrases (enforced in automated script validators): 'neon-drenched', 'concrete jungle', 'demons of his past', 'the city never sleeps', 'a web of lies', 'little did he know', 'shadows danced', 'cold steel', 'symphony of violence', 'deafening silence'. Also strictly forbid overt philosophical/ideological name-dropping ('Faustian', 'Kafkaesque', 'Nietzschean', 'existential', 'nihilism') — express relentless absurd endurance purely through concrete behavior."
            },
            {
                "heading": "The MUBI / Janus Films Litmus Test",
                "detail": "Before keeping any line, prop, or UI effect, ask: 'Would this survive in a 1963 Akira Kurosawa / Carol Reed / Jean-Pierre Melville film frame?' If it feels noisy, corny, or mobile-gamey, cut it immediately."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Banned Cliché Validator", "value": "Automated regex scan in pipeline compile & CI check (0 allowed)"},
                {"key": "Forbidden UI Widgets", "value": "0 XP bars, 0 star ratings, 0 floating arrows, 0 rounded pills"},
                {"key": "Prose Discipline", "value": "Concrete sensory nouns; zero melodramatic speechifying"},
                {"key": "External URL Check", "value": "0 http:// or https:// strings permitted in index.html"}
            ],
            "implementation_notes": "Run the cliché and zero-external-URL checks automatically inside `pipeline/audit_level1.py` and `pipeline/compile_visual_bible.py` so regressions fail loudly before deployment."
        },
        "anti_patterns": [
            "Sneaking in 'neon-lit' or 'shadows danced' during rapid iteration passes.",
            "Adding gamified 'CLUE FOUND +50 PTS!' popups that destroy cinematic stillness."
        ],
        "executable_prompt": "ANTI-CLICHE GUARDRAIL SPEC: Reject all neon/cyberpunk color bleed, VHS RGB glitches, fedora clichés, melodramatic crying faces, arcade score popups, overt ideological labels, and banned AI noir clichés ('neon-drenched', 'concrete jungle', 'shadows danced', 'cold steel', 'web of lies'). Every frame and sentence must pass the 35mm Janus Films restraint test."
    },
    55: {
        "kicker": "PART X · EXECUTABLE PROMPT #1 — CLUT-INDEXED INK STAGES",
        "core_directive": "Use this self-contained production prompt and Python quantization workflow whenever generating or upgrading Level 1's two master wide stage plates (`Stage A: Room 4A + Landing`, `Stage B: Vestibule + Snowbound Curb`) and their companion CLUT color-cycling effect masks.",
        "design_principles": [
            {
                "heading": "Stage Generation Prompt Formula",
                "detail": "Lock 16:9 side-view architectural cutaway perspective, true orthographic horizontal floor line (`y = 656px` / `642px`), 42%+ crushed pure black shadows, heavy Sumi brush partitions at exact comic-gutter coordinates (`x=842`, `x=1660`), crisp dip-pen plaster/brick/wood linework, zero characters inside the stage plate, and strictly one muted oxblood spot per zone."
            },
            {
                "heading": "Companion CLUT Atmospheric Mask Authoring",
                "detail": "Generate a paired `640×360` indexed `Uint8Array` mask (`stageA_clut.bin`, `stageB_clut.bin`) where `0` = transparent and sequential index bands paint exact hand-crafted paths for window sleet (`160–175`), radiator steam (`176–191`), bare bulb halation (`192–207`), stairwell draft (`208–223`), red exit bulb surge (`224–239`), and wet curb puddle ripples (`240–255`)."
            },
            {
                "heading": "Boot Specular-Mask Extraction",
                "detail": "Derive the dynamic relighting specular highlight layer automatically at boot via a 15-line luminance-threshold offscreen canvas pass — zero extra image files required."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Stage A Resolution", "value": "1660 × 720 (Room 4A 0..842 + 4th-Floor Landing 842..1660)"},
                {"key": "Stage B Resolution", "value": "1460 × 720 (Ground Vestibule 0..715 + Snowbound Curb 715..1460)"},
                {"key": "CLUT Mask Format", "value": "640 × 360 indexed 8-bit PNG/Uint8Array (~18 KB gzipped each)"},
                {"key": "Character Cleanliness", "value": "0 foreground people baked in (stray dog baked at x=2745 curb only)"}
            ],
            "implementation_notes": "Always verify exact pixel alignment of props (`x=220` Bed, `435` Radiator/Window, `592` Mirror, `675` Desk, `800` Door 4A, `1170` Phone, `1890` Box 4A, `2368` Red Bulb, `2745` Streetlamp) immediately after updating stage plates."
        },
        "anti_patterns": [
            "Generating perspective fish-eye rooms where floorboards slope steeply — makes side-scrolling boots float awkwardly.",
            "Baking Herman into the static room background image."
        ],
        "executable_prompt": "PROMPT #1 — MASTER STAGE ART + CLUT MASK: Generate a side-view 2D architectural cutaway ink stage for BALLAST Level 1 (1660x720 Stage A: Room 4A & 4th-Floor Landing; 1460x720 Stage B: Ground Vestibule & Snowbound Curb). Pure 35mm black-and-white Sin City / Max Payne brush-and-nib chiaroscuro, flat horizontal walk floor baseline, >=42% pure #050505 black ink shadows, strictly muted oxblood (#8A2222) on the desk notice, Box 4A wax seal, and vestibule exit bulb ONLY. Zero protagonist inside the plate. Pair with a 640x360 indexed CLUT atmospheric mask encoding Bands A–F (slots 160–255)."
    },
    56: {
        "kicker": "PART X · EXECUTABLE PROMPT #2 — 12-FRAME HERMAN INK ATLAS",
        "core_directive": "Use this production prompt and Python packing pipeline to generate, despill, boot-register, and pack Herman's upgraded 12-frame ink sprite atlas into one single zero-fringe PNG with automatic boot-baked shadow and stealth masks.",
        "design_principles": [
            {
                "heading": "Consistent Character Sheet Prompting",
                "detail": "Generate on a solid flat chromakey-free stark white (`#FFFFFF`) or solid mid-gray matte backdrop in strict matching side-profile orthographic scale: lean 28-year-old harbor clerk in heavy dark wool overcoat, upturned collar, hands in pockets, dark damp hair, crisp white shirt notch, leather boots, stark 3px Sumi outer contour and 2px shoulder rim-light."
            },
            {
                "heading": "Automated Python Atlas Packing & Registration",
                "detail": "Use Pillow (`PIL`) to segment each cell, run monochrome ink despill (clamping RGB channels strictly to grayscale `L` so zero colored fringe ever leaks), align every pose's lowest boot heel pixel to `y = 589` inside a `380×593` cell, center torso mass at `x = 190`, and output one 4×3 atlas PNG + JSON frame map."
            },
            {
                "heading": "Zero-Cost Derived Masks",
                "detail": "At game boot in JS, slice each cell onto tiny offscreen canvases to synthesize solid `#050505` directional floor shadow masks and crushed-obsidian + 10px oxblood-rim stealth masks automatically."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Atlas Layout", "value": "4 cols × 3 rows (12 poses × 380×593px) -> 1 packed PNG"},
                {"key": "Poses Included", "value": "Idle, 6-frame Walk, 2-frame Creep, Turn-Pivot, Reach, Watch-Check"},
                {"key": "Monochrome Despill", "value": "Strict R=G=B luminance clamp + crisp alpha threshold >= 18"},
                {"key": "Boot Heel Lock", "value": "Exact y = cellH - 4 across all 12 frames (0px vertical jitter)"}
            ],
            "implementation_notes": "Validate every frame by overlaying all 12 cells at 30% alpha in a single debug PNG — boot soles and crown heights must align cleanly within ±3px."
        },
        "anti_patterns": [
            "Using AI background removal that leaves fuzzy 3px white or green fringes around black trenchcoat edges.",
            "Allowing Herman's coat length or head size to change between Idle and Walk frames."
        ],
        "executable_prompt": "PROMPT #2 — HERMAN 12-FRAME INK ATLAS: Generate a cohesive orthographic side-profile monochrome ink sprite sheet of Herman (28, lean mature clerk, dark wool overcoat, hands in pockets, shadowed eyes, leather dress boots, Max Payne / Sin City brush-ink linework, 3px solid outer contour) across 12 frames: Idle, 6-step weighted Walk, 2-step Creep, Turn-Pivot coat swing, Reach/Inspect, and 10:45 Watch-Check. Post-process via Python Pillow with strict grayscale despill and identical y=99.3% boot-sole registration."
    },
    57: {
        "kicker": "PART X · EXECUTABLE PROMPT #3 — CLUT + LIGHTING RENDERER",
        "core_directive": "Use this architectural code prompt to build the rebuilt Level 1 rendering core: combining full-res hand-inked stages, Mark Ferrari 8-bit CLUT palette cycling, specular dynamic lamp relighting, 5-plane parallax, and zero-slide locomotion inside a single zero-dependency engine.",
        "design_principles": [
            {
                "heading": "Exact 10-Layer Render Stack Order",
                "detail": "1. Camera world transform (recoil + clamped focal push-in). 2. Plane 0/1 far parallax cranes (clipped inside Room 4A window & open on curb). 3. Full-res Hand-Inked Stage A/B. 4. Hybrid 640×360 CLUT Palette-Cycled Atmospheric Overlay (Bands A–F with fractional interpolation). 5. Specular-masked dynamic lamp cones (swinging bare bulb, surging red exit bulb, sweeping headlights). 6. Ground contact shadow + away-from-lamp directional silhouette shadow. 7. Boot-locked Herman sprite (velocity lean, stride arc, turn squash, stealth mask) + heel-strike dust/snow kicks + breath. 8. Feathered architectural edge parallax + 1.38x foreground lens sleet. 9. Diegetic sound rings & unobstructed object tags. 10. Screen-space per-zone silver-halide split-tone multiply, 16px cinema letterbox bars, radial lens vignette, 22fps Tri-X grain, and 35mm splice overlay."
            },
            {
                "heading": "Sub-Millisecond CLUT Engine",
                "detail": "Implement WebGL dependent-texture CLUT lookup (`uIndexMap` + 256×1 `uPalette`) with automatic seamless fallback to `Uint32Array` Canvas 2D buffer blitting if WebGL context is unavailable."
            },
            {
                "heading": "Strict 60fps & Reduced-Motion Invariants",
                "detail": "Clamp `dt <= 0.05`, cull off-screen zone effects, cache all masks at boot, and honor `prefers-reduced-motion` across flicker, flashes, and camera recoil."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Render Stack Layers", "value": "10 strictly ordered world-space & screen-space cinema passes"},
                {"key": "CLUT Cycle Speed", "value": "6 independent bands · fractional lerp · < 0.4ms/frame"},
                {"key": "Locomotion Math", "value": "stepDist += dxMoved; advance stride every 34 world px"},
                {"key": "Dependencies", "value": "0 external JS/CSS libraries (100% vanilla HTML5)"}
            ],
            "implementation_notes": "Keep the entire renderer cleanly modularized inside one self-contained `index.html` (or 3 clean local ES modules bundled cleanly) so GitHub Pages and iOS WKWebView deploy identically with zero build-tool fragility."
        },
        "anti_patterns": [
            "Drawing UI text inside the zoomed world-space transform so HUD fonts blur or shift during focal push-ins.",
            "Pulling in 3 MB Three.js or PixiJS bundles for a crisp 2.5D ink renderer that runs faster in 400 lines of native Canvas/WebGL."
        ],
        "executable_prompt": "PROMPT #3 — 60FPS CLUT + NOIR RENDERER: Build a zero-dependency HTML5 Canvas/WebGL renderer executing the 10-layer BALLAST cinema stack: 5-plane 2.5D parallax, full-res hand-inked stages, a 256-slot Mark Ferrari CLUT color-cycling atmospheric overlay (Bands A–F with fractional blending), specular-masked dynamic lamp & headlight relighting, directional SpriteShadows, foot-locked 12-frame Herman locomotion with heel-strike particles, diegetic sound rings, silver-halide split-tone grading, and 22fps Tri-X grain under an 8.5ms mobile frame budget."
    },
    58: {
        "kicker": "PART X · EXECUTABLE PROMPT #4 — AAA iOS UI, DIALOGUE & AUDIO",
        "core_directive": "Use this production prompt to build the complete Apple Design Award iOS interface layer: zero-plastic archival chrome, portrait-framed player-paced multi-turn dialogues, tactile close-up panels, Ledger + Story Log, CoreHaptics bridge, and procedural chamber Web Audio.",
        "design_principles": [
            {
                "heading": "Complete UI & Control Architecture",
                "detail": "Top 30px matte cinema header (Title, live clock, oxblood `LEAD`, `Ledger (N)` with pulsing ready-to-link dot, `Audio`, `Restart`); bottom-center readable serif narration strip (auto-hidden in dialogue/modals); tactile bottom-left `‹` / `›` / `CREEP` hold pads + bottom-right dynamic oxblood `Context Action [E]` button; direct floor tap/drag tether; and non-blocking dismissible portrait rotate whisper bar."
            },
            {
                "heading": "Readable Multi-Turn Graphic-Novel Dialogue Stage",
                "detail": "Lower-third matte ink panel with left Retina monochrome speaker portrait plate, `16.5px` Georgia serif typewriter reveal (52 chars/sec, instant tap/Space finish, zero rushed auto-dismiss), clear bordered choice grid including dashed `[HOLD SILENCE]` cards, automatic archival into `Ledger -> Story Log`, and deep 2–3 turn scenes for Room 4A Intro, Mr. Kowal, Dead-Wire Wall Phone, and Nadia Kowalski."
            },
            {
                "heading": "Tactile Panels, Haptics & Procedural Noir Score",
                "detail": "Proportional `380×390` side-by-side iPhone landscape modals (Mirror Wipe, Desk Slip + Top Drawer, Rotary Wall Phone, Box 4A Envelope Tear, Pocket Ledger), unified `triggerPulse()` CoreHaptics/vibration/recoil bridge, defensive `localStorage` autosave, and 100% procedural bowed cello, felt piano, harbor foghorn, and Foley Web Audio."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Viewport Safe Areas", "value": "100dvh + viewport-fit=cover + env(safe-area-inset-*)"},
                {"key": "Dialogue Readability", "value": "18.3:1 WCAG AAA contrast · 0 auto-close timers"},
                {"key": "Multi-Turn Scenes", "value": "Room 4A (2) · Kowal (3) · Wall Phone (2) · Nadia (3)"},
                {"key": "Offline Persistence", "value": "Defensive try/catch localStorage autosave + Prologue Resume"}
            ],
            "implementation_notes": "Keep all UI rules 100% local CSS with 0px archival corners, zero external font/CDN URLs, and full `prefers-reduced-motion` + keyboard parity."
        },
        "anti_patterns": [
            "Rushing players out of dialogue with a short countdown bar.",
            "Leaving exploration captions, walk pads, and dialogues overlapping on the same screen."
        ],
        "executable_prompt": "PROMPT #4 — AAA iOS UI, DIALOGUE & AUDIO: Implement BALLAST's zero-plastic archival iOS interface (0px corners, env(safe-area-inset-*), top LEAD header, tactile ‹/›/CREEP pads + dynamic Context Action button, non-blocking portrait whisper bar), player-paced portrait-framed multi-turn graphic-novel dialogue stage (52 chars/sec typewriter, zero auto-dismiss, explicit dashed [HOLD SILENCE] cards), proportional 380x390 tactile close-up panels, Ledger + Story Log with 2-tap red-ink clue linking, CoreHaptics bridge, and 100% procedural Web Audio chamber noir score."
    },
    59: {
        "kicker": "PART X · 12-STATE VISUAL AUDIT & APPLE DESIGN QA RUBRIC",
        "core_directive": "Never ship visual upgrades blind. Expand the automated headless Chrome visual & runtime auditor (`pipeline/audit_level1.py`) to verify 12 deterministic game states across desktop, iPhone landscape, and iPhone portrait — plus automated checks for JS syntax, zero external URLs, CLUT cycle integrity, and WCAG contrast.",
        "design_principles": [
            {
                "heading": "The 12 Mandatory Visual Audit Captures",
                "detail": "1. Desktop Ken Burns Prologue (1280×800). 2. iPhone Landscape Prologue (844×390). 3. Room 4A Exploration + CLUT Window Sleet/Steam + Controls (1280×800). 4. Room 4A Mid-Stride Walking + Boot Dust + Cast Shadow (1280×800). 5. 4th-Floor Landing Swinging Bulb + Phone Sound Ring (1280×800). 6. Ground Vestibule Stealth Concealed + Surging Red Bulb + Buzz Ring (1280×800). 7. Snowbound Curb Silver-Halide + Foghorn + Puddle CLUT + Dog Breath (1280×800). 8. Desktop Nadia 3-Turn Graphic-Novel Dialogue + Portrait (1280×800). 9. iPhone Landscape Kowal Dialogue + Peephole Portrait (844×390). 10. iPhone Landscape Side-by-Side Drawer/Envelope Modal (844×390). 11. Pocket Ledger Confirmed Red-Ink Deduction & Story Log (1280×800). 12. iPhone Portrait Room 4A + Controls + Non-Blocking Whisper Bar (390×844)."
            },
            {
                "heading": "Human Visual Inspection Gate",
                "detail": "Passing script exit code 0 is NOT enough — visually inspect every newly touched screenshot to verify: zero clipped text, zero floating parallax bars, zero modal badge bleed, correct away-from-lamp shadow direction, and 40%+ pure-black noir balance."
            },
            {
                "heading": "Apple Design Award Polish Checklist",
                "detail": "Score every release across 6 gates: Visual Unity (ink consistency), Atmospheric Depth (CLUT + parallax + grain), Locomotion Weight (zero foot-sliding), Reading Comfort (WCAG AAA, zero rush), Tactile Agency (7 distinct verbs), and Mobile Ergonomics (safe areas + portrait grace + < 1.8 MB payload)."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Automated Audit States", "value": "12 headless Chrome PNG captures across 3 device viewports"},
                {"key": "Static Code Checks", "value": "node --check JS syntax · 0 missing assets · 0 external URLs · 0 banned clichés"},
                {"key": "Performance Verification", "value": "< 8.5ms frame time · < 1.8 MB total payload"},
                {"key": "Visual Inspection Rule", "value": "Every changed state visually verified before git push"}
            ],
            "implementation_notes": "Use `?skip=1` query hooks (setting `_isAuditMode = true` and hiding `#prologue` immediately with `display:none`) so automated captures never pollute user `localStorage` and never show mid-fade prologue ghosts."
        },
        "anti_patterns": [
            "Shipping CSS or Canvas edits without inspecting actual mobile landscape (844×390) and mobile portrait (390×844) renders.",
            "Allowing even a single external CDN URL or SVG xmlns string to slip into offline-first HTML."
        ],
        "executable_prompt": "12-STATE QA AUDIT SPEC: Run an automated headless Chrome visual and runtime auditor capturing 12 deterministic states across 1280x800, 844x390, and 390x844 (Prologue, Room 4A, Mid-Stride Walk, Landing Phone, Vestibule Stealth, Snowbound Curb, Desktop & Mobile Dialogues, Tactile Modal, Confirmed Ledger, Portrait UX), verifying JS syntax, zero missing assets, zero external URLs, zero banned clichés, and human visual inspection before every deploy."
    },
    60: {
        "kicker": "PART X · LEVEL 1 FULL REBUILD EXECUTION ROADMAP",
        "core_directive": "This 60-page Bible is now the binding visual and technical contract for rebuilding BALLAST Level 1 into a flagship iOS noir interactive graphic novel. Execute the rebuild cleanly across 5 verifiable phases once you approve this direction.",
        "design_principles": [
            {
                "heading": "Phase 1 — Hybrid 8-Bit CLUT Color-Cycling & Dynamic Specular Engine",
                "detail": "Build the 256-slot silver-halide + oxblood CLUT cycling engine (`Bands A–F` with fractional sub-step blending) + boot-extracted specular highlight mask for live swinging-bulb, surging red exit bulb, and sweeping headlight relighting across Stage A and Stage B."
            },
            {
                "heading": "Phase 2 — 12-Frame Packed Herman Ink Atlas & 5-Plane Parallax Polish",
                "detail": "Upgrade Herman's sprites into one packed boot-registered 12-frame atlas (adding dedicated creep and turn-pivot coat-swing frames) and clip Plane 0 Berth 14 crane silhouettes inside Room 4A's frosted window panes for true multi-plane depth."
            },
            {
                "heading": "Phase 3–5 — Editorial UI Polish, Tactile Micro-Details & 12-State Audit Launch",
                "detail": "Refine archival 0px chrome, speaker portrait live subtle breathing/waveform animation, persistent Audio preference in `localStorage`, stairwell acoustic slapback reverb, complete 12-state headless visual QA pass, and push live to GitHub Pages (plus ready-to-wrap iOS WKWebView/CoreHaptics project structure)."
            }
        ],
        "technical_spec": {
            "metrics": [
                {"key": "Phase 1 Deliverable", "value": "Live 6-band 256-slot CLUT color cycling + specular dynamic relighting"},
                {"key": "Phase 2 Deliverable", "value": "Packed 12-frame Herman atlas + true 5-plane window/curb parallax"},
                {"key": "Phase 3 Deliverable", "value": "Animated dialogue portraits + persistent audio + stairwell reverb"},
                {"key": "Phase 4–5 Deliverable", "value": "12-state visual audit green + live GitHub Pages deployment"}
            ],
            "implementation_notes": "Every phase preserves 100% backward compatibility with `BALLAST_CH1_SAVE_V1`, stays strictly under the 1.8 MB payload cap, and passes all anti-cliché and zero-external-URL checks."
        },
        "anti_patterns": [
            "Jumping straight into Chapter 02 before Level 1 establishes an unforgettable Apple Design Award visual and interactive benchmark.",
            "Rewriting working physics or story systems from scratch instead of upgrading modularly against this 60-page spec."
        ],
        "executable_prompt": "SIGN-OFF EXECUTION GATE — REBUILD LEVEL 1 TO BIBLE SPEC: Following all 60 pages of the BALLAST Level 1 Visual Direction Bible, execute Phase 1 (256-slot Mark Ferrari CLUT color-cycling atmospheric engine + specular dynamic ink relighting), Phase 2 (12-frame packed boot-registered Herman atlas + 5-plane window/curb parallax), Phase 3 (live portrait animations + stairwell acoustic reverb + persistent audio), and Phase 4–5 (12-state visual self-audit across desktop/iPhone landscape/portrait + live deployment)."
    },
}
