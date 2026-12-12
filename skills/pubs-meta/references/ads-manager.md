# Building in Ads Manager (drafts only)

Ad account and business IDs: vault note `04 Marketing/Meta ads performance
history.md` (never commit them here). Use the browser profile where Facebook
is signed in with access to the Roogo ad account (named in the same note). Ads Manager is
in English; account time zone is **Pacific** (Ouaga = PDT + 7 h in October,
PST + 8 h after the first Sunday of November).

## Fastest path for a new listing

Once one ad set is right, **duplicate the ad set** (Ad sets tab > tick >
Duplicate > Original campaign, 1 copy, untick "Show existing reactions…") and
rename it. WhatsApp, budget, dates, audience and placements carry over.

**Do not reuse the copied ad.** A duplicated ad keeps the old primary text
hidden on Facebook Feed and Facebook Stories even after you replace every
visible field (seen 2026-10-16: Zagtouli copy showed the Balkuy text only in
Advanced preview). In the copied ad set: "…" menu > **Create ad**, build it
fresh, then switch the copied ad **off** and rename it `À SUPPRIMER · …` for
Salif to delete (permanent deletion is his call). Always open Advanced preview
(expand icon) and read the Facebook placements before handing over.

Conversation templates are shared across ads: never edit one used by a live
ad. Use **Duplicate** on the template, then edit the copy (name with the code).

## Campaign

| Field | Value |
|---|---|
| Create > Buying type | Auction |
| Objective | Engagement |
| Setup | Manual engagement campaign (not "Tailored messages") |
| Name | `Vente · Sprint Oct 2026 · WhatsApp` (rent: `Location · …`) |
| Budget strategy | Ad set budget; "Share up to 20%" unticked |
| A/B test, frequency control | Off |
| Special Ad Categories | **Housing**, country Burkina Faso |

Housing is required for real-estate listings. A campaign has one country list,
so diaspora targeting needs its own campaign.

## Ad set

| Field | Value |
|---|---|
| Name | `Vente · VEN-023 Balkuy · Ouaga · Oct 2026` |
| Conversion location | Message destinations, Page Roogo Burkina |
| Message destinations | Manual destination: untick Messenger and Instagram, keep **WhatsApp +226 67 00 61 16** (Housing forbids multi-destination) |
| Performance goal | Maximize number of conversations |
| Bid strategy | Highest volume, no value rules |
| Budget | Daily 5 $ (Meta may spend up to 1.75× on a day, 7× per week) |
| Start | when published |
| End | tick "Set an end date"; hours/minutes/AM-PM are separate spinbuttons. 23:59 Ouaga on Oct 31 = 4:59 PM PDT |
| Audience | see [audience.md](audience.md) |
| Placements | Show more settings > Placements > In-stream ads for reels > untick **Facebook in-stream reels** (video only). Keep Feeds, Stories/Status/Reels, Search, Apps and sites |
| Ad set scheduling, Advertiser | Off / empty |

## Ad

| Field | Value |
|---|---|
| Name | `VEN-023 · Balkuy · Carrousel` or `… · Image` |
| Identity | Page Roogo Burkina, Instagram roogo.burkina, Threads: use Instagram |
| Format | Carousel (or Single image: Feed 4x5, then customise Stories/Status/Reels with the 9x16) |
| Cards | Add cards > Add image cards > Upload, select **in card order** (click order = card order) |
| Headline per card | from `Textes.txt`; press **Tab** after typing or it is lost |
| Description | type on card 1, then "Apply to all cards" |
| Carousel optimizations | "Show best performing cards first" off, "Add music" off |
| Format display options | Edit: untick Collage, Single image, Video slideshow, Collection; keep Carousel only |
| Primary text | paste from `Textes.txt` (emoji type fine) |
| Call to action | Send WhatsApp message |
| Conversations | Create template > **Start conversations** (never the form); welcome message, pre-filled message ≤ 80 characters, template name `VEN-023 · Balkuy · message pré-rempli` |

The ad's welcome message **replaces** the WhatsApp Business app greeting for
chats started from the ad, so the qualifying questions live here.

## Single-image ad (same ad set as the carousel)

Ad set "…" menu > Create ad > name `VEN-xxx · Lieu · Image` > Set up creative >
Image ad > pick the Feed 4x5 poster > Crop step: column **Vertical** > Replace >
the 9x16 poster (Stories, Status, Reels); untick **Crop and expand (Meta AI)**
in every column > Text: primary text, headline (`titre_image`), description >
Done. Then Advantage+ creative enhancements > Edit > switch **Visual touch-ups**
off > Save. Conversations > Saved templates: Meta preselects the last template
used (or English "Hi! Please let us know…"): pick the one with this listing's
code and check the Destination tab of the preview.

## Uploading files from Claude in Chrome

The media picker's Upload button creates a hidden file input on click, and a
real click opens a native dialog the extension cannot see. Patch first, then
trigger Upload from script and upload to the captured input:

```js
if(!window.__fpPatched){const o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type==='file'){this.setAttribute('aria-label','Claude file input');if(!this.isConnected){this.style.cssText='position:fixed;left:0;top:0;opacity:.01';document.body.appendChild(this);}window.__lastFileInput=this;return;}return o.apply(this,arguments)};window.__fpPatched=true}
[...document.querySelectorAll('[role=button]')].find(x=>x.textContent.trim()==='Upload').click()
```

Then `find "Claude file input"` and `file_upload` with up to 10 MB per call.
Re-apply the patch after any page reload. Name upload files
`Roogo VEN-xxx <lieu> carrousel 01 - accroche.jpg` so they are findable.
"Change image" opens a single-select picker; carousel "Add image cards" is multi-select.

## Traps seen

- English defaults everywhere ("Chat with us", "Hello! Can I get more info on
  this?", "Join now" form): replace all.
- The Chrome extension can drop mid-batch; re-list browsers, re-open the edit
  URL with `selected_campaign_ids/adset_ids/ad_ids`, check state before
  repeating an action.
- The window size can change between screenshots; re-take one before clicking
  by coordinates.
- "Review and publish (N)" counts every draft in the account, including old
  ones (e.g. "Boost Property Posts Ad"). Tell Salif which drafts are ours.
- After the first publish, the footer button reads "Preview to publish". Never click it.
- **"Discard drafts" (top bar) throws away every unpublished draft in the
  account.** On 2026-10-18 the Balkuy and Zagtouli image drafts were gone after
  the faulty "À SUPPRIMER" drafts were cleaned up. To drop one bad draft, use
  that ad's own "…" menu > Discard, never the top-bar button. After any
  publish, open each ad set and count its ads against the handover list.
- WhatsApp Status needs WhatsApp in the ad set's Platforms list. With the
  Housing category, Platforms showed only Facebook, Instagram, Audience
  Network and Threads, so Status never ran (Oct 2026 sprint: 0 Status
  impressions; in Q1 Status was the cheapest placement at $0.17).
- "Multi-advertiser ads" is ticked by default (our ad can appear next to
  others in one unit). Left on so far; a candidate to test.

## Before handing over

`get_page_text` on campaign, each ad set and each ad. Confirm: names with
code and "Oct 2026", French everywhere, cash-only welcome, pre-filled names the
place, end date, budget, no placement warning ("All errors have been resolved").
Then list the drafts for Salif. He publishes.

## Burkina-only campaigns without Housing (since 2026-10-18)

Housing is required only for US-based advertisers or audiences in the US,
Canada or listed European countries. Kazedra/Roogo is registered in
Ouagadougou and bills from Burkina Faso, so a Burkina-only campaign can run
with **no Special Ad Category**: WhatsApp Status becomes available ("WhatsApp
Status included" under Placements), and age and interest targeting work.
Diaspora campaigns covering France, Italy, US or Canada still need Housing.

Traps met building it:
- In the ad set, "Next" jumps to the ad: scroll the form instead to reach
  Budget & schedule and Audience.
- Editing the saved audience opens a dialog that changes the saved audience
  itself ("Update") or creates a new one ("Save as new"); leave it unless
  Salif agrees to a new saved audience.
- Image ad > Enhancements: "Add music" and "Add animation" are ON by default;
  switch every toggle off. "Adjust brightness and contrast" (essential
  enhancement) cannot be switched off from the ad.
- Quick duplicate of an ad set asks to "Apply recommendations" (music, video,
  Advantage+ creative): untick before Duplicate.
- Pressing Escape in the editor can open "Publish draft items?": click Close.
- Ad "Delete" warns it cannot be recovered: do not confirm; rename
  `À SUPPRIMER · …`, switch off, leave it to Salif.
- **"Related media" can mix properties** (found 2026-10-26): the live Zagtouli
  image ad carried 6 related media including Balkuy and Nagrin posters, so
  Meta could show another property's poster with the Zagtouli text and
  pre-filled message. Check "Related media" on every ad (must be 0 or the same
  property only), never press "Apply now" on the "add related media"
  suggestion, and remove it with the bin icon.
- Welcome message: max about 300 characters. The "Visit website" call to action
  button is labelled in English, so put the listing link as plain text in the
  welcome message instead. Listing slugs never change after creation.
- Duplicating a live ad to test a new visual is safe when the text stays the
  same: Quick duplicate (untick Advantage+ creative), rename, Edit media >
  Continue, pick the new 4x5, Replace the Vertical with the 9x16.
- Changing one ad's welcome message only (found 2026-10-27): Conversations >
  **Duplicate**, edit the text, then **Previous** (not Save): the new text
  applies to this ad and the shared template keeps its old text. Do it on each
  ad of the pair (Image and Vitrine). If Duplicate does nothing, reload the
  ad's edit URL and scroll with the wheel to the button.
