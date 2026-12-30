export type ChapterId = 'ch01' | 'ch02' | 'ch03' | 'ch04' | 'ch05' | 'ch06';

export type Berth14Route = 'coal_steps' | 'lighted_quay';
export type KowalStance = 'pressed' | 'lied' | 'silent' | null;
export type DawnEnding = 'broadcast_names' | 'open_mic' | 'silence' | null;

export interface ClueItem {
  id: string;
  title: string;
  tag: string;
  summary: string;
  scribble: string;
  timestamp: string;
  chapter?: ChapterId;
}

export interface ChapterMetadata {
  id: ChapterId;
  number: number;
  title: string;
  shortTitle: string;
  timeWindow: string;
  timestamp: string;
  accentHex: string;
  paperIndoorHex: string;
  paperOutdoorHex: string;
  startDist: number;
  navMin: number;
  navMax: number;
}

export const CHAPTER_ORDER: ChapterId[] = ['ch01', 'ch02', 'ch03', 'ch04', 'ch05', 'ch06'];

export const CHAPTER_METADATA: Record<ChapterId, ChapterMetadata> = {
  ch01: {
    id: 'ch01', number: 1, title: 'The Room & The Stairs', shortTitle: 'Room 4A',
    timeWindow: '10:45 PM – 11:05 PM', timestamp: '10:45 PM', accentHex: '#8A2222',
    paperIndoorHex: '#EDE6D6', paperOutdoorHex: '#E2E7EC', startDist: 3.6, navMin: 0.7, navMax: 55.2,
  },
  ch02: {
    id: 'ch02', number: 2, title: 'Berth 14 & The Morgue', shortTitle: 'Berth 14 & Morgue',
    timeWindow: '11:05 PM – 12:00 AM', timestamp: '11:05 PM', accentHex: '#7A1C1C',
    paperIndoorHex: '#E9E2D5', paperOutdoorHex: '#DDE3E8', startDist: 0.8, navMin: 0.4, navMax: 52,
  },
  ch03: {
    id: 'ch03', number: 3, title: 'The Viaduct & Diner 19', shortTitle: 'Viaduct & Diner 19',
    timeWindow: '12:05 AM – 01:25 AM', timestamp: '12:05 AM', accentHex: '#C87D20',
    paperIndoorHex: '#ECE2CE', paperOutdoorHex: '#DEE3E8', startDist: 0.8, navMin: 0.4, navMax: 56,
  },
  ch04: {
    id: 'ch04', number: 4, title: 'Quay 4 Cold Storage', shortTitle: 'Quay 4 Cold Storage',
    timeWindow: '01:30 AM – 02:50 AM', timestamp: '01:30 AM', accentHex: '#7CC6D6',
    paperIndoorHex: '#E2E8E8', paperOutdoorHex: '#DCE5EA', startDist: 0.8, navMin: 0.4, navMax: 48,
  },
  ch05: {
    id: 'ch05', number: 5, title: 'The Harborview Grand', shortTitle: 'Harborview Grand',
    timeWindow: '02:55 AM – 04:10 AM', timestamp: '02:55 AM', accentHex: '#B58D3D',
    paperIndoorHex: '#ECE3D2', paperOutdoorHex: '#E1E5E9', startDist: 0.8, navMin: 0.4, navMax: 46,
  },
  ch06: {
    id: 'ch06', number: 6, title: 'The Breakwater & MV Orla', shortTitle: 'Breakwater & MV Orla',
    timeWindow: '04:15 AM – 05:35 AM', timestamp: '04:15 AM', accentHex: '#D94E1F',
    paperIndoorHex: '#E5E3DE', paperOutdoorHex: '#D8DCE2', startDist: 0.8, navMin: 0.4, navMax: 54,
  },
};

export interface CampaignCarryOverState {
  berth14Route: Berth14Route;
  kowalStance: KowalStance;
  injuries: string[];
  allClues: ClueItem[];
  confirmedDeductions: string[];
  totalSplices: number;
  moralLedgerScore: number;
}

export function isChapterId(value: string | null): value is ChapterId {
  return Boolean(value && CHAPTER_ORDER.includes(value as ChapterId));
}

export function getNextChapter(chapter: ChapterId): ChapterId | null {
  const index = CHAPTER_ORDER.indexOf(chapter);
  return index >= 0 && index < CHAPTER_ORDER.length - 1 ? CHAPTER_ORDER[index + 1] : null;
}
