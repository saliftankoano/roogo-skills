# Video study

Give a link to a video you like. Get back what it is made of, measured, and
which parts we could make our own.

## What you get

- **The picture, measured:** number of shots, cuts per minute, how long shots
  last, where the edit speeds up, how much of the screen time is moving,
  the colour palette. Plus contact sheets and close-up bursts of animations.
- **The sound, measured:** speaking speed, every pause and its length, which
  words are pushed, how loud the music sits under the voice, tempo, and
  whether the cuts land on the beat or in the pauses.
- **A swap sheet:** ten layers (hook, structure, shots, text, animation,
  colour, voice, music, sound effects, call to action). For each: what they
  do, what we do today, and how we would replace it with our own.
- **A Cartesia script shape:** their rhythm rewritten as punctuation for
  Sandrine, on our own words.
- **Three to five recommendations** ranked, each marked steal, adapt or leave.

## How it gets better

Two things are written down after every study:

1. **Your verdicts.** Each recommendation you accept, adapt or reject goes
   into the style profile with your words. Once the same kind of verdict
   shows up twice, it becomes a pattern, and later studies stop proposing
   what you keep rejecting and lean toward what you keep choosing.
2. **Our own numbers.** Our published videos are measured with the same
   tools, so a study says "they cut every 1.8 s, we cut every 2.8 s" instead
   of "they cut fast".

The skill also reports what went wrong in its own run, so its scripts and
instructions get fixed.

## Limits, said plainly

The agent does not hear or see playback. It measures the audio and looks at
frames. Speed, pauses, loudness and cuts are measured. Tone of voice, warmth
and whether a joke lands are its reading, marked as such. Anything that
depends on the ear gets a short test clip for you to judge.

## Run it

```bash
python3 scripts/recuperer.py "<link>" --out "<folder>/complet"
python3 scripts/etudier.py "<folder>/complet/source/source.mp4" --out "<folder>/ouverture" --debut 0 --fin 90
python3 scripts/rafale.py "<folder>/source/source.mp4" --a 12.2 --duree 1.0 --n 8
```
