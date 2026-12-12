# Audio, cost, revisions, and delivery

## Music

- Start from Roogo's vault music library: read `Musique/Index.md`, then pick a
  bed in `Musique/Instrumentales/` unless the requester supplies a track or says
  they will score it. The index records each track's provenance; folder
  membership alone does not prove a licence.
- Never edit the library file. Trim, duck, and fade a copy in the project.
- Mix low under the full runtime (around 0.14 gain under narration as a
  starting point) with a fade of about 1 to 1.5 seconds in and out. Record the
  chosen file in the manifest.

## Mixing

- **When mixing several delayed voice tracks, always use a longest-duration
  mix, never a first-input duration.** A first-input duration truncates the
  whole mix to whichever input is listed first, with no error: a 43 second
  video once had its audio cut at 5.6 seconds. Verify with a volume detection
  pass and cross-check the transcribed word count against the script.
- **Run the final loudness pass on the fully mixed output**, narration and
  music together. Layering music after an already-normalised narration drops
  the combined level.
- Relative requests such as "music up a little" become an explicit,
  reproducible gain change, rechecked on the encoded file.

## Cost

Every paid call goes through the fal helper with the estimate shown and
approved first (see [character-clips.md](character-clips.md)). Character clips
are the expensive line: Kling silent shots and Fabric lip-sync seconds, plus
stills. Voice lines and transcription are cheap by comparison, and Cartesia
runs on the existing subscription. Give the requester one total before
generating and the actual spend in the summary.

## Revisions

- **When only audio, text, or captions change, reuse the existing footage.**
  Extract segments from the prior render by timecode instead of regenerating.
  On the reference build, revision rounds two through seven needed no new
  character generation; only a new silent reaction shot to fix lip sync did.
- A changed line under a lip-synced shot is a new shot, not a reuse; see
  [narration-and-voice.md](narration-and-voice.md).
- If no segment duration changes, the audio mix and caption track can often be
  reused or rebuilt in part.
- Make feedback operational before acting: what is wrong, where and when,
  the desired visible behaviour, what must stay, and how the fix will be
  accepted.

## Delivery

- Work in the conversation's working folder (the `nettoyage` skill defines it,
  finished files in `final/`). Never write renders into a repository.
- Copy the finished export into the vault's `Videos/` folder. A non-property
  video gets its own clearly named subfolder or stays at the `Videos/` root.
- Name the file like a real French title, for example
  `Roogo - Vendez avec Roogo, gagnez plus.mp4`.
- If a social caption is requested, write it in French with roogobf.com on its
  own line near the phone number and exactly **5 hashtags**: on TikTok
  `#burkinatiktok #ouagadougou #fyp` plus two chosen for this video's goal; on
  Instagram and Facebook `#Roogo #Ouagadougou #ImmobilierBurkina` plus two;
  none on WhatsApp Status. Rules and tag bank: vault note
  "04 Marketing/Hashtag rules".
- **Nothing is posted or scheduled without Salif's written OK** on the final
  video and the post text.
