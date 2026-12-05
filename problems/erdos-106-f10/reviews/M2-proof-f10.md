# Review of erdos-106-f10-M2

Mission: missions/M2-proof-f10.md
Mission hash: 9aba043f21f783712720b63a57e9b7021e6062684ea552e033e9f7942058328b
Reviewer: independent reviewer agent (Claude Opus 5.5, claude-opus-5-5), Claude Code subagent session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: REVISE

## Scope of the review

Read: the mission (repository commit 985e0c8), the problem's README.md,
statement.md, literature.md, approaches.md, status.md, AGENTS.md (section
"Mission review and READY") and templates/mission-review.md.

Sources read, retrieved 2026-12-05: https://www.erdosproblems.com/106;
https://github.com/Sprite143/erdos-106-counterexample (README);
https://arxiv.org/abs/2411.07274 and https://arxiv.org/abs/2601.22163
(abstracts only).

Not read: the full texts of BKU24, Praton (math/0504341), Singh; any source
for Newman's proof.

## Findings

1. Openness: sound. erdosproblems.com/106 on 2026-12-05 says it is not known
   whether f(10) = 3; no claimed resolution found by a web search the same
   day.

2. Source faithfulness: sound. Newman's f(5) = 2 is attributed by
   erdosproblems.com to a personal communication to Erdős (no published proof
   is cited there, consistent with the brief). BKU24's abstract restricts to
   axis-parallel squares; erdosproblems.com states the general formula for g.
   The f(17) repository says no published upper bound other than
   Cauchy-Schwarz is known for unrestricted f (its own statement; not
   independently verified). The Cauchy-Schwarz bound
   f(10) <= sqrt(10) is correct.

3. Logical reduction: defect in H2, which task 4 asks the agent to prove. H2
   reads: "replacing a tilted square by the largest axis-parallel square in
   its hole loses at most a computable amount, and the axis-parallel bound
   has enough slack at n = 10 to absorb it". There is no slack: the
   axis-parallel bound is g(10) = 3, exactly the target. Replacement gives an
   axis-parallel packing with sum <= g(10) = 3, hence original sum <= 3 + loss,
   which proves f(10) <= 3 only if the loss is 0. The loss is positive for
   any genuinely tilted square that is wedged (the f(17) construction is
   exactly a positive loss: 0.173246... tilted against 0.173122...
   axis-parallel in the same hole). So H2 as stated is either vacuous or
   false and cannot be the target of a proof. A coherent version needs a
   stability (deficiency) form of the axis-parallel result: for example,
   "an axis-parallel packing of 10 squares that leaves a hole of a given
   shape has side sum at most 3 - h(hole)", together with a loss estimate
   L(tilted square, hole) and the inequality L <= h. The mission must state
   such a replacement precisely, and it must use something specific to
   n = 10, since at n = 17 exactly this kind of argument fails.

4. Hypotheses: sound apart from point 3. The mission handles the withdrawn H1
   well: it forbids its use, gives the 2 + 8 counterexample (checked by the
   reviewer: two squares of side 1/2 tiling [0,1] x [0,1/2] and eight of side
   1/4 tiling [0,1] x [1/2,1], sum 3), asks for any replacement stability
   statement to be tested against explicit constructions and M1's data, and
   forbids presenting conditional arguments as proofs. A further family for
   task 3 (reviewer's example): one square of side 1/2 in each of two
   quadrants and four squares of side 1/4 in each of the other two, also 10
   squares with sum 3; equality cases are numerous, which supports the
   mission's demand for a classification.

5. Completeness and exactness: sound. Verification asks for an independent
   second check and exact certificates for numerical steps. Remark for the
   statement: the 2 + 8 packing shows that f(10) >= 3 is attained with all
   sides positive, so the convention on degenerate squares does not matter
   at n = 10 (statement.md's caveat can be resolved).

6. Computability and budget: sound. The mission is mainly literature and
   proof; numerical work has a 10 CPU-hour Stage 0 and an approval gate. The
   Stage 0 content is loosely defined ("numerical work"), acceptable here
   because the mission is not compute-driven, but the agent should report
   what numerical checks it ran and their cost.

## Required changes (if REVISE or REJECT)

1. Rewrite H2 (in the mission's task 4; the brief's wording should match) so
   that it is not vacuous: the axis-parallel bound g(10) = 3 has no slack,
   so the hypothesis must pair a loss estimate for replacing tilted squares
   with a deficiency (stability) estimate for axis-parallel packings that
   leave the relevant hole, and must say what about n = 10 (as opposed to
   n = 17) makes the deficiency dominate. State it as a hypothesis with
   quantifiers before attempting it.
2. In task 2, require an explicit statement of why the f(17) mechanism (a
   tilted square wedged between two corners in a hole of a near-optimal
   axis-parallel packing) is or is not available at n = 10, including
   packings that are not near the 3 x 3 grid (for example the 2 + 8 family),
   since replacement arguments must cover all of them.
