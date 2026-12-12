# Music, mix, verification, captions and delivery

## Music

Start with the Roogo music library in the business vault: read `Musique/Index`
for the catalogue (exact files, durations, provenance), then pick from
`Musique/Instrumentales/` for a scored milestone post. `Musique/Chansons/`
holds the other tracks. Folder membership alone does not prove a licence;
check the provenance in the catalogue before using a track.

Keep the library source intact: copy the track into the working folder and
apply trims, fades and loudness there, at render time.

The one exception: if the requester supplies a specific track with an explicit
instruction to cut the file itself ("cut the first N seconds of it"), modify
that file **in place** as asked, but back it up to the working folder first and
say so. Only that explicit instruction justifies mutating a shared source.

## Mix

Fade in around 0.8 seconds, fade out around 1.5 to 1.8 seconds before the end,
then a final loudness pass on the finished mix:
`loudnorm=I=-14:TP=-1.5:LRA=11`. Trim the audio to the video length so both
streams end together:

```bash
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_wm.mp4)
FADE_START=$(python3 -c "import sys; print(float(sys.argv[1]) - 1.6)" "$DUR")
ffmpeg -y -i video_wm.mp4 -ss "${MUSIC_START:-0}" -i track.mp3 -filter_complex \
  "[1:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,afade=t=in:d=0.8,\
afade=t=out:st=$FADE_START:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest final.mp4
```

## Verify before archiving

- Spot-check frames across the **entire** timeline, not just the first one:
  the start, every crossfade seam, and the very end. A single frame checked at
  the beginning would have missed a transient motion-blur artefact that
  appeared mid clip on a real premium build. It resolved by the next frame,
  but it had to be looked at to know that.
- Confirm the watermark is visible top-right in those frames, and absent only
  over a full centred-logo card if there is one.
- Confirm the output is exactly 1080x1920.
- **Durations match:** compare the video and audio stream durations with
  `ffprobe`; they should agree within one frame.
- **Level check:** listen to the start, the middle and the fade-out, or at
  least measure with `ffmpeg -i final.mp4 -af ebur128 -f null -`, so the music
  is neither clipped nor buried after `loudnorm`.

## Delivery and naming

Save the finished export in the business vault's `Videos/` folder. A milestone
is not a property, so give it its own clearly named subfolder (for example
`Videos/Jalons/`) or leave it at the `Videos/` root until sorted. Only
finished exports go there; working files stay in the conversation's working
folder.

Name the file like a real French title, for example
`Roogo - Merci, 1000 abonnés sur Facebook.mp4`. No em dashes, no emoji, on
screen or in the filename.

When revising an existing milestone video, keep the previous version alongside
with a descriptive suffix, for example `(v1 zoom simple)`, rather than
silently overwriting it. The cheap version is often still wanted elsewhere
after a premium one ships.

## Social caption

Prepare the post text with the video, in French:

- inspirational and positive, thanking the community for the milestone,
  facts exact;
- `roogobf.com` on its own line near the phone number, never `roogo.bf`;
- exactly **5 hashtags**, chosen for this video's goal:
  - TikTok: `#burkinatiktok #ouagadougou #fyp` plus 2 targeted tags, with
    "Roogo" written in the text instead of `#Roogo`;
  - Instagram and Facebook: `#Roogo #Ouagadougou #ImmobilierBurkina` plus 2
    targeted tags;
  - WhatsApp Status: no hashtags;
- no em dashes; light emoji only in the staff caption file, never in the
  video itself.

## Approval

Nothing is posted or scheduled without Salif's written OK. Send him the final
video and the post text, and wait. Report the technique used, the actual spend
on the premium path, and any gotchas.
