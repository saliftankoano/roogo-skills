---
name: appel-proprietaires
description: >-
  Build a Roogo owner call-out ad bundle when one specific renter or buyer
  demand exists and matching property owners should call. Use for requests
  such as "appel à propriétaires", "un client cherche une maison, une
  boutique ou un local à [zone], budget [montant], c'est urgent" (often a
  voice note from the team), "owner call-out ad", or "fais une affiche ou une
  vidéo pour cette recherche". Produces a 1080x1920 carousel video narrated
  by Sandrine with burned-in French captions, plus a French social-caption
  document; the 4:5 static poster is a separate on-request format. Do not use
  for general brand promotion, app feature explainers, testimonial edits, or
  showcase videos of an already published listing.
---

# Appel à propriétaires

One renter or buyer demand in, one ready-to-post owner call-out bundle out.
One ad states one demand. Never combine several demands in a single creative.

## Route the work

1. Collect the demand brief and get the script approved before generating
   anything. Read [references/brief-and-script.md](references/brief-and-script.md).
2. Read [references/brand-system.md](references/brand-system.md) before drawing
   any frame, card, or poster.
3. Whenever generating, splicing, or verifying narration, read
   [references/narration.md](references/narration.md), then only the selected
   provider reference: [references/cartesia.md](references/cartesia.md) for
   **Sandrine, the default narrator**, or
   [references/elevenlabs.md](references/elevenlabs.md) when the requester asks
   for Alimata.
4. For the default deliverable, the vertical carousel video, read
   [references/carousel-video.md](references/carousel-video.md).
5. For the caption document, hashtags, approval, delivery folders and naming,
   read [references/captions-and-publishing.md](references/captions-and-publishing.md).
6. Only when the requester explicitly asks for a static image, read
   [references/static-poster.md](references/static-poster.md).

Preserve any duration, aspect ratio, language, phone number, brand asset, or
delivery specification the requester supplies. Otherwise use the reference
defaults and state them briefly. When the team's knowledge vault is readable,
its notes "Creative production standards", "Voice pronunciation quirks" and
"Hashtag rules" (in `04 Marketing`) override this package if they differ.

## Default bundle

Produce these in order, pausing for approval where noted:

1. **Script**, approved before any paid generation, shown as on-screen text
   and as the text sent to the voice.
2. **Music** from the rights-cleared library (Roogo: vault `Musique/Index`,
   then `Musique/Instrumentales/`), approved with the script.
3. **Narration**: a short sample approved by ear, then the new section only;
   the standard closing clip is spliced, not regenerated.
4. **Carousel video**, 1080x1920, roughly 35 to 40 seconds.
5. **Caption document** in French, covering every platform the team posts to.

## Non-negotiable conventions

- **Cost gate.** State the estimated cost before every paid step and wait for
  the requester's OK. Images and Alimata go through the `fal-roogo` helper
  (`fal.py`): run without `--yes`, show the estimate, rerun with `--yes` only
  after the OK. Never handle API keys yourself. Wonda is not used.
- **Voice.** Sandrine (Cartesia) by default, Alimata (ElevenLabs via fal,
  plain text-to-speech, no tags) on request, one voice per ad. Write "Rohgo"
  for Roogo in all text sent to any voice, plus the other respellings in
  [references/narration.md](references/narration.md); never on screen.
- **Phone number** spoken as French number pairs ("soixante-sept, zéro zéro,
  soixante et un, seize"), and always shown large on screen.
- The video is **1080x1920, true 9:16**. The 4:5 ratio belongs to the static
  poster only; a 4:5 video letterboxes on vertical surfaces.
- **Captions** sit toward the vertical centre, clear of cards and graphics,
  never on the bottom edge, and end before the end card.
- Every video carries the white-circle Roogo badge top-right, excluded only
  over spans that already show the full centred logo
  ([scripts/watermark_badge.py](scripts/watermark_badge.py)).
- Never let an image model render text; every word on screen is drawn with PIL
  in the brand font. Real photos first; generate only the gaps.
- Never reuse furnished listing photography for an unfurnished or modest ask.
- Never promise "garanti". The rent line is "Le loyer vous est versé via Roogo".
- Confirm the spelling of every place name with the requester. Never guess.
- No em dashes mid-sentence and no emoji in any on-screen text, card, poster
  or filename. Only the social caption document may carry light emoji.
- **Nothing is posted without the owner's written OK** (Salif for Roogo).

## Helpers

- [scripts/ass_captions.py](scripts/ass_captions.py): ASS captions with
  spelling fixes, segment anchoring, outro splicing, width check, centred
  position and card windows.
- [scripts/brand_cards.py](scripts/brand_cards.py): budget card, call-to-action
  card and 4:5 poster on the flat terracotta field.
- [scripts/xfade_timeline.py](scripts/xfade_timeline.py): real post-transition
  clip windows, last-clip extension and the watermark `enable` expression.
- [scripts/watermark_badge.py](scripts/watermark_badge.py): the badge overlay.

## Completion checks

Before calling the bundle complete, verify:

- the demand, zone, budget, and contact details match the approved brief;
- the rendered video is exactly 1080x1920 and its video and audio durations
  agree when probed;
- the narration sample was approved by ear, one voice runs through the whole
  ad, and the manifest records provider, voice ID, model, settings and cost;
- the narrated phone number was re-transcribed in isolation and reads back as
  grouped number pairs;
- captions read "Roogo" (never a respelling), were width-checked in the real
  font, sit toward the centre and are absent over every card;
- the watermark is present and is absent over full-logo cards;
- the audio mix was measured rather than guessed;
- each caption carries 5 targeted hashtags, the phone number and roogobf.com
  on its own line;
- no private path, credential, or unapproved claim appears in any deliverable,
  and the bundle is waiting for written approval, not posted.
