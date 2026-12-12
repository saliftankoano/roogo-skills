# The style profile: how suggestions become ours

The profile is one note, kept outside the skill, that every study reads
first and updates last. It is the skill's memory of our taste. The skill
package stays generic; the profile is where the brand lives.

## What it holds

1. **House rules (links only).** Pointers to the maintained standards. Never
   copy rules into the profile: copies go stale.
2. **Our baseline.** One row per video of ours that was measured with this
   skill's scripts: format, date, and the same numbers a study reports. This
   is what "we do" means in a study.
3. **Verdict ledger.** One row per recommendation ever made:
   date, video studied, layer, the recommendation in one line, the verdict
   (accepted, adapted, rejected), and the user's own words. Newest first.
4. **Patterns.** What the ledger adds up to: "we lean toward" and "we lean
   away from", each citing the ledger rows behind it.
5. **Open questions.** Things a study raised that only a test will settle.

## Rules for updating it

- **Record every verdict the turn it is given**, in the user's words. No
  verdict, no row: silence is not acceptance.
- **A pattern needs two verdicts that agree**, or one statement the user
  clearly made as a standing rule ("never", "always", "from now on"). One
  rejection of one idea in one video is a data point, not a law.
- **Label what is yours.** A pattern is the agent's reading of the ledger;
  write it as such. Only the user's quoted words are the user's.
- **Patterns can be overturned.** When a new verdict contradicts a pattern,
  keep both rows, rewrite the pattern to fit the evidence, and note the date.
- **A standing rule graduates.** When a pattern has become a rule the whole
  team should follow, propose it for the maintained standards note. It only
  moves there when the user approves; then the profile links to it.
- **Add to the baseline when we publish.** A video built from a study, once
  approved, gets measured and added, with a link to the study it came from.
  This closes the loop: did we actually move toward what we chose?
- **Keep it short.** When the ledger passes about 60 rows, fold the oldest
  rows that are fully covered by a pattern into a count on that pattern.

## How a study uses it

- "We do" in each layer comes from the baseline, with numbers.
- A recommendation that matches a "lean toward" pattern says so. One that
  runs into a "lean away" pattern is dropped, unless this video gives new
  evidence, in which case it is presented as a deliberate re-test.
- The one stretch recommendation per study is exempt from the patterns by
  design, and labelled.

## Template

```markdown
---
type: "working-record"
status: "agent-maintained; verdicts are the user's, patterns are the agent's reading"
last_reviewed: "<date>"
tags: ["marketing", "video", "style-profile"]
---

# Video style profile

Read first and updated last by the `video-study` skill.

## House rules
- <links to the maintained standards>

## Our baseline
| Video | Format | Measured | Cuts/min | Median shot | Words/min (talking) | Pauses/min | Pause share | Words/phrase | Pause after sentence | LUFS | Bed under voice |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Verdict ledger
| Date | Video studied | Layer | Recommendation | Verdict | In the user's words |
|---|---|---|---|---|---|

## Patterns (agent's reading of the ledger)
### We lean toward
### We lean away from

## Open questions
```
