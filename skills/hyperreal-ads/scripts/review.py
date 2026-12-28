#!/usr/bin/env python3
"""Inspect a constant-rate master locally and sample the cut for human review."""

import argparse
import json
import subprocess
from fractions import Fraction
from pathlib import Path


def inspect(path, cut=None, events=()):
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)
    ])
    streams = json.loads(raw)["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    if not video or not audio:
        raise ValueError("Expected both picture and sound")
    fps = Fraction(video["avg_frame_rate"])
    if fps <= 0 or fps != Fraction(video["r_frame_rate"]):
        raise ValueError("Use a constant frame rate export")
    frames = int(video["nb_frames"])
    if frames < 2 or (cut is not None and not 0 < cut < frames):
        raise ValueError("Check frame count and zero-based ending frame")
    if any(e < 0 or e >= frames for e in events):
        raise ValueError("Event frame outside the video")
    duration = frames / float(fps)
    audio_start = float(audio.get("start_time", 0)) - float(video.get("start_time", 0))
    if max(abs(audio_start), abs(audio_start + float(audio["duration"]) - duration)) > max(.08, 2 / float(fps)):
        raise ValueError("Check audio start or length against the picture")
    samples = {0, frames - 1}
    samples.update(round(i * float(fps)) for i in range(1, int(duration) + 1))
    if cut is not None:
        samples.update((cut - 1, cut, (cut + frames - 1) // 2))
    for event in events:
        samples.update(range(event - 2, event + 3))
    return {
        "width": video["width"], "height": video["height"], "fps": str(fps),
        "frames": frames, "seconds": round(duration, 4),
        "video": video["codec_name"], "audio": audio["codec_name"],
        "sample_rate": audio["sample_rate"],
        "sheet_frames": sorted(i for i in samples if 0 <= i < frames),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("master", type=Path)
    parser.add_argument("sheet", type=Path, help="New JPG file")
    parser.add_argument("--cut", type=int, help="First frame of ending, zero based")
    parser.add_argument("--event", type=int, action="append", default=[],
                        help="Include this zero-based frame and two frames either side")
    args = parser.parse_args()
    if args.sheet.suffix.lower() not in {".jpg", ".jpeg"} or args.sheet.exists():
        parser.error("Choose a new .jpg path")
    try:
        report = inspect(args.master, args.cut, args.event)
        frames = report["sheet_frames"]
        expr = "+".join(f"eq(n,{i})" for i in frames)
        filters = f"select='{expr}',scale=240:-2,tile=5x{(len(frames)+4)//5}"
        subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-n", "-i", str(args.master),
                        "-map", "0:V:0", "-vf", filters, "-frames:v", "1",
                        "-q:v", "2", "-update", "1", str(args.sheet)], check=True)
        if not args.sheet.is_file() or not args.sheet.stat().st_size:
            raise ValueError("No review sheet generated")
    except (ValueError, KeyError, ZeroDivisionError, OSError, subprocess.CalledProcessError) as error:
        parser.error(f"Cannot check master or missing stream metadata ({error})")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
