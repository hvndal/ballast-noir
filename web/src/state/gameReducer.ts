import {
  CHAPTER_METADATA,
  CHAPTER_ORDER,
  isChapterId,
  type Berth14Route,
  type ChapterId,
  type ClueItem,
  type DawnEnding,
  type KowalStance,
} from './campaignTypes';

export type { ClueItem, KowalStance };
export type BerthRoute = Berth14Route;
export type InputMode = 'kbm' | 'gamepad' | 'touch';
export type ModalKind =
  | null
  | 'mirror'
  | 'desk'
  | 'phone'
  | 'envelope'
  | 'ledger'
  | 'settings';

export type DialogueSceneId = 'intro' | 'kowal' | 'phone' | 'nadia' | null;

export interface StoryLogEntry {
  id: string;
  speaker: string;
  line: string;
  choiceLabel?: string;
  isSilence?: boolean;
}

export interface AccessibilitySettings {
  textScale: 1 | 1.15 | 1.3;
  reducedMotion: boolean;
  instantReveal: boolean;
  highContrast: boolean;
  audioEnabled: boolean;
}

export interface GameState {
  currentChapter: ChapterId;
  unlockedChapters: ChapterId[];
  completedChapters: ChapterId[];
  campaignFlags: Record<string, string | number | boolean>;
  injuries: string[];
  confirmedDeductions: string[];
  moralLedgerScore: number;
  finalEnding: DawnEnding;
  devUnlockAll: boolean;
  prologueDone: boolean;
  prologueBeat: number;
  pathDist: number;
  mirrorWiped: boolean;
  bedInspected: boolean;
  bedInspectCount: number;
  deskStubFound: boolean;
  drawerOpened: boolean;
  watchTapped: boolean;
  cylinderSpun: boolean;
  kowalStance: KowalStance;
  door4AUnlocked: boolean;
  phoneLifted: boolean;
  phoneCallerConfronted: boolean;
  box4ATorn: boolean;
  clues: ClueItem[];
  deductionConfirmed: boolean;
  spliceCount: number;
  dogVisited: boolean;
  nadiaCompleted: boolean;
  berth14Route: BerthRoute;
  chapterFinished: boolean;
  storyLog: StoryLogEntry[];
  activeModal: ModalKind;
  activeDialogue: DialogueSceneId;
  dialogueTurn: number;
  whisper: string | null;
  whisperId: number;
  hasSavedSession: boolean;
  inputMode: InputMode;
  settings: AccessibilitySettings;
}

export const CLUE_CATALOG: Record<string, ClueItem> = {
  mirror_pager: {
    id: 'mirror_pager',
    title: 'Pager Reflection in Steam',
    tag: 'ROOM 4A · 22:10',
    summary: 'Single oxblood LED pulsed behind Herman inside the bathroom glass.',
    scribble: './assets/cooked/scribbles/scribble_08_mirror.webp',
    timestamp: '22:10',
  },
  desk_stub_2210: {
    id: 'desk_stub_2210',
    title: 'Razor-Scraped 22:10 Stub',
    tag: 'DESK BLOTTER · FORGERY',
    summary: 'Harbor Registry Slip #409: the entry digit at 22:10 was thinned by a razor blade after stamping.',
    scribble: './assets/cooked/scribbles/scribble_09_stub.webp',
    timestamp: '22:10',
  },
  phone_crane_audio: {
    id: 'phone_crane_audio',
    title: 'Dead-Wire Crane Winch & |||',
    tag: '4F PHONE · TALLY',
    summary: 'Three red-wax scratches behind the Bakelite cradle. Over the dead wire: Berth 14 Crane 04 idling.',
    scribble: './assets/cooked/scribbles/scribble_07_phone.webp',
    timestamp: '22:14',
  },
  box4a_crane04_slip: {
    id: 'box4a_crane04_slip',
    title: "Nadia's Crane 04 Brine Slip",
    tag: 'BOX 4A · WAX SEAL',
    summary: 'Sealed in red anchor wax: "Berth 14 — Crane 04. Check the cold locker before 22:10. — N."',
    scribble: './assets/cooked/scribbles/scribble_05_waxseal.webp',
    timestamp: '22:10',
  },
};

const STORAGE_KEY = 'ballast_campaign_v3';
const LEGACY_STORAGE_KEY = 'ballast_ch1_react_v2';
const AUDIO_PREF_KEY = 'BALLAST_AUDIO_PREF';

export const DEFAULT_SETTINGS: AccessibilitySettings = {
  textScale: 1,
  reducedMotion:
    typeof window !== 'undefined' &&
    Boolean(window.matchMedia?.('(prefers-reduced-motion: reduce)').matches),
  instantReveal: false,
  highContrast: false,
  audioEnabled: true,
};

export function createInitialState(): GameState {
  let audioPref = true;
  try {
    const rawPref = localStorage.getItem(AUDIO_PREF_KEY);
    if (rawPref === '0') audioPref = false;
  } catch {
    // Ignore storage denial in Private Mode
  }

  return {
    currentChapter: 'ch01',
    unlockedChapters: ['ch01'],
    completedChapters: [],
    campaignFlags: {},
    injuries: [],
    confirmedDeductions: [],
    moralLedgerScore: 0,
    finalEnding: null,
    devUnlockAll: false,
    prologueDone: false,
    prologueBeat: 0,
    pathDist: 3.6,
    mirrorWiped: false,
    bedInspected: false,
    bedInspectCount: 0,
    deskStubFound: false,
    drawerOpened: false,
    watchTapped: false,
    cylinderSpun: false,
    kowalStance: null,
    door4AUnlocked: false,
    phoneLifted: false,
    phoneCallerConfronted: false,
    box4ATorn: false,
    clues: [],
    deductionConfirmed: false,
    spliceCount: 0,
    dogVisited: false,
    nadiaCompleted: false,
    berth14Route: 'lighted_quay',
    chapterFinished: false,
    storyLog: [],
    activeModal: null,
    activeDialogue: null,
    dialogueTurn: 0,
    whisper: null,
    whisperId: 0,
    hasSavedSession: false,
    inputMode: 'kbm',
    settings: { ...DEFAULT_SETTINGS, audioEnabled: audioPref },
  };
}

export function loadSavedState(): GameState | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY) || localStorage.getItem(LEGACY_STORAGE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as Partial<GameState>;
    const base = createInitialState();
    const currentChapter = parsed.currentChapter && CHAPTER_ORDER.includes(parsed.currentChapter)
      ? parsed.currentChapter
      : 'ch01';
    return {
      ...base,
      ...parsed,
      currentChapter,
      unlockedChapters: parsed.unlockedChapters?.length ? parsed.unlockedChapters : [currentChapter],
      completedChapters: parsed.completedChapters || [],
      campaignFlags: { ...base.campaignFlags, ...(parsed.campaignFlags || {}) },
      injuries: parsed.injuries || [],
      confirmedDeductions: parsed.confirmedDeductions || [],
      clues: parsed.clues || [],
      activeModal: null,
      activeDialogue: null,
      chapterFinished: false,
      hasSavedSession: true,
      settings: { ...base.settings, ...(parsed.settings || {}) },
    };
  } catch {
    return null;
  }
}

export function persistGameState(state: GameState): void {
  try {
    localStorage.setItem(AUDIO_PREF_KEY, state.settings.audioEnabled ? '1' : '0');
    const persistent: Partial<GameState> = { ...state };
    delete persistent.activeModal;
    delete persistent.activeDialogue;
    delete persistent.whisper;
    delete persistent.hasSavedSession;
    if (persistent.pathDist !== undefined) persistent.pathDist = Number(persistent.pathDist.toFixed(2));
    if (persistent.storyLog) persistent.storyLog = persistent.storyLog.slice(-80);
    localStorage.setItem(STORAGE_KEY, JSON.stringify(persistent));
  } catch {
    return;
  }
}

export function clearSavedState(): void {
  try {
    localStorage.removeItem(STORAGE_KEY);
    localStorage.removeItem(LEGACY_STORAGE_KEY);
  } catch {
    // ignore
  }
}

export function applyAuditQueryOverrides(base: GameState): GameState {
  if (typeof window === 'undefined') return base;
  const qp = new URLSearchParams(window.location.search);
  const st = { ...base };
  const requestedChapter = qp.get('chapter');
  if (isChapterId(requestedChapter)) {
    st.currentChapter = requestedChapter;
    st.unlockedChapters = Array.from(new Set([...st.unlockedChapters, requestedChapter]));
    st.pathDist = requestedChapter === 'ch02' && st.berth14Route === 'coal_steps'
      ? 3.5
      : CHAPTER_METADATA[requestedChapter].startDist;
    st.chapterFinished = false;
    st.activeModal = null;
    st.activeDialogue = null;
  }
  if (qp.get('devUnlock') === '1') {
    st.devUnlockAll = true;
    st.unlockedChapters = [...CHAPTER_ORDER];
  }

  const addClue = (id: string) => {
    const c = CLUE_CATALOG[id];
    if (c && !st.clues.some((x) => x.id === id)) {
      st.clues = [...st.clues, c];
    }
  };

  if (qp.get('skip') === '1') {
    st.prologueDone = true;
  }
  const p = qp.get('path');
  if (p !== null && !Number.isNaN(Number(p))) {
    st.pathDist = Math.max(0.6, Math.min(55.2, Number(p)));
  }
  if (qp.get('unlocked') === '1') {
    st.door4AUnlocked = true;
    st.kowalStance = 'silent';
  }
  if (qp.get('linkable') === '1' || qp.get('deduced') === '1') {
    st.mirrorWiped = true;
    st.deskStubFound = true;
    st.box4ATorn = true;
    st.door4AUnlocked = true;
    st.kowalStance = 'silent';
    addClue('mirror_pager');
    addClue('desk_stub_2210');
    addClue('phone_crane_audio');
    addClue('box4a_crane04_slip');
  }
  if (qp.get('deduced') === '1') {
    st.deductionConfirmed = true;
    st.berth14Route = 'coal_steps';
  }
  const modal = qp.get('open') as ModalKind | 'kowal' | 'nadia' | 'dossier' | 'phone_talk' | null;
  if (modal === 'kowal') {
    st.activeDialogue = 'kowal';
    st.dialogueTurn = Number(qp.get('turn') || '0');
  } else if (modal === 'nadia') {
    st.activeDialogue = 'nadia';
    st.dialogueTurn = Number(qp.get('turn') || '1');
  } else if (modal === 'phone_talk') {
    st.phoneLifted = true;
    st.activeDialogue = 'phone';
  } else if (modal === 'dossier') {
    st.nadiaCompleted = true;
    st.chapterFinished = true;
  } else if (modal && ['mirror', 'desk', 'phone', 'envelope', 'ledger', 'settings'].includes(modal)) {
    st.activeModal = modal as ModalKind;
  }
  return st;
}

export function computeActiveLead(state: GameState): string {
  if (!state.prologueDone) return 'COLD OPEN — FEBRUARY RAIN AT BERTH 14';
  if (state.currentChapter !== 'ch01') {
    return `CHAPTER ${CHAPTER_METADATA[state.currentChapter].number} · Inspect marked evidence and reach the exit.`;
  }
  if (!state.door4AUnlocked) {
    if (!state.deskStubFound && !state.mirrorWiped) {
      return 'Inspect Room 4A (Mirror, Bed, or Desk) — or answer Door 4A.';
    }
    if (!state.deskStubFound) {
      return 'Check the Registry Desk on the right before answering Door 4A.';
    }
    return 'Knock at Door 4A — confront Mr. Kowal in the doorway.';
  }
  if (!state.phoneLifted && state.pathDist < 16) {
    return 'Step onto the 4th-floor landing — lift the ringing wall telephone.';
  }
  if (state.pathDist >= 13.5 && state.pathDist < 36.1) {
    return 'Descend all 4 concrete stair flights toward the ground vestibule.';
  }
  if (state.pathDist >= 35.5 && state.pathDist < 43.2) {
    if (!state.box4ATorn) {
      return 'Open Mailbox 4A for the wax envelope — watch the red exit bulb for headlights.';
    }
    return 'Wait out the unmarked sedan behind the concrete pillar, then slip onto the curb.';
  }
  if (isLedgerReadyToLink(state) && !state.deductionConfirmed) {
    return '22:10 contradiction waiting — open Ledger [Y/N] to connect the forged stubs.';
  }
  if (!state.nadiaCompleted) {
    return 'Cross past the stray dog by the streetlamp — answer Nadia on Belt Radio Ch. 6.';
  }
  if (state.berth14Route === 'coal_steps') {
    return 'Walk east past the coughing dog toward the dark coal steps behind Crane 04.';
  }
  return 'Walk east along the snowbound curb toward Berth 14.';
}

export function isLedgerReadyToLink(state: GameState): boolean {
  const hasStub = state.clues.some((c) => c.id === 'desk_stub_2210');
  const hasSlip = state.clues.some((c) => c.id === 'box4a_crane04_slip');
  return hasStub && hasSlip && !state.deductionConfirmed;
}

export type GameAction =
  | { type: 'ADVANCE_PROLOGUE' }
  | { type: 'SKIP_PROLOGUE'; resume?: boolean }
  | { type: 'SET_PATH_DIST'; pathDist: number }
  | { type: 'OPEN_MODAL'; modal: ModalKind }
  | { type: 'OPEN_DIALOGUE'; scene: DialogueSceneId; turn?: number }
  | { type: 'SET_DIALOGUE_TURN'; turn: number }
  | { type: 'CLOSE_OVERLAYS' }
  | { type: 'MARK_MIRROR_WIPED' }
  | { type: 'INSPECT_IRON_BED' }
  | { type: 'MARK_DESK_STUB' }
  | { type: 'MARK_DRAWER_STATE'; field: 'drawerOpened' | 'watchTapped' | 'cylinderSpun' }
  | { type: 'SET_KOWAL_OUTCOME'; stance: KowalStance; unlockDoor?: boolean }
  | { type: 'MARK_PHONE_LIFTED'; confronted?: boolean }
  | { type: 'MARK_BOX4A_TORN' }
  | { type: 'CONFIRM_DEDUCTION' }
  | { type: 'INCREMENT_SPLICE' }
  | { type: 'VISIT_DOG' }
  | { type: 'COMPLETE_NADIA'; route: BerthRoute }
  | { type: 'FINISH_CHAPTER' }
  | { type: 'APPEND_LOG'; entry: StoryLogEntry }
  | { type: 'SET_WHISPER'; text: string | null }
  | { type: 'SET_INPUT_MODE'; mode: InputMode }
  | { type: 'UPDATE_SETTINGS'; patch: Partial<AccessibilitySettings> }
  | { type: 'ADVANCE_TO_CHAPTER'; chapter: ChapterId }
  | { type: 'RESET_CHAPTER' };

export function gameReducer(state: GameState, action: GameAction): GameState {
  const pushClue = (clues: ClueItem[], id: string): ClueItem[] => {
    const item = CLUE_CATALOG[id];
    if (!item || clues.some((c) => c.id === id)) return clues;
    return [...clues, item];
  };

  switch (action.type) {
    case 'ADVANCE_PROLOGUE':
      if (state.prologueBeat >= 2) {
        return { ...state, prologueDone: true, activeDialogue: 'intro', dialogueTurn: 0 };
      }
      return { ...state, prologueBeat: state.prologueBeat + 1 };

    case 'SKIP_PROLOGUE': {
      if (action.resume) {
        const saved = loadSavedState();
        if (saved) return { ...saved, prologueDone: true };
      }
      return { ...state, prologueDone: true };
    }

    case 'SET_PATH_DIST':
      return { ...state, pathDist: action.pathDist };

    case 'OPEN_MODAL':
      return { ...state, activeModal: action.modal, activeDialogue: null };

    case 'OPEN_DIALOGUE':
      return {
        ...state,
        activeModal: null,
        activeDialogue: action.scene,
        dialogueTurn: action.turn ?? 0,
      };

    case 'SET_DIALOGUE_TURN':
      return { ...state, dialogueTurn: action.turn };

    case 'CLOSE_OVERLAYS':
      return { ...state, activeModal: null, activeDialogue: null };

    case 'MARK_MIRROR_WIPED':
      return {
        ...state,
        mirrorWiped: true,
        clues: pushClue(state.clues, 'mirror_pager'),
        whisper: 'A pale red dot blinks in the wet glass behind his shoulder.',
        whisperId: state.whisperId + 1,
      };

    case 'INSPECT_IRON_BED': {
      const n = state.bedInspectCount + 1;
      return {
        ...state,
        bedInspected: true,
        bedInspectCount: n,
        whisper:
          n === 1
            ? 'Slept two nights in a damp coat. Rust keeps better hours than men.'
            : 'Still damp. Sleep can wait until dawn.',
        whisperId: state.whisperId + 1,
      };
    }

    case 'MARK_DESK_STUB':
      return {
        ...state,
        deskStubFound: true,
        clues: pushClue(state.clues, 'desk_stub_2210'),
      };

    case 'MARK_DRAWER_STATE':
      return { ...state, [action.field]: true };

    case 'SET_KOWAL_OUTCOME':
      return {
        ...state,
        kowalStance: action.stance ?? state.kowalStance,
        door4AUnlocked: action.unlockDoor ? true : state.door4AUnlocked,
      };

    case 'MARK_PHONE_LIFTED':
      return {
        ...state,
        phoneLifted: true,
        phoneCallerConfronted: action.confronted ? true : state.phoneCallerConfronted,
        clues: pushClue(state.clues, 'phone_crane_audio'),
      };

    case 'MARK_BOX4A_TORN':
      return {
        ...state,
        box4ATorn: true,
        clues: pushClue(state.clues, 'box4a_crane04_slip'),
      };

    case 'CONFIRM_DEDUCTION':
      return {
        ...state,
        deductionConfirmed: true,
        whisper: '22:10 forged after Nadia left the envelope. The main gate at Berth 14 is a trap.',
        whisperId: state.whisperId + 1,
      };

    case 'INCREMENT_SPLICE':
      return {
        ...state,
        spliceCount: state.spliceCount + 1,
        pathDist: 35.8,
        whisper:
          state.spliceCount === 0
            ? 'The same tires on wet salt. I have already stood on this bottom step.'
            : null,
        whisperId: state.whisperId + 1,
      };

    case 'VISIT_DOG':
      return {
        ...state,
        dogVisited: true,
        whisper: 'Warm breath over black water. Neither of us owns a dry room tonight.',
        whisperId: state.whisperId + 1,
      };

    case 'COMPLETE_NADIA':
      return {
        ...state,
        nadiaCompleted: true,
        berth14Route: action.route,
        activeDialogue: null,
        whisper:
          action.route === 'coal_steps'
            ? 'Unguarded coal steps behind Crane 04. Nadia drops the floodlight.'
            : 'Keep clear of the lighted quay. Cranes wait ahead in freezing sleet.',
        whisperId: state.whisperId + 1,
      };

    case 'FINISH_CHAPTER':
      return { ...state, chapterFinished: true, activeModal: null, activeDialogue: null };

    case 'APPEND_LOG': {
      if (state.storyLog.some((e) => e.id === action.entry.id)) return state;
      return { ...state, storyLog: [...state.storyLog, action.entry] };
    }

    case 'SET_WHISPER':
      return { ...state, whisper: action.text, whisperId: state.whisperId + 1 };

    case 'SET_INPUT_MODE':
      return state.inputMode === action.mode ? state : { ...state, inputMode: action.mode };

    case 'UPDATE_SETTINGS':
      return { ...state, settings: { ...state.settings, ...action.patch } };

    case 'ADVANCE_TO_CHAPTER': {
      const completedChapters = Array.from(new Set([...state.completedChapters, state.currentChapter]));
      const unlockedChapters = Array.from(new Set([...state.unlockedChapters, action.chapter]));
      const startDist = action.chapter === 'ch02' && state.berth14Route === 'coal_steps'
        ? 3.5
        : CHAPTER_METADATA[action.chapter].startDist;
      return {
        ...state,
        currentChapter: action.chapter,
        unlockedChapters,
        completedChapters,
        pathDist: startDist,
        chapterFinished: false,
        activeModal: null,
        activeDialogue: null,
        dialogueTurn: 0,
        prologueDone: true,
        finalEnding: action.chapter === 'ch06' ? null : state.finalEnding,
      };
    }

    case 'RESET_CHAPTER': {
      clearSavedState();
      const fresh = createInitialState();
      return { ...fresh, settings: state.settings, prologueDone: true };
    }

    default:
      return state;
  }
}
