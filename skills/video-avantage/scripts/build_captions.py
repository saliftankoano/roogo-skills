#!/usr/bin/env python3
"""Hand-rolled word-by-word captions, placed per segment toward the centre.

White text with a black stroke, the active word in an orange rounded box, the
line revealed word by word within each short chunk. Each segment gets its own
centre-Y so captions never sit on the bottom edge and never cover an on-screen
card or label. Hosted animated-caption tools pin captions to the bottom with
no position control, which is why this exists (see references/captions.md).

Pipeline:
  1. Word timings: transcribe the fully mixed narration with the fal-roogo
     helper (`fal.py transcribe --audio vo.mp3 --out words.json`); its output
     is the [{"word", "start", "end"}] list read here.
  2. Undo TTS respellings ("Rohgo" -> "Roogo") so the screen shows the real
     spelling.
  3. Render every caption state as a transparent PNG.
  4. Flatten all states into ONE transparent track with frame-exact
     accounting (caption_timing.clip_frames), then overlay it once.

Plan file (JSON):

    {
      "fps": 30,
      "total_duration": 46.0,
      "segments": [{"name": "hook", "start": 0.0, "center_y": 950},
                   {"name": "card", "start": 5.45, "center_y": 1450}],
      "end_captions_at": 41.2
    }

`segments` are in playback order with their real start on the post-transition
timeline. `end_captions_at` (optional) stops captions before the end card.

Usage:
    python3 build_captions.py --words words.json --plan plan.json \
        --font path/to/urbanist.ttf --work-dir cap_frames \
        --track cap_frames/caption_track.mov
    python3 build_captions.py ... --base video.mp4 --out captioned.mp4

Requires Pillow; ffmpeg only for the track and composite steps.
"""

import argparse
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from caption_timing import clip_frames  # noqa: E402

WIDTH, HEIGHT = 1080, 1920
STROKE = 5
GAP = 16
FONT_SIZE = 64
HIGHLIGHT = (255, 133, 20, 255)
DEFAULT_CENTER_Y = 1250
TRAILING_HOLD = 0.25
PUNCTUATION = ",.?!:;\u2026"

# Variants the transcriber returns for the spoken brand name, mapped back to
# the on-screen spelling. Extend per project with --fix.
DEFAULT_FIXES = {
    "rohgo": "Roogo", "rogo": "Roogo", "rougo": "Roogo", "ruogo": "Roogo",
    "roggo": "Roogo", "r\u00f4ogo": "Roogo", "bourkina": "Burkina",
    "waga": "Ouaga",
}


def load_words(path, fixes=None):
    """Read word timings and restore on-screen spellings."""
    with open(path, encoding="utf-8") as handle:
        words = json.load(handle)
    return apply_fixes(words, DEFAULT_FIXES if fixes is None else fixes)


def apply_fixes(words, fixes):
    fixed = []
    for word in words:
        text = word["word"].strip()
        core = text.rstrip(PUNCTUATION)
        suffix = text[len(core):]
        replacement = fixes.get(core.lower())
        fixed.append({**word, "word": (replacement + suffix) if replacement else text})
    return fixed


def chunk_words(words, max_words=4):
    """Close a chunk at sentence punctuation or after max_words words."""
    chunks, current = [], []
    for word in words:
        current.append(word)
        if word["word"].endswith((".", "?", "!", "\u2026")) or len(current) >= max_words:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)
    return chunks


def segment_center(t, segments):
    """Centre-Y of the segment playing at time t."""
    center = segments[0].get("center_y", DEFAULT_CENTER_Y) if segments else DEFAULT_CENTER_Y
    for segment in segments:
        if segment["start"] <= t:
            center = segment.get("center_y", DEFAULT_CENTER_Y)
        else:
            break
    return center


def load_font(path, size=FONT_SIZE, weight="ExtraBold"):
    if not path:
        return ImageFont.load_default(size)
    face = ImageFont.truetype(path, size)
    try:
        face.set_variation_by_name(weight)
    except (OSError, ValueError):
        pass
    return face


def render_state(font, chunk, active, center_y, width=WIDTH, height=HEIGHT):
    """One caption state: words up to `active`, the active one highlighted."""
    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    line = chunk[: active + 1]
    boxes = [draw.textbbox((0, 0), w["word"], font=font, stroke_width=STROKE) for w in line]
    widths = [box[2] - box[0] for box in boxes]
    top, bottom = min(b[1] for b in boxes), max(b[3] for b in boxes)
    x = (width - sum(widths) - GAP * (len(line) - 1)) / 2
    y = center_y - (bottom - top) / 2 - top
    for index, word in enumerate(line):
        if index == active:
            box = boxes[index]
            draw.rounded_rectangle(
                [x - 16, y + box[1] - 10, x + widths[index] + 16, y + box[3] + 10],
                radius=10, fill=HIGHLIGHT)
        draw.text((x, y), word["word"], font=font, fill=(255, 255, 255, 255),
                  stroke_width=STROKE, stroke_fill=(0, 0, 0, 255))
        x += widths[index] + GAP
    return canvas


def caption_intervals(words, segments, total_duration, max_words=4, end_at=None):
    """Return (start, end, state) covering the whole video.

    `state` is None for a blank gap, otherwise (chunk, active_index, center_y).
    """
    limit = min(end_at, total_duration) if end_at else total_duration
    intervals, cursor = [], 0.0
    for chunk in chunk_words(words, max_words):
        first = chunk[0]["start"]
        if first >= limit:
            break
        center = segment_center(first, segments)
        if first > cursor + 0.02:
            intervals.append((cursor, first, None))
        for index, word in enumerate(chunk):
            start = max(word["start"], cursor)
            end = chunk[index + 1]["start"] if index + 1 < len(chunk) \
                else word["end"] + TRAILING_HOLD
            end = min(end, limit)
            if end > start:
                intervals.append((start, end, (chunk, index, center)))
                cursor = end
    if cursor < total_duration:
        intervals.append((cursor, total_duration, None))
    return intervals


def frame_plan(intervals, fps):
    """Frames per interval from rounded cumulative targets.

    Intervals too short to own a frame are dropped first, then the counts come
    from caption_timing.clip_frames, so they always sum to the video length.
    """
    kept, last_target = [], 0
    for interval in intervals:
        target = round(interval[1] * fps)
        if target > last_target:
            kept.append(interval)
            last_target = target
    frames = clip_frames([interval[1] for interval in kept], fps)
    return list(zip(kept, frames))


def build_track(plan, font, work_dir, out_path, fps):
    """Render the states and concatenate them into one transparent track."""
    os.makedirs(work_dir, exist_ok=True)
    blank = os.path.join(work_dir, "blank.png")
    Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0)).save(blank)
    clips = []
    for index, ((_, _, state), frames) in enumerate(plan):
        png = blank
        if state is not None:
            png = os.path.join(work_dir, f"state{index:04d}.png")
            render_state(font, *state).save(png)
        clip = os.path.join(work_dir, f"clip{index:04d}.mov")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png,
                        "-frames:v", str(frames), "-r", str(fps), "-c:v", "qtrle",
                        "-pix_fmt", "argb", clip], check=True)
        clips.append(clip)
    listing = os.path.join(work_dir, "concat.txt")
    with open(listing, "w", encoding="utf-8") as handle:
        handle.writelines(f"file '{os.path.abspath(c)}'\n" for c in clips)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                    "-i", listing, "-c", "copy", out_path], check=True)


def composite(base_video, track, out_path):
    """The single overlay pass. Never chain one overlay per word."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", base_video, "-i", track,
                    "-filter_complex", "[0:v][1:v]overlay=0:0[v]", "-map", "[v]",
                    "-map", "0:a?", "-c:v", "libx264", "-crf", "18", "-pix_fmt",
                    "yuv420p", "-c:a", "copy", out_path], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--words", required=True, help="word timings JSON")
    parser.add_argument("--plan", required=True, help="segments plan JSON")
    parser.add_argument("--font", help="caption font (Urbanist variable or a bold face)")
    parser.add_argument("--work-dir", default="cap_frames")
    parser.add_argument("--track", help="output transparent caption track (.mov)")
    parser.add_argument("--base", help="base video to caption")
    parser.add_argument("--out", help="captioned output video")
    parser.add_argument("--max-words", type=int, default=4)
    parser.add_argument("--fix", action="append", default=[], metavar="HEARD=SHOWN",
                        help="extra spelling fix, repeatable")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the frame plan without rendering")
    args = parser.parse_args()

    with open(args.plan, encoding="utf-8") as handle:
        plan_spec = json.load(handle)
    fps = plan_spec.get("fps", 30)
    fixes = dict(DEFAULT_FIXES)
    for item in args.fix:
        heard, shown = item.split("=", 1)
        fixes[heard.lower()] = shown
    words = load_words(args.words, fixes)
    intervals = caption_intervals(words, plan_spec.get("segments", []),
                                  plan_spec["total_duration"], args.max_words,
                                  plan_spec.get("end_captions_at"))
    plan = frame_plan(intervals, fps)
    total = sum(frames for _, frames in plan)
    print(f"{len(plan)} clips, {total} frames, "
          f"target {round(plan_spec['total_duration'] * fps)}")
    if args.dry_run:
        return
    track = args.track or os.path.join(args.work_dir, "caption_track.mov")
    build_track(plan, load_font(args.font), args.work_dir, track, fps)
    print(f"saved {track}")
    if args.base and args.out:
        composite(args.base, track, args.out)
        print(f"saved {args.out}")


if __name__ == "__main__":
    main()
