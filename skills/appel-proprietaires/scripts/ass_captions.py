#!/usr/bin/env python3
"""Build the burned-in ASS caption track for an owner call-out video.

Input is a word-timestamp transcript of the FINAL processed narration, either
the whisper JSON shape (`{"segments": [{"start", "end", "text", "words": [...]}]}`)
or a flat list of `{"word", "start", "end"}` (the `fal.py transcribe` shape).

What it does that a naive caption pass gets wrong:

* Spelling: transcribers render the respelled brand name and place names
  inconsistently ("Rogo", "Rougo", "Rohgo", "Bourkina", "Waga"). Built-in fixes
  restore the on-screen spelling; add more with --fix WRONG=RIGHT.
* Segment anchoring (--script-segments): when place names or numbers are badly
  misheard, ignore the per-word text. Keep the transcriber's SEGMENT windows,
  which stay reliable, put the known-correct script text in their place (one
  line per segment, same count and order, asserted) and spread the words
  evenly across each window.
* Reusable outro (--append-segments): a fixed closing clip spliced after the
  freshly generated narration already has known segment timings. Pass them
  with --append-offset (the duration of the audio before the outro) instead
  of re-transcribing the clip.
* Width: chunks break at punctuation and are width-checked in the real font
  against the usable canvas width, not capped at a blind word count; long
  place names overflow a four-word cap.
* Position: captions sit toward the vertical centre (bottom-centre alignment
  with a large bottom margin), never on the bottom edge where platform
  interface covers them.
* Cards: --hide START END removes captions over brand cards (budget, call to
  action, end card), which carry their own text. Hide the last card from its
  start to the end of the video so captions end before it.

Usage:
    python3 ass_captions.py --words vo_words.json --font urbanist.ttf \
        --out captions.ass --delay 0.7 --hide 24.1 28.3 --hide 31.9 99
    python3 ass_captions.py --words hook_words.json --font urbanist.ttf \
        --script-segments hook_script.txt \
        --append-segments outro_segments.json --append-offset 19.84 \
        --out captions.ass

`outro_segments.json` is a list of `[start, end, "text"]` rows.
"""

import argparse
import json
import re

BREAKING = ".?!,:;"
SENTENCE_END = ".?!"

# Transcript spelling -> on-screen spelling. Keys are compared without
# surrounding punctuation and case-insensitively; trailing punctuation is kept.
DEFAULT_FIXES = {
    "rogo": "Roogo",
    "rohgo": "Roogo",
    "rougo": "Roogo",
    "ruogo": "Roogo",
    "roggo": "Roogo",
    "rôogo": "Roogo",
    "bourkina": "Burkina",
    "waga": "Ouaga",
}


def parse_fixes(pairs):
    fixes = dict(DEFAULT_FIXES)
    for pair in pairs or []:
        if "=" not in pair:
            raise ValueError(f"--fix expects WRONG=RIGHT, got {pair!r}")
        wrong, right = pair.split("=", 1)
        fixes[wrong.strip().lower()] = right.strip()
    return fixes


def fix_word(text, fixes):
    match = re.match(r"^(\W*)(.*?)(\W*)$", text, re.S)
    lead, core, trail = match.groups()
    replacement = fixes.get(core.lower())
    if replacement is None:
        return text
    return f"{lead}{replacement}{trail}"


def load_transcript(data):
    """Return (segments, words). segments: [(start, end)], words: [(s, e, text)]."""
    if isinstance(data, dict) and "segments" in data:
        segments, words = [], []
        for segment in data["segments"]:
            segments.append((float(segment["start"]), float(segment["end"])))
            for word in segment.get("words", []):
                words.append((float(word["start"]), float(word["end"]),
                              word["word"].strip()))
        return segments, words
    if isinstance(data, list):
        words = [(float(w["start"]), float(w["end"]), w["word"].strip()) for w in data]
        return [], words
    raise ValueError("unrecognised transcript shape")


def distribute(window_start, window_end, text):
    """Spread the words of `text` evenly over [window_start, window_end]."""
    tokens = text.split()
    if not tokens:
        return []
    step = (window_end - window_start) / len(tokens)
    return [(window_start + i * step, window_start + (i + 1) * step, token)
            for i, token in enumerate(tokens)]


def anchor_on_segments(segments, script_lines):
    if len(segments) != len(script_lines):
        raise ValueError(
            f"transcript has {len(segments)} segments but the script has "
            f"{len(script_lines)} lines; split the script to match, in order")
    words = []
    for (start, end), line in zip(segments, script_lines):
        words.extend(distribute(start, end, line))
    return words


def merge_fragments(words):
    """Glue transcriber fragments such as '-la' or '-nous' onto the previous word."""
    merged = []
    for start, end, text in words:
        if text.startswith("-") and merged:
            prev_start, _, prev_text = merged.pop()
            merged.append((prev_start, end, prev_text + text))
        else:
            merged.append((start, end, text))
    return merged


def chunk(words, measure, max_width, max_words=6):
    """Group words into caption chunks that fit `max_width` as measured."""
    chunks, current = [], []
    for word in words:
        candidate = current + [word]
        too_wide = measure(" ".join(w[2] for w in candidate)) > max_width
        if current and (too_wide or len(candidate) > max_words):
            chunks.append(current)
            current = [word]
        else:
            current = candidate
        if current and current[-1][2][-1:] in BREAKING:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)

    # Fold an orphan single word into the previous chunk when it still fits.
    folded = []
    for item in chunks:
        if (folded and len(item) == 1
                and folded[-1][-1][2][-1:] not in SENTENCE_END
                and measure(" ".join(w[2] for w in folded[-1] + item)) <= max_width):
            folded[-1] = folded[-1] + item
        else:
            folded.append(item)
    return folded


def timed_lines(chunks, gap=0.05, tail=1.2):
    lines = []
    for index, item in enumerate(chunks):
        start = item[0][0]
        end = item[-1][1] + tail
        if index + 1 < len(chunks):
            # Hold until the next chunk, but never linger over a long silence.
            end = max(start + 0.2, min(end, chunks[index + 1][0][0] - gap))
        text = " ".join(w[2] for w in item).replace(" ,", ",")
        lines.append((start, end, text))
    return lines


def apply_hide(lines, hidden):
    """Trim or drop caption lines that overlap any hidden [start, end] window."""
    result = []
    for start, end, text in lines:
        pieces = [(start, end)]
        for h_start, h_end in hidden:
            next_pieces = []
            for p_start, p_end in pieces:
                if p_end <= h_start or p_start >= h_end:
                    next_pieces.append((p_start, p_end))
                    continue
                if p_start < h_start:
                    next_pieces.append((p_start, h_start))
                if p_end > h_end:
                    next_pieces.append((h_end, p_end))
            pieces = next_pieces
        # Keep the earliest surviving piece long enough to read; drop slivers.
        pieces = [p for p in pieces if p[1] - p[0] >= 0.3]
        if pieces:
            result.append((pieces[0][0], pieces[0][1], text))
    return result


def ass_time(seconds):
    seconds = max(0.0, seconds)
    hours = int(seconds // 3600)
    minutes = int(seconds % 3600 // 60)
    return f"{hours}:{minutes:02d}:{seconds % 60:05.2f}"


def ass_document(lines, width=1080, height=1920, font_name="Urbanist",
                 font_size=78, margin_v=760, margin_lr=60):
    # Colours are &HAABBGGRR: white fill, navy (#1F3A52) outline.
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font_name},{font_size},&H00FFFFFF,&H00FFFFFF,&H00523A1F,&H80000000,-1,0,0,0,100,100,0,0,1,5,2,2,{margin_lr},{margin_lr},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = [f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,0,,{t}"
              for s, e, t in lines]
    return header + "\n".join(events) + "\n"


def font_measure(font_path, font_size):
    from PIL import ImageFont

    font = ImageFont.truetype(font_path, font_size)
    try:
        font.set_variation_by_name("Bold")
    except (OSError, ValueError):
        pass
    return lambda text: font.getlength(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--words", required=True, help="transcript JSON")
    parser.add_argument("--font", required=True,
                        help="the brand font file, used for the width check")
    parser.add_argument("--out", required=True)
    parser.add_argument("--script-segments",
                        help="known-correct text, one line per transcript segment")
    parser.add_argument("--append-segments",
                        help="JSON [[start, end, text], ...] of a reusable clip")
    parser.add_argument("--append-offset", type=float, default=0.0,
                        help="seconds of audio before the appended clip")
    parser.add_argument("--delay", type=float, default=0.0,
                        help="narration lead-in delay in the final mix")
    parser.add_argument("--fix", action="append", help="WRONG=RIGHT, repeatable")
    parser.add_argument("--hide", nargs=2, type=float, action="append",
                        metavar=("START", "END"),
                        help="window with no captions (cards), repeatable")
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1920)
    parser.add_argument("--font-size", type=int, default=78)
    parser.add_argument("--margin-lr", type=int, default=60)
    parser.add_argument("--margin-v", type=int, default=760,
                        help="bottom margin; 760 on 1920 keeps captions just "
                             "below the vertical centre")
    args = parser.parse_args()

    fixes = parse_fixes(args.fix)
    with open(args.words, encoding="utf-8") as handle:
        segments, words = load_transcript(json.load(handle))
    if args.script_segments:
        if not segments:
            raise SystemExit("--script-segments needs a transcript with segments")
        with open(args.script_segments, encoding="utf-8") as handle:
            script_lines = [line.strip() for line in handle if line.strip()]
        words = anchor_on_segments(segments, script_lines)
    if args.append_segments:
        with open(args.append_segments, encoding="utf-8") as handle:
            for start, end, text in json.load(handle):
                words.extend(distribute(start + args.append_offset,
                                        end + args.append_offset, text))

    words = [(s + args.delay, e + args.delay, fix_word(t, fixes))
             for s, e, t in merge_fragments(words) if t]
    measure = font_measure(args.font, args.font_size)
    usable = args.width - 2 * args.margin_lr
    lines = timed_lines(chunk(words, measure, usable))
    lines = apply_hide(lines, sorted(args.hide or []))

    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(ass_document(lines, args.width, args.height,
                                  font_size=args.font_size,
                                  margin_v=args.margin_v,
                                  margin_lr=args.margin_lr))
    widest = max((measure(t) for _, _, t in lines), default=0)
    print(f"{len(lines)} caption lines, widest {widest:.0f}px of {usable}px")


if __name__ == "__main__":
    main()
