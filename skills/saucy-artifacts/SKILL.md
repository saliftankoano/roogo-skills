---
name: saucy-artifacts
description: >-
  Extension of the built-in artifact-design skill, always loaded right after it.
  Salif's house style for EVERY Artifact page (proposals, council reviews,
  plans, research, comparisons, dashboards, explainers, any HTML page published
  with the Artifact tool). Visual first, little text that flows like a story,
  and a high level of smooth GSAP motion ("delightful UX"). Load it together
  with artifact-design before writing any artifact for Salif, even when the
  request does not mention design, e.g. "fais une page", "make an artifact",
  "show me", "council", "think about this for Roogo", "write up the plan". Not
  for videos (hyperframes skills) or app UI code in the Roogo repos.
---

# Saucy artifacts

Salif is extremely visual. Every artifact must let him understand the point by **looking**, then confirm it by reading a few short lines. Motion is part of the experience, not decoration: it draws the eye and makes the page feel alive. He calls this **delightful UX**.

Stated by Salif on 2026-10-24, building on 2026-10-10 ("show me visually"), 2026-10-13 (smooth GSAP, mobile-first, check text wrapping) and 2026-10-21 (no AI-template boxes). The text density of the brand pairing page v2 (2026-10-23) was praised: short, digestible. What it lacked was visuals and motion.

**How this skill relates to `artifact-design`:** the built-in `artifact-design` ships with Claude Code and cannot be edited, so this skill is its layer (Salif chose this on 2026-10-24). Load the built-in first for the technical contract (title, theme tokens, CDN allowlist, phone width, complete at rest). Where its taste guidance differs from this file (e.g. "keep flourishes limited", "one orchestrated moment", treating a plan as utilitarian), **this file wins for Salif**: every page gets visuals and a high level of motion, whatever the subject.

## The three rules

### 1. Every idea gets a visual

Before writing a section, decide **what the reader sees**. A section made only of paragraphs is unfinished. Pick from the visual vocabulary below, and use the information's real shape:

| Information | Visual |
|---|---|
| A formula, a pairing, a mechanism | Equation of chips that assemble (A + B → result) |
| A few key numbers | Big count-up numbers with a one-line caption |
| Shares, proportions, audiences | Animated bars, a ring or a 100-dot grid that fills |
| Comparison of options | Side-by-side columns or a 2×2 map where each option is a dot placed on two axes |
| A sequence, a plan, a calendar | Horizontal timeline whose line draws itself, with dated stops |
| Flow, cause and effect | SVG diagram with paths that draw in |
| Opinions (LLM Council) | Four voices as avatar initials placed on a spectrum (for / against), each with a one-line take, then the Chairman |
| Before and after | Two states, a slider or a toggle |
| People and places | Real photos (Roogo listings, the team) before icons; inline SVG icons drawn by hand otherwise |
| Verdicts | Coloured status words or pills (go / test / no), not paragraphs |
| A quote | Large display type, the source in small text below |

Show proportions to scale (a 73% bar is 73% long). Label what matters directly on the visual instead of in a legend.

### 2. Little text, flowing like a story

- **Order the page as a story**: hook (the question in one line) → what we know (visual) → the idea (visual) → options (visual) → what could go wrong → recommendation → the decisions Salif must make. Each section hands off to the next.
- **Text budget**: a section's prose is at most 2 to 3 short sentences. Bullets at most one line each. If it needs more, it needs a visual instead.
- **Space**: generous vertical space between sections (64px or more). One idea per screen on a phone.
- Plain words, short sentences, active voice. Bold the few words that carry the meaning.
- Rules that hold everywhere: no em dashes mid-sentence, no emoji in the page, French for team-facing pages, English or French matching what Salif writes.

### 3. A high level of smooth motion

Use **GSAP 3.12.5 + ScrollTrigger** from cdnjs (exact URLs in the template). Motion should be rich and smooth, never jittery.

- **Page load**: the hero builds in sequence (label, title split into words or lines, lede, then the hero visual), 0.6 to 1.2 s total, `power3.out` / `expo.out`.
- **Scroll**: each section plays its own entrance as it arrives: staggered children, bars that grow, numbers that count up, SVG paths that draw (`strokeDashoffset`), equation chips that fly together, timeline line that extends.
- **Ambient**: one subtle continuous motion is welcome (a slow float on the hero visual, a pulsing "go" dot). Not more than one or two.
- **Micro-interactions**: hover lifts and highlights on anything interactive; tap to expand details instead of showing all the text.
- Stagger 0.06 to 0.12 s; durations 0.5 to 0.9 s; nothing longer than 1.5 s.

**Complete at rest, without breaking the contract.** All content is visible in the HTML by default. Animate with `gsap.from(...)` inside a ScrollTrigger using `immediateRender: false` and `start: "top bottom"` (or the template's `reveal()` helper), so an element sits in its final, readable state until the moment it enters, then plays from there. Never leave content at `opacity: 0` in CSS waiting for JS. Count-ups render the final number in the HTML and replay from 0 on enter. If GSAP fails to load, or `prefers-reduced-motion: reduce` is set, everything is simply shown.

## Look and feel

- **No AI-template boxes** (Salif, 2026-10-21): no rounded cards with a coloured edge bar, no frosted panels, no ruled lines or dividers. Group with space, a small uppercase label and type size. One soft colour band per page at most is fine for the key moment (the recommendation).
- **Roogo pages** use the brand palette as tokens: Terracotta Ember `#C96A2E`, Sand Dune `#F4E8D7`, Desert Night `#2B241D`, light by default (the dark tokens exist only because the contract asks). Use Roogo's real logo or real listing photos when they help; never invent app screens.
- **Mobile-first**: design at 390px first, then let it breathe on desktop. Check every heading and chip for awkward wrapping.
- Type: one characterful display face (e.g. Bricolage Grotesque) and one readable body face (e.g. Source Sans 3), with a clear scale.

## Workflow

1. Load `artifact-design` and this skill. Plan the story: list sections, and for each write *the visual* before *the words*.
2. Start from `assets/template.html` (tokens, fonts, GSAP wiring, `reveal`, `countUp`, `drawPath`, `growBars` helpers). Copy it to the scratchpad, never edit the template in place.
3. Write the page. Keep the text budget.
4. One preview or screenshot (contract rule), fix once, publish.
5. Add or update the row in the vault `00 Start Here/Artifact index.md` the same turn and push the vault (standing rules).
6. Chat reply: the link, one or two lines on what to look at, and the decisions needed.

## Self-check before publishing

- [ ] Could Salif get the main point from the visuals alone, without reading the paragraphs?
- [ ] Does every section have a visual? Does any block of prose exceed 3 sentences?
- [ ] Does the hero animate on load, and does every section have its own entrance?
- [ ] Is everything readable with JS off and with reduced motion?
- [ ] No boxes with edge bars, no frosted panels, no rules. No em dashes, no emoji.
- [ ] Looks right at 390px wide, nothing wraps badly.
