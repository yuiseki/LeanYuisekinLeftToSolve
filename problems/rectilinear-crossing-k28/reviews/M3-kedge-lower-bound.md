# Review of rectilinear-crossing-k28-M3

Mission: missions/M3-kedge-lower-bound.md
Mission hash: a29dcf609e07593c27712aefb226c8aa8f31f6d797249832be5aa450bb8183d8
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: REVISE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read in the original, retrieved 2026-12-05: arXiv:1102.5065v2
(https://arxiv.org/abs/1102.5065 and its TeX source): Inequality (lower),
Identity (crossingsvsksets), Theorem 1 (Central Theorem), Theorem
"recursive", Section 6. LiB `notes/rectilinear-crossing.md` at 24de565.

Not read: Cetina et al. arXiv:1009.4736 (3-decomposability), Aichholzer,
García, Orden, Ramos (2007), the Aichholzer-Krasser order type papers.

## Findings

1. Openness: sound (as for M1 and M2: nothing newer than 7233 <= cr̄ <= 7234
   found on 2026-12-05).

2. Source faithfulness: sound. The pseudolinear bound 7233 is in the
   Section 6 table of arXiv:1102.5065v2, and the inequalities it uses are
   proved there for allowable sequences. The author list "Aichholzer,
   García, Orden, Ramos" matches the source of Inequality (lower) cited in
   the paper as [AGOR].

3. Logical reduction: sound in direction, but the mission misdescribes its own
   core object. The stop condition (a pseudolinear 7233 drawing kills
   every inequality valid for pseudolinear drawings) is correct. What the
   mission does not see: with the known bounds the "integer program" of task
   1 is trivial and has a unique optimum. The constraints are independent
   lower bounds E_{<=k} >= b_k with integer b_k, the objective
   sum_{k=0}^{12} (25 - 2k) E_{<=k} - 2457 has positive coefficients, and
   (reviewer's recomputation, integer arithmetic)

   b = (3, 9, 18, 30, 45, 63, 84, 108, 135, 167, 205, 249, 314)

   gives exactly 7233. So the optimum is 7233 and the only optimal vector
   is b. The goal "an inequality violated by every optimal vector" is the
   same as "prove that no 28-point set (or allowable sequence) has
   (≤k)-edge vector b". That is M1's question with only a proof (not a
   search) allowed, and the mission should say so and share M1's
   findings. The rigidity of b is a resource: for example Theorem 1 of the
   paper forces s(12, π) = s(13, π) = 0 for every halfperiod π (see the
   review of M1), and b forces a triangular hull and exactly 64 halving
   lines.

4. Hypotheses: sound. No unproved hypothesis is a premise, and the
   verification section requires each new inequality to state the class it
   holds for. One point needs to be explicit in task 3: the order type
   database for up to 11 points lists realizable order types; abstract
   (pseudolinear) order types include non-realizable ones from 9 points on.
   Inequalities derived from the database by exhausting realizable
   configurations of 9 to 11 points hold only for point sets; that is
   allowed, but the derivation must say so (the "uses realizability"
   clause).

5. Completeness and exactness: sound as written, over-engineered for task 1.
   The mission rightly refuses LP duals as certificates for integer claims.
   For the known bounds no exact branch and bound is needed: the
   two-line argument of point 3 (positive coefficients, independent integer
   lower bounds) is a complete written proof of "the optimum is 7233 and the
   optimal vector is unique". Exact ILP machinery becomes relevant only after
   coupling constraints are added (for example E_{<=k} - E_{<=k-1} >= 2k + 3,
   or inequalities derived in task 3); the mission should say that the
   certificate requirement applies then.

6. Computability and budget: defect. The stop conditions say "Stage 0 pilot
   of at most 10 CPU-hours" but do not say what Stage 0 consists of, unlike
   M1 and M2. Task 3 includes potentially huge work (all order types of
   11 points: the Aichholzer-Krasser count is about 2.3 * 10^9, from
   memory, not re-verified here), so the pilot must be defined and the
   11-point enumeration must be explicitly behind the approval gate.

## Required changes (if REVISE or REJECT)

1. Define Stage 0: for example tasks 1 and 2 (now almost immediate) plus a
   timing of inequality derivation from order types of at most 9 or 10
   points, with a measured extrapolation; put any use of the 11-point
   database behind the requester's approval.
2. State in task 1 that, with the known bounds, the optimum 7233 is attained
   only by b = (3, 9, 18, 30, 45, 63, 84, 108, 135, 167, 205, 249, 314) (to be
   re-derived by the agent), so that the task becomes "show that b is not the
   (≤k)-edge vector of any 28-point set", and relate this explicitly to M1.
3. Say that the exact integer certificate requirement applies once coupling
   constraints are added; for independent lower bounds a written argument
   suffices.
4. In task 3, say that inequalities derived from the realizable order type
   database for 9 or more points hold only for point sets and must be
   labelled as using realizability.
