# Pending AI art prompts

SPRITE_CAPABILITY: DEFERRED_ART

The campaign is playable before the remaining raster art arrives. `pipeline/generate_fallback_sprites.py` reads the canonical outputs in `assets/art_pack/prompts_001_105.json` and creates lightweight monochrome WebP placeholders only where no file exists. Existing Nano Banana sprites are never overwritten.

Runtime images and textures also use `web/src/engine/spriteResolver.ts`, which keeps a crisp ink card visible until the canonical real image loads. Replace any placeholder by adding the real WebP at the same canonical path; no code edit is required.

Raw prompts for missing chapter assets are written beside this file as `ch02_sprites.md` through `ch06_sprites.md` when their fallback batches are generated.
