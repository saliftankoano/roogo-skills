# Narration

Provider-independent workflow. Follow it whatever voice is selected, then read
**only** the selected provider reference: [cartesia.md](cartesia.md) for
Sandrine (the default) or [elevenlabs.md](elevenlabs.md) for Alimata.

## Select the voice

| Voice | Provider | Role in this format |
| --- | --- | --- |
| **Sandrine** | Cartesia, voice ID `2435841c-fce7-4fd5-aed1-dc7008eb7d20`, `sonic-3.5`, French | **Default narrator** for every owner call-out ad. |
| **Alimata** | ElevenLabs, voice ID `4SFJvuIUvxaPLgk8FoK3`, through fal | Only when the requester asks for the ElevenLabs voice. Plain text-to-speech only. |

- **One voice per ad.** A mid-ad voice change reads as two different
  advertisers, and the reusable outro must be in the same voice as the rest.
- Never substitute a voice silently. If the selected one is unavailable, stop
  and ask. Do not introduce or test other voices without asking.
- Record the provider, voice ID, model and every delivery setting in the build
  manifest. Publishing a voice ID is configuration, not permission: confirm
  the account has access and the right to use the voice before generating.

## Sample by ear before the full narration

Generate one short representative sample, including a brand-name line and the
phone-number line, and have the requester confirm it **by ear**. A successful
generation proves nothing about how the ad sounds, and a transcript can agree
while the sound is still wrong. Only after the sample is accepted do you
generate the full narration. Any change of voice, model, speed or a new
respelling means a new sample.

## Spoken text is not on-screen text

Text sent to a voice uses respellings so it sounds right. On-screen text,
captions, posters and filenames always keep the normal spelling.

| On screen | In the text sent to the voice | Notes |
| --- | --- | --- |
| Roogo | **Rohgo** | Every voice and every provider, since 2026-09-28. Replaces the older per-voice spellings "Rôogo" and "Roh-go". |
| Burkina Faso, Burkina | **Bourkina Faso**, **Bourkina** | Every voice. |
| Ouaga, Ouagadougou | **Waga** | Every voice. |
| roogobf.com | **Rohgo bé èf point com** | Otherwise read letter by letter. |
| Nagrin | Nagrain | |
| Tanghin | **Than-gain** for Alimata; normal spelling for Sandrine | Checked by ear per voice. |
| FCFA | **francs CFA** | |
| R+1, R+2 | **R plus un**, **R plus deux** | |
| Years | In full words, for example "mille neuf cent quatre-vingt-cinq" | |
| Phone numbers | French number pairs (below) | |

The team's maintained list is the vault note "Voice pronunciation quirks" in
`04 Marketing`; check it for additions before a new script. To add a quirk:
generate a short test clip, transcribe it back with a large model (the tiny
default model garbles French and raises false alarms), have the requester
confirm by ear, then record the row with the date and the voices checked.

## Spoken phone numbers

Write the number as **French number pairs**, for example "soixante-sept, zéro
zéro, soixante et un, seize" for 67 00 61 16. Never individual digits: "six,
sept" is read as two separate numbers and sounds like a different phone number.

Verify rather than assume. Re-transcribe the phone-number segment **in
isolation** and confirm the digits come back grouped as pairs. Long passes
regularly mishear numbers and names, for example "71" for "61".

## Reusable closing clip

The closing block never mentions the zone, criteria or budget, so it is a
fixed clip spliced after the freshly generated hook, criteria and budget
section, instead of being regenerated on every build. Standard text, with the
spoken respelling:

> Ne laissez plus votre maison vide. Chaque mois qui passe, c'est de l'argent
> perdu. Confiez-la à Rohgo. Le loyer vous est versé via Rohgo, en toute
> sécurité. Appelez-nous maintenant au soixante-sept, zéro zéro, soixante et
> un, seize.

- Generate it once in the ad's voice (Sandrine by default) with "Rohgo", pass
  the by-ear sample check, and re-transcribe the number in isolation.
- Store it in the project's reusable-assets folder, outside this repository,
  together with its known-good **segment timestamps** (one `[start, end,
  "text"]` row per sentence, on-screen spelling). Roogo keeps it next to its
  owner call-out tools in the marketing repository. This package ships no
  audio.
- Splice: concatenate the new section and the clip (ffmpeg concat), then build
  outro captions from the stored timestamps offset by the new section's
  duration (`ass_captions.py --append-segments ... --append-offset ...`). Do
  not re-transcribe the outro.
- A clip belongs to the voice that produced it. A clip made with another voice
  or an older brand spelling ("Rôogo") is regenerated, not mixed into a
  Sandrine ad. Changing the published phone number also means regenerating it
  and its timestamps.
- Only the audio and its timings are reusable; the outro's visual cards are
  rebuilt per video.

## Timing and delivery

- The final processed narration, not the raw provider download, is the timing
  backbone for slide boundaries and captions. Probe its duration before
  building any timeline.
- Correct transcript spellings against the approved script before they reach
  the screen. The brand name ("Rogo", "Rougo", "Ruogo", "Roggo", "Rôogo"),
  place names ("Noura" for Nora, "Wayalguin" for Wayalghin) and singular or
  plural forms ("cours" for cour) are the usual offenders.
