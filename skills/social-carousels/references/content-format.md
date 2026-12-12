# carrousel.json

One file describes one carousel. `scripts/build_carrousel.py` renders it; the
Roogo Studio stores the same object, so keep it valid JSON with no extra logic.

## Top level

| Field | Required | Meaning |
| --- | --- | --- |
| `file_title` | yes | French descriptive title; output files are `<file_title> - NN.png`. |
| `topic` | no | Short subject, used for search in the Studio. |
| `audience` | no | Who it is for. |
| `sources` | yes | URLs or vault notes that back every factual claim. |
| `slides` | yes | 3 to 20 slides (7 to 10 recommended), in order. |
| `caption` | yes | Full French caption with roogobf.com, WhatsApp line and 5 hashtags. |
| `brand` | no | Overrides `site`, `phone`, `phone_2`, `badge` (logo image path or URL). Defaults: roogobf.com, (+226) 67 00 61 16, 53 11 11 19, the white-circle Roogo badge. |
| `theme` | no | Overrides the look for this carousel: `colors` (`sand`, `paper`, `night`, `terra`, `terra_light`, `muted`, hex), `fonts` (`display`, `body`, `google_fonts_url`), `photo_treatment` (default for every slide). |

## Slide fields

Every slide has `type`, `photo` (a path relative to the JSON or an
`https://` URL), optional `photo_position` (CSS `object-position`, e.g.
`"50% 70%"`), optional `photo_treatment` (`saturation`, `brightness`, `shade`;
1 = normal for saturation and brightness, house defaults 0.55, 0.85 and 1),
`photo_source` (`real` or `generated`) and `label` (top-left kicker). Wrap words in `*...*` to
set them in the italic accent colour.

| `type` | Fields | Use |
| --- | --- | --- |
| `cover` | `title`, `subtitle`, `swipe` (default "Glissez") | First slide. Light sand band at the top, dark text, real photo. |
| `point` | `number`, `title`, `action`, `action_label` (default "À faire") | One idea: giant numeral, headline, action under a small label. |
| `roogo` | `title`, `steps` (2 to 4 short strings) | What Roogo really does, on a terracotta-tinted photo. |
| `cta` | `title`, `actions` (`icon`: `save` or `share`, `text`), `whatsapp_line` | Last slide: save and share, WhatsApp line, phone, site. |

The script warns when a slide passes 35 words and refuses unknown types or
missing photos.

## Modular by design

Nothing visual is baked into a slide. Every background photo, its framing and
darkening, the logo, the colours and the fonts are fields in this file with
house defaults in `assets/carrousel.css`. To change a picture, change its
`photo` and rebuild; the text and layout stay. Rendered PNG and JPEG files are
outputs: never edit them, never treat them as the source.

## Roogo Studio mapping

Built 2026-10-22 (roogo-web branch `feat/studio-carousels`, migration 102 to
run). « Nouveau > Carrousel » imports a folder holding this file and its photos;
the Studio keeps the file unchanged:

| carrousel.json | Studio |
| --- | --- |
| whole object | `studio_artifacts.meta` of a new `carousel` artifact |
| `file_title` | `studio_artifacts.title` and the project name |
| each slide's `photo` | its own file in the `content-studio` bucket, swappable per slide (pick another field photo or upload) |
| rendered `jpeg/` slides | outputs regenerated from the JSON after any change (`meta.slides`), never edited directly |
| `caption` | `studio_publications.caption` (status `a_faire`, founder approves) |
| `sources`, `photo_source` | shown to the founder at review |

The Studio's slide design is a verbatim copy of `assets/carrousel.css`: change
the design here first, then paste it into roogo-web (`CAROUSEL_CSS` in
`lib/studio/carousel.ts`). Until Studio carousels are live, deliver the files
and the JSON in the Downloads folder.
