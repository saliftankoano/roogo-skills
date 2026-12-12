# Brand system

Every value below is fixed configuration for this ad format. Brand fonts,
logos, and music are supplied from the team's own assets; they are not bundled
in this package and their licenses are not granted by it. For Roogo:

| Asset | Where it lives |
| --- | --- |
| Font, Urbanist variable | Roogo app repository, `assets/fonts/urbanist.ttf` |
| Logo, transparent | Roogo app repository, `assets/images/logo_160.png` |
| Music | the vault's `Musique/` library (`Index`, then `Musique/Instrumentales/`) |
| Reusable outro narration | the team's reusable-assets folder, see [narration.md](narration.md) |

Pass these paths to the scripts as arguments; never copy them into this
repository.

## Palette

| Role | Value |
| --- | --- |
| Primary orange, Terracotta Ember | `#C96A2E` |
| Navy, text and contrast | `#1F3A52` |
| Background | White `#FFFFFF` |
| Panels | Light gray `#F8F8F8` |
| Accent, Sand Dune | `#F4E8D7` |

## Type and marks

- Font: Urbanist variable, weights selected with
  `set_variation_by_name("Bold")`, `"SemiBold"`, or `"Regular"`.
- Logo: the transparent Roogo mark. On an orange field, always place it on a
  white rounded chip with a radius near 52 to 56 pixels, otherwise the orange
  wordmark disappears into the background.
- All on-screen text is drawn with PIL. An image model must never render text.
  When the logo must appear in a generated image, attach the real logo file as
  a reference; never describe it in words.

## Copy rules

- No em dashes and no emoji in ad copy.
- The phone number is always visible and large: (+226) 67 00 61 16, with
  53 11 11 19 as the second line when both are shown. A reachable human number
  is a legitimacy signal for this audience, not clutter.
- Never promise "garanti". The rent wording is exactly "Le loyer vous est
  versé via Roogo".
- Spoken respellings ("Rohgo", "Bourkina", "Waga") never appear on screen.
- The site link belongs in every social caption, on its own line near the phone
  number.
- Final files carry real French titles, for example `Roogo - <hook>.mp4`,
  because platforms use the filename as the default upload title.

## Flat field, the house style for static frames

Cards and posters use a solid terracotta field with the logo on a white chip, a
giant qualifier headline, short cream sublines, a framed photo card, a navy
budget pill, one call-to-action line, and the phone number as the largest
element on the frame. A white background with gray panels is not the house
style; use it only when a brief explicitly demands it.

## Imagery direction

Photographs are generated modest, clean, and realistic for the stated budget:
cement or banco walls, a swept red-earth courtyard, neither luxurious nor
run-down. No text, no signage, no imported suburban look, and no people who do
not belong to the local context. For an owner-facing frame, a smiling local
owner holding keys in front of the house is the established composition.
