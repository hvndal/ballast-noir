import type { BerthRoute, GameState } from './gameReducer';

export type PortraitKind = 'herman' | 'kowal' | 'phone' | 'nadia';

export interface DialogueChoice {
  label: string;
  isSilence?: boolean;
  isDeduction?: boolean;
  timedMs?: number;
  nextTurn?: number;
  onSelect?: (state: GameState) => {
    kowalOutcome?: 'pressed' | 'lied' | 'silent';
    unlockDoor4A?: boolean;
    confrontPhone?: boolean;
    finishNadia?: BerthRoute;
  };
}

export interface DialogueTurn {
  speaker: string;
  portrait: PortraitKind;
  line: string;
  italic?: boolean;
  choices: DialogueChoice[];
}

export const PROLOGUE_FRAMES = [
  {
    index: 0,
    caption: 'Eleven minutes past ten. The harbor freezes from the pilings inward, the exact way it did last winter.',
    image: './assets/cooked/prologue_port.webp',
  },
  {
    index: 1,
    caption: 'A man does not stay awake for three nights waiting for a miracle. He waits for an error in the ink.',
    image: './assets/cooked/mirror_ink.webp',
  },
  {
    index: 2,
    caption: 'Room 4A. Wet wool on the radiator. Someone has already climbed to the fourth-floor landing.',
    image: './assets/cooked/prologue_port.webp',
  },
];

export function getDialogueTurn(
  scene: 'intro' | 'kowal' | 'phone' | 'nadia',
  turn: number,
  state: GameState
): DialogueTurn {
  if (scene === 'intro') {
    if (turn === 0) {
      return {
        speaker: 'HERMAN · ROOM 4A',
        portrait: 'herman',
        italic: true,
        line: 'Water hammers in the iron radiator. Three days since the Helga file closed, and still my coat has not dried.',
        choices: [{ label: 'Look across the room', nextTurn: 1 }],
      };
    }
    return {
      speaker: 'HERMAN · ROOM 4A',
      portrait: 'herman',
      italic: true,
      line: 'The registry stub on the desk does not match the pager pulse. Across the threshold, heavy boots stop outside Door 4A.',
      choices: [{ label: 'Rise and investigate Room 4A' }],
    };
  }

  if (scene === 'kowal') {
    if (turn === 0) {
      return {
        speaker: 'MR. KOWAL · DOOR 4A',
        portrait: 'kowal',
        line: '“Back rent is due Friday, Herman. And a man in an oilskin harbor coat just paid cash downstairs asking if your lamp was lit.”',
        choices: [
          {
            label: '“Did he leave a name, or only a badge?”',
            nextTurn: 1,
            onSelect: () => ({ kowalOutcome: 'pressed' }),
          },
          {
            label: '“Tell whoever comes back the room is empty.”',
            nextTurn: 1,
            onSelect: () => ({ kowalOutcome: 'lied' }),
          },
          {
            label: '[HOLD SILENCE — let the hallway go still]',
            isSilence: true,
            timedMs: 5200,
            nextTurn: 1,
            onSelect: () => ({ kowalOutcome: 'silent' }),
          },
        ],
      };
    }
    if (turn === 1) {
      const stanceLine =
        state.kowalStance === 'silent'
          ? 'Kowal shifts his wet boots under the door slit. Silence makes old landlords confess twice as fast. “No badge,” he mutters. “He lingered by Mailbox 4A and pushed red wax under the lid.”'
          : state.kowalStance === 'lied'
            ? 'Kowal spits softly on the landing tile. “Empty coat smells like harbor brine to me. Before he left, he jammed an envelope sealed in red wax into Mailbox 4A.”'
            : 'Kowal lowers his voice to a rasp behind the oak latch. “Harbor pilot’s coat, no name. He waited by the street glass and slid red wax into Mailbox 4A.”';
      return {
        speaker: 'MR. KOWAL · DOOR 4A',
        portrait: 'kowal',
        line: stanceLine,
        choices: [
          { label: '“What kind of car is idling across the curb?”', nextTurn: 2 },
          {
            label: '[HOLD SILENCE — stare at the peephole brass]',
            isSilence: true,
            timedMs: 4800,
            nextTurn: 2,
          },
        ],
      };
    }
    return {
      speaker: 'MR. KOWAL · DOOR 4A',
      portrait: 'kowal',
      line: '“Black sedan, headlights cut, motor ticking in the sleet. Four flights down, Herman. Take the iron rail if your boots slip.”',
      choices: [
        {
          label: 'Slide the brass chain and step into the stairwell',
          onSelect: () => ({ unlockDoor4A: true }),
        },
      ],
    };
  }

  if (scene === 'phone') {
    if (turn === 0) {
      return {
        speaker: 'DEAD WIRE · 4F LANDING',
        portrait: 'phone',
        line: 'Beneath sixty cycles of copper hum, a dry steel winch bell tolls once across water. A flat voice breathes into the mouthpiece: “You are behind schedule, Herman.”',
        choices: [
          { label: '“I hear Crane 04’s iron bell behind you. You’re calling from Berth 14.”', nextTurn: 1, onSelect: () => ({ confrontPhone: true }) },
          { label: '“Who carved three tally marks behind this cradle?”', nextTurn: 1 },
          { label: '[HOLD SILENCE — listen to the harbor wind in the wire]', isSilence: true, timedMs: 5000, nextTurn: 1 },
        ],
      };
    }
    const line2 = state.phoneCallerConfronted
      ? 'A sharp intake of breath. Metal clicks hard against Bakelite—the dead wire goes completely flat before you can speak another word.'
      : '“The shift log was corrected to 22:10 tonight,” the voice whispers, already receding behind cable wind. “Stay clear of the lighted quay.” Click.';
    return {
      speaker: 'DEAD WIRE · DISCONNECTED',
      portrait: 'phone',
      line: line2,
      choices: [{ label: 'Hang up Bakelite receiver & descend four flights' }],
    };
  }

  // Nadia Belt Radio Ch. 6
  if (turn === 0) {
    return {
      speaker: 'NADIA · BELT RADIO CH. 6',
      portrait: 'nadia',
      line: 'Squelch snaps open through frozen air. “Herman—you made the curb. Did you get the brine envelope from Box 4A before the Port car rolled past?”',
      choices: [
        { label: '“I tore the wax seal in the vestibule.”', nextTurn: 1 },
        { label: '“[HOLD SILENCE — keep mic keyed in the wind]”', isSilence: true, timedMs: 4500, nextTurn: 1 },
      ],
    };
  }
  if (turn === 1) {
    const unlocked: DialogueChoice[] = [];
    if (state.deductionConfirmed) {
      unlocked.push({
        label: '[1] 22:10 DEDUCTION — “Someone razor-scraped the registry stub AFTER you wrote that note. The main Berth 14 gate is an ambush.”',
        isDeduction: true,
        nextTurn: 2,
      });
    }
    unlocked.push({
      label: `${unlocked.length + 1}. “Kowal said a man in an oilskin harbor coat came asking for me at ten.”`,
      nextTurn: 2,
    });
    unlocked.push({
      label: '[HOLD SILENCE — watch the distant crane beacon]',
      isSilence: true,
      timedMs: 4800,
      nextTurn: 2,
    });
    return {
      speaker: 'NADIA · BELT RADIO CH. 6',
      portrait: 'nadia',
      line: state.deductionConfirmed
        ? '“Watch the floodlights near the main gate—two Port Authority cars just cut their engines by the weigh station.”'
        : '“Port patrols doubled along the Berth 14 weigh gate ten minutes ago. Move careful when you reach the pilings.”',
      choices: unlocked,
    };
  }

  const finalRoute: BerthRoute = state.deductionConfirmed ? 'coal_steps' : 'lighted_quay';
  return {
    speaker: 'NADIA · BELT RADIO CH. 6',
    portrait: 'nadia',
    line: state.deductionConfirmed
      ? 'A quiet breath crosses the channel. “Good eye, Herman. Forget the main road—take the rusted coal steps behind Crane 04. I’m killing the floodlight for four minutes. Move.”'
      : '“Stay off the lighted asphalt by the weigh station, Herman. Cut past the stray dog and wait in the crane shadows until midnight.”',
    choices: [
      {
        label: state.deductionConfirmed
          ? 'Clip the radio shut & walk toward the dark coal steps behind Crane 04'
          : 'Clip the radio shut & walk east into Berth 14 sleet',
        onSelect: () => ({ finishNadia: finalRoute }),
      },
    ],
  };
}
