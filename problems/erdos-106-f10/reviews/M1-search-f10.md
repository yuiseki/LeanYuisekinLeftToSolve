# Review of erdos-106-f10-M1

Mission: missions/M1-search-f10.md
Mission hash: fcf198641ac2d36ba66d7d481e5c27c4eb325ade8779f1e93f791b99d60b1dac
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read, retrieved 2026-12-05:

- https://www.erdosproblems.com/106
- https://github.com/Sprite143/erdos-106-counterexample (README only)
- arXiv abstracts: https://arxiv.org/abs/2411.07274 (BKU24),
  https://arxiv.org/abs/2601.22163 (Singh).

Not read: the repository's code (`lp.py`, `bku.py`, `witness.py`),
arXiv:2511.02864 Section 35, Praton, Halász.

## Findings

1. Openness: sound. erdosproblems.com/106 (2026-12-05): "As noted above it
   is known that f(5) = 2. It is not known whether f(10) = 3." A web search
   on 2026-12-05 found no claimed resolution.

2. Source faithfulness: sound, with one imprecision inherited from the
   source. Verified: f(2) = 1 (Erdős), f(5) = 2 (Newman, personal
   communication), BKU24 determine all axis-parallel values
   g(k^2 + 2c + 1) = k + c/k for -k < c < k (so g(10) = 3), Singh's
   monotonicity of k(f(k^2 + 1) - k), and f(17) > 4 with sum
   2190452873/547596200 (README of the repository, which also says an
   extensive search at n = 10 found nothing and that `bku.py` matches all 26
   BKU values for n = 1..26). The imprecision: "for a fixed angle vector the
   problem is a linear program" (repository README, repeated in the brief).
   For fixed angles, containment is linear in centres and sides, but
   non-overlap of two squares is a disjunction (some separating direction
   among the edge normals, on one side or the other); the feasible set is a
   finite union of polytopes. It is an LP only after one separating
   direction and side is fixed per pair. The mission's task 2 does say
   "contact patterns", so the method is right; the report should state the
   LP formulation precisely.

3. Logical reduction: sound. An explicit packing with exact coordinates, side
   sum > 3, checked by two exact checkers, gives f(10) > 3 and settles the
   question in the negative. The mission is explicit that a failed search
   proves nothing (stop conditions; task 5 warns against reading "near 3" as
   "near the grid"). Remark: if f(10) > 3, then a packing with sum > 3 and
   some slack exists (shrink every square slightly), so every angle in an
   open set works and a grid of rational angles can find it in principle; so
   restricting angles to a grid loses nothing in principle, only in
   resolution.

4. Hypotheses: sound. The withdrawn H1 is explicitly not used; task 5 records
   the counterexample families (the 2 + 8 packing: two squares of side 1/2
   and eight of side 1/4, sum 1 + 2 = 3, checked by the reviewer).

5. Completeness and exactness: sound for a search mission. Exact certificates
   are required (rational or algebraic coordinates, separating-axis
   witnesses and exact clipping). Non-blocking: (a) exact LP solving with a
   tilted square needs rational cos and sin; say that angles are taken with
   rational cosine and sine (Pythagorean triples, as in the f(17) repository:
   cos t = 255/257, sin t = 32/257), or that algebraic numbers are handled
   exactly. (b) Task 2 enumerates "contact patterns", which cannot be
   exhaustive (up to 8 separating choices per tilted pair, 45 pairs); the
   report should describe the sampled patterns, not call the enumeration
   complete. (c) Restricting to 1 to 3 tilted squares is a search choice and
   should be reported as such.

6. Computability and budget: sound. Stage 0 (task 1 and a small slice of task
   2, report LP solves per CPU-hour and coverage) is defined and capped at
   10 CPU-hours; further runs are gated on approval, and the mission says
   explicitly that no budget figure in it is a prior estimate.

## Required changes (if REVISE or REJECT)

None. Non-blocking: state that the LP is defined for fixed angles and a fixed
separating direction per pair; require rational cos and sin (or exact
algebraic handling) for tilted squares; describe the coverage of contact
patterns honestly as sampled.
