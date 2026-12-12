# Milestone

Turn an existing static celebration graphic into a scored, watermarked 9:16
video post: a follower count, an anniversary, a download milestone, an award,
a press mention.

This is a much smaller job than the other Roogo video skills. There is no
script to write and no character to cast. The whole craft is bringing one
existing image to life without damaging its typography.

## What it is for

A static milestone graphic already exists and the ask is to post it as a video,
usually with music.

Use `video-avantage` when the video needs to explain a feature or a benefit,
and `appel-proprietaires` when a specific renter or buyer demand should make
owners call.

## Cheap or premium: you choose, every time

| | Cheap, zoom | Premium, seedance-2 |
| --- | --- | --- |
| Technique | Slow Ken Burns zoom on the composited still | `seedance-2` image-to-video through the `fal-roogo` helper; the confetti and sparkles actually move |
| Cost | effectively nothing | about $0.30 per second at 720p: about $1.52 per 5 s, $4.55 per 15 s; 1080p about 2.2x |
| Duration | any length | up to 15 seconds per clip, chained beyond |
| Best for | quick turnaround, frequent posts | one big milestone worth the spend |

The gap is roughly forty to fifty times, so the agent always asks rather than
assuming. Say which path you want in the prompt to skip the question. On the
premium path the agent shows you the printed estimate and waits for your OK
before every paid clip.

seedance-2 is allowed for milestone and celebration content only. It stays
banned for property videos, recurring AI presenters and sustained dialogue.
When people appear in a clip, prompts name them as Burkinabè.

## Install

Copy this directory into your skills directory, commonly
`~/.claude/skills/milestone` for Claude Code or `~/.codex/skills/milestone`
for Codex. If a copy is already there, compare and back it up before
replacing it.

## Requirements

- `ffmpeg` and `ffprobe`. The cheap path needs nothing else besides Python 3.
- Python 3 with Pillow for the watermark badge.
- The transparent Roogo logo file from the team's brand assets.
- For the premium path, the `fal-roogo` skill and its `fal.py` helper with a
  configured fal key (the helper finds it; the agent never handles it) and
  balance headroom.
- Your own graphic and a track from the Roogo music library. Neither is
  bundled here.

## Example prompt

```text
$milestone On a atteint 1000 abonnés sur Facebook. Voici le graphique.
Version simple (zoom), 30 secondes, avec une instrumentale de la bibliothèque.
```

## What you get

1. The graphic composited to fill 1080x1920 with none of it cropped away.
2. A rendered video on the path you chose.
3. The Roogo watermark badge top-right on the whole video.
4. Music from the vault library, faded in and out, with a loudness pass and
   matching video and audio durations.
5. Frames spot-checked across the whole timeline, not just the first one.
6. The final saved in the vault `Videos/` folder with a French title, and a
   French caption with `roogobf.com` and 5 targeted hashtags.
7. The technique used and, on the premium path, the actual spend.

## Review checkpoints

You choose the path and, on the premium path, approve each quoted spend
before it runs. The agent checks typography and logo sharpness on frames from
every generated clip, and checks the crossfade seam on every build rather than
assuming it is clean. Nothing is posted without Salif's written OK.

## Limits

- This package is instructions and helpers, not a rendering service.
- It does not design the graphic; it animates one that already exists.
- It adds music, not narration. A milestone that needs a spoken line is an
  explainer video and belongs to `video-avantage`.
- Generated motion costs real money per clip and cannot exceed 15 seconds per
  generation; longer videos are chained from the previous clip's last frame.
- A shared music file is only ever modified in place on an explicit
  instruction, and is backed up first.
- A revision keeps the previous version alongside rather than overwriting it.

## How it is organised

- [SKILL.md](SKILL.md) is the agent-facing contract.
- [Composite the graphic to 9:16](references/composite.md)
- [Cheap path: Ken Burns zoom](references/cheap-zoom.md)
- [Premium path: seedance-2 generated motion](references/premium-motion.md)
- [Watermark](references/watermark.md)
- [Music, checks, caption and delivery](references/music-and-delivery.md)
- Helpers: [composite_9x16.py](scripts/composite_9x16.py),
  [zoom_cheap.sh](scripts/zoom_cheap.sh),
  [watermark_badge.py](scripts/watermark_badge.py)
