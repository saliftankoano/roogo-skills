# ElevenLabs narration, through fal

Use this reference only when the requester asks for the ElevenLabs voice
Alimata instead of the default narrator, Sandrine. Also follow the
provider-independent workflow in [narration.md](narration.md).

## Voice

- **Alimata**, voice ID `4SFJvuIUvxaPLgk8FoK3`, model
  `eleven_multilingual_v2`. The default ElevenLabs voice. Other packages in
  this repository label the same ID `Rapoko`, with the provider catalog name
  `Ropako-voice`; keep the exact ID in manifests whichever label the copy uses.

## Route: the house fal helper

Generate through `fal.py speech`, the helper bundled with the `fal-roogo`
skill in this repository (`skills/fal-roogo/scripts/fal.py`). Read that
skill before the first call. It reads the fal key by itself, so this format
needs no `ELEVENLABS_API_KEY`; never read, print or copy any key, and never
call fal with your own code to get around the helper. Wonda is not used.

The cost gate is mandatory:

1. Run the command **without** `--yes`. It prints `estimated cost: $...` and
   stops.
2. Show the estimate to the requester, with what it buys (sample or full
   narration, how many seconds).
3. Wait for a clear OK in the conversation, then rerun the identical command
   with `--yes`. A changed text is a new quote.

```bash
python3 fal.py speech --text-file sample_fr.txt --voice 4SFJvuIUvxaPLgk8FoK3 \
  --lang fr --out sample.mp3          # prints the estimate, spends nothing
python3 fal.py speech --text-file sample_fr.txt --voice 4SFJvuIUvxaPLgk8FoK3 \
  --lang fr --out sample.mp3 --yes    # only after the requester's OK
```

Run `python3 fal.py speech --help` for the current flags. `fal.py transcribe`
returns word timings in the flat `{"word", "start", "end"}` shape that
`ass_captions.py` accepts; a local whisper run is free and gives segments too.

## Delivery

Plain text-to-speech only: no bracketed emotion tags and never the dialogue
endpoint. Both have been rejected by ear; they make her sound sharp and not
like the same person, even with an identical voice ID. Take tone from
**punctuation** instead: exclamation marks, ellipses, question marks.

Preserve the exact voice ID, model, stability, similarity and speed in the
manifest. Lowering stability to 0.3 made her less reliable, not more
expressive.

## Take-to-take inconsistency

Alimata can change words between takes of identical text (a year read
correctly once and wrongly the next, "francs CFA" garbled). Transcribe
**every** take back and check it. If one line is wrong, splice the correct line
from another take with the same settings at a natural pause instead of
regenerating everything.

## Brand name

Write **Rohgo** in the text sent to the voice, never on screen. It replaced
the older ElevenLabs spelling "Rôogo" on 2026-09-28; "Rougo" overshot into a
full French vowel and was rejected. Apply the rest of the respelling table in
[narration.md](narration.md), including "Than-gain" for Tanghin, which is
specific to this voice.
