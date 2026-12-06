# fal-roogo

The house rules for generating Roogo media through fal.ai, in one skill. Any
agent that needs an image, a voice line, a transcript or a short clip, and is
not already inside a video workflow skill, uses this one.

## What it does

It wraps one helper, [scripts/fal.py](scripts/fal.py), and tells the agent how
to use it safely:

- **Cost first.** Every paid command prints an estimate and stops. The agent
  shows you the estimate and runs the command only after your yes.
- **No key handling.** The helper reads the key itself. The agent never reads,
  prints or copies it.
- **Real assets first.** Real photos, footage and recorded voice come before
  anything generated.
- **The right model for the job.** Seedance only for milestone and celebration
  clips, Kling for silent shots, lipsync for short talking shots, gpt-image-2
  at medium quality for images.
- **Default voices.** Alimata on ElevenLabs. Sandrine on Cartesia, which does
  not go through this helper.

## Commands

`speech`, `dialogue`, `transcribe`, `image`, `video`, `kling`, `lipsync`. Run
`python3 scripts/fal.py <command> --help` for the flags.

## Setup

Python 3 (standard library only) and `ffprobe`. Store the fal API key once in
the macOS keychain:

```bash
security add-generic-password -U -a "$USER" -s roogo-content-key -l "fal.ai API key (Roogo content)" -w
```

Or export `FAL_KEY` for the session. Never paste the key into a file or a chat.

## Example prompts

- "Génère une image du salon en 9:16 pour ce projet."
- "Fais la voix off de ce texte avec Alimata."
- "Transcris cet audio avec les temps de chaque mot."

## Limits

- It does not build a whole video. Use `vsl`, `visite-pov`, `milestone`,
  `video-avantage`, `appel-proprietaires` or `shorts-educatifs` for that.
- Cartesia voices and music are outside this helper.
- Prices in the script header were checked on 2026-09-26 and 2026-09-28.

## Files

- [SKILL.md](SKILL.md): the agent's operating instructions.
- [scripts/fal.py](scripts/fal.py): the helper.
