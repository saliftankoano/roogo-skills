"""Roogo Meta ad visuals from real listing photos, driven by a plan JSON.

Makes, per listing: Feed poster 4:5, Feed poster 4:5 with 3 photos, Status/Stories
poster 9:16 (text kept inside the safe zones), and a 1:1 carousel deck
(hook card with price, photo cards with labels, contact card). Optionally a
multi-listing carousel (one hook card per listing + one contact card).
Text is drawn with Urbanist; no emoji on images.

Usage: python3 visuels_pub.py <plan.json> <out_dir>
Photo paths in the plan may be absolute or relative to the plan file.
Prints overflow warnings; fix the text or layout until it says "no overflow".
"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "..", "assets", "fonts") + "/"
def F(w, size): return ImageFont.truetype(FD + f"Urbanist-{w}.ttf", int(size))
TERRA=(201,106,46); SAND=(244,232,215); NIGHT=(43,36,29); WHITE=(255,255,255); ORANGE=(232,128,40); RULE=(214,196,172)
WA, CALL = "67 00 61 16", "53 11 11 19"
LOGO = Image.open(os.path.join(HERE, "..", "assets", "logo-roogo.png")).convert("RGBA")
_g = LOGO.convert("L").point(lambda v: 255 if v < 245 else 0); LOGO = LOGO.crop(_g.getbbox())
WARN = []

def cover(im, w, h, fx=.5, fy=.5):
    r = max(w/im.width, h/im.height); im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
    x = int((im.width-w)*fx); y = int((im.height-h)*fy); return im.crop((x, y, x+w, y+h))
def photo(path): return Image.open(path).convert("RGB")
def fit(d, text, weight, size, maxw):
    while size > 12:
        f = F(weight, size)
        if d.textlength(text, font=f) <= maxw: return f
        size -= 2
    return F(weight, size)
def ctext(d, y, text, font, fill, W):
    w = d.textlength(text, font=font); d.text(((W-w)/2, y), text, font=font, fill=fill); return font.getbbox(text)[3]
def badge(c, x, y, size):
    b = Image.new("RGBA", (size, size), (0,0,0,0)); ImageDraw.Draw(b).ellipse((0,0,size-1,size-1), fill=(255,255,255,245))
    lg = LOGO.copy(); lg.thumbnail((int(size*.74), int(size*.74)), Image.LANCZOS)
    b.alpha_composite(lg, ((size-lg.width)//2, (size-lg.height)//2+2))
    sh = Image.new("RGBA", (size+20, size+20), (0,0,0,0)); ImageDraw.Draw(sh).ellipse((10,12,size+8,size+10), fill=(0,0,0,70))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (x-10, y-10)); c.alpha_composite(b, (x, y))
def stripe(d, W, y):
    d.polygon([(0, y-30), (W, y-6), (W, y+14), (0, y-10)], fill=TERRA); d.rectangle((0, y+8, W, y+14), fill=SAND)

def price_band(d, W, y, bh, price, ferme, big):
    """Price centred in a terracotta band; optional 'PRIX FERME' tag; shrinks to fit."""
    s = 1.0
    while True:
        fn, fc, ft = F("Black", big*s), F("ExtraBold", big*.48*s), F("ExtraBold", big*.36*s)
        parts = [(price, fn), ("FCFA", fc)] + ([("PRIX FERME", ft)] if ferme else [])
        gaps = [big*.2*s, big*.42*s]
        tw = sum(d.textlength(t, font=f) for t, f in parts) + sum(gaps[:len(parts)-1])
        if tw <= W - 70 or s < .6: break
        s -= .04
    d.rectangle((0, y, W, y+bh), fill=TERRA)
    nb = fn.getbbox(price); base = y + (bh-(nb[3]-nb[1]))/2 - nb[1] + nb[3]
    x = (W - tw)/2
    for i, (t, f) in enumerate(parts):
        bb = f.getbbox(t)
        if t == "PRIX FERME":
            pw = d.textlength(t, font=f); ph = bb[3]-bb[1]
            top = y + (bh - ph)/2 - 10
            d.rounded_rectangle((x-14, top-2, x+pw+14, top+ph+22), 10, outline=WHITE, width=3)
            d.text((x, top+10-bb[1]), t, font=f, fill=WHITE)
        else:
            d.text((x, base - bb[3]), t, font=f, fill=WHITE)
        x += d.textlength(t, font=f) + (gaps[i] if i < len(gaps) else 0)

def contact_line(d, W, y, size):
    parts = [("WhatsApp : ", F("Bold", size), NIGHT), (WA, F("Black", size*1.1), TERRA), ("   ·   Appel : ", F("Bold", size), NIGHT), (CALL, F("Black", size*1.1), TERRA)]
    tw = sum(d.textlength(t, font=f) for t, f, _ in parts)
    if tw > W - 70: return contact_line(d, W, y, size-2)
    x = (W-tw)/2; base = y + F("Black", size*1.1).getbbox(WA)[3]
    for t, f, col in parts:
        d.text((x, base - f.getbbox("Ag0")[3] + (0 if f.size > size else -1)), t, font=f, fill=col); x += d.textlength(t, font=f)
    return F("Black", size*1.1).getbbox(WA)[3]

# ---------------- Feed 4:5 ----------------
def feed(p, multi):
    W, H = 1080, 1350
    c = Image.new("RGBA", (W, H), SAND+(255,)); d = ImageDraw.Draw(c)
    heroH = 470 if multi else 620
    c.paste(cover(photo(p["hero"]), W, heroH, .5, p["fy"]), (0,0)); stripe(d, W, heroH); badge(c, 40, 36, 170)
    y = heroH + 30; gap = 10 if multi else 14
    y += ctext(d, y, p["title"], fit(d, p["title"], "Black", 94, W-90), TERRA, W) + gap
    y += ctext(d, y, p["sub"], fit(d, p["sub"], "ExtraBold", 56, W-110), NIGHT, W) + gap
    if multi:
        th, tw = 200, (W-90)//2
        for i, ph in enumerate(p["thumbs"][:2]):
            t = cover(photo(ph), tw, th); m = Image.new("L", (tw, th), 0); ImageDraw.Draw(m).rounded_rectangle((0,0,tw-1,th-1), 18, fill=255)
            c.paste(t, (36 + i*(tw+18), y+4), m)
        y += th + gap + 8
    else:
        y += ctext(d, y, p["facts"], fit(d, p["facts"], "SemiBold", 36, W-100), NIGHT, W) + gap + 6
    price_band(d, W, y, 122, p["price"], p.get("ferme"), 104); y += 122 + gap + 4
    if multi: y += ctext(d, y, p["facts"], fit(d, p["facts"], "SemiBold", 32, W-90), NIGHT, W) + gap
    y += ctext(d, y, p["where"], fit(d, p["where"], "SemiBold", 34, W-100), NIGHT, W) + gap
    if not multi: y += ctext(d, y, p["trust"], fit(d, p["trust"], "Medium", 32, W-110), NIGHT, W) + gap
    footH = 88; cy0 = H - footH - 64
    d.line((60, cy0-12, W-60, cy0-12), fill=RULE, width=2); contact_line(d, W, cy0, 38)
    d.rectangle((0, H-footH, W, H), fill=NIGHT); ctext(d, H-footH+14, "roogobf.com", F("ExtraBold", 50), ORANGE, W)
    if y > cy0 - 16: WARN.append(f"feed overflow {p['slug']} multi={multi} y={y} limit={cy0-16}")
    return c

# ---------------- Status / Stories 9:16 with safe zones ----------------
SAFE_TOP, SAFE_BOTTOM = 270, 1536   # top 14 % and bottom 20 % of 1920 are covered by app UI
def status(p):
    W, H = 1080, 1920
    c = Image.new("RGBA", (W, H), SAND+(255,)); d = ImageDraw.Draw(c)
    heroH = 840
    c.paste(cover(photo(p["hero"]), W, heroH, .5, p["fy"]), (0,0))
    # bottom zone: a second real photo, under the reply bar, nothing important on it
    low = cover(photo(p["thumbs"][0]), W, H-SAFE_BOTTOM-10, .5, .5); c.paste(low, (0, SAFE_BOTTOM+10))
    sh = Image.new("RGBA", (W, 90), (0,0,0,0)); sd = ImageDraw.Draw(sh)
    for i in range(90): sd.line((0, i, W, i), fill=SAND+(int(255*(1-i/90)),))
    c.alpha_composite(sh, (0, SAFE_BOTTOM+10))
    stripe(d, W, heroH); badge(c, 40, SAFE_TOP+10, 170)
    y = heroH + 34; gap = 18
    y += ctext(d, y, p["title"], fit(d, p["title"], "Black", 100, W-90), TERRA, W) + gap
    y += ctext(d, y, p["sub"], fit(d, p["sub"], "ExtraBold", 58, W-110), NIGHT, W) + gap
    y += ctext(d, y, p["facts"], fit(d, p["facts"], "SemiBold", 38, W-100), NIGHT, W) + gap + 6
    price_band(d, W, y, 136, p["price"], p.get("ferme"), 116); y += 136 + gap + 4
    y += ctext(d, y, p["where"], fit(d, p["where"], "SemiBold", 38, W-100), NIGHT, W) + gap + 8
    y += contact_line(d, W, y, 42) + y*0 + gap
    y += ctext(d, y, "roogobf.com", F("ExtraBold", 50), TERRA, W) + 0
    if y > SAFE_BOTTOM - 10: WARN.append(f"status overflow {p['slug']} y={y} limit={SAFE_BOTTOM-10}")
    return c

# ---------------- Carousel 1:1 ----------------
def arrow(d, x, y, s, col):
    d.line((x, y, x+s, y), fill=col, width=6); d.polygon([(x+s+4, y), (x+s-14, y-13), (x+s-14, y+13)], fill=col)
def hook(p, cue=None):
    W = H = 1080
    c = Image.new("RGBA", (W, H), SAND+(255,)); d = ImageDraw.Draw(c); ph = 600
    c.paste(cover(photo(p["hero"]), W, ph, .5, p["fy"]), (0,0)); stripe(d, W, ph); badge(c, 34, 30, 150)
    y = ph + 30
    y += ctext(d, y, p["title"], fit(d, p["title"], "Black", 84, W-80), TERRA, W) + 10
    y += ctext(d, y, p["sub"], fit(d, p["sub"], "ExtraBold", 48, W-100), NIGHT, W) + 22
    price_band(d, W, y, 112, p["price"], p.get("ferme"), 96); y += 112 + 24
    cue = cue or p["cue"]; fs = F("Bold", 36); tw = d.textlength(cue, font=fs) + 70; x = (W-tw)/2
    d.text((x, y), cue, font=fs, fill=NIGHT); arrow(d, x + d.textlength(cue, font=fs) + 18, y + 22, 46, TERRA)
    if y + 50 > H - 10: WARN.append(f"hook overflow {p['slug']}")
    return c
def card(p, path, fx, fy, label):
    W = H = 1080
    c = Image.new("RGBA", (W, H)); c.paste(cover(photo(path), W, H, fx, fy), (0,0))
    sh = Image.new("RGBA", (W, 300), (0,0,0,0)); sd = ImageDraw.Draw(sh)
    for i in range(300): sd.line((0, i, W, i), fill=(20,16,12, int(150*(i/300)**1.6)))
    c.alpha_composite(sh, (0, H-300)); badge(c, 34, 30, 112); d = ImageDraw.Draw(c)
    f = fit(d, label, "ExtraBold", 54, W-140); tw = d.textlength(label, font=f); bb = f.getbbox(label); px, py = 30, 20
    x, y = 44, H - 70 - (bb[3]-bb[1]) - 2*py
    d.rounded_rectangle((x, y, x+tw+2*px, y+(bb[3]-bb[1])+2*py), 20, fill=NIGHT+(235,))
    d.rectangle((x, y+12, x+8, y+(bb[3]-bb[1])+2*py-12), fill=ORANGE); d.text((x+px, y+py-bb[1]), label, font=f, fill=WHITE)
    ft = F("Bold", 32); tag = p["tag"]; tw2 = d.textlength(tag, font=ft)
    d.rounded_rectangle((W-tw2-80, 46, W-36, 106), 30, fill=TERRA); d.text((W-tw2-58, 76-(ft.getbbox(tag)[1]+ft.getbbox(tag)[3])/2), tag, font=ft, fill=WHITE)
    return c
def cta(lines, title, photos=(), fy=.5):
    """Contact card: real photo band on top (one photo, or several side by side), selling title, recap, WhatsApp button, numbers."""
    W = H = 1080
    c = Image.new("RGBA", (W, H), SAND+(255,)); d = ImageDraw.Draw(c)
    ph = 400 if len(photos) <= 1 else 330
    if photos:
        n = len(photos); w = (W - (n-1)*8) // n
        for i, pth in enumerate(photos):
            c.paste(cover(photo(pth), w if i < n-1 else W - i*(w+8), ph, .5, fy), (i*(w+8), 0))
        stripe(d, W, ph); badge(c, 34, 30, 130); y = ph + 34
    else:
        badge(c, (W-180)//2, 54, 180); y = 262
    y += ctext(d, y, title, fit(d, title, "Black", 84, W-100), TERRA, W) + 14
    for ln in lines: y += ctext(d, y, ln, fit(d, ln, "Bold", 38, W-120), NIGHT, W) + 8
    y += 22
    btn = "Écrivez-nous sur WhatsApp"; fb = F("ExtraBold", 46); bw = d.textlength(btn, font=fb) + 120; bh = 94
    d.rounded_rectangle(((W-bw)/2, y, (W+bw)/2, y+bh), 47, fill=NIGHT); bb = fb.getbbox(btn)
    d.text(((W-bw)/2+60, y+(bh-(bb[3]-bb[1]))/2-bb[1]), btn, font=fb, fill=WHITE); y += bh + 22
    y += ctext(d, y, WA, F("Black", 80), TERRA, W) + 8
    y += ctext(d, y, "Appel : " + CALL, F("Bold", 40), NIGHT, W)
    d.rectangle((0, H-92, W, H), fill=NIGHT); ctext(d, H-92+16, "roogobf.com", F("ExtraBold", 52), ORANGE, W)
    if y > H - 104: WARN.append(f"cta overflow {title[:24]} y={y} limit={H-104}")
    return c

def save(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True); img.convert("RGB").save(path, quality=92)

def load_plan(path):
    plan = json.load(open(path, encoding="utf-8")); base = os.path.dirname(os.path.abspath(path))
    ab = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    global WA, CALL
    WA = plan.get("contact", {}).get("whatsapp", WA); CALL = plan.get("contact", {}).get("appel", CALL)
    P = {}
    for b in plan["biens"]:
        P[b["slug"]] = dict(slug=b["slug"], code=b["code"], hero=ab(b["photo_principale"]["chemin"]), fy=b["photo_principale"].get("fy", .5),
            thumbs=[ab(t) for t in b["vignettes"]], ferme=b.get("prix_ferme", False), title=b["titre"], sub=b["sous_titre"],
            facts=b["faits"], price=b["prix"], where=b["lieu"], tag=b["etiquette"], cue=b["invite"], trust=b["confiance"],
            cards=[(ab(c["photo"]), c.get("fx", .5), c.get("fy", .5), c["titre"]) for c in b["cartes"]],
            recap=b["recap"], name=b["nom_dossier"], contact_title=b["titre_contact"])
    return plan, P

if __name__ == "__main__":
    plan, P = load_plan(sys.argv[1]); OUT = sys.argv[2]
    for k, p in P.items():
        base = os.path.join(OUT, f"{p['code']} - {p['name']}")
        save(feed(p, False), f"{base}/Roogo {p['code']} - {p['name']} (Fil 4x5).jpg")
        save(feed(p, True), f"{base}/Roogo {p['code']} - {p['name']} (Fil 4x5, 3 photos).jpg")
        save(status(p), f"{base}/Roogo {p['code']} - {p['name']} (Statut et Stories 9x16).jpg")
        deck = [hook(p)] + [card(p, *cd) for cd in p["cards"]] + [cta([p["recap"]], p["contact_title"], [p["hero"]], p["fy"])]
        if len(deck) > 10: WARN.append(f"{p['code']}: {len(deck)} cartes, Meta en accepte 10 au maximum")
        for i, im in enumerate(deck, 1):
            kind = "accroche" if i == 1 else ("contact" if i == len(deck) else "photo")
            save(im, f"{base}/Carrousel/{i:02d} - {kind}.jpg")
    m = plan.get("multi")
    if m:
        d = os.path.join(OUT, m["dossier"])
        for i, slug in enumerate(m["slugs"], 1):
            save(hook(P[slug], cue=m["invite"]), f"{d}/Carrousel/{i:02d} - {P[slug]['code']} {slug}.jpg")
        save(cta(m["lignes"], m["titre_contact"], [P[x]["hero"] for x in m["slugs"]]), f"{d}/Carrousel/{len(m['slugs'])+1:02d} - contact.jpg")
    print("\n".join(WARN) if WARN else "no overflow")
