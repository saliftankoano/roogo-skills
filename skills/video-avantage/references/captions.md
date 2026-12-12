# Captions

Captions are hand-rolled for this format. A hosted animated-caption operation
reproduces the look faithfully, but its position is pinned to the bottom edge
with no exposed parameter to move it, confirmed by passing a dozen plausible
parameter names plus a deliberately bogus key: none errored and none changed
the render. When the video's own graphics live near the bottom, price labels,
comparison cards, an end-card contact bar, bottom-pinned captions collide with
them and become unreadable.

## Build

[scripts/build_captions.py](../scripts/build_captions.py) does steps 2 to 6;
`--dry-run` prints the frame plan without rendering.

1. **Word timestamps** come from transcribing the fully mixed narration with
   the fal helper (`fal.py transcribe --audio vo.mp3 --out words.json`, after
   the estimate and the requester's OK). Pass the extracted audio, not the
   video.
2. **Restore on-screen spellings.** The transcript holds what was spoken, so
   "Rohgo", "Rogo", "Rougo" and similar become "Roogo" again, and "Bourkina"
   becomes "Burkina". Add project-specific fixes with `--fix HEARD=SHOWN`, and
   check proper nouns against the approved script.
3. **Chunk the words** into short groups, closing every four words or at
   sentence-ending punctuation.
4. **Render each state** as a PNG: the accumulated line with the current word
   in an orange rounded box, white fill with a black stroke, Urbanist
   ExtraBold.
5. **Position per segment.** The plan file gives each segment a centre-Y based
   on what is on screen then: just below a comparison card, upper middle above
   bottom price labels, whatever clear space remains around dense centred
   text. Toward the vertical centre, never the bottom edge, never over a
   graphic. Set `end_captions_at` so captions stop before the end card.
6. **Composite as one flattened overlay track.** Every state becomes a short
   looped clip, the clips are concatenated into one transparent track, and that
   track is overlaid once.

   Never chain many individually timed overlay filters. One attempt chained
   about a hundred timed overlays in a single filter graph and ran for over
   three hours before being killed; the flattened track takes seconds.
7. **Frame-exact accounting.** Each clip's frame count is the difference
   between successive **rounded cumulative** target frames, never a per-clip
   duration in seconds; seconds drifted one build three seconds out of sync
   over about 114 clips. The script uses
   [scripts/caption_timing.py](../scripts/caption_timing.py) for this.

## Check

Confirm the flattened track's total frame count equals the base video's, and
review captions on the encoded file with playback controls visible, not only in
a source preview. Correct the brand name and any misheard proper nouns against
the approved script before rendering.
