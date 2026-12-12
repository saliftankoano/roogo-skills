# Appel à propriétaires

Turn one renter or buyer demand into a ready-to-post owner call-out ad bundle:
a narrated vertical carousel video with burned-in French captions, plus the
social copy the team pastes when publishing.

The name is the French phrase the team uses for this format, a call to property
owners. One ad states one demand.

## What it is for

A client is searching for a specific property, in a specific zone, at a
specific budget, and the goal is to make owners of matching properties call.
The ad calls owners in; it never advertises an available listing.

Use a different tool when:

- the request is about explaining an app feature, a differentiator, or a
  business-model benefit;
- the request is to animate an existing celebration graphic;
- real photographs of an already published listing exist and the goal is to
  showcase that property.

## Install

Copy this directory into your skills directory: `~/.codex/skills/appel-proprietaires`
for Codex or `~/.claude/skills/appel-proprietaires` for Claude Code. Install the
`fal-roogo` skill from this repository next to it; its `fal.py` helper is the
route for images and Alimata. If a copy already exists, compare and back it up
before replacing it.

## Requirements

- Narration: Sandrine, the default narrator, on Cartesia (`CARTESIA_API_KEY`
  or the documented macOS Keychain item); or Alimata on ElevenLabs through the
  `fal-roogo` skill's `fal.py` helper, which also generates any missing
  images. The helper reads its own key and prints a cost estimate; nothing is
  spent until you approve it and the command is rerun with `--yes`. Wonda is
  not used.
- `ffmpeg` and `ffprobe`.
- Python with `Pillow` for on-screen text and cards, and `python-docx` for the
  caption document.
- A transcription tool for word and segment timestamps (local whisper, or
  `fal.py transcribe`).
- Your own brand assets, none of them bundled: for Roogo, the Urbanist font
  and the logo from the Roogo app repository (`assets/fonts/urbanist.ttf`,
  `assets/images/logo_160.png`), the vault's `Musique/` library, and the
  reusable closing narration clip kept in the team's reusable-assets folder.

If authentication fails, or the selected voice is unavailable, stop and ask.
Do not substitute another voice or another image model silently.

## Example prompt

```text
$appel-proprietaires A client is looking for a shop on the Nora road, between
the grocery and the courthouse, to sell cosmetics, budget 50 000 FCFA a month,
urgent. Start with the script and the music pick only, no generation yet.
Confirm the spelling of every place name with me before anything is rendered.
```

You can also ask for Alimata instead of Sandrine, or for your language-matched
**Salif French** or **Salif English** Cartesia voice; the
[Cartesia reference](references/cartesia.md) carries the exact mappings.
English requires an explicitly approved adaptation of this French format.

## What you get

1. A script, approved by you before anything is generated, shown as the
   on-screen text and as the spoken text with its respellings ("Rohgo" for
   Roogo, "Waga" for Ouaga, the phone number as French number pairs).
2. A music selection from the rights-cleared library, approved with the script.
3. Narration in one voice, Sandrine by default, after you approve a short
   sample by ear. The standard closing lines and phone number come from a
   reusable, already verified clip spliced onto the new section.
4. A 1080x1920 carousel video, roughly 35 to 40 seconds, with burned-in
   captions toward the vertical centre, brand cards, a measured audio mix, and
   the corner watermark.
5. A French caption document: video title, TikTok caption, page post, a group
   repost with a share ask, and publishing notes. Each caption has 5 targeted
   hashtags, the phone number and roogobf.com on its own line.

The 4:5 static poster is a separate format, produced only when you ask for it.

## Review checkpoints

You approve the script and music, every cost estimate, and the voice sample
by ear before the full narration, and you confirm place-name spelling. Nothing
is posted without your written OK. The agent verifies the render itself: the
canvas is exactly 1080x1920, video and audio durations agree, the spoken
number reads back as pairs, captions fit the frame in the real font and stay
off the cards, and the watermark is absent over full-logo cards.

## Limits

- This package is instructions and helpers, not a rendering service. It
  provisions no credentials, fonts, logos, music, footage or audio clips.
- The voice IDs it names are configuration, not permission to use those voices.
- A reusable closing clip belongs to the voice that produced it. Switching
  voice means regenerating it, never mixing two voices in one ad.
- Generated housing imagery must match the stated budget and must never reuse
  furnished listing photography for a modest unfurnished ask.
- No guarantee of rental may be promised in the copy.

## How it is organised

- [SKILL.md](SKILL.md) is the agent-facing contract.
- [Demand brief and script](references/brief-and-script.md)
- [Brand system](references/brand-system.md)
- [Narration](references/narration.md), and the provider references for
  [ElevenLabs](references/elevenlabs.md) and [Cartesia](references/cartesia.md)
- [Carousel video](references/carousel-video.md)
- [Captions, hashtags, approval, delivery, and naming](references/captions-and-publishing.md)
- [Static poster, on request](references/static-poster.md)
- Helpers: [ass_captions.py](scripts/ass_captions.py),
  [brand_cards.py](scripts/brand_cards.py),
  [xfade_timeline.py](scripts/xfade_timeline.py) and
  [watermark_badge.py](scripts/watermark_badge.py)
