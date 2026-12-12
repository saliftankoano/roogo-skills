# ElevenLabs narration and dialogue (through fal)

Use this reference when an ElevenLabs voice is needed: Alimata as the narrator
option, or Jerome and Isac as named characters. Also follow the
provider-independent workflow in [narration-and-voice.md](narration-and-voice.md).

All ElevenLabs calls go through the house fal helper, `scripts/fal.py` in the
`fal-roogo` skill (in this repository at `skills/fal-roogo/scripts/fal.py`).
No `ELEVENLABS_API_KEY` is needed or used. The helper reads its own key; never
read, print, or copy it, and never call fal another way to get around the
estimate.

## Cast

- **Alimata**, voice ID `4SFJvuIUvxaPLgk8FoK3`, `eleven_multilingual_v2`. The
  default ElevenLabs voice again since 2026-12-06. Some older packages label the
  same ID `Rapoko` (catalog name `Ropako-voice`); keep the exact ID in
  manifests whichever label the copy uses.
- **Jerome**, voice ID `YwEKgPNrswweXodAZi29`. Male, African-accented. Named
  characters.
- **Isac**, voice ID `SomyDQQmnE7TsltdiDgp`. A second male character voice.

Do not substitute one voice for another without approval.

## Alimata: plain text-to-speech only

```text
python3 <fal-roogo>/scripts/fal.py speech --text-file narrateur.txt --out vo_hook.mp3
```

That prints the estimate; rerun with `--yes` after the requester's OK. No
bracketed emotion tags and never the dialogue endpoint: both make her sound
"sharp", not like Alimata. Take tone from punctuation (exclamation marks,
ellipses, question marks). She varies from take to take, so transcribe every
take and, if one line is wrong, splice the correct line from another take with
the same settings at a natural pause rather than regenerating everything.
Lowering stability below the default made her worse.

## Named characters: the dialogue endpoint with tags

```text
python3 <fal-roogo>/scripts/fal.py dialogue --script lignes.json --stability 0.45 --out scene2.mp3
```

`lignes.json` is a list of `{"voice": "<id>", "text": "..."}`. Prefix one or two
bracketed tags to a line, for example `[resigned, quietly disappointed]` or
`[pleased, confident, warm]`, at stability around 0.45. The endpoint reads tags
as direction and does not speak them; confirm by transcribing. Three or more
tags, or stability below about 0.35, sounds overacted.

## Brand name and respellings

Write **Rohgo** for Roogo in narration and dialogue text, never on screen, plus
the other respellings in [narration-and-voice.md](narration-and-voice.md). The
older "Rôogo" spelling was replaced on 2026-09-28. Confirm by ear on a short
test clip.

## Settings and files

- Record voice IDs, model, stability, similarity, speed, and the exact text in
  the manifest.
- Generate scene-sized files in the conversation's working folder, validate
  them, then normalise. Never write outputs into a repository.
