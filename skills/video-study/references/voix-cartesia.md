# From a measured voice to a Cartesia transcript

Cartesia is directed mainly by punctuation. A pace score gives the two things
punctuation controls: where the speaker pauses and for how long, and how many
words sit between two breaths. This file is how to carry that rhythm onto our
own words.

## Carry the shape, not the words

Never translate or paraphrase their script. Write our message first, in the
spoken French a person in Ouagadougou would use (short, simple, the small
words people really say: "en", "c'est", "là"). Then give it their shape:

- **Phrase length.** If their median is 6 words between breaths, cut our
  sentences so most phrases run 5 to 7 words.
- **Pause pattern.** Where do they stop longest: after the question, before
  the number, before the brand name? Put our longest stops in the same roles.
- **Speed curve.** Fast hook then slower proof, or the reverse. Mirror the
  order, not the exact figures.

## Pause to punctuation

| Measured pause | Write | Notes |
|---|---|---|
| under 0.15 s | nothing | natural flow |
| 0.15 to 0.3 s inside a phrase | a comma | also the way to set off a pushed word: commas on both sides |
| 0.3 to 0.6 s | full stop, `?` or `!` | the ordinary sentence boundary; our Sandrine baseline is about 0.35 s here |
| 0.6 to 1.0 s | full stop, and if the voice does not hold long enough, one `<break time="400ms"/>` after it | punctuation first, then at most one break tag per boundary, 300 to 650 ms, never two in a row |
| over 1 s | two separate takes placed on the timeline | that gap is an edit (a reaction, a beat), not something to ask the voice for |

- A **louder** word (bold in the pace score): set it off with commas, or
  make it the last word before a stop. A **held** word (italic): end the
  phrase on it; a word cannot be stretched by spelling.
- A question in their delivery becomes a real `?` in ours. Lists become
  separate sentences when they list slowly, commas when they rattle.
- Avoid "..." and full stops that chop a phrase a person would say in one
  breath. The test is always: would someone really talk like this?

## Speed

Compare their words per minute while talking with the profile's figure for
our voice. Close the gap with punctuation and wording first (shorter phrases
feel faster, more stops feel slower). Use Cartesia's speed control last and
in small steps. Emotion controls are English-only on Cartesia, so French
delivery is punctuation and wording alone.

## Deliver the voice layer as

1. Their numbers next to ours (speed while talking, pauses per minute, pause
   share, words per phrase, pause after a sentence).
2. One short paragraph on the delivery, marked as judged.
3. A sample: 3 to 5 lines of **our** script written as a Cartesia
   transcript in their rhythm, each with the measured pattern it copies.
   Spoken-text respellings follow the vault's
   `04 Marketing/Voice pronunciation quirks.md` ("Rohgo"); captions keep
   normal spelling.
4. An offer to render 2 or 3 punctuation variants of one line for the user to
   pick by ear, with the cost stated. Nothing sound-dependent is decided on
   paper.

After rendering, run `audio.py` on our take: the same pace score, now for
our voice, shows whether the rhythm actually carried over.
