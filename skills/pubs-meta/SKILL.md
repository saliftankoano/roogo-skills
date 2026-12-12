---
name: pubs-meta
description: >-
  Plan, build and follow Roogo's paid Meta ads (Facebook, Instagram, WhatsApp
  Status) for listings for sale or rent: strategy from the Q1 baseline, French
  copy that passes house rules, poster and carousel visuals from real listing
  photos, the full Ads Manager build as drafts (Engagement, Housing category,
  WhatsApp-only, click-to-WhatsApp welcome and pre-filled message), naming with
  the listing code, measurement from WhatsApp, and the Atelier Ads Manager
  teaching page kept up to date. Use for "pub Meta", "publicité Facebook",
  "lancer une campagne", "carrousel pour VEN-xxx", "booster ce bien",
  "créer les pubs dans Ads Manager", "bilan des pubs". Do not use for videos
  (`visite-pov`, `vsl`, `appel-proprietaires`, `video-avantage`), organic posts
  without spend, or owner acquisition songs (`chansons-roogo`).
---

# Publicités Meta Roogo

Read [README.md](README.md) for the plain explanation. Everything below was
learned building the October 2026 sales sprint (Balkuy VEN-023, Zagtouli
VEN-003, Nagrin VEN-010); the real files are the worked example.

## Non-negotiables

- **Never click Publish** (or "Review and publish") and never turn a campaign
  on without Salif's explicit written yes for that publish. Drafts only.
- **Never send a WhatsApp message** from Roogo's WhatsApp. Reading for
  measurement is fine; sending needs Salif's explicit consent.
- **Everything French**, including Meta's English defaults (« Chat with us »,
  « Hello! Can I get more info on this? », the « Join now » form).
- **Cash only.** Roogo offers no financing: never ask or mention it.
- **Prices are the listed prices.** Quote them from the listing or the vault
  conflicts note, never from memory; « prix ferme » only when Salif said so.
- **Names carry the listing code** and the month in full:
  `Vente · VEN-023 Balkuy · Ouaga · Oct 2026`, `VEN-023 · Balkuy · Carrousel`.
- Claims must be visible in the photos or written in the listing. A card label
  describes what the photo shows.

## Workflow

1. **Context.** Read in the Roogo business vault:
   `04 Marketing/Meta ads performance history.md`, `08 Decisions/Meta ads cycle one plan.md`,
   `00 Start Here/Conflicts and confirmations.md`, the listing in the Roogo admin.
   For strategy calls (which listings, budget, angle) run the LLM Council and
   give a recommendation, not agreement. Baseline numbers:
   [references/strategy.md](references/strategy.md).
2. **Brief.** Per listing: code (VEN-/LOC-), place, price, firm or not,
   occupied or not, what the photos show, the goal and the end date. Ask only
   what the listing and vault do not answer.
3. **Plan file.** Copy `scripts/plan.exemple.json` to the work folder and fill
   it: listing facts, photo paths and crops, card titles, main texts, card
   headlines, description, image headline, pre-filled message (≤ 80
   characters, names the place), welcome message. Copy rules:
   [references/copy-rules.md](references/copy-rules.md).
4. **Check the texts.** `python3 scripts/textes_pub.py plan.json --check`
   until « 0 problème(s) ».
5. **Make the visuals and text files.**
   `python3 scripts/textes_pub.py plan.json <kit>` and
   `python3 scripts/visuels_pub.py plan.json <kit>` until « no overflow ».
   Look at every image: labels match photos, nothing in the 9:16 safe zones,
   price readable. Kit goes to the vault under
   `91 Attachments/Kit de lancement Meta, <campagne>/` (one folder per listing).
6. **Build in Ads Manager as drafts.** Every setting, in order, with the
   traps: [references/ads-manager.md](references/ads-manager.md). Audience
   and Housing limits: [references/audience.md](references/audience.md).
   Save a screenshot at each step (`save_to_disk: true`) for teaching.
7. **Review before asking to publish.** `get_page_text` on each ad: every
   visible text French, welcome cash-only, pre-filled names the place, no
   placement warning, names carry the code. Then give Salif the list and wait
   for his written yes. Only he decides to publish.
8. **Measure and teach.** [references/measurement.md](references/measurement.md):
   WhatsApp tracker, review dates, cut rules, and adding each ad's sheet (then
   its results) to the Atelier Ads Manager artifact.
9. **Record.** Update the vault notes, the artifact index row, push the vault
   backup. End with improvement candidates for this skill: gap, evidence,
   exact change, target file.

## Files

- `scripts/plan.exemple.json`: the October 2026 sprint, the shape to copy.
- `scripts/textes_pub.py`: writes `Textes.txt` per listing and checks rules.
- `scripts/visuels_pub.py`: Feed 4:5, Feed 3 photos, Status 9:16, carousel 1:1.
- `scripts/collage_pub.py`: the **Vitrine** formats, named by Salif's choice on 2026-10-26: **Vitrine Fil 4x5** (feed) and **Vitrine Statut 9x16** (Status, Stories, Reels): large-photo collage, photos about 80 % of the poster, one label per photo (Salif, 2026-10-26: the 3-photo poster's photos were too small). Preferred over carousels, which cost twice as much.
- `scripts/photos_annonce.py`: downloads a listing's photos from roogobf.com (edit the slugs inside) when the original photo folder is gone.
- `assets/`: Urbanist fonts and the Roogo logo used on images.
