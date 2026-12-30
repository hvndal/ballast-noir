import type { ChapterModule } from '../engine/chapterContract';
import type { ChapterId } from '../state/campaignTypes';
import { ch01TenementModule } from './ch01_tenement';

export const CHAPTER_REGISTRY: Partial<Record<ChapterId, ChapterModule>> = {
  ch01: ch01TenementModule,
};

export function getChapterModule(chapter: ChapterId): ChapterModule {
  const module = CHAPTER_REGISTRY[chapter];
  if (!module) throw new Error(`Chapter module not registered: ${chapter}`);
  return module;
}
