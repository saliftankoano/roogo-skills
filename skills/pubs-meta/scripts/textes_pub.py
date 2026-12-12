"""Write the ad texts for each listing (Textes.txt, ready to paste into Ads Manager)
and check every text against Roogo's house rules.

Usage: python3 textes_pub.py <plan.json> <out_dir>
       python3 textes_pub.py <plan.json> --check     (check only, write nothing)

Exit code 1 when a rule is broken. Fix the plan, run again until "0 problème".
"""
import sys, os, re, json

EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
BANNED = {
    "financement": "Roogo ne propose aucun financement : ventes au comptant uniquement",
    "crédit": "Roogo ne propose aucun financement : ventes au comptant uniquement",
    "négociable": "les prix affichés sont définitifs",
    "faux": "ne jamais écrire « faux » pour un élément du bien",
    "—": "pas de tiret long",
    " – ": "pas de tiret moyen comme ponctuation",
    "8 h": "pas d'horaires promis : « un conseiller vous répond rapidement »",
}
MAX_HEADLINE = 40      # Meta coupe les titres de carte au-delà d'environ 40 caractères
MAX_PREFILL = 80       # limite dure de Meta pour le message pré-rempli WhatsApp
MAX_EMOJI = 3          # texte principal et messages WhatsApp ; aucun emoji sur les images ni dans les titres

problems = []
def bad(where, msg): problems.append(f"{where} : {msg}")

SHORT_M = re.compile(r"\d\s?M\b")
def check_common(where, text):
    if SHORT_M.search(text): bad(where, "écrire « 35 millions », jamais « 35 M » (l'équipe trouve « M » confus, 2026-10-20)")
    low = text.lower()
    for k, why in BANNED.items():
        if k.lower() in low: bad(where, f"« {k.strip()} » interdit ({why})")

LOGISTICS = ("visitez quand vous voulez", "quand vous voulez", "le jour qui vous arrange")
def check_primary(where, text, contact, price=None):
    check_common(where, text)
    if any(x in text.lower() for x in LOGISTICS): bad(where, "le texte vend le bien, pas la visite (Salif, 2026-10-16)")
    n = len(EMOJI.findall(text))
    if n > MAX_EMOJI: bad(where, f"{n} emoji (maximum {MAX_EMOJI})")
    for need in ("roogobf.com", contact["whatsapp"], contact["appel"]):
        if need not in text: bad(where, f"il manque « {need} »")
    tags = re.findall(r"#\w+", text)
    if len(tags) != 5: bad(where, f"{len(tags)} hashtags (il en faut 5, dont #Roogo)")
    if "#Roogo" not in tags: bad(where, "il manque #Roogo")
    if price and price not in text: bad(where, f"le prix complet « {price} FCFA » n'apparaît pas")

def check_short(where, text, limit):
    check_common(where, text)
    if any(x in text.lower() for x in LOGISTICS): bad(where, "une carte doit rendre le bien attirant, pas parler de la visite (Salif, 2026-10-16)")
    if EMOJI.search(text): bad(where, "pas d'emoji dans un titre ou une description")
    if len(text) > limit: bad(where, f"{len(text)} caractères (maximum conseillé {limit})")

def check_prefill(where, text, must):
    check_common(where, text)
    if len(text) > MAX_PREFILL: bad(where, f"{len(text)} caractères, Meta refuse au-delà de {MAX_PREFILL}")
    for m in must:
        if m.lower() not in text.lower(): bad(where, f"doit nommer « {m} » (sert au suivi : quelle pub a amené la discussion)")

def block(title, body): return f"===== {title} =====\n{body.rstrip()}\n"

def texts_for(t, where, contact, price, place, ad_names):
    out = []
    for c in t["principaux"]:
        check_primary(f"{where} texte {c['id']}", c["texte"], contact, price)
        out.append(block(f"TEXTE PRINCIPAL {c['id']} ({c['angle']})", c["texte"]))
    for i, h in enumerate(t["titres_cartes"], 1): check_short(f"{where} titre carte {i}", h, MAX_HEADLINE)
    if len(t["titres_cartes"]) > 10: bad(where, "plus de 10 cartes")
    out.append(block("TITRES DES CARTES DU CARROUSEL (dans l'ordre)", "\n".join(f"Carte {i} : {h}" for i, h in enumerate(t["titres_cartes"], 1))))
    check_short(f"{where} description", t["description"], MAX_HEADLINE)
    out.append(block("DESCRIPTION (même texte sur chaque carte, puis « Apply to all cards »)", t["description"]))
    if t.get("titre_image"):
        check_short(f"{where} titre image", t["titre_image"], MAX_HEADLINE)
        out.append(block("TITRE DE LA PUBLICITÉ IMAGE", t["titre_image"]))
    check_prefill(f"{where} pré-rempli", t["pre_rempli"], place)
    out.append(block(f"MESSAGE PRÉ-REMPLI WHATSAPP ({len(t['pre_rempli'])}/80)", t["pre_rempli"]))
    out.append(block("NOMS DANS ADS MANAGER", "\n".join(ad_names)))
    return "\n".join(out)

def main():
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    check_only = len(sys.argv) > 2 and sys.argv[2] == "--check"
    out_dir = None if check_only else sys.argv[2]
    contact, month = plan["contact"], plan["mois"]
    if re.search(r"[A-Za-zé]{3}\d{2}\b", month): bad("mois", "écrire « Oct 2026 », jamais « Oct26 »")
    greet = plan["accueil"]; check_common("message d'accueil", greet)
    if len(EMOJI.findall(greet)) > MAX_EMOJI: bad("message d'accueil", "trop d'emoji")
    if "comptant" not in greet: bad("message d'accueil", "préciser « paiement au comptant »")
    for b in plan["biens"]:
        kind = "Vente" if b.get("type", "vente") == "vente" else "Location"
        place = b["slug"].capitalize()
        if not re.match(r"^(VEN|LOC)-\d{3}$", b["code"]): bad(b["slug"], f"code « {b['code']} » invalide (attendu VEN-xxx ou LOC-xxx)")
        names = [f"Ensemble : {kind} · {b['code']} {place} · Ouaga · {month}",
                 f"Publicité 1 : {b['code']} · {place} · Carrousel",
                 f"Publicité 2 : {b['code']} · {place} · Image",
                 f"Modèle de conversation : {b['code']} · {place} · message pré-rempli"]
        txt = texts_for(b["textes"], f"{b['code']} {place}", contact, b["prix"], [place], names)
        for c in b["cartes"]: check_short(f"{b['code']} image « {c['titre']} »", c["titre"], 48)
        if out_dir:
            d = os.path.join(out_dir, f"{b['code']} - {b['nom_dossier']}"); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "Textes.txt"), "w", encoding="utf-8").write(txt)
    m = plan.get("multi")
    if m:
        codes = " ".join(b["code"] for b in plan["biens"] if b["slug"] in m["slugs"])
        places = [s.capitalize() for s in m["slugs"]]
        names = [f"Ensemble diaspora : Vente · {codes} · Diaspora · {month}",
                 f"Ensemble reciblage : Vente · {codes} · Reciblage · {month}",
                 f"Publicité : {codes} · {m['dossier']} · Carrousel"]
        txt = texts_for(m["textes"], m["dossier"], contact, None, places, names)
        if out_dir:
            d = os.path.join(out_dir, m["dossier"]); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "Textes.txt"), "w", encoding="utf-8").write(txt)
    if out_dir:
        open(os.path.join(out_dir, "Message d'accueil WhatsApp.txt"), "w", encoding="utf-8").write(greet + "\n")
    print("\n".join(problems) if problems else "", f"{len(problems)} problème(s)", sep="\n" if problems else "")
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()
