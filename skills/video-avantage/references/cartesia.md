# Cartesia narration

Use this reference when Cartesia is the provider, which is the default for the
narrator. Also follow the provider-independent workflow in
[narration-and-voice.md](narration-and-voice.md).

Sandrine is the default narrator for all Roogo voice-overs (confirmed by Salif
on 2026-12-06). Cartesia voices do not go through the fal helper; they run on
Roogo's own Cartesia account.

## Approved cast

- **Sandrine**, voice ID `2435841c-fce7-4fd5-aed1-dc7008eb7d20`; provider
  catalog name `Sandrine rtb`. Model `sonic-3.5`, language `fr`. The narrator.
- **Salif French**, voice ID `16dba105-0026-4ff7-bf90-12562786a97c`. French host
  and presenter, only when Salif presents.
- **Salif English**, voice ID `c84975e2-dba8-45ae-9fd7-53f2590ea7d2`. English
  host and presenter for an explicitly English production.

No other Cartesia voice is approved for this format. Stock French voices and
earlier clones were rejected because they do not sound African. Treat these
names and IDs as user-provided catalog metadata; they do not authorize paid
generation or another person's voice use.

## Direction through punctuation

Cartesia has no bracketed emotion-tag convention, and pasting ElevenLabs-style
tags risks having them spoken aloud. Write each transcript as a performance:

1. **Punctuation first.** Question marks, "...", full stops between list items,
   "!", and commas around a stressed word carry the delivery. Sandrine reads it
   well on her own: an exclamation on the opener, a setup and reveal ("Et pas
   n'importe où : ..."), and a question answered at once all land without tags.
2. **At most one break tag per meaningful boundary**, 300 to 650 ms, with the
   punctuation kept before it and never chained, for example
   `Et le résultat ?<break time="500ms"/>Deux fois plus.`
3. **Fit timing with punctuation before the speed control.** The emotion
   control is English-only, so it is not used for French.
4. Render **two or three punctuation variants** of any key line for the
   requester to choose by ear, and transcribe them to confirm no markup is
   spoken.

When a speed or volume control is used, record it in the manifest and
regenerate the approval sample.

## Brand name and respellings

Write **Rohgo** for Roogo in every transcript, as for every other voice, plus
the other respellings in [narration-and-voice.md](narration-and-voice.md)
("Bourkina", "Waga", phone numbers in French pairs). Confirm by ear on a short
test clip before building the full video.

## Production defaults

- Read credentials from `CARTESIA_API_KEY`, or on macOS from a login-Keychain
  generic password (service `ai.cartesia.api-key`, account `default`) retrieved
  with `/usr/bin/security find-generic-password -s ai.cartesia.api-key -a default -w`.
  Never print, log, or commit the value.
- For a known script use the bytes endpoint or the official SDK's
  file-generation method; streaming adds nothing for an approved transcript.
- Prefer `sonic-3.5`; pin a dated snapshot when a build must be reproducible.
- Generate lossless WAV at 44.1 or 48 kHz, then normalise and encode.

## API shape

Use the current official SDK or `POST /tts/bytes` with the required API version
header: `model_id`, `transcript` (one scene-sized utterance), `voice` in ID mode,
`language` (`fr`, or `en` for an approved English production), and an
`output_format` of WAV `pcm_s16le` at 44.1 kHz.

## Lip sync

A line generated here cannot be laid under footage whose mouth was animated to
another take, voice, or provider. A VEED Fabric shot must be driven by the exact
approved audio file; if the line changes, regenerate the shot or replace it with
a non-verbal reaction. See [character-clips.md](character-clips.md).
