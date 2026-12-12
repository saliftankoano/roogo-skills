---
name: fal-roogo
description: >-
  Generate Roogo media through fal.ai with the house helper `fal.py`: voice
  (ElevenLabs speech and dialogue), transcripts with word timings, images
  (gpt-image-2, with the logo as reference), silent image-to-video shots
  (Kling), short talking shots (lipsync) and milestone clips (Seedance). Use
  this skill whenever a task needs any AI-generated image, voice line,
  transcript or clip for Roogo and no workflow skill already covers it, and
  whenever someone mentions fal, fal.ai, "génère une image", "generate a
  voice-over", "transcris cet audio", "anime cette photo", gpt-image, Kling,
  Seedance or ElevenLabs, including from inside a HyperFrames project that
  needs an asset. It carries the rules that protect the budget and the brand:
  cost estimate approved before every paid run, the API key never handled,
  real assets first, which model is allowed for which job, and the default
  voices. Do NOT use it to build a whole video (use `vsl`, `visite-pov`,
  `milestone`, `video-avantage`, `appel-proprietaires`, `shorts-educatifs`
  or `hyperframes`); those skills call this helper for their assets.
---

# fal-roogo

One helper does every fal.ai call for Roogo: [scripts/fal.py](scripts/fal.py),
bundled with this skill.

It needs only Python 3 and `ffprobe`. Run `python3 scripts/fal.py <command> --help`
for the exact flags; the table below is the map, not the manual.

## The three rules that matter most

**1. Estimate first, then the user's yes, then `--yes`.** Every command prints
`estimated cost: $…` and stops unless `--yes` is passed. Run it without
`--yes`, show the user the estimate (and what it buys: how many images, how many
seconds), and wait for a clear yes in the conversation before running it
again with `--yes`. Several calls can be approved together if you list them
with a total. The gate exists because past sessions burned about $19 and $15
on clips nobody could use; the estimate is cheap, the surprise is not. A yes
covers what was quoted, so a retry with a changed prompt or a longer
duration is a new quote. After the work, report what was actually spent.

**2. Never touch the key.** The script reads `FAL_KEY` or the macOS keychain
item `roogo-content-key` by itself. Do not read, print, export, log or copy
the key, and do not call fal with `curl` or your own code to get around the
helper: the helper is what enforces the estimate. If it says no key was
found, stop and tell the user; on another machine only they set `FAL_KEY`.

**3. Real assets before generated ones.** If real listing photos, footage or
a recorded voice exist for the job, use them. Generate only what is missing,
and say what you generated. Viewers and owners trust real places; a
generated room passed off as a listing is a false claim.

## Which command for which job

| Need | Command | Notes |
| --- | --- | --- |
| Voice line (one voice) | `speech` | ElevenLabs multilingual v2. Default voice is **Alimata**, the default ElevenLabs voice (reinstated on 2026-12-06). Plain text only: no bracketed emotion tags, use punctuation for tone. |
| Lines by named character voices | `dialogue` | ElevenLabs v3, a JSON list of `{"voice", "text"}`. Not for Alimata (she sounds wrong on this endpoint). |
| Word timings for captions | `transcribe` | Scribe v2. Output is the `[{"word","start","end"}]` shape the caption scripts expect. |
| Image | `image` | gpt-image-2, **medium** quality by default (indistinguishable from high in a side-by-side test). `--ref` attaches reference images; always attach the real logo file when the logo must appear, prose never reproduces it. Ratios: 9:16, 4:5, 1:1, 16:9. |
| Silent moving shot from a still | `kling` | Kling 2.5. No visible dialogue. 5 or 10 s. |
| Short talking shot | `lipsync` | A face still plus an approved voice line. Keep lines short. |
| Milestone or celebration clip | `video` | Seedance 2.0. See the limit below. |

Prices are in the script header; trust the
printed estimate over any figure remembered from elsewhere.

## Limits that are decisions, not preferences

- **Seedance (`video`) is for milestone and celebration clips only**: short,
  no dialogue, no character who must stay the same across cuts. It is banned
  for property videos, a recurring AI presenter and sustained dialogue,
  because that is exactly where it failed (frozen presenters, bad lip sync).
  If a brief seems to need an AI actor for a property, ask the user first.
- **Cartesia voices do not go through this helper.** Sandrine, the default
  Cartesia voice and the narrator of AI property videos, runs on Roogo's own
  Cartesia account; the video skills (`vsl`, `visite-pov`) hold that recipe.
  Use `speech` here only when an ElevenLabs voice is what the job calls for.
- **No new voices without asking.** Use the voices already approved in Roogo's
  creative production standards. Character voices must sound African.
- **People in generated images or clips**: say explicitly in every prompt
  that they are Burkinabè / West African; the models default elsewhere.
- **Music** is not generated here. Use Roogo's rights-safe music library.

## Text sent to a voice, text shown on screen

Spoken text follows Roogo's pronunciation respellings:
write "Rohgo" for Roogo, "Bourkina Faso", "Waga" for Ouaga. On-screen text,
captions and filenames keep the normal spelling. Copy on images and video
has no em dashes and no emoji, and never "faux" for a part of a property.

## Where files go

Write outputs to the conversation's working folder (the `nettoyage` skill
defines it, finished files in `final/`), or into the HyperFrames
project's own assets folder when the asset belongs to that project. Never
into a repository. Name finished assets like real French titles, not slugs.

## When something fails

- `fal error 4xx/5xx`: report the message as printed. Do not retry a paid
  call in a loop; one retry at most, and only with the same approved cost.
- A result that looks wrong (wrong logo, wrong people, garbled word): show it
  to the user with the cause you suspect before spending on another attempt.
- Anything that depends on how it sounds: render a short test line first and
  let the user judge by ear before the full script.
