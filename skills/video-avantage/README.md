# Video avantage

Turn one Roogo feature, differentiator, or business-model benefit into a
narrated vertical explainer video, built entirely from generated actors,
comparison cards, and text cards. No property photography required.

The name is the French phrase the team uses for this format, a benefit video.

## What it is for

Roogo has something to explain or dramatise, a commission model, voice notes,
3D tours, and **no real listing photography or footage exists to build from**.
The video is carried by generated actors, narration, and on-screen data.

Use a different tool when:

- a specific renter or buyer demand exists and the ad should make owners call;
- real photographs of a published listing exist and the goal is to showcase
  that property;
- an existing celebration graphic simply needs to be animated.

## Install

Copy this directory into your skills directory: `~/.codex/skills/video-avantage`
for Codex or `~/.claude/skills/video-avantage` for Claude. Install the sibling
`fal-roogo` skill too; every paid generation goes through its `scripts/fal.py`.
If a copy already exists, compare and back it up before replacing it.

## Requirements

- The `fal-roogo` helper with its key already configured (it reads the key
  itself; this package never handles it). ElevenLabs voices, transcription,
  stills, Kling clips, and VEED Fabric lip sync all run through it. No
  `ELEVENLABS_API_KEY` is used.
- A Cartesia key for the default narrator Sandrine (`CARTESIA_API_KEY` or the
  macOS Keychain item described in the Cartesia reference).
- `ffmpeg` and `ffprobe`; Python 3 with `Pillow`.
- Roogo's own brand assets: the logo `assets/images/logo_160.png` and the
  Urbanist font `assets/fonts/urbanist.ttf` from the Roogo app repo, and the
  vault music library (`Musique/Index.md`, `Musique/Instrumentales/`). None are
  bundled here, and this package grants no rights to them.

## Example prompt

The narrator defaults to Sandrine on Cartesia. Ask for Alimata to use the
ElevenLabs voice instead, or for Salif's own voice when he presents.

```text
$video-avantage Make a 45 second French vertical video explaining why our
commission is transparent compared with a classic broker. Use the approved
numbers I gave you, do not derive new ones. Write the script first and stop
there; I want to approve it and the music before any clip is generated. Tell me
the expected spend before you start generating.
```

## What you get

1. A script in the cold-open structure, approved before any generation.
2. A cost estimate for every paid step, approved by you before anything is
   spent.
3. Narration by Sandrine (or Alimata on request), character lines in
   African-sounding voices, "Rohgo" in every spoken text.
4. Character clips from Kling 2.5 Turbo Pro (silent) and VEED Fabric 1.0 (a few
   short lip-sync lines), plus comparison and text cards.
5. Hand-rolled captions toward the centre, clear of graphics and the end card.
6. A mixed, loudness-normalised, watermarked vertical video with a real French
   filename, copied to the vault `Videos/` folder, plus the actual spend.
7. On request, a French social caption with roogobf.com and five hashtags,
   left for Salif to approve before anything is posted.

## Review checkpoints

You approve the script, the numbers, the music, and the cost estimate before
anything is generated. For anything that depends on how it sounds, the agent sends a short
test clip for you to confirm by ear before building the full video. The agent
verifies the render itself: no silent beat, no caption collision, no
lip-sync mismatch, matching audio and video durations, and a frame-exact
caption track.

## Limits

- This package is instructions and helpers, not a rendering service. It
  provisions no credentials, fonts, logos, music, or footage.
- `seedance-2` and `sync-lipsync-v2-pro` are banned for this format; Wonda is
  not used.
- Commission and price figures are parameters: the agent checks the current
  rule in Roogo's vault before rendering any number.
- The voice IDs it names are configuration, not permission to use those voices.
- A change of voice or provider invalidates any footage whose mouth was animated
  to the old take; that shot is regenerated as a reaction clip.
- Character clips cost real money per generation and need your OK on the
  estimate. Revisions that change only
  audio, text, or captions reuse existing footage instead of regenerating it.
- Numbers on screen come from the approved reference model, never re-derived
  for a new creative.

## How it is organised

- [SKILL.md](SKILL.md) is the agent-facing contract.
- [Brief and story structure](references/brief-and-structure.md)
- [Brand system](references/brand-system.md)
- [Narration and character voice](references/narration-and-voice.md), and the
  provider references for [Cartesia](references/cartesia.md) and
  [ElevenLabs through fal](references/elevenlabs.md)
- [Character clips](references/character-clips.md): models, method, cost gate
- [Comparison and explainer cards](references/comparison-cards.md)
- [Captions](references/captions.md)
- [Audio, cost, revisions, and delivery](references/audio-and-revisions.md)
- Helpers: [mandate_card.py](scripts/mandate_card.py),
  [build_captions.py](scripts/build_captions.py),
  [caption_timing.py](scripts/caption_timing.py), and
  [watermark_badge.py](scripts/watermark_badge.py). Tests live in the
  repository's `tests/test_video_avantage.py`.
