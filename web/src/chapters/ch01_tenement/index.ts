import * as THREE from 'three';
import { buildTenementDiorama } from '../../engine/CutawayBuilder';
import type { ChapterModule, ChapterSceneHandles } from '../../engine/chapterContract';
import {
  HOTSPOTS,
  NAV_MAX_DIST,
  NAV_MIN_DIST,
  findNearestSplineDist,
  sampleNavSpline,
} from '../../engine/tenementLayout';
import { CHAPTER_METADATA } from '../../state/campaignTypes';

const metadata = CHAPTER_METADATA.ch01;

export const ch01TenementModule: ChapterModule = {
  id: 'ch01',
  title: metadata.title,
  timeWindow: metadata.timeWindow,
  accentHex: metadata.accentHex,
  paperIndoorHex: metadata.paperIndoorHex,
  paperOutdoorHex: metadata.paperOutdoorHex,
  navMin: NAV_MIN_DIST,
  navMax: NAV_MAX_DIST,
  startDist: metadata.startDist,
  exitDist: 54.4,
  hotspots: HOTSPOTS,
  sampleSpline: sampleNavSpline,
  findNearestSplineDist,
  buildDiorama(scene: THREE.Scene): ChapterSceneHandles {
    const handles = buildTenementDiorama(scene);
    return {
      root: handles.archGroup,
      architectureGroup: handles.archGroup,
      cutoutGroup: handles.cutoutGroup,
      fxGroup: handles.fxGroup,
      accentMaterials: [handles.craneBeaconMat, handles.exitBulbMat, handles.pagerLedMat],
    };
  },
};
