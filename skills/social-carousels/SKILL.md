---
name: social-carousels
description: >-
  Make a Roogo educational social carousel for Instagram and Facebook: 7 to 10
  slides at 1080x1350 (4:5) that people save and share, on a topic Roogo's
  audience lives with (land fraud, renting, buying, owning). One idea per slide,
  a muted photo behind every slide (real footage first), editorial serif type,
  Roogo appearing late with only what it really does, and a WhatsApp contact on
  the last slide; plus a French caption. Use for requests such as "carrousel",
  "carousel Instagram", "fais un carrousel sur...", "post à enregistrer",
  "7 signes de...", "checklist en slides", or turning notes into a swipeable
  post. Do not use for one listing (`pubs-meta` or `visite-pov`), for paid ad
  text, or for any video.
---

# Social carousels

A topic and its facts in; a validated `carrousel.json`, rendered slides, a
contact sheet and a French caption out. The JSON is the single source of truth:
the Roogo Studio stores and displays the same file (see
[references/content-format.md](references/content-format.md)).

## Boundaries

- One property for sale or rent is `pubs-meta` (paid) or `visite-pov` (video).
- Nothing is posted without Salif's written OK. Never publish from this skill.
- Every paid generation step states its cost first.

## Workflow

1. **References.** Study 3 to 5 carousels people save (Instagram through the
   Roogo browser profile). Extract principles, never copy a look. The house
   principles already extracted are in [references/design.md](references/design.md).
2. **Content.** Write the cover hook, one point per slide, the Roogo slide and
   the call to action following [references/content.md](references/content.md):
   at most 30 words per slide, every factual claim with a source in `sources`.
3. **Values check.** Before any image work, run the check in
   [references/values-check.md](references/values-check.md) (proof, humour from
   a real local situation, no warning that hits something Roogo does, no
   guarantee Roogo cannot keep, a contact action). Fix the copy, then continue.
4. **Images.** One different, on-topic photo per slide. Real footage first; the
   cover should be real. Pull and grade frames as in
   [references/images.md](references/images.md); generate only the gaps.
5. **Build.** Fill `carrousel.json` (start from
   [assets/exemple/carrousel.json](assets/exemple/carrousel.json)), then run
   `python3 scripts/build_carrousel.py <carrousel.json>`. It renders every
   slide with headless Chrome and writes PNGs, JPEG copies for publishing
   (`out/jpeg/`), `out/apercu.png` and the caption file.
6. **Review.** Look at the contact sheet, then each slide at full size: line
   wraps, text over a busy area, burned-in text or frames from a source video at
   the edges and under the cover's sand band. Fix and rebuild.
7. **Deliver** to `~/Desktop/Agent/<Sujet> <date>/`: `final/` with French
   descriptive names (`file_title` - NN.png), the caption, `a-reprendre/` with
   the JSON and photos, `LISEZMOI.md` listing claims still to verify. To plan
   it, import the `a-reprendre/` folder in the Roogo Studio with « Nouveau >
   Carrousel » (once Studio carousels are live): the Studio keeps the same
   JSON, lets the team swap photos and settings, and sends it to Salif.

## Non-negotiables

- Modular, never baked: every background photo, its framing and darkening, the
  logo, colours and fonts are fields in `carrousel.json` (see
  [references/content-format.md](references/content-format.md)). Swap a photo by
  changing the field and rebuilding; rendered files are outputs, not sources.

- No rounded cards with a coloured edge bar, no frosted or glass panels, no
  boxed callouts, and no ruled lines (dividers, underlines, full-width rules):
  space, a small uppercase label, then text
  set directly on the darkened photo.
- No emoji and no em dashes on slides. French only.
- roogobf.com and the WhatsApp number appear on the last slide and in the
  caption; the caption carries 5 hashtags.
