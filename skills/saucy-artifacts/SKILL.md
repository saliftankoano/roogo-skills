---
name: saucy-artifacts
description: >-
  Extension of the built-in artifact-design skill, always loaded right after it.
  Salif's taste for EVERY Artifact page (proposals, council reviews, plans,
  research, comparisons, dashboards, explainers, any HTML page published with
  the Artifact tool). Visual first, little text that flows like a story, smooth
  motion that explains ("delightful UX"), and a look invented for each subject
  so no two pages feel the same. Load it together with artifact-design before
  writing any artifact for Salif, even when the request does not mention design,
  e.g. "fais une page", "make an artifact", "show me", "council", "think about
  this for Roogo", "write up the plan". Not for videos (hyperframes skills) or
  app UI code in the Roogo repos.
---

# Saucy artifacts

Salif is extremely visual. Every artifact must let him understand the point by **looking**, then confirm it by reading a few short lines. Motion is part of the experience: it draws the eye, explains what changes, and makes the page feel alive. He calls this **delightful UX**.

History: stated 2026-10-24, building on 2026-10-10 ("show me visually"), 2026-10-13 (smooth GSAP, mobile-first, check text wrapping) and 2026-10-21 (no AI-template boxes). **Revised 2026-12-12** after Salif's feedback: the first version made pages too rigid and too alike, and some animations (formula chips especially) were not smooth. « My goal is not to make every artifact look the same. » This file is now a set of **principles and quality bars, not a layout**. Creativity comes first.

**How this skill relates to `artifact-design`:** the built-in skill gives the technical contract (title, theme, CDN allowlist, phone width, complete at rest). This file adds Salif's taste on top. Where they differ on taste, this file wins.

## Digestible first: keep pages short (Salif, 2026-12-12)

« Being digestible is very crucial for me. » Pages had grown too long (the offer page ran to about 12 sections). Length is now a hard limit, not a taste call.

- **The first screen carries the whole answer**: the question, the recommendation in one line, and the decisions Salif must make. Someone who reads only that screen can decide.
- **At most 5 sections after the first screen**, and the whole page reads in about 2 minutes on a phone (roughly 8 phone screens at most). If the subject needs more, make a second page or put the extra behind a tap.
- **One idea per section, said once.** No section repeats what another shows (no recap of the offer in the council, no second list of decisions).
- **Details on demand**: evidence, sources, sample copy, risks and full council voices go in tap-to-open parts (`<details>` or a toggle), closed by default. Closed parts still count against nothing; open ones must stay short.
- **Cut before adding**: when a section is added, remove or fold another. Before publishing, cut every section that would not change Salif's decision.

## What never changes

1. **Visual first.** A reader gets the main point from the visuals alone. A section made only of paragraphs is unfinished.
2. **Little text.** At most 2 to 3 short sentences per block, bullets of one line, plain words, the few key words in bold. No em dashes, no emoji. French for team-facing pages.
3. **Motion that explains, done smoothly** (rules below). Every page has some; it is never jittery.
4. **No AI-template look** (2026-10-21): no rounded cards with a coloured edge bar, no frosted panels, no ruled lines or dividers.
5. **Mobile first**: right at 390px, nothing wraps badly, then let it breathe on desktop.
6. **Honest content**: no invented app screens, data or quotes; label estimates as estimates.

Everything else (palette, fonts, layout, structure, which visuals) is chosen fresh for each page.

## Invent the page from its subject

Before writing, answer in one line each:

- **What is the one picture of this subject?** Not a generic chart: the thing itself. An offer for tradespeople could be a work receipt or a hardware-shop flyer; a pricing debate a market stall price board; a launch plan a road through Ouaga's neighbourhoods; a council review a palaver under a tree; a funnel a water tap filling jerrycans. Build the page around that **signature visual**, and let it come back or evolve as the story moves.
- **What world does it live in?** Its brand (Roogo, Toumda/Touma, Kazedra, Floreo), its place, its era, its material (paper, fabric, phone, map, ledger). Take colours and type from there.
- **What layout fits the story?** A single scrolling column is one option among many: a horizontal journey, a scrollytelling pinned scene where the visual stays and the text changes, a poster, a split screen, a board, a dashboard, a book of spreads, a single interactive object with controls. Pick the one the content wants.
- **How is it different from the last artifacts?** If it would look like a sibling of the previous page (same palette, same fonts, same sequence of label, title, stats, bars), change at least the palette, the type and the layout pattern.

### Ideas, not a menu

These are starting points when nothing better comes from the subject. Combine them, bend them, or ignore them.

| Information | Some ways to show it |
|---|---|
| A formula or mechanism | Terms that physically combine (weights on a scale, gears, ingredients into a pot), a live calculator with sliders, a before/after that recomputes |
| A few key numbers | Huge numbers set as typography, objects to count (dots, people, bags of cement), a dial |
| Shares, proportions | Bars to scale, a filling container, a 100-dot grid, a stacked strip |
| Options compared | A map on two axes, a tournament, columns that rise, a toggle between scenarios |
| Sequence, plan, calendar | A road or path that draws, a calendar that flips, a pinned scene whose state advances on scroll |
| Opinions (LLM Council) | Voices placed on a spectrum, seats around a table, a debate thread, a vote tally; then the Chairman |
| Before and after | A slider, a toggle, a split image |
| People and places | Real photos first; drawn SVG maps and objects otherwise |
| Verdicts | Coloured words, stamps, pills |

Show proportions to scale and label the visual directly instead of using a legend.

### Look

- **Brand pages** use that brand's real palette and fonts (Roogo: Terracotta Ember `#C96A2E`, Sand Dune `#F4E8D7`, Desert Night `#2B241D`; Toumda/Touma: the « Terre au soleil » kit in the vault `04 Marketing/Brand Toumda/Identity kit.md`). Within a brand, vary composition, scale and imagery so pages do not repeat.
- **Pages with no brand** get a palette and type pairing chosen for the subject. Vary the display face from page to page; do not default to the same one.
- **Light by default** for Roogo-related pages (dark tokens only because the contract asks). Flat colour fields that reach the edges are welcome; so is one full-bleed moment.
- Group with space, scale and colour fields, not boxes and lines.

## Motion that feels good

Motion quality matters more than motion quantity. A page with three beautiful moments beats a page where everything slides in the same way.

**Choreography**
- **One tween per element.** Never animate a section's children with a generic reveal *and* animate the same elements (or their parents) again with a component tween: the two transforms fight and the result stutters. Give each element one owner. If a component has its own animation, exclude it from the generic reveal (e.g. mark it `data-anim` and skip it).
- **Vary entrances by meaning.** A number counts, a bar grows, a path draws, a term joins an equation, a scene changes state. Text can simply fade and rise a little. Not every section needs an entrance; some can be still so the moving ones stand out.
- **At least one moment that is the idea itself**, e.g. the formula actually computes, the map fills as the plan advances, the guarantee timeline is scrubbed by scroll.

**Smoothness**
- Animate only `transform` and `opacity` (and `clip-path`, `strokeDashoffset` for drawing). Never animate `left`, `top`, `width`, `height` or margins: they reflow the page and stutter on phones.
- **No sideways fly-ins for items in a wrapping row** (chips, words, pills). When a row wraps on a phone, alternating `x` offsets look broken. Use a short rise (`y` 10 to 16px) with fade, or a clip-path reveal, with a small stagger.
- **Overshoot (`back.out`) only for small objects** (a dot, a badge, a stamp), never for text or wide rows. Default easing `power3.out` or `expo.out`.
- Durations 0.4 to 0.8 s, staggers 0.04 to 0.1 s, nothing over 1.5 s. Distances small: 12 to 24px.
- Trigger when the element is well inside the view (`start: "top 85%"`), not the moment its top edge appears.
- Scale animations start from 0.92 or more, never from 0 for text.
- Prefer one timeline per component over many independent tweens, so the parts stay in sync.
- Scroll-scrubbed scenes (`scrub: true`, `pin`) are allowed and often the most delightful; make sure the page still reads at rest and on reduced motion.

**Complete at rest.** All content is visible in the HTML by default. Use `gsap.from(...)` with `immediateRender: false` inside a ScrollTrigger, or the helpers in `assets/motion.js`, so an element is readable until it enters, then plays. Count-ups render the final number in the HTML. If GSAP fails or `prefers-reduced-motion: reduce` is set, everything is simply shown.

**Libraries.** GSAP 3.12.5 + ScrollTrigger from cdnjs is the default. Other allowed libraries (e.g. a chart library from cdnjs) are fine when they do real work.

## Workflow

1. Load `artifact-design` and this skill. Answer the four questions under « Invent the page from its subject ». Plan the story: for each section, the visual before the words. Default order: the first screen answers (question, recommendation, decisions), then at most 5 sections of support, each with its visual. Change it when the subject wants another, never longer.
2. Write the page from scratch. `assets/motion.js` holds tested motion helpers to paste in if useful (word split, reveal with one owner per element, count-up, bars, path drawing). It is a toolbox, not a page skeleton: do not copy its look.
3. **Watch the motion before publishing.** Open the page in the browser pane at 390px, slow the timeline (`gsap.globalTimeline.timeScale(0.25)` in the console), scroll through, and fix anything that jumps, doubles or wraps badly. If a local file cannot be previewed, publish and check the published page.
4. Publish, add or update the row in the vault `00 Start Here/Artifact index.md` the same turn, push the vault (standing rules).
5. Chat reply: the link, one or two lines on what to look at, and the decisions needed.

## Self-check before publishing

- [ ] Does the first screen hold the question, the recommendation and the decisions? At most 5 sections after it, about 2 minutes on a phone, details behind a tap?
- [ ] Could Salif get the main point from the visuals alone?
- [ ] Is there a signature visual that belongs to this subject only?
- [ ] Would this page be mistaken for the previous artifact? If yes, change palette, type or layout.
- [ ] Does any element have two tweens? Does anything animate `left`, `width` or `top`? Does any wrapping row fly in sideways?
- [ ] Watched at quarter speed at 390px: nothing jumps, overlaps or wraps badly.
- [ ] Readable with JS off and with reduced motion.
- [ ] No boxes with edge bars, frosted panels or rules. No em dashes, no emoji.
