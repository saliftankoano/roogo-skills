#!/usr/bin/env python3
"""Fetch a video to study (YouTube, TikTok, Instagram, Facebook... or a local file).

Usage: recuperer.py <url-or-path> --out <dossier>
Writes <dossier>/source/source.mp4, source/meta.json and any subtitles found.
The download is capped at 720p: enough to read text and motion, light to analyse.
"""
import argparse, json, pathlib, shutil, subprocess, sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--out", required=True)
    ap.add_argument("--hauteur", type=int, default=720, help="max height to download")
    a = ap.parse_args()

    src_dir = pathlib.Path(a.out).expanduser() / "source"
    src_dir.mkdir(parents=True, exist_ok=True)
    target = src_dir / "source.mp4"
    meta = {"source": a.source}

    local = pathlib.Path(a.source).expanduser()
    if local.exists():
        shutil.copy2(local, target)
        meta.update(title=local.stem, local=True)
    else:
        if not shutil.which("yt-dlp"):
            sys.exit("yt-dlp is missing: brew install yt-dlp")
        h = a.hauteur
        cmd = ["yt-dlp", "--no-playlist", "--no-progress",
               "-f", f"bv*[height<={h}]+ba/b[height<={h}]/b",
               "--merge-output-format", "mp4",
               "--write-info-json", "-o", str(src_dir / "source.%(ext)s"), a.source]
        r = subprocess.run(cmd)
        if not target.exists():
            sys.exit("Download failed (exit %d). Read the error above: a 429 or sign-in wall means wait or "
                     "ask the user for the file; an extractor error means `brew upgrade yt-dlp`." % r.returncode)
        # Subtitles are a bonus (the sound is transcribed locally) and YouTube rate-limits them
        # with 429, which used to abort the whole download. Fetch the original language only,
        # in a separate best-effort call.
        subprocess.run(["yt-dlp", "--no-playlist", "--skip-download", "--no-progress", "--ignore-errors",
                        "--write-subs", "--write-auto-subs", "--sub-langs", "en-orig,fr-orig,.*-orig",
                        "--convert-subs", "srt", "-o", str(src_dir / "source.%(ext)s"), a.source],
                       stderr=subprocess.DEVNULL)
        info_path = src_dir / "source.info.json"
        if info_path.exists():
            info = json.loads(info_path.read_text())
            for k in ("title", "uploader", "channel", "duration", "upload_date", "view_count",
                      "like_count", "comment_count", "webpage_url", "language", "categories", "tags"):
                if info.get(k) is not None:
                    meta[k] = info[k]
            meta["description"] = (info.get("description") or "")[:1500]
            meta["chapters"] = [{"start": c.get("start_time"), "title": c.get("title")}
                                for c in (info.get("chapters") or [])]
            info_path.unlink()  # the full dump is large and not needed again
    meta["subtitles"] = sorted(p.name for p in src_dir.glob("*.srt"))
    (src_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
    print(json.dumps(meta, ensure_ascii=False, indent=2))
    print(f"\nVideo: {target}")


if __name__ == "__main__":
    main()
