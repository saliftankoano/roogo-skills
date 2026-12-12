#!/usr/bin/env python3
"""One command: fetch, measure the picture, measure the sound.

Usage: etudier.py <url-or-path> --out <dossier> [--langue fr] [--debut s] [--fin s]
"""
import argparse, pathlib, shutil, subprocess, sys

HERE = pathlib.Path(__file__).parent


def build_names(source, out):
    """Proper names found in the video's own captions, comma-separated.
    Whisper misspells names (Deslauriers came out as Delaurieres) but its timing is what the
    pause measurement needs; the captions spell names right with loose timing. So audio.py
    keeps Whisper's words and timing and only corrects near-miss names against this list.
    Do NOT pass these to Whisper as a prompt: tested, it dropped the sentence punctuation,
    merged phrases and cut the measured pauses from 21 to 16 a minute. Looks beside the
    video and in <out>/source."""
    import collections, json, re
    folders = [pathlib.Path(source).expanduser().parent, out / "source"]
    text = ""
    for d in folders:
        for srt in d.glob("*.srt"):
            text += re.sub(r"<[^>]+>|\d+:\d+:\d+[,.]\d+ --> .*|^\d+$", " ", srt.read_text(), flags=re.M) + " "
    toks = re.findall(r"[A-Za-z][A-Za-z'-]+", text)
    lower = {t for t in toks if t[0].islower()}
    # A name is capitalised and never appears in lowercase ("Deslauriers", "Loewenstein"; not "Most").
    names = collections.Counter(t for t in toks if t[0].isupper() and len(t) > 3 and t.lower() not in lower)
    return ",".join(w for w, _ in names.most_common(60)) or None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--out", required=True)
    ap.add_argument("--langue", default=None)
    ap.add_argument("--debut", default=None)
    ap.add_argument("--fin", default=None)
    a = ap.parse_args()
    out = pathlib.Path(a.out).expanduser()
    video = out / "source" / "source.mp4"
    py = sys.executable
    if not video.exists():
        subprocess.run([py, str(HERE / "recuperer.py"), a.source, "--out", str(out)], check=True)
    if a.debut or a.fin:
        # Cut one clip so picture AND sound cover the same window; every time in the
        # reports is then counted from the start of the window.
        clip = out / "source" / "fenetre.mp4"
        cut = ["ffmpeg", "-v", "error", "-y"] + (["-ss", a.debut] if a.debut else []) + ["-i", str(video)] \
              + (["-t", str(float(a.fin) - float(a.debut or 0))] if a.fin else []) \
              + ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", str(clip)]
        subprocess.run(cut, check=True)
        video = clip
        print(f"Window {a.debut or 0}s to {a.fin or 'end'}s cut to {clip}; times below start at 0 = window start.")
    subprocess.run([py, str(HERE / "visuel.py"), str(video), "--out", str(out)], check=True)
    noms = build_names(a.source, out)
    runner = ["uv", "run", "--quiet"] if shutil.which("uv") else [py]
    subprocess.run(runner + [str(HERE / "audio.py"), str(video), "--out", str(out), "--visuel", str(out / "visuel.json")]
                   + (["--langue", a.langue] if a.langue else [])
                   + (["--noms", noms] if noms else []), check=True)
    print(f"\nDone. Read {out}/visuel.md, {out}/audio.md, then look at the sheets in {out}/planches/.")


if __name__ == "__main__":
    main()
