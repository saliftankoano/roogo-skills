#!/usr/bin/env python3
"""Draw the flat-terracotta brand frames for an owner call-out ad with PIL.

Every word is drawn here in the brand font, never by an image model, so
spelling and accents are exact. The font and logo are the project's own
assets (for Roogo: `assets/fonts/urbanist.ttf` and `assets/images/logo_160.png`
in the Roogo app repository); they are not bundled with this package.

Subcommands:
    budget  1080x1920 video card: "SON BUDGET", the amount, the unit, and the
            rent line. --amount-to adds a second line for a range.
    cta     1080x1920 video card: question, navy pill, phone number, closing line.
    poster  1080x1350 (4:5) static poster in the flat-field house style.

Examples:
    python3 brand_cards.py budget --font urbanist.ttf --logo logo.png \
        --amount "45 000" --out card_budget.png
    python3 brand_cards.py cta --font urbanist.ttf --logo logo.png \
        --phone "+226 67 00 61 16" --out card_cta.png
    python3 brand_cards.py poster --font urbanist.ttf --logo logo.png \
        --photo shop.png --headline BOUTIQUE --subhead "RECHERCHÉE" \
        --line "Voie de Nora, entre l'Alimentation et le Palais de Justice" \
        --line "Local commercial pour produits cosmétiques" \
        --budget "BUDGET : 50 000 FCFA / MOIS" --urgent \
        --question "Vous avez une boutique disponible ? Appelez maintenant" \
        --phone "67 00 61 16" --out poster.png

No em dashes and no emoji in any text passed here.
"""

import argparse

from PIL import Image, ImageDraw, ImageFont

ORANGE = (201, 106, 46)   # Terracotta Ember #C96A2E
NAVY = (31, 58, 82)       # #1F3A52
WHITE = (255, 255, 255)
CREAM = (244, 232, 215)   # Sand Dune #F4E8D7

RENT_LINE = "Le loyer vous est versé via Roogo"


class Painter:
    def __init__(self, font_path, width, height):
        self.font_path = font_path
        self.width = width
        self.image = Image.new("RGB", (width, height), ORANGE)
        self.draw = ImageDraw.Draw(self.image)

    def font(self, size, weight="Bold"):
        font = ImageFont.truetype(self.font_path, size)
        try:
            font.set_variation_by_name(weight)
        except (OSError, ValueError):
            pass
        return font

    def fit(self, text, max_width, size, weight="Bold", min_size=40, step=4):
        """Largest font at or below `size` that fits `max_width`."""
        font = self.font(size, weight)
        while self.draw.textlength(text, font=font) > max_width and size > min_size:
            size -= step
            font = self.font(size, weight)
        return font

    def centred(self, y, text, font, fill=WHITE):
        width = self.draw.textlength(text, font=font)
        self.draw.text(((self.width - width) / 2, y), text, font=font, fill=fill)

    def logo_chip(self, logo_path, top, chip, radius):
        """Logo on a white rounded chip; on orange the wordmark vanishes otherwise."""
        left = (self.width - chip) // 2
        self.draw.rounded_rectangle([left, top, left + chip, top + chip],
                                    radius=radius, fill=WHITE)
        inner = int(chip * 0.85)
        logo = Image.open(logo_path).convert("RGBA")
        logo = logo.resize((inner, round(logo.height * inner / logo.width)),
                           Image.LANCZOS)
        self.image.paste(logo, (left + (chip - logo.width) // 2,
                                top + (chip - logo.height) // 2), logo)

    def pill(self, y, text, font, fill=NAVY, pad_x=48, height=None):
        width = self.draw.textlength(text, font=font)
        height = height or int(font.size * 1.65)
        left = (self.width - width - 2 * pad_x) / 2
        self.draw.rounded_rectangle([left, y, left + width + 2 * pad_x, y + height],
                                    radius=height // 2, fill=fill)
        bbox = self.draw.textbbox((0, 0), text, font=font)
        text_y = y + (height - (bbox[3] - bbox[1])) / 2 - bbox[1]
        self.draw.text((left + pad_x, text_y), text, font=font, fill=WHITE)


def budget_card(args):
    p = Painter(args.font, 1080, 1920)
    p.logo_chip(args.logo, 140, 300, 52)
    p.centred(620, args.label, p.font(64), CREAM)
    if args.amount_to:
        p.centred(730, args.amount, p.fit(args.amount, 920, 190))
        p.centred(930, f"à {args.amount_to}", p.font(90))
        p.centred(1080, args.unit, p.font(90))
    else:
        p.centred(760, args.amount, p.fit(args.amount, 920, 230))
        p.centred(1040, args.unit, p.font(90))
    p.centred(1650, args.footer, p.fit(args.footer, 960, 40, "SemiBold"), CREAM)
    p.image.save(args.out)


def cta_card(args):
    p = Painter(args.font, 1080, 1920)
    p.logo_chip(args.logo, 140, 300, 52)
    p.centred(650, args.question, p.fit(args.question, 960, 58))
    p.pill(800, args.button, p.font(52), height=120, pad_x=80)
    p.centred(1010, args.phone, p.fit(args.phone, 980, 110))
    p.centred(1170, args.closing, p.fit(args.closing, 960, 56), CREAM)
    p.image.save(args.out)


def poster(args):
    p = Painter(args.font, 1080, 1350)
    p.logo_chip(args.logo, 44, 220, 44)
    p.centred(300, args.headline, p.fit(args.headline, 1000, 150))
    p.centred(460, args.subhead, p.fit(args.subhead, 1000, 96), NAVY)
    y = 566
    for line in args.line or []:
        p.centred(y, line, p.fit(line, 1000, 37, "SemiBold"), CREAM)
        y += 48

    photo_w, photo_h, photo_y = 968, 420, 668
    photo = Image.open(args.photo).convert("RGB")
    scale = max(photo_w / photo.width, photo_h / photo.height)
    photo = photo.resize((round(photo.width * scale), round(photo.height * scale)),
                         Image.LANCZOS)
    left = (photo.width - photo_w) // 2
    top = (photo.height - photo_h) // 2
    photo = photo.crop((left, top, left + photo_w, top + photo_h))
    mask = Image.new("L", (photo_w, photo_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, photo_w, photo_h], radius=32, fill=255)
    photo_x = (p.width - photo_w) // 2
    p.draw.rounded_rectangle([photo_x - 8, photo_y - 8, photo_x + photo_w + 8,
                              photo_y + photo_h + 8], radius=38, fill=WHITE)
    p.image.paste(photo, (photo_x, photo_y), mask)
    if args.urgent:
        font = p.font(38)
        tag_w = p.draw.textlength("URGENT", font=font)
        p.draw.rounded_rectangle([photo_x + 24, photo_y + 24,
                                  photo_x + 76 + tag_w, photo_y + 86],
                                 radius=31, fill=NAVY)
        p.draw.text((photo_x + 50, photo_y + 34), "URGENT", font=font, fill=WHITE)

    p.pill(1104, args.budget, p.fit(args.budget, 880, 48), height=78)
    p.centred(1198, args.question, p.fit(args.question, 1000, 36, "SemiBold"))
    p.centred(1238, args.phone, p.fit(args.phone, 1000, 96, min_size=80))
    p.image.save(args.out)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--font", required=True, help="variable brand font file")
    common.add_argument("--logo", required=True, help="transparent logo PNG")
    common.add_argument("--out", required=True)
    sub = parser.add_subparsers(dest="command", required=True)

    budget = sub.add_parser("budget", parents=[common])
    budget.add_argument("--amount", required=True, help='e.g. "45 000"')
    budget.add_argument("--amount-to", help="upper bound of a range")
    budget.add_argument("--unit", default="FCFA / MOIS")
    budget.add_argument("--label", default="SON BUDGET")
    budget.add_argument("--footer", default=RENT_LINE)
    budget.set_defaults(func=budget_card)

    cta = sub.add_parser("cta", parents=[common])
    cta.add_argument("--phone", required=True)
    cta.add_argument("--question", default="Votre maison correspond ?")
    cta.add_argument("--button", default="Appelez-nous maintenant")
    cta.add_argument("--closing", default="Confiez-la à Roogo")
    cta.set_defaults(func=cta_card)

    post = sub.add_parser("poster", parents=[common])
    post.add_argument("--photo", required=True)
    post.add_argument("--headline", required=True, help="audience word, giant")
    post.add_argument("--subhead", required=True)
    post.add_argument("--line", action="append", help="cream subline, repeatable")
    post.add_argument("--budget", required=True)
    post.add_argument("--urgent", action="store_true")
    post.add_argument("--question", required=True)
    post.add_argument("--phone", required=True)
    post.set_defaults(func=poster)

    args = parser.parse_args()
    args.func(args)
    print(f"saved {args.out}")


if __name__ == "__main__":
    main()
