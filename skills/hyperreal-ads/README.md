# Hyperreal Ads

Turn a real customer problem into a short, believable social ad. The agent
can compare ideas, write a shootable script, direct a performance, finish
an edit or repair an existing spot.

```text
Audience → ideas → visual storyboard → your approval → generation → edit
```

## Review the storyboard

![Six illustrated vertical shots from a conversation, with timings and acting notes.](assets/storyboard.svg)

Before generating video, the agent shows you a numbered board with the
timing, dialogue, action, ending and estimated cost. Ask for a change by
panel number or approve the board and budget together. The agent waits for
your approval before generating even a test clip. See [the review process](references/storyboard.md).
This example uses six panels. A one-shot product demo might need only three
drawings to show the action.

## Start in Codex or Claude Code

Copy this complete folder into your local skills directory under the name
`hyperreal-ads`. Use `~/.codex/skills/` for Codex or `~/.claude/skills/` for
Claude Code. Start a fresh session. The same [instructions](SKILL.md) serve both.
No provider account is needed to develop an idea.

```text
$hyperreal-ads We want renters in Ouaga to discover a 3D tour.
Compare three angles and write the best one in natural French. Script only.
```

```text
/hyperreal-ads Fais une pub pour les propriétaires qui vivent loin.
On a une vraie capture de la fiche du bien. Trouve une idée qui fonctionne
sans dialogue. Prépare le découpage et le budget.
```

```text
$hyperreal-ads This shot feels fake. Find where the motion breaks
and recut the existing take without spending anything.
```

## What to supply and expect

Share the audience, offer, available footage or proof, intended action,
constraints and budget if known. The agent picks a treatment suited to the
viewer. See [how it chooses](references/concepts.md) and [sample scenes](references/direction.md).
It can work from an existing shoot. Generation needs authorized provider
access and an agreed cost. For Roogo on fal.ai, install the separate
`fal-roogo` helper. The package includes no media, credentials or licensed voices.

A full production delivers the approved storyboard, master and editable project, caption files
where applicable, posting copy, technical checks and cost summary.
The optional [edit template](assets/StoryAd.tsx) uses React, Remotion 4 and
@remotion/media. The optional [review tool](scripts/review.py) needs Python
3.10+, FFmpeg and ffprobe. See [setup and checks](references/finish.md).
Review acting and physics by watching the cut. Nothing is published by the skill.
