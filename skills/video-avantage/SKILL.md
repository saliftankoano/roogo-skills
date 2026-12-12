---
name: video-avantage
description: >-
  Build a Roogo feature or benefit explainer video from AI-generated actors and
  narration when no real listing photography or footage exists. Use for
  requests such as "fais une vidéo sur [fonctionnalité]", "explique la
  commission, les notes vocales ou les visites 3D en vidéo", "on n'a pas de
  photos, il faut des acteurs IA", "refais le style de la vidéo commission
  transparente", or any request to promote an app feature, a differentiator,
  or a business-model benefit rather than a specific property. Produces a
  narrated, captioned, watermarked vertical video built from generated
  character clips, comparison cards, and text cards. Do not use for a specific
  renter or buyer demand call-out (`appel-proprietaires`) or for showcasing a
  real listing (`visite-pov`).
---

# Video avantage

One feature or benefit in, one narrated explainer video out, built from
generated actors and on-screen data. One feature equals one video. Get the
script, the numbers, and the music approved before any paid generation.

## Route the work

1. Brief and script: read
   [references/brief-and-structure.md](references/brief-and-structure.md).
2. Cards and text frames: read [references/brand-system.md](references/brand-system.md);
   for a comparison, also [references/comparison-cards.md](references/comparison-cards.md)
   and [scripts/mandate_card.py](scripts/mandate_card.py).
3. Voice: read [references/narration-and-voice.md](references/narration-and-voice.md),
   then only the provider in use: [references/cartesia.md](references/cartesia.md)
   (Sandrine, the default narrator) or [references/elevenlabs.md](references/elevenlabs.md)
   (Alimata and the character voices, through fal).
4. Character shots: read [references/character-clips.md](references/character-clips.md)
   before quoting or generating any clip.
5. Captions: read [references/captions.md](references/captions.md) and use
   [scripts/build_captions.py](scripts/build_captions.py).
6. Mix, cost, revisions, delivery: read
   [references/audio-and-revisions.md](references/audio-and-revisions.md).

Preserve any duration, language, ratio, voice, or delivery the requester gives;
otherwise use the defaults here and state them.

## Non-negotiable conventions

- **Cost gate.** Every paid call goes through the `fal-roogo` helper: run it
  without `--yes`, show the estimate, wait for a clear yes, then rerun with
  `--yes`. Wonda is not used.
- **Banned models: `seedance-2` and `sync-lipsync-v2-pro`.** Character scenes
  use Kling 2.5 Turbo Pro (silent) and VEED Fabric 1.0 (short lip sync).
- **Narrator = Sandrine** (Cartesia). Alimata is the ElevenLabs option, plain
  text-to-speech only. Characters must sound African.
- **"Rohgo" in every spoken text, for every voice**; never on screen. Apply the
  other respellings in [references/narration-and-voice.md](references/narration-and-voice.md).
- **Every beat has a voice.** No silent segment.
- **Never reuse lip-synced footage under a different line, voice, or
  provider.** Regenerate that shot as a non-verbal reaction.
- **Watermark** top-right on every segment except full-logo title and end
  cards: [scripts/watermark_badge.py](scripts/watermark_badge.py).
- **Captions toward the vertical centre**, clear of graphics, ending before the
  end card.
- No em dashes and no emoji on screen or in spoken text; contact numbers and
  roogobf.com visible on the end card; final file named like a French title.
- Reuse rendered segments when a revision only changes audio, text, or captions.
- **Nothing is posted** without Salif's written OK.

## Completion checks

- The cold open states the payoff within the first few seconds.
- No silent segment; no caption over a graphic or the end card.
- The brand name and any sound-dependent choice were confirmed by ear on a short
  test clip; every take was transcribed and no markup was spoken.
- No mouth-animated shot plays under a changed line, voice, or provider.
- The mix used a longest-duration mix, a final loudness pass on the combined
  output, and its duration matches the video.
- The caption track's frame count equals the video's.
- Watermark present, and absent over full-logo cards.
- Every number on screen matches the approved, current business rule.
- The manifest records provider, voice IDs, models, settings, and the music file.
- The summary states estimated and actual spend, the delivery path, and the
  social caption draft awaiting Salif's OK.
