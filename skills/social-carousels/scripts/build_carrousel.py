#!/usr/bin/env python3
"""Build a Roogo social carousel (1080x1350 PNG slides) from a JSON content file.

Usage:
  build_carrousel.py <carrousel.json> [--out DIR] [--html-only]

The JSON file is the single source of truth for a carousel: the text, the photo
and the type of every slide (see references/content-format.md). Photo paths are
relative to the JSON file. The script writes slides.html next to the PNGs, renders
every slide with headless Chrome, saves JPEG copies for publishing (jpeg/) and a
contact sheet (apercu.png).
"""

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]
TYPES = {"cover", "point", "roogo", "cta"}
DEFAULT_FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;"
                 "0,9..144,600;1,9..144,500&family=Urbanist:wght@500;600;700;800&display=block")


def rich(text: str) -> str:
    """Escape text and turn *words* into the italic accent (<em>)."""
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", html.escape(text, quote=False))


def img_url(src: str, base: Path) -> str:
    """A photo or logo is never baked in: a local path (relative to the JSON) or a URL."""
    if src.startswith(("http://", "https://", "data:")):
        return src
    path = (base / src).resolve()
    if not path.is_file():
        sys.exit(f"Photo introuvable : {path}")
    return path.as_uri()


def top(label: str, i: int, n: int) -> str:
    # No ruled lines anywhere (Salif, 2026-10-21): space and type do the separating.
    return f'<div class="top"><span class="k">{rich(label)}</span><span class="n">{i:02d} / {n:02d}</span></div>'


TREATMENT_VARS = {"saturation": "--photo-sat", "brightness": "--photo-bright", "shade": "--shade"}
THEME_VARS = {"sand": "--sand", "paper": "--paper", "night": "--night", "terra": "--terra",
              "terra_light": "--terraLt", "muted": "--muted"}


def treatment_style(t: dict | None) -> str:
    """Per-slide photo treatment: saturation, brightness, shade strength (1 = house default)."""
    if not t:
        return ""
    unknown = set(t) - set(TREATMENT_VARS)
    if unknown:
        sys.exit(f"photo_treatment : clés inconnues {sorted(unknown)} (attendu : {sorted(TREATMENT_VARS)})")
    return ' style="' + ";".join(f"{TREATMENT_VARS[k]}:{float(v)}" for k, v in t.items()) + '"'


def hex_rgb(value: str) -> str:
    v = value.lstrip("#")
    return ",".join(str(int(v[i:i + 2], 16)) for i in (0, 2, 4))


def theme_css(theme: dict) -> str:
    """Colours and fonts are settings: the JSON can override any of them."""
    colors = theme.get("colors", {})
    rules = [f"{THEME_VARS[k]}:{v}" for k, v in colors.items() if k in THEME_VARS]
    if "night" in colors:
        rules.append(f"--deep:{hex_rgb(colors['night'])}")
    if "terra" in colors:
        rules.append(f"--terra-rgb:{hex_rgb(colors['terra'])}")
    fonts = theme.get("fonts", {})
    if fonts.get("display"):
        rules.append(f"--font-display:'{fonts['display']}',serif")
    if fonts.get("body"):
        rules.append(f"--font-body:'{fonts['body']}',sans-serif")
    for k, v in theme.get("photo_treatment", {}).items():
        rules.append(f"{TREATMENT_VARS[k]}:{float(v)}")
    return ":root{" + ";".join(rules) + "}" if rules else ""


def slide(s: dict, i: int, n: int, base: Path, brand: dict) -> str:
    kind = s.get("type")
    if kind not in TYPES:
        sys.exit(f"Slide {i}: type inconnu {kind!r} (attendu : {sorted(TYPES)})")
    photo = img_url(s["photo"], base)
    pos = html.escape(s.get("photo_position", "50% 50%"))
    bg = f'<img class="bg" src="{photo}" style="object-position:{pos}">'
    badge = f'<img class="badge" src="{brand["badge_url"]}">'
    treat = treatment_style(s.get("photo_treatment"))
    foot = f'<div class="foot"><span>{html.escape(brand["site"])}</span><span class="arrow">→</span></div>'

    if kind == "cover":
        return (f'<section class="s cover"{treat}>{bg}<div class="in">{top(s.get("label", ""), i, n)}'
                f'<h1>{rich(s["title"])}</h1><p class="sub">{rich(s.get("subtitle", ""))}</p></div>'
                f'{badge}<div class="pill">{html.escape(s.get("swipe", "Glissez"))} →</div></section>')
    if kind == "point":
        action = ""
        if s.get("action"):
            action = (f'<div class="action"><b>{rich(s.get("action_label", "À faire"))}</b>'
                      f'<p>{rich(s["action"])}</p></div>')
        return (f'<section class="s"{treat}>{bg}<div class="shade"></div><div class="in">'
                f'{top(s.get("label", ""), i, n)}<div class="num">{html.escape(str(s["number"]))}</div>'
                f'<h1>{rich(s["title"])}</h1></div>{action}{foot}</section>')
    if kind == "roogo":
        steps = "".join(f'<div><i>{k}</i>{rich(t)}</div>' for k, t in enumerate(s["steps"], 1))
        return (f'<section class="s terra"{treat}>{bg}<div class="shade"></div><div class="in">'
                f'{top(s.get("label", "Sur Roogo"), i, n)}<h1>{rich(s["title"])}</h1>'
                f'<div class="steps">{steps}</div></div>{badge}</section>')
    # cta
    icons = {
        "save": '<path d="M6 3h12v18l-6-4.5L6 21z"/>',
        "share": '<path d="M21 3 3 10.5l7 3 3 7.5z"/><path d="m10 13.5 4.5-4.5"/>',
    }
    rows = "".join(
        f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        f'stroke-linejoin="round">{icons.get(a.get("icon", "save"), icons["save"])}</svg>{rich(a["text"])}</div>'
        for a in s.get("actions", [])
    )
    contact = (f'<div class="contact"><div><div class="wa">{rich(s.get("whatsapp_line", ""))}</div>'
               f'<div class="w">{html.escape(brand["phone"])}</div>'
               f'<div class="t">{html.escape(brand["site"])} · {html.escape(brand.get("phone_2", ""))}</div></div>'
               f'{badge}</div>')
    return (f'<section class="s cta"{treat}>{bg}<div class="shade"></div><div class="in">'
            f'{top(s.get("label", ""), i, n)}<h1>{rich(s["title"])}</h1><div class="icons">{rows}</div></div>'
            f'{contact}</section>')


def build_html(spec: dict, base: Path) -> str:
    brand = {"site": "roogobf.com", "phone": "(+226) 67 00 61 16", "phone_2": "53 11 11 19",
             "badge": str(ASSETS / "badge-roogo.png")}
    brand.update(spec.get("brand", {}))
    brand["badge_url"] = img_url(brand["badge"], base)
    theme = spec.get("theme", {})
    fonts_url = theme.get("fonts", {}).get("google_fonts_url", DEFAULT_FONTS)
    slides = spec["slides"]
    n = len(slides)
    if not 3 <= n <= 20:
        sys.exit(f"{n} slides : un carrousel Instagram en accepte de 3 à 20 (7 à 10 recommandées).")
    for k, s in enumerate(slides, 1):
        words = len(re.findall(r"\w+", " ".join(str(v) for key, v in s.items()
                                                   if key in ("title", "subtitle", "action", "steps", "whatsapp_line"))))
        if words > 35:
            print(f"Attention : slide {k} a {words} mots (cible : 30 maximum).", file=sys.stderr)
    body = "\n".join(slide(s, k, n, base, brand) for k, s in enumerate(slides, 1))
    css = (HERE.parent / "assets" / "carrousel.css").read_text()
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link href="{html.escape(fonts_url)}" rel="stylesheet">
<style>{css}{theme_css(theme)}</style></head><body>
{body}
<script>const n=+(new URLSearchParams(location.search).get('s')||1);document.querySelectorAll('.s')[n-1].classList.add('on');</script>
</body></html>"""


def render(page: Path, out: Path, n: int, stem: str) -> list[Path]:
    chrome = next((c for c in CHROME_CANDIDATES if c and Path(c).exists()), None)
    if not chrome:
        sys.exit("Chrome introuvable : installez Google Chrome pour le rendu.")
    files = []
    for k in range(1, n + 1):
        target = out / f"{stem} - {k:02d}.png"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--window-size=1080,1350",
                        "--virtual-time-budget=6000", f"--screenshot={target}",
                        f"{page.as_uri()}?s={k}"], check=True, capture_output=True)
        files.append(target)
    return files


def contact_sheet(files: list[Path], target: Path) -> None:
    from PIL import Image
    w, h, cols = 360, 450, 5
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 10) + 10, rows * (h + 10) + 10), "#ddd")
    for k, f in enumerate(files):
        sheet.paste(Image.open(f).resize((w, h)), (10 + (k % cols) * (w + 10), 10 + (k // cols) * (h + 10)))
    sheet.save(target)


def jpeg_copies(files: list[Path], folder: Path) -> None:
    """Instagram publishing (and the Roogo Studio) only accept JPEG slides."""
    from PIL import Image
    folder.mkdir(exist_ok=True)
    for f in files:
        Image.open(f).convert("RGB").save(folder / f"{f.stem}.jpg", quality=92, optimize=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--html-only", action="store_true")
    a = ap.parse_args()
    spec = json.loads(a.spec.read_text())
    base = a.spec.resolve().parent
    out = (a.out or base / "out").resolve()
    out.mkdir(parents=True, exist_ok=True)
    page = out / "slides.html"
    page.write_text(build_html(spec, base))
    if a.html_only:
        print(page)
        return
    stem = spec.get("file_title", "Roogo - carrousel")
    files = render(page, out, len(spec["slides"]), stem)
    contact_sheet(files, out / "apercu.png")
    jpeg_copies(files, out / "jpeg")
    if spec.get("caption"):
        (out / "Légende Instagram.txt").write_text(spec["caption"].rstrip() + "\n")
    print(f"{len(files)} slides dans {out} (aperçu : apercu.png)")


if __name__ == "__main__":
    main()
