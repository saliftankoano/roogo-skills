# Saucy artifacts

Taste for every HTML page an agent publishes for Roogo: proposals, council
reviews, plans, research, comparisons, dashboards and explainers. Principles
and quality bars, not a layout: each page gets a look invented for its subject,
so no two pages feel the same.

## What never changes

- **Digestible first.** The first screen carries the whole answer (question,
  recommendation, decisions). At most 5 sections after it, about 2 minutes on
  a phone, details behind a tap.
- **Visual first.** The main point reads from the visuals alone, built around
  one signature visual that belongs to the subject.
- **Little text.** Two or three short sentences per block, plain words.
- **Motion that explains, done smoothly.** One tween per element, only
  `transform` and `opacity`, no sideways fly-ins for wrapping rows, readable
  with JavaScript off or reduced motion.
- **No AI-template look** (cards with coloured edge bars, frosted panels,
  ruled dividers). Mobile-first at 390px. Honest content only.

## Needs

Written for Claude's Artifact tool and its built-in `artifact-design` skill,
which this skill layers on top of. Other agents can apply the rules and the
motion toolbox to any static HTML page.

## Files

- [SKILL.md](SKILL.md): the principles, workflow and self-check.
- [assets/motion.js](assets/motion.js): tested GSAP helpers (word split,
  reveal with one owner per element, count-up, bars, path drawing). A toolbox,
  not a page skeleton.
