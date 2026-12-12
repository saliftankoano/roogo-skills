# Brand system

Brand fonts, logo, and music come from Roogo's own assets. They are not bundled
here, and this package grants no rights to them.

## Assets

| Asset | Where |
| --- | --- |
| Logo | Roogo app repo, `assets/images/logo_160.png` (transparent) |
| Font | Roogo app repo, `assets/fonts/urbanist.ttf` (variable; pick weights by name) |
| Music | Roogo vault `Musique/`: start at `Musique/Index.md`, beds in `Musique/Instrumentales/` |

Pass these paths to the scripts as arguments; nothing is hard-coded.

## Palette

| Role | Value |
| --- | --- |
| Primary, Terracotta | `#C96A2E` |
| Clay brown, secondary background | `#5A2D0C` |
| Sand, accent text | `#F4E8D7` |

## Type and marks

- Urbanist for every drawn text (ExtraBold for captions and totals, SemiBold for
  labels). The 2026-07 reference video used Nunito ExtraBold, which is
  acceptable only when matching that video.
- Logo full and centred on title and end cards; the white-circle badge
  top-right everywhere else ([watermark_badge.py](../scripts/watermark_badge.py)).
- All on-screen text is drawn with PIL. An image or video model never renders
  text or the logo.
- Flat brand-colour fields and space, not boxed "AI template" callouts with a
  coloured edge bar, frosted panels, or ruled dividers. The phone-mockup
  comparison card is the one established exception.

## Copy rules

- No em dashes and no emoji in spoken or on-screen copy.
- Keep spoken French simple ("on s'occupe de tout", not formal phrasing).
- The end card keeps the contact numbers visible (+226 67 00 61 16 call or
  WhatsApp, +226 53 11 11 19) and roogobf.com. Never write roogo.bf.
- Show only real product behaviour; no invented notifications or flows.
- Final files carry real French titles, for example
  `Roogo - Vendez avec Roogo, gagnez plus.mp4`, because platforms use the
  filename as the default upload title.

## Canvas

Vertical 1080x1920 at 30 fps unless the requester specifies otherwise. Keep
important content clear of the platform interface at the top and bottom.
