# Social carousels

Roogo educational carousels for Instagram and Facebook: 7 to 10 slides at
1080x1350 that people save and share, plus a French caption.

## What it produces

- `carrousel.json`: the whole carousel (text, photo and type of every slide,
  sources, caption). The Roogo Studio stores the same file.
- One PNG per slide, JPEG copies for publishing (`jpeg/`, Instagram only takes JPEG), a contact sheet (`apercu.png`) and `Légende Instagram.txt`.

## Setup

- Google Chrome (headless rendering) and Python 3 with Pillow.
- Optional: the house fal tool for generated photos, about $0.042 per image.

## Use

```sh
python3 scripts/build_carrousel.py path/to/carrousel.json
```

Start from `assets/exemple/carrousel.json` (the first approved carousel, « 7
signes d'une arnaque à la parcelle », 2026-10-21). Its photos are not in this
public repository: put your own in `photos/` next to the JSON.

## Limits

- Never publishes. Posting needs Salif's written OK.
- Slide types: cover, point, roogo, cta. New layouts go into
  `assets/carrousel.css` and the script, not into one carousel.
