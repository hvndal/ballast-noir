/**
 * Continuous 3D Cutaway Tenement Architecture & 54-Step Climbable Stair Spline.
 * Right-handed world coordinates (meters):
 *   +X = East toward Berth 14 harbor (0..42m)
 *   +Y = Elevation (-0.35m street curb up to +15.2m Room 4A ceiling)
 *   +Z = Toward 22-degree tilted cinema camera
 */

export type ZoneId =
  | 'Z1_ROOM_4A'
  | 'Z2A_LANDING_4F'
  | 'Z2B_STAIRWELL'
  | 'Z3A_VESTIBULE'
  | 'Z3B_SNOW_CURB';

export type SurfaceKind = 'wood' | 'tile' | 'concrete' | 'slush';

export interface SplineSample {
  pathDist: number;
  x: number;
  y: number;
  z: number;
  zone: ZoneId;
  zoneLabel: string;
  surface: SurfaceKind;
  onStairs: boolean;
  stairSlopeDir: -1 | 0 | 1; // visual X direction when descending/ascending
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

export const NAV_MIN_DIST = 0.7;
export const NAV_MAX_DIST = 55.2;

export const HOTSPOTS: HotspotDef[] = [
  { id: 'mirror', label: 'STEAMED MIRROR', verb: 'WIPE MIRROR', pathDist: 1.25, radius: 1.45, x: 1.25, y: 12.0, z: -0.6 },
  { id: 'bed', label: 'IRON BED', verb: 'INSPECT BED', pathDist: 3.3, radius: 1.35, x: 3.3, y: 12.0, z: -0.75 },
  { id: 'desk', label: 'REGISTRY DESK', verb: 'SEARCH DESK', pathDist: 6.8, radius: 1.5, x: 6.8, y: 12.0, z: -0.65 },
  { id: 'door4a', label: 'DOOR 4A · KOWAL', verb: 'ANSWER DOOR', pathDist: 8.65, radius: 1.3, x: 8.85, y: 12.0, z: -0.2, isHighlightRed: true },
  { id: 'phone', label: 'ROTARY PHONE', verb: 'LIFT RECEIVER', pathDist: 12.5, radius: 1.45, x: 12.5, y: 12.0, z: -1.1 },
  { id: 'pillar', label: 'SHADOW ALCOVE', verb: 'HIDE IN SHADOW', pathDist: 37.9, radius: 1.1, x: 24.3, y: 0.0, z: 0.25 },
  { id: 'box4a', label: 'MAILBOX 4A', verb: 'TEAR SEAL', pathDist: 40.2, radius: 1.35, x: 26.6, y: 0.0, z: -1.05, isHighlightRed: true },
  { id: 'street_door', label: 'STREET GLASS DOOR', verb: 'STEP OUTSIDE', pathDist: 42.6, radius: 1.2, x: 29.0, y: 0.0, z: 0.0 },
  { id: 'dog', label: 'STRAY BLACK DOG', verb: 'PAUSE BY DOG', pathDist: 48.0, radius: 1.5, x: 34.5, y: -0.35, z: -0.1 },
  { id: 'nadia', label: 'BELT RADIO CH. 6', verb: 'ANSWER CH. 6', pathDist: 50.6, radius: 1.8, x: 37.1, y: -0.35, z: 0.15, isHighlightRed: true },
];

// Quantize linear flight height with a tactile 28% step-riser curve so every tread feels physically planted
function stairStepY(t: number, y0: number, y1: number, steps: number): number {
  const s = t * steps;
  const i = Math.floor(s);
  const f = s - i;
  const smooth = i + (f < 0.35 ? 0 : Math.pow((f - 0.35) / 0.65, 1.35));
  const blended = t * 0.72 + (Math.min(steps, smooth) / steps) * 0.28;
  return y0 + (y1 - y0) * blended;
}

export function sampleNavSpline(rawDist: number): SplineSample {
  const d = Math.max(NAV_MIN_DIST, Math.min(NAV_MAX_DIST, rawDist));

  // Z1: Room 4A (0.0 -> 9.0)
  if (d < 9.0) {
    return {
      pathDist: d,
      x: d,
      y: 12.0,
      z: 0.0,
      zone: 'Z1_ROOM_4A',
      zoneLabel: '4F · ROOM 4A',
      surface: 'wood',
      onStairs: false,
      stairSlopeDir: 0,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Z2A: 4F Landing (9.0 -> 14.5)
  if (d < 14.5) {
    const t = (d - 9.0) / 5.5;
    return {
      pathDist: d,
      x: 9.0 + t * 5.5,
      y: 12.0,
      z: t > 0.75 ? ((t - 0.75) / 0.25) * 0.62 : 0.0,
      zone: 'Z2A_LANDING_4F',
      zoneLabel: '4F · LANDING',
      surface: 'tile',
      onStairs: false,
      stairSlopeDir: 0,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Z2B: Flight 4 (14.5 -> 19.3) | X: 14.5 -> 19.3, Y: 12.0 -> 9.0, Z: +0.62 (front)
  if (d < 19.3) {
    const t = (d - 14.5) / 4.8;
    return {
      pathDist: d,
      x: 14.5 + t * 4.8,
      y: stairStepY(t, 12.0, 9.0, 14),
      z: 0.62,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · FLIGHT 4',
      surface: 'concrete',
      onStairs: true,
      stairSlopeDir: 1,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Switchback 3F (19.3 -> 20.5)
  if (d < 20.5) {
    const t = (d - 19.3) / 1.2;
    return {
      pathDist: d,
      x: 19.3 + Math.sin(t * Math.PI) * 0.85,
      y: 9.0,
      z: 0.62 - t * 1.54,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · 3F TURN',
      surface: 'concrete',
      onStairs: false,
      stairSlopeDir: 0,
      defaultFacing: t < 0.5 ? 1 : -1,
      behindRailing: t > 0.55,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Z2B: Flight 3 (20.5 -> 25.3) | X: 19.3 -> 14.5, Y: 9.0 -> 6.0, Z: -0.92 (BEHIND RAILING!)
  if (d < 25.3) {
    const t = (d - 20.5) / 4.8;
    return {
      pathDist: d,
      x: 19.3 - t * 4.8,
      y: stairStepY(t, 9.0, 6.0, 13),
      z: -0.92,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · FLIGHT 3',
      surface: 'concrete',
      onStairs: true,
      stairSlopeDir: -1,
      defaultFacing: -1,
      behindRailing: true,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Switchback 2F (25.3 -> 26.5)
  if (d < 26.5) {
    const t = (d - 25.3) / 1.2;
    return {
      pathDist: d,
      x: 14.5 - Math.sin(t * Math.PI) * 0.55,
      y: 6.0,
      z: -0.92 + t * 1.54,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · 2F LANDING',
      surface: 'concrete',
      onStairs: false,
      stairSlopeDir: 0,
      defaultFacing: t < 0.5 ? -1 : 1,
      behindRailing: t < 0.45,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Z2B: Flight 2 (26.5 -> 31.3) | X: 14.5 -> 19.3, Y: 6.0 -> 3.0, Z: +0.62 (front)
  if (d < 31.3) {
    const t = (d - 26.5) / 4.8;
    return {
      pathDist: d,
      x: 14.5 + t * 4.8,
      y: stairStepY(t, 6.0, 3.0, 14),
      z: 0.62,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · FLIGHT 2',
      surface: 'concrete',
      onStairs: true,
      stairSlopeDir: 1,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Switchback 1F (31.3 -> 32.3)
  if (d < 32.3) {
    const t = (d - 31.3) / 1.0;
    return {
      pathDist: d,
      x: 19.3 + t * 0.2,
      y: 3.0,
      z: 0.62 - t * 0.92,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · 1F TURN',
      surface: 'concrete',
      onStairs: false,
      stairSlopeDir: 0,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Z2B: Flight 1 (32.3 -> 36.1) | X: 19.5 -> 22.5, Y: 3.0 -> 0.0, Z: -0.3 -> 0.0
  if (d < 36.1) {
    const t = (d - 32.3) / 3.8;
    return {
      pathDist: d,
      x: 19.5 + t * 3.0,
      y: stairStepY(t, 3.0, 0.0, 13),
      z: -0.3 + t * 0.3,
      zone: 'Z2B_STAIRWELL',
      zoneLabel: 'STAIRWELL · FLIGHT 1',
      surface: 'concrete',
      onStairs: true,
      stairSlopeDir: 1,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: false,
      isOutdoor: false,
    };
  }

  // Z3A: Ground Vestibule (36.1 -> 43.1) | X: 22.5 -> 29.5, Y: 0.0
  if (d < 43.1) {
    const x = 22.5 + (d - 36.1);
    const concealed = x >= 23.65 && x <= 24.95;
    // Gently tuck toward Z=+0.22 behind the front concrete pillar when inside stealth alcove!
    const zOffset = concealed ? Math.sin(((x - 23.65) / 1.3) * Math.PI) * 0.28 : 0.0;
    return {
      pathDist: d,
      x,
      y: 0.0,
      z: zOffset,
      zone: 'Z3A_VESTIBULE',
      zoneLabel: concealed ? 'VESTIBULE · PILLAR SHADOW' : 'GF · VESTIBULE',
      surface: 'tile',
      onStairs: false,
      stairSlopeDir: 0,
      defaultFacing: 1,
      behindRailing: false,
      inPillarShadow: concealed,
      isOutdoor: false,
    };
  }

  // Z3B: 2 Granite Stoop Steps (43.1 -> 44.1) then Snowbound Harbor Curb (44.1 -> 55.6)
  const x = 29.5 + (d - 43.1);
  const stoopT = Math.min(1, (d - 43.1) / 1.0);
  const y = d < 44.1 ? stairStepY(stoopT, 0.0, -0.35, 2) : -0.35;
  return {
    pathDist: d,
    x,
    y,
    z: 0.15,
    zone: 'Z3B_SNOW_CURB',
    zoneLabel: 'BERTH 14 · SNOW CURB',
    surface: 'slush',
    onStairs: d < 44.1,
    stairSlopeDir: d < 44.1 ? 1 : 0,
    defaultFacing: 1,
    behindRailing: false,
    inPillarShadow: false,
    isOutdoor: true,
  };
}

/** Map a 3D world click `(wx, wy)` back to the closest navigable spline distance! */
export function findNearestSplineDist(wx: number, wy: number): number {
  let bestD = 3.6;
  let bestScore = Infinity;
  for (let d = NAV_MIN_DIST; d <= NAV_MAX_DIST; d += 0.25) {
    const s = sampleNavSpline(d);
    const dx = s.x - wx;
    const dy = (s.y + 0.9 - wy) * 1.45; // bias elevation strongly so clicking lower flights picks that flight
    const err = dx * dx + dy * dy;
    if (err < bestScore) {
      bestScore = err;
      bestD = d;
    }
  }
  return bestD;
}
