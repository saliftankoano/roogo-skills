"""Large-photo collage posters for Roogo Meta ads (Feed 4:5 and Status 9:16).

Salif, 2026-10-26: the 3-photo poster showed the house but the photos were too
small to see. Here the photos take about 80 % of the poster: one large photo
with the title on it, two medium photos below, each labelled with what it
shows, then one compact strip for price, contacts and roogobf.com.

Usage: python3 collage_pub.py <collage.json> <out_dir>
collage.json: {"biens": [{"code", "nom_dossier", "titre", "sous_titre", "prix",
  "prix_ferme", "photos": [{"chemin", "fx", "fy", "etiquette"} x3, optional 4th
  for the Status bottom zone]}]}
"""
import sys, os, json
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import visuels_pub as V
from visuels_pub import F, cover, photo, fit, badge, price_band, contact_line, TERRA, SAND, NIGHT, WHITE, ORANGE

def shade(c, x, y, w, h, top=False, strength=190):
    g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for i in range(h):
        a = int(strength * ((1 - i / h) if top else (i / h)) ** 1.4)
        gd.line((0, i, w, i), fill=(20, 16, 12, a))
    c.alpha_composite(g, (x, y))

def label(c, d, x, y, w, h, text, size=34):
    """Label on the lower-left of a photo, on a dark gradient."""
    shade(c, x, y + h - 120, w, 120)
    f = fit(d, text, "ExtraBold", size, w - 44)
    d.text((x + 22, y + h - 22 - f.getbbox(text)[3]), text, font=f, fill=WHITE)

def place(c, ph, x, y, w, h, r=0):
    im = cover(photo(ph["chemin"]), w, h, ph.get("fx", .5), ph.get("fy", .5))
    if r:
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
        c.paste(im, (x, y), m)
    else:
        c.paste(im, (x, y))

def hero_title(c, d, b, W, heroH, top_pad):
    """Title and subtitle on the hero photo, white on a dark gradient."""
    shade(c, 0, heroH - 260, W, 260, strength=215)
    ft = fit(d, b["titre"], "Black", 86, W - 80); fs = fit(d, b["sous_titre"], "ExtraBold", 50, W - 80)
    ys = heroH - 34 - fs.getbbox(b["sous_titre"])[3]
    yt = ys - 12 - ft.getbbox(b["titre"])[3]
    d.text((40, yt), b["titre"], font=ft, fill=WHITE)
    d.text((40, ys), b["sous_titre"], font=fs, fill=(255, 214, 170))
    return yt

def feed(b):
    W, H, g = 1080, 1350, 10
    c = Image.new("RGBA", (W, H), SAND + (255,)); d = ImageDraw.Draw(c)
    heroH = 610; rowY = heroH + g; rowH = 440; half = (W - g) // 2
    p = b["photos"]
    place(c, p[0], 0, 0, W, heroH)
    hero_title(c, d, b, W, heroH, 0)
    if p[0].get("etiquette"):   # hero label top-right, small
        f = F("Bold", 28); t = p[0]["etiquette"]; tw = d.textlength(t, font=f)
        shade(c, 0, 0, W, 150, top=True, strength=120)
        d.text((W - 36 - tw, 44), t, font=f, fill=WHITE)
    badge(c, 34, 30, 150)
    place(c, p[1], 0, rowY, half, rowH); label(c, d, 0, rowY, half, rowH, p[1]["etiquette"])
    place(c, p[2], half + g, rowY, half, rowH); label(c, d, half + g, rowY, half, rowH, p[2]["etiquette"])
    y = rowY + rowH
    price_band(d, W, y, 122, b["prix"], b.get("prix_ferme"), 100); y += 122
    footH = 84
    contact_line(d, W, y + 22, 36)
    d.rectangle((0, H - footH, W, H), fill=NIGHT)
    V.ctext(d, H - footH + 12, "roogobf.com", F("ExtraBold", 48), ORANGE, W)
    if y + 22 + 50 > H - footH: V.WARN.append(f"feed overflow {b['code']}")
    return c

SAFE_TOP, SAFE_BOTTOM = V.SAFE_TOP, V.SAFE_BOTTOM
def status(b):
    W, H, g = 1080, 1920, 10
    c = Image.new("RGBA", (W, H), SAND + (255,)); d = ImageDraw.Draw(c)
    p = b["photos"]; heroH = 780; rowY = heroH + g; rowH = 470; half = (W - g) // 2
    place(c, p[0], 0, 0, W, heroH)
    hero_title(c, d, b, W, heroH, SAFE_TOP)
    badge(c, 34, SAFE_TOP + 10, 150)
    place(c, p[1], 0, rowY, half, rowH); label(c, d, 0, rowY, half, rowH, p[1]["etiquette"])
    place(c, p[2], half + g, rowY, half, rowH); label(c, d, half + g, rowY, half, rowH, p[2]["etiquette"])
    y = rowY + rowH
    price_band(d, W, y, 130, b["prix"], b.get("prix_ferme"), 108); y += 130 + 16
    y += contact_line(d, W, y, 40) + 14
    y += V.ctext(d, y, "roogobf.com", F("ExtraBold", 48), TERRA, W)
    # bottom zone (under the reply bar): a 4th photo, nothing important on it
    low = p[3] if len(p) > 3 else p[0]
    place(c, low, 0, SAFE_BOTTOM + 10, W, H - SAFE_BOTTOM - 10)
    sh = Image.new("RGBA", (W, 80), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    for i in range(80): sd.line((0, i, W, i), fill=SAND + (int(255 * (1 - i / 80)),))
    c.alpha_composite(sh, (0, SAFE_BOTTOM + 10))
    if y > SAFE_BOTTOM - 6: V.WARN.append(f"status overflow {b['code']} y={y}")
    return c

if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1], encoding="utf-8")); base = os.path.dirname(os.path.abspath(sys.argv[1])); OUT = sys.argv[2]
    for b in cfg["biens"]:
        for ph in b["photos"]:
            if not os.path.isabs(ph["chemin"]): ph["chemin"] = os.path.join(base, ph["chemin"])
        n = b["nom_dossier"]
        V.save(feed(b), os.path.join(OUT, f"Roogo {b['code']} - {n} (Vitrine Fil 4x5).jpg"))
        V.save(status(b), os.path.join(OUT, f"Roogo {b['code']} - {n} (Vitrine Statut 9x16).jpg"))
    print("\n".join(V.WARN) if V.WARN else "no overflow")
