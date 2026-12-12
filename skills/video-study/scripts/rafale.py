#!/usr/bin/env python3
"""Burst of frames around one moment, to see HOW something moves.

One frame per shot shows what is on screen; it cannot show an animation.
A burst lays N consecutive frames side by side so the entrance, the easing
(fast then slow? overshoot?), the direction and the stagger become visible.

Usage: rafale.py <video> --a 12.4 [--duree 1.2] [--n 8] [--out dossier]
Start ~0.2 s before the moment (a cut time from visuel.json, a caption change).
"""
import argparse, pathlib, subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--a", type=float, required=True, help="start time in seconds")
    ap.add_argument("--duree", type=float, default=1.2)
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    out_dir = pathlib.Path(a.out).expanduser() if a.out else pathlib.Path(a.video).parent.parent / "rafales"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"rafale-{a.a:07.2f}s.jpg"
    cols = min(a.n, 4)
    rows = -(-a.n // cols)
    step_ms = a.duree / a.n * 1000
    vf = (f"fps={a.n / a.duree:.4f},scale=380:-2,"
          f"drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6,"
          f"tile={cols}x{rows}:padding=6:color=white")
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{a.a:.3f}", "-t", f"{a.duree:.3f}", "-i", a.video,
           "-vf", vf, "-frames:v", "1", "-q:v", "3", str(out)]
    r = subprocess.run(cmd)
    if r.returncode != 0:  # drawtext needs a font build; fall back to no timestamps
        vf = f"fps={a.n / a.duree:.4f},scale=380:-2,tile={cols}x{rows}:padding=6:color=white"
        cmd[cmd.index("-vf") + 1] = vf
        subprocess.run(cmd, check=True)
    print(f"{out}  ({a.n} frames, one every {step_ms:.0f} ms, read left to right, top to bottom; "
          f"the clock on each frame counts from {a.a:.2f} s)")


if __name__ == "__main__":
    main()
