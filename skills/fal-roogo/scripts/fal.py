#!/usr/bin/env python3
"""Roogo content generation through fal.ai (replaces the wonda CLI, 2026-09-26).

The API key is read from the FAL_KEY environment variable, or else from the
macOS keychain item `roogo-content-key`. It is never printed or written to disk.

Every paid command prints its estimated cost first. Pass --yes to run it;
without --yes the command stops after the estimate, so an agent has to show
the estimate to Salif before spending (see Creative production standards).

Commands
  speech      ElevenLabs multilingual v2 TTS (default voice: Alimata)
  dialogue    ElevenLabs v3 text-to-dialogue (named character voices)
  transcribe  ElevenLabs Scribe v2 speech-to-text with word timestamps
  image       OpenAI gpt-image-2 (optionally with reference images, e.g. the logo)
  video       Seedance 2.0 text/image-to-video. MILESTONE/CELEBRATION CLIPS ONLY:
              banned for property videos and any recurring AI presenter or
              sustained dialogue (see the 2026-09-26 Seedance exception decision)
  kling       Kling 2.5 Turbo Pro image-to-video, for silent shots (no visible dialogue)
  lipsync     VEED Fabric 1.0: still + our own voice line -> short talking shot

Examples
  fal.py speech --text-file hook.txt --out vo_hook.mp3 --yes
  fal.py transcribe --audio vo_mix.mp3 --out words.json --yes
  fal.py image --prompt-file salon.txt --ratio 9:16 --out salon.png --yes
  fal.py image --prompt "..." --ref roogo/assets/logo.png --ratio 4:5 --out ad.png --yes
"""
import argparse
import base64
import json
import mimetypes
import os
import time
import subprocess
import sys
import urllib.request

ALIMATA = "4SFJvuIUvxaPLgk8FoK3"

# Published fal prices, checked 2026-09-26. Update when fal changes them.
TTS_PER_1K_CHARS = 0.10
STT_PER_MIN = 0.008
# gpt-image-2 cost per image for the portrait sizes we use (1024x1536).
IMAGE_PRICE = {"low": 0.005, "medium": 0.042, "high": 0.165}
# Seedance 2.0 per second of generated video.
VIDEO_PER_SEC = {"720p": 0.3034, "1080p": 0.682}
# Kling 2.5 Turbo Pro image-to-video and VEED Fabric 1.0 lip sync, checked 2026-09-28.
KLING_FIRST_5S = 0.35
KLING_PER_EXTRA_SEC = 0.07
FABRIC_PER_SEC = {"480p": 0.08, "720p": 0.15}

RATIOS = {
    "9:16": {"width": 1024, "height": 1536},  # carousel videos
    "4:5": {"width": 1024, "height": 1280},   # static posters
    "1:1": {"width": 1024, "height": 1024},
    "16:9": {"width": 1536, "height": 1024},
}


def api_key():
    key = os.environ.get("FAL_KEY")
    if key:
        return key
    try:
        return subprocess.run(
            ["security", "find-generic-password", "-s", "roogo-content-key", "-w"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
    except subprocess.CalledProcessError:
        sys.exit("No fal key: set FAL_KEY or add keychain item 'roogo-content-key'.")


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        return f"data:{mime};base64,{base64.b64encode(f.read()).decode()}"


def call(endpoint, payload):
    req = urllib.request.Request(
        f"https://fal.run/{endpoint}",
        data=json.dumps(payload).encode(),
        headers={"Authorization": f"Key {api_key()}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"fal error {e.code} on {endpoint}: {e.read().decode()[:500]}")


def call_queued(endpoint, payload, poll=5):
    """Long jobs (video) go through the fal queue instead of one blocking request."""
    headers = {"Authorization": f"Key {api_key()}", "Content-Type": "application/json"}
    req = urllib.request.Request(f"https://queue.fal.run/{endpoint}",
                                 data=json.dumps(payload).encode(), headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        job = json.load(r)
    while True:
        with urllib.request.urlopen(urllib.request.Request(job["status_url"], headers=headers), timeout=60) as r:
            status = json.load(r)["status"]
        if status == "COMPLETED":
            break
        if status not in ("IN_QUEUE", "IN_PROGRESS"):
            sys.exit(f"fal job ended with status {status}")
        print(f"  {status.lower()}...")
        time.sleep(poll)
    with urllib.request.urlopen(urllib.request.Request(job["response_url"], headers=headers), timeout=60) as r:
        return json.load(r)


def upload(path):
    """Put a local file on fal storage and return its public URL."""
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    req = urllib.request.Request(
        "https://rest.alpha.fal.ai/storage/upload/initiate?storage_type=fal-cdn-v3",
        data=json.dumps({"content_type": mime, "file_name": os.path.basename(path)}).encode(),
        headers={"Authorization": f"Key {api_key()}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        target = json.load(r)
    with open(path, "rb") as f:
        put = urllib.request.Request(target["upload_url"], data=f.read(), method="PUT",
                                     headers={"Content-Type": mime})
    urllib.request.urlopen(put, timeout=300).close()
    return target["file_url"]


def download(url, out):
    urllib.request.urlretrieve(url, out)
    print(f"saved {out}")


def gate(estimate, args):
    print(f"estimated cost: ${estimate:.4f}")
    if not args.yes:
        sys.exit("not run: re-run with --yes once the estimate is approved")


def read_text(args, name):
    text = getattr(args, name)
    path = getattr(args, name + "_file")
    if path:
        text = open(path, encoding="utf-8").read().strip()
    if not text:
        sys.exit(f"--{name} or --{name}-file is required")
    return text


def cmd_speech(args):
    text = read_text(args, "text")
    gate(len(text) / 1000 * TTS_PER_1K_CHARS, args)
    payload = {"text": text, "voice": args.voice, "language_code": args.lang,
               "stability": args.stability, "similarity_boost": args.similarity,
               "speed": args.speed}
    download(call("fal-ai/elevenlabs/tts/multilingual-v2", payload)["audio"]["url"], args.out)


def cmd_dialogue(args):
    lines = json.load(open(args.script, encoding="utf-8"))  # [{"voice": id, "text": "..."}]
    gate(sum(len(l["text"]) for l in lines) / 1000 * TTS_PER_1K_CHARS, args)
    payload = {"inputs": lines, "language_code": args.lang, "stability": args.stability}
    download(call("fal-ai/elevenlabs/text-to-dialogue/eleven-v3", payload)["audio"]["url"], args.out)


def cmd_transcribe(args):
    dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", args.audio],
        check=True, capture_output=True, text=True).stdout)
    gate(dur / 60 * STT_PER_MIN, args)
    res = call("fal-ai/elevenlabs/speech-to-text/scribe-v2",
               {"audio_url": data_uri(args.audio), "language_code": args.lang})
    # Same shape build_captions.py expects: [{"word", "start", "end"}]
    words = [{"word": w["text"], "start": w["start"], "end": w["end"]}
             for w in res.get("words", []) if w.get("type") == "word"]
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=1)
    print(f"saved {args.out} ({len(words)} words)\ntext: {res.get('text', '')}")


def cmd_image(args):
    prompt = read_text(args, "prompt")
    gate(IMAGE_PRICE[args.quality] * args.n, args)
    payload = {"prompt": prompt, "image_size": RATIOS[args.ratio], "quality": args.quality,
               "num_images": args.n, "output_format": "png"}
    endpoint = "openai/gpt-image-2"
    if args.ref:
        endpoint += "/edit"
        payload["image_urls"] = [data_uri(p) for p in args.ref]
    images = call(endpoint, payload)["images"]
    base, ext = os.path.splitext(args.out)
    for i, img in enumerate(images):
        download(img["url"], args.out if len(images) == 1 else f"{base}_{i + 1}{ext}")


def cmd_video(args):
    prompt = read_text(args, "prompt")
    gate(VIDEO_PER_SEC[args.resolution] * args.duration, args)
    payload = {"prompt": prompt, "aspect_ratio": args.ratio, "resolution": args.resolution,
               "duration": str(args.duration), "generate_audio": args.audio}
    endpoint = "bytedance/seedance-2.0/text-to-video"
    if args.image:
        endpoint = "bytedance/seedance-2.0/image-to-video"
        payload["image_url"] = data_uri(args.image)
    download(call_queued(endpoint, payload)["video"]["url"], args.out)


def cmd_kling(args):
    """Silent image-to-video shot (no dialogue); approved 2026-09-28 for the app story ads."""
    prompt = read_text(args, "prompt")
    gate(KLING_FIRST_5S + KLING_PER_EXTRA_SEC * (args.duration - 5), args)
    payload = {"prompt": prompt, "image_url": data_uri(args.image), "duration": str(args.duration),
               "negative_prompt": "blur, distort, low quality, talking, open mouth speaking, text, watermark",
               "cfg_scale": 0.5}
    download(call_queued("fal-ai/kling-video/v2.5-turbo/pro/image-to-video", payload)["video"]["url"], args.out)


def cmd_lipsync(args):
    """Short talking shot: a still plus our own voice line (VEED Fabric 1.0). Keep lines short."""
    dur = float(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", args.audio],
        check=True, capture_output=True, text=True).stdout)
    gate(dur * FABRIC_PER_SEC[args.resolution], args)
    # Fabric rejects data URIs (2083-character URL limit), so upload to fal storage first.
    payload = {"image_url": upload(args.image), "audio_url": upload(args.audio),
               "resolution": args.resolution}
    download(call_queued("veed/fabric-1.0", payload)["video"]["url"], args.out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("speech")
    s.add_argument("--text"); s.add_argument("--text-file", dest="text_file")
    s.add_argument("--voice", default=ALIMATA)
    s.add_argument("--lang", default="fr")
    s.add_argument("--stability", type=float, default=0.5)
    s.add_argument("--similarity", type=float, default=0.75)
    s.add_argument("--speed", type=float, default=1.0)
    s.set_defaults(func=cmd_speech)

    d = sub.add_parser("dialogue")
    d.add_argument("--script", required=True, help='JSON list of {"voice": id, "text": ...}')
    d.add_argument("--lang", default="fr")
    d.add_argument("--stability", type=float, default=0.5)
    d.set_defaults(func=cmd_dialogue)

    t = sub.add_parser("transcribe")
    t.add_argument("--audio", required=True)
    t.add_argument("--lang", default="fra")
    t.set_defaults(func=cmd_transcribe)

    i = sub.add_parser("image")
    i.add_argument("--prompt"); i.add_argument("--prompt-file", dest="prompt_file")
    i.add_argument("--ratio", choices=RATIOS, default="9:16")
    i.add_argument("--quality", choices=IMAGE_PRICE, default="medium")
    i.add_argument("--ref", action="append", help="reference image path (repeatable)")
    i.add_argument("--n", type=int, default=1)
    i.set_defaults(func=cmd_image)

    v = sub.add_parser("video")
    v.add_argument("--prompt"); v.add_argument("--prompt-file", dest="prompt_file")
    v.add_argument("--image", help="start frame (image-to-video); omit for text-to-video")
    v.add_argument("--ratio", default="9:16")
    v.add_argument("--resolution", choices=VIDEO_PER_SEC, default="720p")
    v.add_argument("--duration", type=int, default=5, choices=range(4, 16))
    v.add_argument("--audio", action="store_true", help="let the model generate sound (off by default)")
    v.set_defaults(func=cmd_video)

    k = sub.add_parser("kling")
    k.add_argument("--prompt"); k.add_argument("--prompt-file", dest="prompt_file")
    k.add_argument("--image", required=True, help="start frame")
    k.add_argument("--duration", type=int, default=5, choices=(5, 10))
    k.set_defaults(func=cmd_kling)

    ls = sub.add_parser("lipsync")
    ls.add_argument("--image", required=True, help="face still, mouth visible")
    ls.add_argument("--audio", required=True, help="the approved voice line")
    ls.add_argument("--resolution", choices=FABRIC_PER_SEC, default="720p")
    ls.set_defaults(func=cmd_lipsync)

    for sp in (s, d, t, i, v, k, ls):
        sp.add_argument("--out", required=True)
        sp.add_argument("--yes", action="store_true", help="run after printing the estimate")

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
