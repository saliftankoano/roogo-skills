# Premium path: generated motion with seedance-2

Image-to-video makes the graphic's own decorative elements, confetti, sparkles,
light rays, actually move, while the typography and logo stay locked and sharp.

The generator is `seedance-2` (Seedance 2.0 on fal) through the house helper
`fal.py video` from the `fal-roogo` skill. Wonda is no longer used.

This path is deliberately **not automated end to end**. Each generated clip
needs a quality check before spending on the next, and whether to chain a
second clip is itself a cost decision.

## Scope: where seedance-2 is allowed

- **Allowed for milestone and celebration content only** (Salif, 2026-09-26):
  short clips of at most 15 seconds, no dialogue, no character who must keep
  the same identity across cuts.
- **Banned** for property videos, for any recurring AI presenter and for
  sustained dialogue. That is where it failed before (frozen presenters, bad
  lip sync, money lost). If a brief drifts that way, stop and ask.
- **When people appear**, name them as Burkinabè in every prompt, for example
  "a group of young Burkinabè friends cheering". In an earlier milestone build,
  3 of 8 clips defaulted to non-Burkinabè people until the prompts said so.

## Price

From the helper's price table: about **$0.30 per second at 720p**, so about
$1.52 for a 5 second clip and $4.55 for a 15 second clip. 1080p costs about
2.2 times as much. A 30 second chained build at 720p is about $9.10. The
estimate the helper prints is the figure to quote; trust it over this page if
they differ.

## 1. Check the balance, quote, and wait for the OK

Check the fal account balance (dashboard, Usage) before starting, so a chained
build cannot stall halfway for lack of credit.

Run the command **without** `--yes`. It prints `estimated cost: $...` and
stops without spending:

```bash
python3 <fal-roogo>/scripts/fal.py video --image composite_9x16.png \
  --duration 15 --prompt-file prompt_clip1.txt --out anim_clip1.mp4
```

`<fal-roogo>` is wherever the `fal-roogo` skill is installed. The helper reads
its key by itself; never read, print or copy the key. Defaults are 9:16, 720p,
no generated sound; `--duration` accepts 4 to 15 seconds.

Show the requester the estimate and what it buys (one clip, N seconds). Wait
for a clear yes in the conversation, then rerun the same command with
`--yes`. A yes covers what was quoted: a second clip, a longer duration, a
higher resolution or a changed prompt is a new quote.

## 2. Prompt template

> Static celebratory graphic comes alive: gold and orange confetti pieces
> continue falling and gently swirling through the air, tiny sparkle particles
> twinkle and drift, soft light rays subtly pulse in the background. The camera
> stays completely still, locked off, no zoom, no pan. All text, numbers, and
> the logo remain perfectly sharp, static, and unchanged, never warping or
> morphing. Only the confetti, sparkles, and background light are in motion.
> Elegant, premium, subtle motion graphics feel, no camera movement, no
> distortion of typography.

Adapt the named decorative elements to whatever the actual graphic contains.
Naming elements the graphic does not have invites the model to invent them.
Send the composited still without the watermark; the badge goes on afterwards.

## 3. Check frames before doing anything else

Extract four or five frames spread across the clip and look specifically for
typography and logo warping. This is the main failure mode. Catching it on the
first clip saves the cost of a second.

```bash
for t in 0.5 4 8 12 14.5; do
  ffmpeg -y -ss "$t" -i anim_clip1.mp4 -frames:v 1 "check_${t}.png" -loglevel error
done
```

If a clip is wrong, show the frames and the suspected cause before quoting a
retry. One retry at most, and only as a new approved quote.

## 4. Chain beyond 15 seconds

Extract the exact last frame of the clip just generated and generate the next
clip **from that frame** with the same prompt, changing "comes alive" to a
"continues" framing since the motion is already established. This keeps the
motion continuous instead of visibly resetting at the cut.

```bash
ffmpeg -y -sseof -0.1 -i anim_clip1.mp4 -frames:v 1 lastframe.png -loglevel error
python3 <fal-roogo>/scripts/fal.py video --image lastframe.png --duration 15 \
  --prompt-file prompt_clip2.txt --out anim_clip2.mp4   # quote, OK, then --yes
```

Check the new clip's frames too, before proceeding.

## 5. Join with a crossfade

Normalise both clips to 1080x1920 at 30 frames per second (the 720p output is
smaller than the delivery size), then join them with a short crossfade, offset
at the first clip's duration minus the crossfade duration:

```bash
for c in 1 2; do
  ffmpeg -y -i anim_clip$c.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,setsar=1" \
    -an -c:v libx264 -crf 18 -pix_fmt yuv420p c$c.mp4 -loglevel error
done
ffmpeg -y -i c1.mp4 -i c2.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=0.4:offset=14.6[vout]" \
  -map "[vout]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p video_silent.mp4
```

Read the real first-clip duration with `ffprobe` rather than assuming 15.0.
Spot-check a frame at the join itself. The seam is invisible when both clips
came from the same continuous-motion chain, but verify it on every build
rather than assuming.

## 6. Report the spend

Check the balance again after each clip, keep a running total of what each
approved `--yes` run cost, and state the total to the requester directly in
the final summary, not only in a log.
