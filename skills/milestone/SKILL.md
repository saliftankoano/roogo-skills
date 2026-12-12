---
name: milestone
description: >-
  Turn an existing static Roogo milestone or celebration graphic (a follower
  count, an anniversary, app downloads, an award) into a watermarked 9:16
  video post with music. Use for requests such as "on a atteint [N]
  abonnés", "we hit [N] followers", "milestone post", "anime ce graphique de
  célébration", "fais une vidéo pour célébrer [chiffre]" or "transforme cette
  affiche en vidéo". Always ask the requester to choose the cheap path (a
  slow zoom, near free) or the premium path (seedance-2 image-to-video on
  fal, about $1.52 per 5 s clip at 720p) before building. Do not use for
  feature or benefit explainer videos (`video-avantage`) or owner call-out
  ads (`appel-proprietaires`).
---

# Milestone

One static milestone graphic in, one scored, watermarked 9:16 video out. There
is no script to write and no character to cast; the job is bringing one
existing image to life without damaging its typography.

## Always ask first: cheap or premium

The cost gap is roughly forty to fifty times, so the requester chooses
deliberately every time. Never assume; ask if the request does not say.

| | Cheap, zoom | Premium, seedance-2 |
| --- | --- | --- |
| Technique | Slow Ken Burns zoom on the composited still | `seedance-2` image-to-video via `fal.py video`; confetti and sparkles actually move |
| Cost | effectively nothing, ffmpeg only | about $0.30/s at 720p: about $1.52 per 5 s, $4.55 per 15 s; 1080p about 2.2x |
| Duration | any length | up to 15 s per clip, chained beyond |
| When it is worth it | quick turnaround, frequent milestone posts | one big milestone worth the spend and the wait |

## Route the work

1. **Composite to 9:16.** Read [references/composite.md](references/composite.md)
   and run [scripts/composite_9x16.py](scripts/composite_9x16.py).
2. **Animate.**
   - Cheap: [references/cheap-zoom.md](references/cheap-zoom.md), using
     [scripts/zoom_cheap.sh](scripts/zoom_cheap.sh).
   - Premium: [references/premium-motion.md](references/premium-motion.md),
     step by step, with the cost gate and a frame check between clips.
3. **Watermark.** Read [references/watermark.md](references/watermark.md) and
   build the badge with [scripts/watermark_badge.py](scripts/watermark_badge.py).
4. **Music, checks, caption and delivery.** Read
   [references/music-and-delivery.md](references/music-and-delivery.md).

## Non-negotiable conventions

- **Never crop real content** to reach 9:16. Extend the canvas behind the
  untouched original instead.
- **Never run a zoom directly on a 1080 pixel source.** Upscale about six
  times first, or the motion jitters.
- **Watermark on the whole video:** the white-circle Roogo badge top-right,
  left off only over a title or end card that already shows the full centred
  logo.
- **Cost gate on every paid run:** run `fal.py video` without `--yes`, show the
  printed estimate, wait for a clear yes, then rerun with `--yes`. Each new
  clip, retry or resolution change is a new quote. Never handle the fal key.
- **seedance-2 is for milestone and celebration content only** (Salif,
  2026-09-26). It stays banned for property videos, any recurring AI
  presenter and sustained dialogue. When people appear, name them as
  Burkinabè in every prompt. Wonda is not used.
- **Check frames from every generated clip** before chaining the next one or
  committing to a final render. Typography distortion is the main failure mode.
- **Scored, not narrated.** No voice-over in this format. A milestone that
  needs a spoken line is an explainer and belongs to `video-avantage`.
- **Music from the vault library** (`Musique/Index`, then
  `Musique/Instrumentales/`); keep sources intact unless told to trim the file
  itself, and back it up first.
- **Finals go to the vault `Videos/` folder** with a real French title, for
  example `Roogo - Merci, 1000 abonnés sur Facebook.mp4`. No em dashes, no
  emoji on screen or in filenames. Keep the previous version alongside when
  revising.
- **Caption with 5 hashtags** per the hashtag rules and `roogobf.com` on its
  own line. **Nothing is posted without Salif's written OK.**

## Completion checks

Before delivering, verify:

- the composited still contains all of the original graphic, uncropped;
- the output is exactly 1080x1920;
- frames were spot-checked at the start, at every crossfade seam, and at the
  very end, not only at the first frame;
- typography and the logo are sharp and unwarped in every checked frame;
- the watermark is present top-right, and absent only over a full-logo card;
- video and audio durations match within one frame;
- music fades are present and the final mix passed the loudness and level
  checks;
- on the premium path, the fal balance was checked before and after, and each
  paid run had an approved quote;
- any shared source asset modified in place was backed up first;
- the final is in the vault `Videos/` folder, the caption is ready, and it
  waits for Salif's written OK;
- the spend, the technique used, and any gotchas are reported.
