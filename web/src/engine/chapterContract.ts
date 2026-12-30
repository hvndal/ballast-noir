import * as THREE from 'three';
import type { CampaignCarryOverState, ChapterId } from '../state/campaignTypes';

export type SurfaceKind = 'wood' | 'tile' | 'concrete' | 'slush' | 'metal' | 'carpet';

export interface SplineSample {
  pathDist: number;
  x: number;
  y: number;
  z: number;
  zone: string;
  zoneLabel: string;
  surface: SurfaceKind;
  onStairs: boolean;
  stairSlopeDir: -1 | 0 | 1;
  defaultFacing: 1 | -1;
  behindRailing: boolean;
  inPillarShadow: boolean;
  isOutdoor: boolean;
}

export interface HotspotDef {
  id: string;
  label: string;
  verb: string;
  pathDist: number;
  radius: number;
  x: number;
  y: number;
  z: number;
  isHighlightRed?: boolean;
}

export interface ChapterSceneHandles {
  root: THREE.Group;
  architectureGroup: THREE.Group;
  cutoutGroup: THREE.Group;
  fxGroup: THREE.Group;
  accentMaterials: THREE.Material[];
  update?: (time: number, dt: number, sample: SplineSample) => void;
}

export interface ChapterModule {
  id: ChapterId;
  title: string;
  timeWindow: string;
  accentHex: string;
  paperIndoorHex: string;
  paperOutdoorHex: string;
  hullTiltRad?: number;
  navMin: number;
  navMax: number;
  startDist: number;
  exitDist: number;
  hotspots: HotspotDef[];
  sampleSpline(d: number): SplineSample;
  findNearestSplineDist?(x: number, y: number): number;
  buildDiorama(scene: THREE.Scene, carry: CampaignCarryOverState): ChapterSceneHandles;
}

export function findNearestOnSpline(module: ChapterModule, x: number, y: number): number {
  if (module.findNearestSplineDist) return module.findNearestSplineDist(x, y);
  let bestD = module.startDist;
  let bestScore = Infinity;
  for (let d = module.navMin; d <= module.navMax; d += 0.25) {
    const sample = module.sampleSpline(d);
    const dx = sample.x - x;
    const dy = (sample.y + 0.9 - y) * 1.45;
    const score = dx * dx + dy * dy;
    if (score < bestScore) {
      bestScore = score;
      bestD = d;
    }
  }
  return bestD;
}
