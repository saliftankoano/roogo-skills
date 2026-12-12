# Saucy artifacts

House style for every HTML page an agent publishes for Roogo: proposals,
council reviews, plans, research, comparisons, dashboards and explainers.

## The three rules

1. **Every idea gets a visual.** Count-ups, bars to scale, timelines that draw
   themselves, option maps, before and after. A section of paragraphs only is
   unfinished.
2. **Little text, flowing like a story.** Hook, what we know, the idea,
   options, risks, recommendation, decisions needed. Two or three short
   sentences per section at most.
3. **A high level of smooth motion.** GSAP 3.12.5 and ScrollTrigger: the hero
   builds on load, each section plays its own entrance, everything stays
   readable with JavaScript off or reduced motion.

No AI-template boxes (cards with coloured edge bars, frosted panels, ruled
dividers). Roogo pages use the brand palette, light by default, mobile-first
at 390px.

## Needs

Written for Claude's Artifact tool and its built-in `artifact-design` skill,
which this skill layers on top of. Other agents can use the rules and the
template for any static HTML page.

## Files

- [SKILL.md](SKILL.md): the rules, workflow and self-check.
- [assets/template.html](assets/template.html): tokens, fonts, GSAP wiring and
  the `reveal`, `countUp`, `drawPath` and `growBars` helpers.
