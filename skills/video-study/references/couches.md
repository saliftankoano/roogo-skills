# The ten layers

A video is studied as ten layers so that any one of them can be swapped
without touching the others. For each layer write three short parts:

- **They do:** the observation, with its number or frame reference, marked
  measured, seen or judged.
- **We do:** our current practice from the style profile's baseline, numbers
  side by side with theirs where a number exists. If we have no baseline for
  this layer, say so; that gap is itself worth reporting.
- **Swap:** how we would make this layer ours: the tool, the asset, the
  house rule it must respect, and the rough cost or effort. If the layer
  should stay as they do it, say "steal" and what exactly to reproduce.

Skip a layer the video does not have (no voice, no text) in one line.

| # | Layer | What to look at | Where it comes from |
|---|---|---|---|
| 1 | **Hook** (first 3 to 5 s) | First frame, first words, time to first word, time to first cut, what question it opens, when the brand first appears | sheet 1, `first_word_at`, `first_cut_at`, `cuts_in_first_5s` |
| 2 | **Structure** | Beats with timestamps (hook, problem, turn, proof, offer, CTA), share of runtime each takes, where the pace changes | pace score, `cuts_per_minute_by_tenth`, `wpm_per_10s`, chapters in `meta.json` |
| 3 | **Shots and cuts** | Shot count and length, framing (face, hands, screen, b-roll), camera movement, cut style (hard, dissolve, whip, match), whether cuts fall in speech pauses or on beats | `visuel.md`, sheets, `cut_timing` |
| 4 | **On-screen text** | Captions or not, words per caption, position, font character (weight, case, width), highlight colour, stroke or box, title cards | sheets, bursts |
| 5 | **Animation and motion** | What moves (text, cards, photos, camera), direction, duration in ms, easing or overshoot, stagger, how busy the screen is overall | bursts, `motion_share` |
| 6 | **Colour and light** | Palette, saturation, brightness, grade (warm, flat, contrasty), consistency between shots | `palette`, `saturation_mean`, sheets |
| 7 | **Voice** | Who speaks and in what register (judged), speed while talking, pause pattern, phrase length, pushed words, how the delivery changes at the hook and at the CTA | pace score; see `voix-cartesia.md` |
| 8 | **Music** | Present or not, tempo, how far under the voice, where it rises, drops or stops, genre and mood (judged) | `mix`, `rhythm`, loudness |
| 9 | **Sound effects** | Hits on cuts or on text entrances, whooshes, silence used as an effect. Mostly judged: a sound hit on a cut in a stretch without speech is a candidate, not proof | `on_a_sound_hit_pct`, long pauses in the pace score |
| 10 | **Call to action** | What is asked, how many asks, when it starts, how long it holds, what is on screen while it is said | last sheet, end of pace score |

## The vibe

After the ten layers, write the vibe in two or three sentences: the overall
feeling and the three layers that produce most of it. "Calm and trustworthy:
long shots (median 6 s), a voice at 150 words a minute with half-second
pauses after every claim, and a muted warm palette" is useful. "Professional
and engaging" is not; it could describe any video.

## Reading the numbers

Rough marks for speech-led short video, to place a result, not to grade it:

- Speed while talking: under 150 wpm is slow and deliberate, 150 to 190
  conversational, over 200 fast (sketches, hype). French runs a little
  higher in syllables per second than English at the same feel.
- Pauses as a share of speaking time: under 12% is breathless, 15 to 25%
  natural, over 30% dramatic or dialogue with reaction gaps.
- Cuts per minute: under 6 is contemplative (tours, single takes), 10 to 20
  ordinary social editing, over 30 fast. One number hides the shape, so
  always read the by-tenth curve with it.
- A pause over about 1 s inside speech is almost always an edit decision
  (a reaction shot, a beat for a joke), not a breath.

Our own baseline in the profile matters more than these marks.
