# Cartesia narration

Use this reference for Sandrine, the default narrator, or another approved
Cartesia voice. Also follow the provider-independent workflow in
[narration.md](narration.md).

## Approved voices

- **Sandrine**, voice ID `2435841c-fce7-4fd5-aed1-dc7008eb7d20`; provider
  catalog name `Sandrine rtb`; model `sonic-3.5`; language `fr`. **The
  default narrator for this ad format** and for all Roogo voice-overs.
- **Salif French**, voice ID `16dba105-0026-4ff7-bf90-12562786a97c`;
  French (`fr`) host/presenter when the requester selects Salif's own voice.
- **Salif English**, voice ID `c84975e2-dba8-45ae-9fd7-53f2590ea7d2`;
  English (`en`) host/presenter for an explicitly approved English adaptation.

Salif supplied his two own-voice mappings for reuse on 2026-09-09. Match his
selected voice to the approved narration language; ask if ambiguous. These
options do not change the format's French-language default or Sandrine's
narrator role, authorize paid generation, grant other users voice rights, or
overwrite saved provider profiles.

Treat the name and ID mapping as user-provided voice-catalog metadata, and
audition the voice in the approved language before the full narration. Keep
one voice for the whole ad.

## Production defaults

- Cartesia voices do not go through the fal helper. Read credentials from
  `CARTESIA_API_KEY`; never read aloud, print, log or commit the value. On
  macOS, a reusable alternative is a generic login-Keychain item with service
  `ai.cartesia.api-key` and account `default`; retrieve only the password with
  `/usr/bin/security find-generic-password -s ai.cartesia.api-key -a default -w`,
  without printing it. If no key is found, stop and ask.
- State the estimated cost of the generation (characters times the plan's
  rate) and wait for the requester's OK before the full narration.
- For a known script, prefer the bytes endpoint or the official SDK's
  file-generation method. WebSocket and SSE add nothing when the full
  transcript is already written and approved.
- Set the language to `fr`, or `en` for an explicitly approved English
  adaptation.
- Prefer `sonic-3.5`. Pin a dated stable snapshot when a build must be
  reproducible; do not use a floating latest alias for a delivered ad.
- Generate a lossless WAV source at 44.1 or 48 kHz, then normalize and encode
  the delivery format. Do not use raw PCM unless the caller also records and
  applies its encoding metadata.

## API shape

Use the current official SDK or `POST /tts/bytes` with the required API
version header. A typical request contains:

- `model_id`: the chosen stable Sonic model or pinned snapshot;
- `transcript`: one complete section of the approved script, with the spoken
  respellings applied;
- `voice`: ID mode with the approved voice ID;
- `language`: `fr`, or `en` for an approved English adaptation;
- `output_format`: WAV, `pcm_s16le`, 44.1 kHz.

## Direct delivery with punctuation

Punctuation is the main direction tool for Sandrine; she needs no tags. Write
the transcript as a performance: an exclamation on the opener, a question
answered at once ("Votre maison correspond ? Confiez-la à Rohgo !"), "..."
before a reveal, full stops between list items, commas around a stressed
word. Fit timing with punctuation before reaching for the speed control.

For a deliberate silence before the call to action or the phone number, use
at most one break tag per boundary, punctuation before it, never chained:
`Votre maison correspond ?<break time="650ms"/>Appelez maintenant.` Chained
tags split linguistic context and sound unnatural.

Avoid the optional speed, emotion and volume controls until the plain sample
has been auditioned; the emotion control is documented for English only, so
it is not used for French. When a control is used, record it in the manifest
and regenerate the approval sample. For a line that matters, render two or
three punctuation variants and let the requester choose by ear; transcribe
them to confirm no markup is spoken.

## Brand name and the phone number

Write **Rohgo** in the transcript, as for every other voice (house rule since
2026-09-28; the older "Roh-go" is retired). Apply the rest of the respelling
table in [narration.md](narration.md). Only if a by-ear check still finds a
word wrong, consider a Cartesia pronunciation dictionary, store its ID in the
manifest, and confirm the result by ear before building the full ad.

Write the number as French number pairs and re-transcribe that segment in
isolation to confirm the digits come back grouped.
