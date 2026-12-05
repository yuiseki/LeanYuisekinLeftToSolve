# Review of rectilinear-crossing-k28-M2

Mission: missions/M2-point-set-search.md
Mission hash: dc0f938f7c92be6ea91e4f8b4fdf0edd32319818f53fde21b27c7e33aff5b869
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read in the original, retrieved 2026-12-05:

- arXiv:1102.5065v2 (abstract https://arxiv.org/abs/1102.5065 and TeX
  source): the pseudolinear lower bound 7233 for n = 28 (Section 6 table).
- Leaps in Bounds `notes/rectilinear-crossing.md` at
  24de565069f4b826fc3807fa44330567146a90ed (raw.githubusercontent.com).

Not read: Aichholzer's archived point files, Chappell's rcn-records,
Cetina et al. arXiv:1009.4736, Fabila-Monroy and López arXiv:1403.1288.

## Findings

1. Openness: sound. See the review of M1: no set below 7234 at n = 28 is
   recorded in the LiB notes at 24de565, and a web search on 2026-12-05
   found no claim.

2. Source faithfulness: sound with one overstatement. Verified in the LiB
   notes: the annealing reached 7237 at n = 28; 3-fold symmetric annealing
   reached the optimum for 24, 27 and 30; "the 3-fold symmetric search with a
   fixed point or orbit structure for n = 26 and 28" is listed as not yet
   tried (supports structure (i)). But structure (iv) has been tried in
   part: the notes say the 29-point set minus a point gave 7250 before
   annealing and that the annealing from it "ended no better than fresh
   runs", and that removing the best point from the (n+1)-set was tried for
   30 <= n <= 99. So the Goal's "starting structures not tried before" is
   not accurate for (iv). Report (iv) as a repeat with a different local
   search, not as new. Not a mathematical defect.

3. Logical reduction: sound. An explicit 28-point set in general position with
   7233 crossings gives cr̄(K_28) <= 7233; with cr̄ >= cr̃ >= 7233
   (arXiv:1102.5065, Section 6, verified) this gives cr̄(K_28) = 7233. The
   mission correctly says that a failed search is evidence, not a proof of
   7234.

4. Hypotheses: sound. No hypothesis is a premise. The brief's H2 (optimal
   sets come from 27- or 30-point structures) only guides the choice of
   starts. A remark for interpreting results: a 7233 set need not contain
   an optimal 27-point subset. Averaging, sum over p of cr(P \ p) =
   (n - 4) cr(P) = 24 * 7233, so the mean 27-subset has 6199.7 crossings,
   above cr̄(K_27) = 6180. Structure (iii) is exact over one fixed 27-point
   set but heuristic as a search for 7233 sets; the report should say so.

5. Completeness and exactness: sound. Exact orientation tests and two
   independent counters (all-4-subsets convexity vs. triangle containment,
   cr = C(n,4) minus the number of non-convex 4-sets) are the right
   certificate. Structure (iii) is genuinely exhaustive for its stated scope:
   two placements of the new point in the same open cell of the arrangement
   of the C(27,2) = 351 lines give the same order type, hence the same count,
   so one point per cell (and none on a line) covers all extensions of that
   27-point set. Non-blocking: (a) "64/128-bit" tests need a stated bound on
   coordinate size (an orientation determinant of coordinates below 2^B fits
   in about 2B + 2 bits); the independent checker should use arbitrary
   precision integers, as LiB's did. (b) Name which optimal 27-point set(s)
   are used in (iii); optimal sets are not unique.

6. Computability and budget: sound. Stage 0 is defined (tasks 1 and 2, a short
   run of each structure, the exact cell count of (iii), moves per CPU-hour)
   and capped at 10 CPU-hours; larger runs need approval based on the pilot.
   The cell count of (iii) is at most 1 + 351 + C(351, 2) = 61,777, and each
   cell needs an O(n^2) or faster recount, so (iii) itself fits in the pilot.

## Required changes (if REVISE or REJECT)

None. Non-blocking: correct "not tried before" for structure (iv) (LiB
tried the 29-point set minus a point, 7250 before annealing); say that (iii)
is exact only over the chosen 27-point set(s) and name them; state the
coordinate bound behind the fixed-width orientation tests.
