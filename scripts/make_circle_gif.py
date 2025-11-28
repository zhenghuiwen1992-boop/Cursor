#!/usr/bin/env python3
"""Generate an animated GIF that mimics the pulsing circle icon."""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

from PIL import Image, ImageDraw

CANVAS = 220  # square canvas so we can crop later if needed
FRAME_COUNT = 36
FRAME_DURATION_MS = 55
OUTPUT_PATH = Path(__file__).resolve().parents[1] / "assets" / "circle-pulse.gif"
BG = (239, 244, 255, 255)
ACCENT = (70, 84, 255, 255)
RING_ALPHA = 130


def draw_corner_brackets(draw: ImageDraw.ImageDraw, center: Tuple[int, int]) -> None:
    """Render the square scanning icon using four corner brackets."""
    cx, cy = center
    gap = 52
    leg = 26
    width = 8
    for dx in (-1, 1):
        for dy in (-1, 1):
            x = cx + dx * gap
            y = cy + dy * gap
            draw.line([(x - dx * leg, y), (x, y)], fill=ACCENT, width=width)
            draw.line([(x, y - dy * leg), (x, y)], fill=ACCENT, width=width)


def draw_center_details(draw: ImageDraw.ImageDraw, center: Tuple[int, int]) -> None:
    cx, cy = center
    # Target dot
    draw.ellipse([(cx - 10, cy - 10), (cx + 10, cy + 10)], fill=ACCENT)
    draw.ellipse([(cx - 3, cy - 3), (cx + 3, cy + 3)], fill=(255, 255, 255, 255))
    # Small sparkle composed of a rotated diamond
    sparkle = [(0, -15), (6, -5), (0, 5), (-6, -5)]
    sparkle_points = [
        (cx + px, cy + py - 28) for px, py in sparkle
    ]
    draw.polygon(sparkle_points, fill=ACCENT)


def add_rings(draw: ImageDraw.ImageDraw, center: Tuple[int, int], frame_index: int) -> None:
    """Draw three concentric rings that animate outward."""
    cx, cy = center
    base_radius = 55
    max_extra = 40
    wave_count = 3
    progress = frame_index / FRAME_COUNT
    for i in range(wave_count):
        local_progress = (progress + (i / wave_count)) % 1
        radius = base_radius + local_progress * max_extra
        alpha = int(RING_ALPHA * (1 - local_progress) ** 1.5)
        color = (*ACCENT[:3], max(alpha, 10))
        draw.ellipse(
            [
                (cx - radius, cy - radius),
                (cx + radius, cy + radius),
            ],
            outline=color,
            width=6,
        )


def build_frame(frame_index: int) -> Image.Image:
    image = Image.new("RGBA", (CANVAS, CANVAS), BG)
    draw = ImageDraw.Draw(image)
    center = (CANVAS // 2, CANVAS // 2)
    add_rings(draw, center, frame_index)
    draw_corner_brackets(draw, center)
    draw_center_details(draw, center)
    return image


def main() -> None:
    frames = [build_frame(i) for i in range(FRAME_COUNT)]
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUTPUT_PATH,
        save_all=True,
        append_images=frames[1:],
        optimize=True,
        duration=FRAME_DURATION_MS,
        loop=0,
        disposal=2,
    )
    print(f"Saved {OUTPUT_PATH.relative_to(Path.cwd())}")


if __name__ == "__main__":
    main()
