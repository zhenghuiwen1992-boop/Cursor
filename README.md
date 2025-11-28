# Circle Pulse GIF

This repo contains a small utility script and the resulting GIF that recreates the pulsing scan-circle shown in the reference screenshot.

## Files
- `assets/circle-pulse.gif` – exported animation at 220×220px.
- `scripts/make_circle_gif.py` – Pillow-based generator that recreates the asset programmatically.

## Regenerating the GIF
1. Ensure Python 3 is available (3.10+ recommended).
2. Install Pillow if it is not already present:
   ```bash
   pip install pillow
   ```
3. Run the generator script from the repository root:
   ```bash
   python3 scripts/make_circle_gif.py
   ```
   The command will overwrite `assets/circle-pulse.gif` with the newly rendered frames.

## Customizing
- Adjust colors at the top of `scripts/make_circle_gif.py` (`BG`, `ACCENT`, `RING_ALPHA`).
- Modify the pulsing feel by tweaking `FRAME_COUNT`, `FRAME_DURATION_MS`, or the `base_radius/max_extra` values in `add_rings`.
- The corner brackets and sparkle live in `draw_corner_brackets` and `draw_center_details` respectively if you need to fine-tune their proportions.
