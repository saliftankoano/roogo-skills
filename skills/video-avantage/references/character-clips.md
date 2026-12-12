# Character clips

The approved method for AI character scenes, from Roogo's 2026-09-28 decision on
AI-produced app story ads, proven on its pilot (about $4 actual against an $8
estimate for one ad).

## Banned models

**Never use `seedance-2` or `sync-lipsync-v2-pro`** for this format. They failed
on frozen presenters and bad lip sync and cost about $34 in one session. The
only `seedance-2` exception in the house rules is short milestone clips, which
is a different skill. Do not propose any other video model without asking.

## Method

1. **Stage most lines without visible lips.** Voices from behind a door, on the
   phone, off camera, over the shoulder on a phone screen, or as inner voice.
   Keep visible lip sync to two or three short lines per video.
2. **Character stills** with the fal helper's `image` command (gpt-image-2,
   medium quality): one reference sheet per character first, then every shot
   generated with that sheet as `--ref` to keep face and outfit identical. Say
   in every prompt that the people are Burkinabè or West African; the models
   default elsewhere. Never let an image model render text or the logo from
   prose; attach the real logo file when it must appear.
3. **Silent motion shots** with `kling` (Kling 2.5 Turbo Pro image-to-video,
   5 or 10 s, no visible dialogue).
4. **Short talking shots** with `lipsync` (VEED Fabric 1.0): a face still plus
   the exact approved voice line from Sandrine, Alimata, or a character voice.
   Test one shot before any batch.
5. **App screens** are real recordings of the app composited onto the phone in
   editing, never generated. Show only real product behaviour.

All commands are in the `fal-roogo` skill's `scripts/fal.py`
(`skills/fal-roogo/scripts/fal.py` in this repository); `--help` on each command
gives the flags.

## Cost gate

1. Run each paid command **without** `--yes`. It prints `estimated cost: $...`
   and stops.
2. Show the requester the estimate per shot and the total, with what it buys.
   Several shots can be approved together as one listed batch.
3. Wait for a clear yes in the conversation, then rerun the same commands with
   `--yes`. A changed prompt, duration, or retry is a new quote.
4. One retry at most on a failure, at the same approved cost; show a wrong-looking
   result with its likely cause before spending again.
5. Report the actual spend in the summary.

Trust the printed estimate over remembered prices.

## Lip sync discipline

A Fabric shot is tied to the audio file that drove it. If the line, the voice,
or the provider changes, never lay the old footage under the new audio:
regenerate it as a silent Kling reaction ("listening, reacting, mouth mostly
closed, not speaking, no dialogue") and lay the narration over that. Generate
any shot whose line might still change as a reaction from the start.
