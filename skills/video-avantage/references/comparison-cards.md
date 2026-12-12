# Comparison and explainer cards

When a benefit needs a concrete before-and-after or an us-versus-them
comparison, build it as a phone-mockup card with
[scripts/mandate_card.py](../scripts/mandate_card.py). The card content lives in
a JSON spec, so no figure is baked into the script.

```text
python3 scripts/mandate_card.py --spec carte-roogo.json --out carte-roogo.png \
  --font <roogo app repo>/assets/fonts/urbanist.ttf
```

## Anatomy

A white rounded card inside a dark phone bezel on a flat brand-colour field:

1. a kicker line above the phone;
2. the title;
3. itemised rows, label left and value right, costs and red flags in red,
   gains in green;
4. a bold total, and an optional footnote.

Keep row labels short; the script refuses a row that does not fit, and refuses
em dashes and emoji. A label plus a seven-digit FCFA figure is already tight on
the 780 pixel card.

## Numbers discipline

- Every figure is approved by the requester before rendering, and an
  illustrative example is never presented as a real client outcome.
- Reuse the current approved model for a claim; never re-derive a new set of
  numbers for a new creative.
- Before quoting any price, fee, or commission, read Roogo's vault notes
  "Conflicts and confirmations" and the business-model note for that offer.
  A rule that is approved but not yet live in the app is not described as an
  app feature.

## Example: the Roogo Sell commission card

The original "commission transparente" video compared a Roogo sale mandate with
a classic broker. The Roogo side follows the owner-facing commission rule
restored on 2026-10-11 and still current at the time of writing: **10% of the
owner's price plus half of any surplus above it**, with the notary paid from
Roogo's share.

With owner price D and final sale price P: Roogo = 0.10 x D + 0.50 x (P - D),
owner = P - Roogo. Worked example from the vault payout table: owner price
30 000 000 F, sold at 33 000 000 F, Roogo 4 500 000 F, owner receives
28 500 000 F.

Treat the rates as parameters: confirm them against the vault decision note
"Roogo Sell commission with listing ladder" on the day of the build. Internal
pricing (listing markup, negotiation ladder, helper fees) never goes on screen.
The broker side ("commission jusqu'à ...", "écart gardé") is a claim about
competitors: the requester supplies and approves those figures for each video.

## Placement

A card is a beat, not a backdrop. It appears on the line that explains it, and
the captions for that segment are placed clear of it; see
[captions.md](captions.md).
