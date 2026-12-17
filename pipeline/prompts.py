"""Prompt templates, strict writing rules, and anti-cliche constraints for BALLAST."""

import json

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
    "pierced the silence",
    "deafening silence",
    "eyes like daggers",
    "a game of cat and mouse",
    "rain washed away",
    "ghosts of the past",
]

INTERACTION_TYPES = [
    "inspect_clue",
    "reorder_panels",
    "timed_gunshot",
    "dialogue_interrogation",
    "branching_choice",
    "wipe_rain_or_blood",
]

LAYOUT_SIZES = [
    "wide_establishing",
    "tall_vertical",
    "tight_closeup",
    "medium_two_shot",
    "inset_strip",
    "splash",
]

SYSTEM_PROMPT = f"""You are an auteur screenwriter and graphic novel dramatist crafting an interactive iOS noir graphic novel titled BALLAST — 55 pages across 5 chapters (11 pages each), unfolding over one freezing winter night (10:45 PM to 5:35 AM) in the dying port city of Calder.

AESTHETIC & CINEMA LANGUAGE (35MM PURE NOIR — MUBI / JANUS FILMS):
- Shoot every panel in your mind like 35mm black-and-white celluloid (Kodak Double-X 5222 / Ilford HP5 pushed two stops): visible silver grain, locked static frames held a beat too long, unlit deep blacks, hard practical tungsten/sodium/fluorescent light, wet wool, salt crust, frost on iron.
- ZERO cyberpunk neon. ZERO corny comic-book melodrama. Think Jean-Pierre Melville (Le Samourai), Bela Tarr (The Man from London), Ingmar Bergman (Winter Light), Robert Bresson, Allen Baron (Blast of Silence), and Diao Yinan (Black Coal, Thin Ice).
- ONE physical narrative accent color per level (never glowing; strictly physical material/light: oxblood red, sodium amber, fluorescent ice cyan, tungsten brass, distress flare orange).

PROTAGONIST & PHILOSOPHICAL DNA:
- Herman (28): Night-desk maritime registrar in Calder. Quiet, polite, perpetually bruised, overlooked — an archetype of Tobey Maguire's Peter Parker carrying heavy Kafkaesque teenage years (suffocating corridors, silent guilt without a verdict, late rent, absorbing indignities with gentle deadpan endurance).
- Despite everyone's contempt, he loved a prostitute named Katja for two winters — the one warm reality he refused to rationalize away before the port swallowed her trace.
- Literary spine (embodied through concrete imagery and behavior — NEVER name-drop philosophers or lecture):
  * Yukio Mishima (TOP influence): austere bodily discipline, stark beauty of snow/iron/blood on white, contempt for soft bourgeois hypocrisy, quiet fatalistic resolve toward an irrevocable act before dawn.
  * Thomas Mann: Faustian coldness and complicity, grave age stared down at 28, civic rot beneath polite manners.
  * Franz Kafka: absurd port bureaucracy, rubber stamps, doors leading into identical damp hallways.
  * Arthur Schopenhauer & Friedrich Nietzsche: existence as blind grinding Will; uncanny eternal recurrence ("these events have ballooned before — a call, a weird recurring existence").
  * Ernst Junger: crystalline, detached precision observing violence, snow, glass, and steel without flinching.
- RELENTLESS: For all his existential lament over why, how, and what we even exist for, Herman NEVER quits. He absorbs every blow, stands back up bleeding, and walks forward.

STRICT WRITING & ANTI-CLICHE RULES:
- BANNED PHRASES (never use any of these or close variants): {", ".join(BANNED_CLICHES)}.
- SHOW, DON'T TELL: Keep every narration_box strictly under 30 words. Use null on panels where silence hits harder.
- Anchor all reflection in concrete sensory details: wet wool, rusted radiator, burnt diner coffee, fluorescent ballast hum, cracked watch crystal, brine slush, carbon paper, diesel sheen.
- Dialogue: sharp, sparse, subtext-heavy, adult. No speechifying.
- Pacing: Every single page MUST end with forward momentum or a punchy visual hook.
- Output ONLY valid raw JSON with no markdown prose outside the JSON object.
"""


def build_bible_prompt() -> str:
    return """Generate Stage A: the complete Story Bible (bible.json) for BALLAST.

Return a single valid JSON object with this exact schema:
{
  "title": "BALLAST",
  "logline": "string",
  "setting": {
    "city": "Calder",
    "season_and_window": "February freeze, 10:45 PM - 5:35 AM",
    "atmosphere": "string",
    "visual_motif": "string (35mm B&W grain, framing, single physical accent color rule)"
  },
  "premise": {
    "conspiracy": "string",
    "faustian_pact": "string",
    "personal_betrayal": "string",
    "deja_vu_call": "string (the uncanny feeling these events have ballooned before)"
  },
  "philosophical_lens": ["Yukio Mishima (primary)", "Thomas Mann", "Franz Kafka", "Arthur Schopenhauer", "Friedrich Nietzsche", "Ernst Junger"],
  "characters": [
    {
      "id": "snake_case_id",
      "name": "string",
      "age": 28,
      "role": "protagonist | ally | lieutenant | antagonist",
      "occupation": "string",
      "speech_pattern": "string",
      "flaw": "string",
      "hidden_motive": "string",
      "physical_note": "string"
    }
  ],
  "levels": [
    {
      "level": 1,
      "title": "string",
      "location": "string",
      "time_window": "string",
      "accent_color": "string",
      "accent_hex": "#xxxxxx",
      "camera_grammar": "string",
      "summary": "string",
      "turning_point": "string",
      "cliffhanger": "string"
    }
  ]
}

Requirements:
- Exactly 7 characters: Herman (28, protagonist), 2 allies/informants, 3 mid-level lieutenants, 1 main antagonist.
- Exactly 5 levels spanning one escalating winter night.
- Preserve Herman's core backstory: Kafkaesque youth, Tobey-Parker-style bruised relentless quiet endurance, loved a prostitute named Katja despite contempt, Faustian maritime registry pact, recurring sense of a summons/call that has ballooned before, relentless refusal to quit."""


def build_outline_prompt(bible: dict) -> str:
    return f"""Using this Story Bible, generate Stage B: the complete 55-page Beat Sheet (outline.json) — 5 levels, 11 distinct pages per level (55 pages total).

STORY BIBLE:
{json.dumps(bible, indent=2)}

Return a single valid JSON object with this exact schema:
{{
  "total_pages": 55,
  "levels": [
    {{
      "level": 1,
      "title": "string",
      "accent_color": "string",
      "pages": [
        {{
          "level": 1,
          "page": 1,
          "global_page": 1,
          "location": "string",
          "time_of_night": "HH:MM PM/AM",
          "characters_present": ["character_id"],
          "plot_beat": "2-3 concrete sentences describing what changes by the end of this page.",
          "ending_hook": "1 crisp sentence for the final panel's page-turner pull.",
          "interaction_type": "one of: {', '.join(INTERACTION_TYPES)}",
          "interaction_concept": "Brief tactile iOS touch concept serving the 35mm cinema."
        }}
      ]
    }}
  ]
}}

Rules:
- Vary interaction_type across consecutive pages (avoid repeating the same mechanic back-to-back).
- Every level must have pages 1..11 (global_page 1..55).
- Page 11 of each level must land the level's cliffhanger cleanly into the next level's Page 1.
- Level 5 Page 11 must deliver the irrevocable Mishima-stark final interactive choice and quiet 5:35 AM dawn closing frame."""


def build_page_prompt(
    bible_slice: dict,
    state: dict,
    prev_two_panels: list,
    beat: dict,
) -> str:
    return f"""Write Stage C: Page {beat['page']:02d} of Level {beat['level']} (Global Page {beat['global_page']}/55) of BALLAST.

1. RELEVANT STORY BIBLE SLICE:
{json.dumps(bible_slice, indent=2)}

2. CURRENT ROLLING MEMORY (state.json):
{json.dumps(state, indent=2)}

3. FINAL 2 PANELS OF PREVIOUS PAGE (for seamless panel-to-panel flow):
{json.dumps(prev_two_panels, indent=2)}

4. CURRENT PAGE BEAT:
{json.dumps(beat, indent=2)}

Return a single valid JSON object with this exact schema:
{{
  "level": {beat['level']},
  "page": {beat['page']},
  "global_page": {beat['global_page']},
  "location": "{beat['location']}",
  "time_of_night": "{beat['time_of_night']}",
  "accent_color": "{bible_slice['level_arc']['accent_color']}",
  "panels": [
    {{
      "panel_number": 1,
      "layout_size": "one of: {', '.join(LAYOUT_SIZES)}",
      "visual_direction": "Concrete 35mm camera angle, lens feel, shadow placement, grain/weather, and restrained accent-color detail renderable by an illustrator.",
      "narration_box": "Under 30 words in Herman's bleak, literary first-person voice — or null when silence hits harder.",
      "dialogue": [
        {{"speaker": "Name", "line": "Sharp, sparse, subtext-heavy line."}}
      ],
      "sfx_and_haptics": "Concrete sound cue / iOS haptic feel",
      "interaction": null
    }}
  ],
  "state_update": {{
    "injuries": ["complete updated list of Herman's active physical injuries"],
    "ammo": 0,
    "painkillers": 0,
    "clues_uncovered": ["short clue labels added/kept"],
    "dead_or_trapped": ["names of dead or trapped characters"],
    "active_lies": ["active deceptions still in play"],
    "deja_vu_echoes": ["recurring motif Herman noticed"]
  }}
}}

Requirements:
- Strictly 4 to 6 panels.
- Exactly ONE panel on this page must have a non-null `interaction` object:
  {{"type": "{beat['interaction_type']}", "prompt": "Short tactile iOS player instruction", "outcome_flags": ["flag_name"]}}
- All other panels must have `"interaction": null`.
- Keep EVERY non-null `narration_box` strictly under 30 words (aim for 8-24 words; use null on at least 1 panel where image and sound carry the beat).
- Zero banned cliches. Concrete sensory realism. End the final panel on a taut visual or dramatic hook."""
