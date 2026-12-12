# Improving this skill

The style profile improves the advice. This step improves the tool: its
scripts, instructions and checks. Every run ends with it.

## What counts as a candidate

A change to this skill that would have made this run more accurate, faster
or cheaper, backed by something that **happened in this run**: a wrong cut
count you had to correct by eye, a pause the score missed, a download that
failed, a layer you could not describe with the tools given, a correction
from the user.

Not candidates: taste (that goes in the style profile), rewording, ideas
without evidence.

## Format

```markdown
### 1. <short title>
- **Gap:** what the skill does or fails to say today, and what went wrong.
- **Evidence:** the command and its output, the measurement, the frame, or
  the user's words from this run.
- **Proposed change:** the exact edit and the file it belongs in.
- **Expected effect:** what improves next run and how we would know.
- **Confidence:** high, medium or low, and why.
```

Rank by expected effect; three strong candidates beat ten weak ones. If
there is none, say "No candidate this run" and give the evidence the skill
held up (cut count matched the sheets, transcript matched the captions, no
correction from the user).

## What happens next

The user accepts, changes or rejects each one. Accepted changes are made in
the skill's source (the skills repository once this skill is published
there, the installed copy until then), and each adds one line to
[journal-des-lecons.md](journal-des-lecons.md). When a new rule replaces an
old one, remove the old one in the same change.
