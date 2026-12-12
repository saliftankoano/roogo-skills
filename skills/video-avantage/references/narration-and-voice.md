# Narration and character voice

Provider-independent workflow. Follow it whatever provider is selected, then
read **only** the selected provider reference:
[elevenlabs.md](elevenlabs.md) or [cartesia.md](cartesia.md).

Getting voice wrong is the single most likely reason a finished video is
rejected, and it is the most expensive thing to discover late.

## Two roles

This format has two distinct speaking roles, and they are directed differently
on every provider:

- **The narrator** carries the argument. One voice, stable across the whole
  video, delivering the cold open, the rewind cue, the explanation, and the
  callback.
- **Named characters** play the story. Each gets its own voice and keeps it for
  the whole film. A character voice never narrates and the narrator never plays
  a character.

Declare each voice's role before generating, and switch voices only at scene
boundaries. Loudness-match the handoffs so a role change does not read as a
level jump.

## Select the voice

House defaults, set by Salif (latest change 2026-12-06):

| Role | Voice | Provider and route |
| --- | --- | --- |
| Narrator (default) | **Sandrine**, `2435841c-fce7-4fd5-aed1-dc7008eb7d20` | Cartesia `sonic-3.5`, French; see [cartesia.md](cartesia.md) |
| Narrator, ElevenLabs option | **Alimata**, `4SFJvuIUvxaPLgk8FoK3` | ElevenLabs multilingual v2 through fal, plain text-to-speech only; see [elevenlabs.md](elevenlabs.md) |
| Named characters | **Jerome** `YwEKgPNrswweXodAZi29`, **Isac** `SomyDQQmnE7TsltdiDgp` | ElevenLabs v3 dialogue through fal, with tags; see [elevenlabs.md](elevenlabs.md) |
| Host or presenter | Salif's own voices | Cartesia, only when Salif presents |

Rules that come with the cast:

- **Character voices must sound African.** Stock French voices (Marc, Gerard,
  Pierre) and the Wendata Nathalie Kaoré clone were rejected for this reason;
  do not use them.
- **No new voice without asking.** Do not audition or introduce another voice,
  designed or cloned, unless the requester approves it first.
- Record the provider, every voice ID, the model, and all delivery settings in
  the build's manifest. A voice ID is configuration, not permission: if a voice
  is unavailable, stop and ask rather than substituting one silently.

## Confirm by ear before spending

For anything sound-dependent, never guess and then rebuild a slow, costly video
around the guess. Generate a short, cheap standalone clip of just the disputed
line or word and have the requester confirm by ear first. A successful
generation, a valid voice ID, and a clean transcript all pass while the video
still sounds wrong to the person who has to publish it.

This applies to the voice itself, to any delivery control, and to the brand
name's pronunciation.

## Spoken respellings

Spoken text sent to any voice, on any provider, uses these respellings. On-screen
text, captions, and filenames keep the normal spelling.

| On screen | In the spoken text |
| --- | --- |
| Roogo | **Rohgo** (every voice since 2026-09-28; replaces older per-voice spellings) |
| roogobf.com | Rohgo bé èf point com |
| Burkina Faso, Burkina | Bourkina Faso, Bourkina |
| Ouaga, Ouagadougou | Waga |
| Nagrin | Nagrain |
| Tanghin | Than-gain for Alimata; Tanghin as written for Sandrine |
| FCFA | francs CFA |
| R+1, R+2 | R plus un, R plus deux |
| Years | written in full, for example "mille neuf cent quatre-vingt-cinq" |
| Phone numbers | French number pairs: "soixante-sept, zéro zéro, soixante et un, seize" |

The live list is maintained in Roogo's vault note "Voice pronunciation quirks";
read it when available, because new rows are added there first. A new quirk is
confirmed by a short test clip, transcribed back, then heard by the requester.

When captions are built from real word timestamps, the transcript renders the
spoken word inconsistently ("Rogo", "Rougo", "Roggo"). Substitute those variants
back to the on-screen spelling before rendering;
[build_captions.py](../scripts/build_captions.py) does this by default.

## Lip sync: never reuse dialogue footage under swapped audio

If a clip was generated with native dialogue, its mouth is animated to specific
words. If the line later changes, even slightly, reusing that footage under a
new voice track reads as broken lip sync. Changing provider or voice counts as
changing the line.

The fix is to regenerate that shot as a silent Kling clip of a non-verbal
reaction, prompting explicitly for listening, reacting, mouth mostly closed,
not speaking, no dialogue (see [character-clips.md](character-clips.md)). Narration can then be laid over it freely, because no mouth movement
is baked in. Apply this proactively to any character shot whose line might
change across revisions, not only to shots that were silent from the start.

## Transcription is a separate choice

Word timestamps for captions come from transcribing the finished narration
track with the fal helper's `transcribe` command, whatever provider voiced it.
Do not switch narration provider merely to match the transcriber. Transcribe
every Alimata take too: she is inconsistent from take to take (years and
"francs CFA" have come out wrong with identical text).
