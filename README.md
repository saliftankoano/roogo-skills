# Roogo Skills

Reusable Codex skills for Roogo product, operations, marketing, and engineering workflows.

Skills are reviewed, improved, sanitized for public use, and migrated here one at a
time. Each skill keeps its operating instructions, focused references, helper scripts,
and public-safe metadata together.

## Repository layout

```text
roogo-skills/
├── skills/          Self-contained skill packages
├── docs/            Repository-level standards and decisions
├── scripts/         Repository validation and maintenance tools
├── tests/
│   └── fixtures/    Public-safe behavioral test inputs
└── .github/
    └── workflows/   Package validation and executable regression tests
```

Each skill belongs in `skills/<skill-name>/` and must contain a `SKILL.md`. A skill may also include `agents/`, `references/`, `scripts/`, and `assets/` when those resources have a concrete purpose.

## Skills

- [Hyperreal Ads](skills/hyperreal-ads/README.md) helps Codex and Claude Code
  choose a premise, direct a believable short ad, edit it and check the result.
  Review the [illustrated storyboard](skills/hyperreal-ads/references/storyboard.md)
  and approve the plan before video generation.
- [Voxplainer — human guide](skills/voxplainer/README.md) — research-led editorial explainers in vertical, long-form, and
  horizontal product formats, with audience/message planning, campaign organization,
  narration, Remotion production, asset provenance,
  and release QA guidance.
- [Appel a proprietaires — human guide](skills/appel-proprietaires/README.md) — owner call-out ad bundles
  built from one renter or buyer demand: a narrated 9:16 carousel video with burned-in
  French captions, plus the social copy for publishing.
- [Video avantage — human guide](skills/video-avantage/README.md) — feature and benefit
  explainer videos built entirely from generated actors, narration, and comparison
  cards, for when no listing photography exists.
- [Milestone — human guide](skills/milestone/README.md) — an existing celebration
  graphic turned into a scored 9:16 video post, on a cheap zoom path or a paid
  generated-motion path.
- [Visite POV — human guide](skills/visite-pov/README.md) — a live listing's real
  photos turned into a narrated 9:16 walkthrough with slow camera drift, a price
  and contact outro, and French captions for posting.
- [VSL — human guide](skills/vsl/README.md) — a video sales letter: a promise, the
  pains the viewer recognizes, how it works, objections answered, then the ask;
  a 16:9 version for the website and a 9:16 version for social.
- [Formation équipe — human guide](skills/formation-equipe/README.md) — staff
  training videos of a Roogo app feature from real captures, a cleaned narration
  and captions; every run ends with evidence-backed improvements for the skill.
- [Good PRD — human guide](skills/good-prd/README.md) — product requirements
  documents, one per ask, grounded in evidence from the code and data, with
  testable requirements, metrics and guardrails, kept as drafts until approved.

A skill is a set of instructions and supporting resources for an agent, not a
standalone video app. Start with each human guide for installation, requirements,
modes, example prompts, and review checkpoints; its `SKILL.md` is the agent-facing
operating contract.

The Roogo video formats are deliberately separate packages with explicit
boundaries, because choosing the wrong one wastes paid generation. Choose
`hyperreal-ads` for a story built around a customer situation. One renter or
buyer demand calling owners in is `appel-proprietaires`; a feature or benefit with no
photography to build from is `video-avantage`; an existing celebration graphic to
animate is `milestone`; a live listing with only photos is `visite-pov`; a sales pitch that persuades on the website and social is `vsl`; a training video for Roogo staff is `formation-equipe`.

Upstream of the video formats:

- [Video study — human guide](skills/video-study/README.md) — a video someone
  else made, measured frame by frame and in sound, broken into ten layers we
  keep, adapt or drop, filtered through a style profile that learns from every
  verdict.
- [Chansons Roogo — human guide](skills/chansons-roogo/README.md) — Suno songs
  and instrumentals for Roogo videos and events, written in a chosen artist mode.

## Social and ads

- [Social carousels — human guide](skills/social-carousels/README.md) —
  educational Instagram and Facebook carousels of 7 to 10 slides people save,
  rendered from one `carrousel.json`, with the French caption.
- [Publicités Meta — human guide](skills/pubs-meta/README.md) — paid Meta ads
  for one listing: strategy, French copy, posters and carousels from real
  photos, and the Ads Manager build left as drafts for the owner to publish.

## Design and product

- [Saucy artifacts — human guide](skills/saucy-artifacts/README.md) — taste
  for agent-made HTML pages: short, visual first, smooth motion, and a look
  invented for each subject.
- [Roogo mobile — human guide](skills/roogo-mobile/README.md) — selectors and
  quirks for automating the Roogo mobile app during development.

## Working habits

- [Logbook — human guide](skills/logbook/README.md) — the agent keeps each
  project's decisions, system notes, changelog, vocabulary and roadmap current
  in five `docs/` files, recording only what was decided, explained, shipped or
  committed to.
- [Nettoyage — human guide](skills/nettoyage/README.md) — the agent cleans up
  after itself: final output and what is needed for later changes go into one
  Downloads folder per conversation, everything else goes to the Trash.

## Product retention

Six principles for apps people come back to, one package each, plus an audit
that runs all six. Each one can review an existing app or be applied while
designing on a Claude Design canvas.

- [The Itch — human guide](skills/the-itch/README.md) — tie the app to the
  feeling that makes people open it; rewrite notifications to speak to it.
- [Lazy Thumb — human guide](skills/lazy-thumb/README.md) — count the steps to
  the core action and cut them toward one, within thumb reach.
- [Paved Path — human guide](skills/paved-path/README.md) — a sensible default
  for every decision, and the core action first on open.
- [Slot Machine — human guide](skills/slot-machine/README.md) — keep the real
  reward fresh between visits, with no gambling mechanics or fake scarcity.
- [Bottomless Pit — human guide](skills/bottomless-pit/README.md) — a next step
  for every dead end, and a clean ending when the job is done.
- [Piggy Bank — human guide](skills/piggy-bank/README.md) — stored value that
  makes each visit better than the last.
- [Retention Audit — human guide](skills/retention-audit/README.md) — all six
  in order, one scored report or one before/after design board.

## Quick start

Copy the package directory you want, for example `skills/voxplainer`, into your
configured Codex user skills directory, commonly `~/.codex/skills/voxplainer`. If it
already exists, compare and back up the existing copy before replacing it. Open a new
task and invoke the skill by name, for example:

```text
$voxplainer Create a French 60-second horizontal product explainer in Editorial
Motion. Audience: hotel managers. Explain why request approval is different
from payment. Use the verified evidence and brand assets I provide; do not
invent product states. Start with the script and storyboard only, without
paid generation. List missing inputs before production.
```

```text
$appel-proprietaires A client is looking for a shop on the Nora road, budget
50 000 FCFA a month, urgent. Start with the script and the music pick only, no
generation yet, and confirm the spelling of every place name with me.
```

See each package's usage guide for setup, modes, and review checkpoints.

## Project logbook

- [System](docs/SYSTEM.md) — how packages, production guidance, and validation work.
- [Decisions](docs/DECISIONS.md) — why we chose this structure and workflow.
- [Changelog](docs/CHANGELOG.md) — verified changes shipped to `main`.
- [Domain](docs/DOMAIN.md) — the vocabulary used in our skills and reviews.
- [Roadmap](docs/ROADMAP.md) — accepted work still to finish.

The logbook documents this skills repository, not the Roogo application's release
history. `logbook` is used to maintain these records; it is not bundled as a skill
in this repository.

## Validation

Use Python 3.10 or newer, PyYAML 6, FFmpeg (including ffprobe), Git and Bash:

```sh
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

CI runs the same package and executable checks and checks committed changes for
whitespace errors. Reference validation follows links from each `SKILL.md`, including
nested references; a disconnected reference cycle fails. When the Codex skill-creator tools
are installed, also run their `quick_validate.py` against each changed package.
Public behavioral review cases live in `tests/fixtures/voxplainer-review.md`; they
require judgment and are not represented as automatic rendering tests.

## License and voice configuration

The repository's original instructions and code use the [MIT License](LICENSE).
This license does not grant rights to Roogo trademarks, third-party media, or any
person's voice. Those assets retain their own rights and provider terms.

The named voice IDs are intentional Roogo configuration, not API keys or account
credentials. Publishing an ID does not make its voice available to every provider
account or grant permission to clone or use it. Validate access and usage rights
before generation; if a voice is unavailable, request an authorized alternative
instead of silently substituting one. Keep credentials and private access records
outside this repository.

Salif's reusable Cartesia choices are **Salif French** (`fr`) and **Salif English**
(`en`). Each narrated package carries its exact mappings in its own Cartesia
reference so copied packages remain self-contained. Select the language-matched
voice when requested; existing narrator defaults and paid-generation approvals
remain unchanged. See [Voxplainer](skills/voxplainer/references/cartesia.md),
[Appel a proprietaires](skills/appel-proprietaires/references/cartesia.md), and
[Video avantage](skills/video-avantage/references/cartesia.md).
