#!/usr/bin/env bash
# Cheap path: slow Ken Burns zoom on a 9:16 composited milestone still.
# Near-free (ffmpeg only), any duration. Output is silent; music and the
# watermark are added afterwards.
#
# Usage: bash zoom_cheap.sh composite_9x16.png [duration_seconds] [out_silent.mp4]

set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "usage: zoom_cheap.sh <composite_9x16.png> [duration_seconds] [out.mp4]" >&2
  exit 1
fi

SRC="$1"
DURATION="${2:-15}"
OUT="${3:-video_silent.mp4}"
FPS=30
FRAMES=$(python3 -c "import sys; print(int(round(float(sys.argv[1]) * $FPS)))" "$DURATION")

# Upscale about 6x before zoompan: zoompan jitters on a 1080 px source.
ffmpeg -y -loop 1 -i "$SRC" -t "$DURATION" \
  -vf "scale=6480:11520,zoompan=z='min(zoom+0.0009,1.1)':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=${FRAMES}:s=1080x1920:fps=${FPS},setsar=1" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p "$OUT" -loglevel error

echo "saved $OUT"
