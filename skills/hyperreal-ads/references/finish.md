# Editing and quality review

## Cut to behavior

Keep the original take and approved storyboard. Compare the first frame,
turn and payoff against the plan. Cut a working copy on the instant a person notices,
decides or reacts. Review the performance without overlays first. Preserve
a useful hesitation or ambient sound bridge. If the shot breaks, go to the
listener or the evidence before the glitch. Never smooth over a bad interaction
with a fake camera shake, artificial zoom or an unrelated graphic.

Build a clean continuous sound mix. Keep intelligible speech and believable
room tone through the last frame. The reference used a short ambience lead
under the last reaction and a quiet location sound over the ending. No score
was needed. Check the actual mix for clipping, loudness, sync, voice changes
and abrupt silence. The reference measured about −16 LUFS integrated.

Transcribe the accepted take. Match captions to the words heard, restore
proper spelling, split at natural phrases and export SRT from the same timings.
Review the brand pronunciation by ear. At 1080 × 1920 the reference used
53 px regular white Roboto with a thin dark outline, at most two lines within
880 px, and 485 px of bottom clearance. Adjust for faces and platform overlays.

## Editable Remotion option

Copy [StoryAd.tsx](../assets/StoryAd.tsx) into a Remotion 4 project with a
matching version of @remotion/media. Use a 1080 × 1920 composition and the
chosen frame rate. Put a trimmed scene starting at frame zero and a mastered
full-length audio file in public/. Set the composition length to the entire
ad. Adapt this illustrative 24 fps example to the real take.

```tsx
import {StoryAd} from "./StoryAd";

export const Ad = () => (
  <StoryAd
    scene="performance.mp4"
    mix="master.wav"
    cues={[{startMs: 500, endMs: 1500, text: "Tu as vu la cour ?"}]}
    ending={{from: 480, content: <ApprovedEnding />}}
  />
);
```

Supply your own ApprovedEnding component and replace the sample cue with the
final cue list. With a 94-frame ending this example runs 574 frames. Omit
ending to let the scene play through. Use an empty cue list for a wordless
spot. Supply badge as a public-relative image path where required. Set
ending.fullLogo only if the full centered logo is present. Load your approved
font before rendering. The scene is muted because master.wav carries its sound.

For a motivated phone insert, use a straight-on photograph in matching light.
The optional PhoneInsert component takes a public-relative plate, the measured
screen rectangle (left, top, width, height, borderRadius) in composition pixels,
and editable children filling that display. The optional handheld movement
affects the whole plate and its inserted content together. Leave it off for
a mounted camera. Track real moving footage separately with a corner pin.
Check all four corners throughout. Put the approved logo, concise offer and
one useful next action on the display. Give viewers enough time to read it.
Keep all contact data in a single editable field and cross-check posting copy.

## Inspect a local export

Run from the skill directory with Python 3.10+, FFmpeg and ffprobe. Use a
constant-rate MP4. Supply your own frame numbers. Both options are optional.

```sh
python3 scripts/review.py master.mp4 review.jpg --cut 480 --event 150
```

The [review script](../scripts/review.py) checks streams and duration alignment,
prints dimensions, rate, frame count and sheet indices, and samples the first
and last frames, each second, the ending boundary and midpoint. Repeat
--event for hand contact, a change of angle or a suspicious movement. It
adds two neighboring frames on each side for inspection. Read left to right,
top to bottom. Use a new output path each run.

- Watch the complete film at speed with sound. Check turns, lips, accents,
  rhythm, audience comprehension and the reason to act.
- Step through interactions, reflections, eye lines, hands, gravity, light,
  wardrobe and room geometry. Compare camera motion against the support.
  Sampling helps locate issues. It cannot certify a performance or physics.
- Watch muted at phone size. Read every caption and the closing action.
  Check the actual product, approved artwork, contact digits and claim scope.
  Inspect first, middle and last frames of any composite for drift.
- Report actual source and export specs separately. Default delivery is
  vertical H.264 with 48 kHz AAC. Include the edit, approved board, verified assets, script,
  settings, timings, social draft and reproduction steps. Keep the archive
  free of secrets, provider logs, dependency folders and private review files.
