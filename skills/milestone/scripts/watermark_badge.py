#!/usr/bin/env python3
"""Build the Roogo watermark badge: a white circle holding the logo, top-right
on a transparent overlay the size of the video.

Every Roogo video carries this badge on its main content. Leave it off only on
spans that already show the full centred Roogo logo (title or end cards). A
milestone graphic is main content, so the badge stays on it.

Copied from the video-avantage package so this skill stays self-contained.

Usage:
    python3 watermark_badge.py --logo path/to/logo.png --out watermark.png
    python3 watermark_badge.py --logo logo.png --out wm.png --width 1080 \
        --height 1920 --logo-height 84 --margin 40

Composite over the whole video:

    ffmpeg -y -i video_silent.mp4 -i watermark.png -filter_complex \
      "[0:v][1:v]overlay=0:0[v]" -map "[v]" -c:v libx264 -crf 18 \
      -pix_fmt yuv420p video_wm.mp4

If the video ends on a card with the full centred logo starting at E seconds,
use overlay=0:0:enable='lt(t,E)' instead.
"""

import argparse

from PIL import Image, ImageDraw

CIRCLE_FILL = (255, 255, 255, 235)


def badge_geometry(width=1080, logo_height=84, margin=40, top=90, right_inset=28):
    """Return (centre_x, centre_y, radius) of the badge circle."""
    radius = logo_height // 2 + 16
    centre_x = width - margin - right_inset - radius
    centre_y = top + radius
    return centre_x, centre_y, radius


def build_badge(logo_path, out_path, width=1080, height=1920, logo_height=84,
                margin=40, top=90, right_inset=28):
    """Render the transparent badge overlay and return its centre coordinates."""
    centre_x, centre_y, radius = badge_geometry(width, logo_height, margin, top,
                                                right_inset)

    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.ellipse(
        [centre_x - radius, centre_y - radius, centre_x + radius, centre_y + radius],
        fill=CIRCLE_FILL,
    )

    logo = Image.open(logo_path).convert("RGBA")
    logo_width = max(1, round(logo.width * logo_height / logo.height))
    logo = logo.resize((logo_width, logo_height), Image.LANCZOS)
    canvas.paste(logo, (centre_x - logo_width // 2, centre_y - logo_height // 2), logo)
    canvas.save(out_path)
    return centre_x, centre_y


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--logo", required=True, help="path to the transparent logo")
    parser.add_argument("--out", required=True, help="output PNG path")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--logo-height", type=int, default=84)
    parser.add_argument("--margin", type=int, default=40)
    args = parser.parse_args()

    build_badge(args.logo, args.out, args.width, args.height, args.logo_height,
                args.margin)
    print(f"saved {args.out}")


if __name__ == "__main__":
    main()
