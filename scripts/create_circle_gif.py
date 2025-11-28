#!/usr/bin/env python3
"""Generate an animated scanning-circle GIF inspired by the provided icon."""
from __future__ import annotations

from math import sin, tau
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = 320
CENTER = SIZE // 2
FRAME_COUNT = 36
FRAME_DURATION_MS = 60

COLORS = {
    "background": (0, 0, 0, 0),
    "reticle": (63, 104, 255, 255),
    "reticle_light": (114, 144, 255, 255),
    "circle_fill": (235, 242, 255, 255),
    "circle_outline": (114, 144, 255, 255),
    "center_dot": (63, 104, 255, 255),
    "sparkle": (63, 104, 255, 255),
    "ripple": (120, 160, 255),
}

CORNER_RADIUS = 82
CORNER_LENGTH = 36
CORNER_WIDTH = 12
CIRCLE_RADIUS = 70
INNER_RADIUS = 32
RETICLE_THICKNESS = 10


def _with_alpha(rgb, alpha):
    return (*rgb[:3], alpha)


def draw_corner(draw: ImageDraw.ImageDraw, x_dir: int, y_dir: int) -> None:
    """Render an L-shaped reticle corner for the scanning effect."""
    base_x = CENTER + x_dir * CORNER_RADIUS
    base_y = CENTER + y_dir * CORNER_RADIUS

    draw.line(
        [(base_x, base_y), (base_x - x_dir * CORNER_LENGTH, base_y)],
        fill=COLORS["reticle"],
        width=CORNER_WIDTH,
        joint="curve",
    )
    draw.line(
        [(base_x, base_y), (base_x, base_y - y_dir * CORNER_LENGTH)],
        fill=COLORS["reticle"],
        width=CORNER_WIDTH,
        joint="curve",
    )


def draw_reticle(draw: ImageDraw.ImageDraw) -> None:
    for x_dir in (-1, 1):
        for y_dir in (-1, 1):
            draw_corner(draw, x_dir, y_dir)


def draw_circle(draw: ImageDraw.ImageDraw) -> None:
    box = [
        CENTER - CIRCLE_RADIUS,
        CENTER - CIRCLE_RADIUS,
        CENTER + CIRCLE_RADIUS,
        CENTER + CIRCLE_RADIUS,
    ]
    draw.ellipse(box, fill=COLORS["circle_fill"], outline=COLORS["circle_outline"], width=RETICLE_THICKNESS)

    inner_box = [
        CENTER - INNER_RADIUS,
        CENTER - INNER_RADIUS,
        CENTER + INNER_RADIUS,
        CENTER + INNER_RADIUS,
    ]
    draw.ellipse(inner_box, fill=COLORS["circle_outline"], outline=None)

    dot_radius = 12
    dot_box = [
        CENTER - dot_radius,
        CENTER - dot_radius,
        CENTER + dot_radius,
        CENTER + dot_radius,
    ]
    draw.ellipse(dot_box, fill=COLORS["center_dot"], outline=None)


def draw_sparkle(draw: ImageDraw.ImageDraw, progress: float) -> None:
    pulse = 0.8 + 0.2 * sin(tau * progress)
    size = 22 * pulse
    cx = CENTER + 70
    cy = CENTER - 40
    points = [
        (cx, cy - size),
        (cx + size * 0.8, cy),
        (cx, cy + size),
        (cx - size * 0.8, cy),
    ]
    draw.polygon(points, fill=COLORS["sparkle"])

    tiny_size = 10 * (1 - 0.3 * sin(tau * progress))
    small_cx = CENTER + 35
    small_cy = CENTER + 45
    small_points = [
        (small_cx, small_cy - tiny_size),
        (small_cx + tiny_size * 0.7, small_cy),
        (small_cx, small_cy + tiny_size),
        (small_cx - tiny_size * 0.7, small_cy),
    ]
    draw.polygon(small_points, fill=COLORS["reticle_light"])


def draw_ripples(base: Image.Image, progress: float) -> None:
    for idx in range(3):
        wave_progress = (progress + idx / 3.0) % 1.0
        radius = CIRCLE_RADIUS + 10 + wave_progress * 36
        alpha = int(160 * (1 - wave_progress))
        if alpha <= 0:
            continue

        overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
        overlay_draw = ImageDraw.Draw(overlay)
        box = [
            CENTER - radius,
            CENTER - radius,
            CENTER + radius,
            CENTER + radius,
        ]
        overlay_draw.ellipse(
            box,
            outline=_with_alpha(COLORS["ripple"], alpha),
            width=RETICLE_THICKNESS,
        )
        base.alpha_composite(overlay)


def draw_frame(frame_index: int) -> Image.Image:
    progress = frame_index / FRAME_COUNT
    frame = Image.new("RGBA", (SIZE, SIZE), COLORS["background"])
    draw = ImageDraw.Draw(frame)

    draw_ripples(frame, progress)
    draw_reticle(draw)
    draw_circle(draw)
    draw_sparkle(draw, progress)

    return frame


def build_frames() -> list[Image.Image]:
    return [draw_frame(idx) for idx in range(FRAME_COUNT)]


def main(output_path: str | Path = "assets/circle-scan.gif") -> None:
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    frames = build_frames()
    frames[0].save(
        output,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        disposal=2,
    )
    print(f"Wrote {output} ({len(frames)} frames)")


if __name__ == "__main__":
    main()
