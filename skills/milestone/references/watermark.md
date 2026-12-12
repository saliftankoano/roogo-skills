# Watermark

Standing house rule since 2026-07-15: every Roogo video carries the white-circle
badge with the Roogo logo, top-right, on all main content. The only spans left
without it are title or end cards that already show the full centred Roogo
logo, where a second logo reads as double branding.

A milestone graphic is main content, even when it contains the Roogo logo
somewhere in its design, so the badge runs over the whole video unless you add
a separate full-logo end card.

## Build the badge

```bash
python3 scripts/watermark_badge.py --logo roogo-logo.png --out watermark.png
```

[scripts/watermark_badge.py](../scripts/watermark_badge.py) draws a white
circle (radius 58 px with the default 84 px logo height) centred about 148 px
from the top and 126 px from the right edge of a 1080x1920 transparent canvas,
and pastes the logo inside it. Use the transparent Roogo house logo file from
the team's brand assets; the logo is never redrawn or described in words.

On a 4:5 graphic composited to 9:16 the badge lands in the blurred band above
the original, so it does not cover the graphic's own text. On a square or
taller graphic, check the first frame: if the badge touches real text or a
number, show Salif the frame and ask before moving or shrinking it. Never drop
it.

## Apply it

Over the whole silent video:

```bash
ffmpeg -y -i video_silent.mp4 -i watermark.png -filter_complex \
  "[0:v][1:v]overlay=0:0[v]" -map "[v]" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p video_wm.mp4
```

If the video ends on a full centred-logo card starting at `E` seconds, use
`overlay=0:0:enable='lt(t,E)'` so the badge stops where that card begins.
Check a frame just before and just after `E`.

Apply the badge after the zoom or after the clips are joined, never before
the zoom (it would grow with the image) and never to the still sent to
seedance-2 (the model would animate or warp it).
