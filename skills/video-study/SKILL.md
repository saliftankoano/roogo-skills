---
name: video-study
description: >-
  Study a video from a link (YouTube, TikTok, Instagram, Facebook) or a file
  through measured frames and measured sound, then break it into layers we can
  keep, replace or drop (hook, structure, shots and cuts, on-screen text,
  animation, colour, voice pace and pauses, music, sound effects, call to
  action). The voice layer becomes a Cartesia transcript directed by
  punctuation. Suggestions are filtered through our style profile, which learns
  from every verdict. Use when the user shares a video and asks to study,
  analyse, break down or learn from it, asks why it works or what its style,
  pacing or voice delivery is, wants our videos measured against others, or
  says "étudie cette vidéo", "analyse ce style", "on peut faire pareil ?". Not
  for rebuilding a video frame for frame (`reverse-any-video`) or making the
  final video (`hyperframes`, `vsl`, `visite-pov`, `video-avantage`).
---

# Video study

A study answers three questions about someone else's video: what is it made
of, why does it land, and which parts would work in our hands. The output is
a **swap sheet**: the video cut into layers, each one described precisely
enough that we could replace it with our own version and leave the rest.

Read [README.md](README.md) for the plain explanation.

## How you watch and listen

You cannot play a video. You see frames and you read measurements. That is
enough to study a video well, as long as you keep three kinds of statement
apart in everything you write:

- **Measured**: came out of a script (cuts per minute, words per minute, pause
  lengths, loudness, palette).
- **Seen**: you looked at the frame or the burst and it is there (font weight,
  caption position, a card sliding up).
- **Judged**: your reading (the tone is teasing, the music feels hopeful).
  Timbre, warmth, accent and comic timing are always judged, never measured.

Say which is which. A confident description of a sound you never heard is the
fastest way to lose the user's trust, and they will check by ear.

## Workflow

1. **Read our style profile first.** Before opening the video, read the
   profile (path in Defaults). It holds our measured baseline, every past
   verdict, and the patterns learned from them. A study written without it is
   generic advice, which is exactly what this skill exists to avoid.

2. **Fetch and measure.** Work in one folder per study (Defaults). Download
   the whole video once (about 40 MB for 13 minutes at 720p), together with
   YouTube's own captions and the chapter list:

   ```bash
   python3 scripts/recuperer.py "<url>" --out "<work folder>/complet"
   ```

   Then measure windows of the local file, each into its own folder:

   ```bash
   python3 scripts/etudier.py "<work folder>/complet/source/source.mp4" \
       --out "<work folder>/ouverture" --debut 0 --fin 90
   ```

   It writes `visuel.md` and `audio.md` (read both in full), contact sheets in
   `planches/`, and the JSON behind them. Times in each report start at 0 at
   the window start. For a video over about 5 minutes, run the opening (first
   60 to 90 s) and one typical middle stretch, plus the closing stretch when
   the call to action matters; the hook and the house rhythm are what
   transfer. A short clip needs no window.

   **The transcript never depends on captions.** It is always made here, by
   transcribing the video's own sound, so it exists for every video that has
   speech, with the word timing the pause measurement needs. YouTube captions
   are an optional extra: when a video has them, they are used only to
   correct names Whisper misspells (shown at the top of `audio.md`); when it
   has none, nothing breaks and names are checked against the screen instead.
   If the link will not download (private, sign-in wall, a 429 from YouTube),
   wait or ask the user for the file; do not work around the wall.

3. **Look.** Read every contact sheet as an image. Check the cut count
   against what you see: animated pieces with soft transitions are
   under-counted (rerun `visuel.py --seuil 0.2`), flashes over-counted
   (`--seuil 0.4`). Then go back for motion: a single frame cannot show an
   animation, so for each kind of movement you want to describe (caption
   entrance, card transition, zoom, logo sting), take a burst:

   ```bash
   python3 scripts/rafale.py "<work folder>/source/source.mp4" --a 12.2 --duree 1.0 --n 8
   ```

   Start about 0.2 s before the moment. From the burst you can state the
   direction, the duration in milliseconds, whether it eases or overshoots,
   and whether elements arrive together or staggered. Three to six bursts
   cover most videos.

4. **Listen.** `audio.md` holds the pace score: one line per phrase with its
   speed, every pause with its length, louder and held words marked. Compare
   the transcript with the captions visible on the frames; Whisper mishears
   names, writes numbers as digits, and can invent words over a music tail.
   Then write the voice layer following
   [references/voix-cartesia.md](references/voix-cartesia.md).

5. **Write the study, layer by layer.** Follow
   [references/couches.md](references/couches.md): ten layers, each with what
   they do, what we do today (from the profile's baseline, with numbers side
   by side), and the swap. The swap is concrete: which of our tools, which
   asset, what it would cost, what rule of ours it has to respect.

6. **Recommend.** End with three to five moves ranked by expected effect,
   each tagged **steal** (the technique, as is), **adapt** (the idea, in our
   style) or **leave** (and why). Every recommendation cites the profile line
   it leans on. Include exactly one **stretch**: something outside our habits
   that the evidence in this video argues for, labelled as such. The profile
   records what we have liked so far; it is not a fence, and a study that
   only confirms our habits teaches nothing.

7. **Ask for verdicts, then write them down.** Ask the user to accept, adapt
   or reject each recommendation, in their own words. Record every verdict in
   the profile the same turn, following
   [references/profil-de-style.md](references/profil-de-style.md). This step
   is what makes the next study better; a study with no recorded verdicts
   improved nothing.

8. **Improve the skill.** Close with improvement candidates for the skill
   itself, following [references/ameliorations.md](references/ameliorations.md).

## What a study is not

Study the craft; do not take the work. Structure, rhythm, a type of
transition, a way of pausing before the price: these are techniques and free
to learn from. Their footage, music, script wording, characters and logo are
theirs and stay out of our videos. Frames from the video appear only in the
private study. When the user wants a faithful rebuild of a whole video, that
is `reverse-any-video`, and only for videos we have the rights to.

## Deliverable

- The study, shown to the user. Roogo default: an artifact page (load
  `artifact-design` then `saucy-artifacts`), visual first: contact-sheet
  frames, the pace score as a timeline, their numbers against ours as bars.
  Add its row to the vault's Artifact index in the same turn.
- A short note saved next to the profile (`<video title>.md`): link, date,
  the key numbers, the recommendations and their verdicts.
- When the user moves on to build something from the study, hand the swap
  sheet to the building skill; do not build here.

## Defaults (Roogo)

- **Style profile:** note
  `04 Marketing/Video studies/Style profile.md` in the Roogo business vault.
  Study notes go in the same folder. If the profile is missing, create it from the template in
  [references/profil-de-style.md](references/profil-de-style.md).
- **House rules** the swaps must respect:
  `04 Marketing/Creative production standards.md` (watermark, captions toward
  the centre, no em dashes or emoji on screen, Sandrine on Cartesia, real
  assets before generation, no AI-template boxes). The profile links to them;
  do not copy them into the study.
- **Work folder:** `~/Desktop/Agent/Étude vidéo - <titre court> <date>/`.
  The downloaded video stays there, never in the vault or a repository.
- **Our own videos** live in the vault under `Videos/`. Measuring one of them
  (`etudier.py "<file>"`) and adding it to the baseline is a valid run of
  this skill, and worth doing whenever a new format ships.
- Any paid step (a Cartesia test line, a generated clip) is quoted before it
  runs.

## Requirements

`ffmpeg`, `ffprobe`, `yt-dlp`, Python 3 with numpy and Pillow, `mlx_whisper`
(Apple Silicon) for the transcript, and `uv` so `audio.py` can pull librosa
for tempo and beats on its own. Without `mlx_whisper` the picture study still
runs; without `uv` everything runs except tempo.
