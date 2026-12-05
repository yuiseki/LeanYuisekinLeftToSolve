# Review of <mission-id>

Mission: missions/<mission-stem>.md
Mission hash: <output of `python3 scripts/check_ready.py hash <mission.md>`>
Reviewer: <agent or person, model and session if an agent; must differ from the mission's author>
Date: <YYYY-MM-DD>
Verdict: <APPROVE | REVISE | REJECT>

## Scope of the review

<What was read: the mission, the brief, the cited sources (with versions).
What was not read.>

## Findings

For each point below: verdict (sound / defect / not applicable) and the
reasoning. A bare "pass" is not a review.

1. Openness: is the problem still open as of the review date, by the
   sources cited?
2. Source faithfulness: do the stated facts (bounds, theorems, statuses)
   match their sources?
3. Logical reduction: does the success condition really imply the claimed
   conclusion, in both directions where a relaxation or auxiliary class is
   used?
4. Hypotheses: is any unproved hypothesis used as a premise? Was it tried
   against simple counterexamples?
5. Completeness and exactness: are enumerations provably complete, are
   certificates of the right kind (exact integer vs relaxation, encoding
   completeness for SAT), is an exact value certified rather than an
   approximation?
6. Computability and budget: is the Stage 0 pilot well defined and within
   10 CPU-hours, and are larger runs gated on its measurements?

## Required changes (if REVISE or REJECT)

<Numbered list.>
