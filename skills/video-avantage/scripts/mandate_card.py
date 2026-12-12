#!/usr/bin/env python3
"""Render a phone-mockup comparison card (the "mandate card") as a 1080x1920 PNG.

Used for us-versus-them or before-and-after breakdowns in a benefit video: a
kicker line above a dark phone bezel holding a white card with a title,
itemised rows (label left, value right), a total and an optional footnote.

The card content comes from a JSON spec, so no number lives in this script.
Every figure in a spec must be approved by the requester and match the current
business rule before it is rendered (see references/comparison-cards.md).

Spec shape (colours are "#RRGGBB" or one of: terracotta, clay, sand, white,
ink, muted, red, green):

    {
      "kicker": "TOUT EST ANNONCE AVANT SIGNATURE",
      "title": "Mandat Roogo",
      "title_color": "terracotta",
      "background": "terracotta",
      "rows": [["Prix du proprietaire", "30 000 000 F", "ink"],
               ["Surplus partage 50/50", "+1 500 000 F", "green"]],
      "total_label": "Vous recevez",
      "total_value": "28 500 000 F",
      "total_color": "green",
      "footnote": "Frais de notaire payes par Roogo",
      "footnote_color": "green"
    }

Usage:
    python3 mandate_card.py --spec card.json --out card.png \
        --font path/to/urbanist.ttf
    python3 mandate_card.py --spec card.json --out card.png \
        --font Nunito-SemiBold.ttf --font-bold Nunito-ExtraBold.ttf

`--font` accepts a variable font (Urbanist): weights are then picked by name.
Without `--font`, Pillow's built-in font is used, which is only fit for tests.
"""

import argparse
import json

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1080, 1920

COLOURS = {
    "terracotta": (201, 106, 46),
    "clay": (90, 45, 12),
    "sand": (244, 232, 215),
    "white": (255, 255, 255),
    "ink": (40, 40, 40),
    "muted": (70, 70, 70),
    "red": (176, 58, 46),
    "green": (46, 139, 87),
}

BEZEL = (20, 20, 22)
DIVIDER = (225, 225, 225)


def colour(value, default="ink"):
    """Resolve a named or #RRGGBB colour to an RGB tuple."""
    value = value or default
    if isinstance(value, (list, tuple)):
        return tuple(value)
    if value.startswith("#") and len(value) == 7:
        return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))
    if value not in COLOURS:
        raise ValueError(f"unknown colour: {value}")
    return COLOURS[value]


class Fonts:
    """Load regular and bold faces from static or variable font files."""

    def __init__(self, regular=None, bold=None, regular_weight="SemiBold",
                 bold_weight="ExtraBold"):
        self.regular = regular
        self.bold = bold or regular
        self.regular_weight = regular_weight
        self.bold_weight = bold_weight

    def _load(self, path, weight, size):
        if not path:
            return ImageFont.load_default(size)
        face = ImageFont.truetype(path, size)
        try:
            face.set_variation_by_name(weight)
        except (OSError, ValueError):
            pass  # static font: the file already carries its weight
        return face

    def get(self, size, bold=False):
        if bold:
            return self._load(self.bold, self.bold_weight, size)
        return self._load(self.regular, self.regular_weight, size)


def render_card(spec, fonts, width=WIDTH, height=HEIGHT):
    """Return the card as a PIL image."""
    canvas = Image.new("RGB", (width, height), colour(spec.get("background"), "clay"))
    draw = ImageDraw.Draw(canvas)

    kicker = spec.get("kicker", "")
    f_kicker = fonts.get(38, bold=True)
    draw.text(((width - draw.textlength(kicker, font=f_kicker)) / 2, 130),
              kicker, font=f_kicker, fill=COLOURS["white"])

    # The phone grows with its content instead of leaving an empty white tail.
    content_h = 50 + 120 + 62 * len(spec.get("rows", [])) + 56 + 50 + 80
    if spec.get("footnote"):
        content_h += 78
    phone_w, phone_h = 780, max(600, content_h + 2 * 22 + 60)
    px, py = (width - phone_w) // 2, 280
    inset = 22
    draw.rounded_rectangle([px, py, px + phone_w, py + phone_h], radius=48, fill=BEZEL)
    draw.rounded_rectangle(
        [px + inset, py + inset, px + phone_w - inset, py + phone_h - inset],
        radius=34, fill=COLOURS["white"])

    left = px + inset + 40
    right = px + phone_w - inset - 40
    y = py + inset + 50
    draw.text((left, y), spec["title"], font=fonts.get(44, bold=True),
              fill=colour(spec.get("title_color"), "muted"))
    y += 80
    draw.line([left, y, right, y], fill=DIVIDER, width=2)
    y += 40

    f_label, f_value = fonts.get(32), fonts.get(34, bold=True)
    for row in spec.get("rows", []):
        label, value = row[0], row[1]
        value_colour = colour(row[2] if len(row) > 2 else None)
        if draw.textlength(label, font=f_label) + draw.textlength(value, font=f_value) \
                > right - left - 24:
            raise ValueError(f"row too long for the card: {label!r} {value!r}")
        draw.text((left, y), label, font=f_label, fill=COLOURS["muted"])
        draw.text((right - draw.textlength(value, font=f_value), y - 4), value,
                  font=f_value, fill=value_colour)
        y += 62

    y += 20
    draw.line([left, y, right, y], fill=DIVIDER, width=2)
    y += 36
    draw.text((left, y), spec.get("total_label", ""), font=fonts.get(34),
              fill=COLOURS["muted"])
    y += 50
    draw.text((left, y), spec.get("total_value", ""), font=fonts.get(60, bold=True),
              fill=colour(spec.get("total_color")))

    if spec.get("footnote"):
        y += 78
        draw.text((left, y), spec["footnote"], font=fonts.get(30, bold=True),
                  fill=colour(spec.get("footnote_color")))
    return canvas


def check_copy(spec):
    """Refuse on-screen copy that breaks the house rules."""
    texts = [spec.get(k, "") for k in ("kicker", "title", "total_label", "total_value",
                                       "footnote")]
    texts += [str(cell) for row in spec.get("rows", []) for cell in row[:2]]
    for text in texts:
        if "\u2014" in text:
            raise ValueError(f"em dash in on-screen copy: {text!r}")
        if any(ord(ch) >= 0x1F000 or 0x2600 <= ord(ch) <= 0x27BF for ch in text):
            raise ValueError(f"emoji in on-screen copy: {text!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--spec", required=True, help="JSON card spec")
    parser.add_argument("--out", required=True, help="output PNG path")
    parser.add_argument("--font", help="regular or variable font file")
    parser.add_argument("--font-bold", help="bold font file (defaults to --font)")
    args = parser.parse_args()

    with open(args.spec, encoding="utf-8") as handle:
        spec = json.load(handle)
    check_copy(spec)
    render_card(spec, Fonts(args.font, args.font_bold)).save(args.out)
    print(f"saved {args.out}")


if __name__ == "__main__":
    main()
