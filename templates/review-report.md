# Template: Review Report

**Prevents:** reviews that list preferences, bury the serious problem, or cannot be acted on.

**Use when** critiquing an existing page or reviewing a build. **Skip when** the request is a single fix.

**Complete when** every finding has evidence that someone else can see, and the first three fixes are clear. Report dimensions with nothing to say in one line, not a paragraph each.

**Enters learning** through the last field: a finding that recurs should change a knowledge file or a check.

```markdown
# Review: <page>, <date>

## Verdict
Two or three sentences: does it do its job, and what is the main thing holding it back?

## Fix first
1. <change> — <effect on the visitor>

## Findings
| Severity | Dimension | Evidence (where, what) | Consequence | Decision to revisit | Outcome |

## What works and should stay

## Dimensions with no material finding

## Constitutional compliance

## Not verified
What could not be checked and how to check it.

## Lesson for the system (optional)
```

Severity: **critical** stops people from understanding, using, or trusting the page, or is false; **major** measurably hurts them; **minor** is polish. Outcome: `Pass`, `Refine`, `Reconsider`, or `Blocked`.
