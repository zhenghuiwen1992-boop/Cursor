# Circle GIF Progress

_Last updated: 2025-11-28_

## What exists now
- Python generator script lives at `scripts/create_circle_gif.py` and builds a 36-frame looping animation with ripples, reticle corners, and sparkles.
- Running `python3 scripts/create_circle_gif.py` writes `assets/circle-scan.gif` (transparent background, 320x320 px) and recreates the asset deterministically.
- Pillow 12.0.0 is available in the user site-packages because it is required for drawing the frames.

## Next adjustments to consider
- Tweak hue/opacity to better match brand colors if you get updated hex codes.
- Export alternate sizes (e.g., 128 px) by changing the `SIZE` constant before rerunning.
- If you need a slower animation, raise `FRAME_DURATION_MS`.
