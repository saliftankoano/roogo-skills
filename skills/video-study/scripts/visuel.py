#!/usr/bin/env python3
"""Measure the picture: cuts, shot lengths, motion, colour, and contact sheets to look at.

Usage: visuel.py <video> --out <dossier> [--seuil 0.30] [--debut s] [--fin s]
Writes <dossier>/visuel.json, visuel.md, plans/*.jpg (one frame per shot) and
planches/*.jpg (contact sheets with shot number + time, made to be read as images).
"""
import argparse, json, pathlib, re, statistics, subprocess, sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def probe(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate:format=duration", "-of", "json", video],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    s = j["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return dict(width=s["width"], height=s["height"], fps=round(float(num) / float(den), 3),
                duration=float(j["format"]["duration"]))


def detect_cuts(video, seuil, debut, fin):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(debut)] + (["-to", str(fin)] if fin else []) + [
        "-i", video, "-an", "-vf", f"scale=320:-2,select='gt(scene,{seuil})',metadata=print:file=-",
        "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    times = [float(t) + debut for t in re.findall(r"pts_time:([\d.]+)", out)]
    scores = [float(s) for s in re.findall(r"scene_score=([\d.]+)", out)]
    cuts = []
    for t, s in zip(times, scores):
        if cuts and t - cuts[-1][0] < 0.25:  # a flash or a fast dissolve fires twice
            if s > cuts[-1][1]:
                cuts[-1] = (t, s)
            continue
        cuts.append((t, s))
    return cuts


def motion_curve(video, debut, fin, fps=5):
    """Mean frame-to-frame change at low resolution: 0 = frozen, high = busy."""
    w, h = 96, 54
    cmd = ["ffmpeg", "-v", "error", "-ss", str(debut)] + (["-to", str(fin)] if fin else []) + [
        "-i", video, "-an", "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw) // (w * h)
    if n < 2:
        return np.zeros(1), fps
    fr = np.frombuffer(raw[: n * w * h], dtype=np.uint8).reshape(n, h, w).astype(np.int16)
    return np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)), fps


def palette(img, k=5):
    q = img.convert("RGB").resize((96, 96)).quantize(k, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()[: k * 3]
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    return [{"hex": "#%02x%02x%02x" % tuple(pal[i * 3: i * 3 + 3]), "share": round(c / total, 2)}
            for c, i in counts]


def font(size):
    for p in ("/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()


def contact_sheets(shots, out_dir, per_sheet=20, cols=5):
    out_dir.mkdir(parents=True, exist_ok=True)
    f = font(18)
    sheets = []
    for si in range(0, len(shots), per_sheet):
        chunk = shots[si: si + per_sheet]
        thumbs = [Image.open(s["frame"]) for s in chunk]
        tw = 300
        th = max(int(t.height * tw / t.width) for t in thumbs)
        rows = -(-len(chunk) // cols)
        sheet = Image.new("RGB", (cols * (tw + 8) + 8, rows * (th + 34) + 8), "white")
        d = ImageDraw.Draw(sheet)
        for i, (s, t) in enumerate(zip(chunk, thumbs)):
            x = 8 + (i % cols) * (tw + 8)
            y = 8 + (i // cols) * (th + 34)
            t = t.resize((tw, int(t.height * tw / t.width)))
            sheet.paste(t, (x, y + 26))
            d.text((x, y + 2), f"#{s['n']}  {s['start']:.1f}s  ({s['dur']:.1f}s)", fill="black", font=f)
        p = out_dir / f"planche-{si // per_sheet + 1:02d}.jpg"
        sheet.save(p, quality=82)
        sheets.append(str(p))
    return sheets


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seuil", type=float, default=0.30, help="scene threshold; lower finds soft cuts")
    ap.add_argument("--debut", type=float, default=0.0)
    ap.add_argument("--fin", type=float, default=None)
    ap.add_argument("--max-plans", type=int, default=160, help="cap on frames extracted")
    a = ap.parse_args()

    out = pathlib.Path(a.out).expanduser()
    (out / "plans").mkdir(parents=True, exist_ok=True)
    info = probe(a.video)
    end = min(a.fin or info["duration"], info["duration"])
    span = end - a.debut

    cuts = detect_cuts(a.video, a.seuil, a.debut, a.fin)
    bounds = [a.debut] + [t for t, _ in cuts if a.debut + 0.2 < t < end - 0.1] + [end]
    motion, mfps = motion_curve(a.video, a.debut, a.fin)

    # A single take (or very long shots) still needs something to look at.
    sample_points = []
    for i in range(len(bounds) - 1):
        s, e = bounds[i], bounds[i + 1]
        sample_points.append((i + 1, s, e, [(s + e) / 2]))
    long_take_step = 4.0

    shots = []
    for n, s, e, _ in sample_points:
        i0, i1 = int((s - a.debut) * mfps), max(int((e - a.debut) * mfps) - 1, int((s - a.debut) * mfps) + 1)
        seg = motion[i0 + 1: i1] if i1 - i0 > 2 else motion[i0:i1]  # skip the cut frame itself
        m = float(seg.mean()) if len(seg) else 0.0
        shots.append(dict(n=n, start=round(s, 2), end=round(e, 2), dur=round(e - s, 2), motion=round(m, 2)))

    # Motion classes relative to this video, anchored by absolute floors.
    for s in shots:
        s["kind"] = "still" if s["motion"] < 0.6 else "gentle" if s["motion"] < 3 else "moving" if s["motion"] < 8 else "busy"

    keep = shots
    if len(shots) > a.max_plans:
        idx = np.linspace(0, len(shots) - 1, a.max_plans).astype(int)
        keep = [shots[i] for i in idx]
    extra = []
    for s in keep:
        times = [(s["start"] + s["end"]) / 2]
        if s["dur"] > 2 * long_take_step:  # long take: also sample along it
            times = list(np.arange(s["start"] + 0.5, s["end"], long_take_step))[:12]
        for j, t in enumerate(times):
            p = out / "plans" / (f"plan-{s['n']:03d}.jpg" if j == 0 else f"plan-{s['n']:03d}-{j}.jpg")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", a.video, "-frames:v", "1",
                            "-vf", "scale=480:-2", "-q:v", "4", str(p)])
            if not p.exists():
                continue
            if j == 0:
                s["frame"] = str(p)
                img = Image.open(p)
                s["palette"] = palette(img, 4)
                hsv = np.asarray(img.convert("HSV").resize((64, 64)), dtype=float)
                s["saturation"] = round(hsv[..., 1].mean() / 255, 2)
                s["brightness"] = round(hsv[..., 2].mean() / 255, 2)
            else:
                extra.append(dict(n=f"{s['n']}.{j}", start=round(float(t), 2), dur=0.0, frame=str(p)))
    framed = sorted([s for s in keep if "frame" in s] + extra, key=lambda s: s["start"])
    sheets = contact_sheets(framed, out / "planches") if framed else []

    durs = [s["dur"] for s in shots]
    q = (lambda p: round(float(np.percentile(durs, p)), 2))
    # Pace curve: cuts per minute in each tenth of the video shows where it speeds up.
    tenths = []
    for i in range(10):
        s0, s1 = a.debut + span * i / 10, a.debut + span * (i + 1) / 10
        c = sum(1 for t in bounds[1:-1] if s0 <= t < s1)
        tenths.append(round(c / (span / 10) * 60, 1))
    all_px = [Image.open(s["frame"]).convert("RGB").resize((48, 48)) for s in keep if "frame" in s]
    if all_px:
        strip = Image.new("RGB", (48 * len(all_px), 48))
        for i, im in enumerate(all_px):
            strip.paste(im, (48 * i, 0))
        overall = palette(strip, 6)
    else:
        overall = []
    kinds = {k: sum(s["dur"] for s in shots if s["kind"] == k) for k in ("still", "gentle", "moving", "busy")}

    summary = dict(
        **info, analysed=[a.debut, round(end, 2)], orientation="vertical" if info["height"] > info["width"] else
        "square" if info["height"] == info["width"] else "horizontal",
        shots=len(shots), cuts_per_minute=round((len(shots) - 1) / span * 60, 1),
        shot_length=dict(median=q(50), mean=round(statistics.mean(durs), 2), p10=q(10), p90=q(90),
                         shortest=min(durs), longest=max(durs)),
        first_cut_at=round(bounds[1] - a.debut, 2) if len(bounds) > 2 else None,
        cuts_in_first_5s=sum(1 for t in bounds[1:-1] if t - a.debut <= 5),
        cuts_per_minute_by_tenth=tenths,
        motion_share={k: round(v / span, 2) for k, v in kinds.items()},
        motion_mean=round(float(motion.mean()), 2),
        saturation_mean=round(float(np.mean([s["saturation"] for s in keep if "saturation" in s] or [0])), 2),
        brightness_mean=round(float(np.mean([s["brightness"] for s in keep if "brightness" in s] or [0])), 2),
        palette=overall, threshold=a.seuil)
    (out / "visuel.json").write_text(json.dumps(dict(summary=summary, shots=shots, cuts=[round(t, 3) for t in bounds[1:-1]],
                                                     sheets=sheets), ensure_ascii=False, indent=1))

    L = summary["shot_length"]
    md = [f"# Picture measurements\n",
          f"- {info['width']}x{info['height']} ({summary['orientation']}), {info['fps']} fps, {info['duration']:.1f} s",
          f"- **{len(shots)} shots, {summary['cuts_per_minute']} cuts/min**; shot length median {L['median']} s "
          f"(10% under {L['p10']} s, 10% over {L['p90']} s, longest {L['longest']} s)",
          f"- First cut at {summary['first_cut_at']} s; {summary['cuts_in_first_5s']} cuts in the first 5 s",
          f"- Cuts/min through the video, by tenth: {tenths}",
          f"- Screen time by motion: {summary['motion_share']} (still = frozen frame or card, gentle = slow drift or small text move, busy = fast action or heavy animation)",
          f"- Colour: saturation {summary['saturation_mean']}, brightness {summary['brightness_mean']} (0 to 1); palette "
          + ", ".join(f"{c['hex']} {int(c['share'] * 100)}%" for c in overall),
          f"- Contact sheets to look at: " + ", ".join(sheets), "",
          "Dissolves and cuts between similar frames can be missed; whip-pans and flashes can be counted as cuts. "
          "Check the count against the contact sheets, and rerun with `--seuil 0.2` (soft) or `0.4` (strict) if it looks wrong.", "",
          "| # | start | length | motion | sat. |", "|---|---|---|---|---|"]
    md += [f"| {s['n']} | {s['start']} | {s['dur']} | {s['kind']} ({s['motion']}) | {s.get('saturation', '')} |" for s in shots[:200]]
    (out / "visuel.md").write_text("\n".join(md) + "\n")
    print("\n".join(md[:9]))


if __name__ == "__main__":
    main()
