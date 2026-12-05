# Mission erdos-106-f10-M2: towards a proof that f(10) = 3

Problem: [erdos-106-f10](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: READY. Approved in [../reviews/M2-proof-f10.md](../reviews/M2-proof-f10.md)
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Determine whether a proof of f(10) <= 3 is within reach, starting from the
literature (Newman's f(5) = 2, BKU24, Praton, Singh), and develop the most
promising line into a proof sketch with explicit lemmas.

## Repository

The same repository as M1 (directory `proof/`), Markdown and, once lemmas are
stable, a Lean project.

## Background to read first

- [../README.md](../README.md), [../approaches.md](../approaches.md).
- BKU24 arXiv:2411.07274; Praton arXiv:math/0504341; Singh arXiv:2601.22163.

## Tasks

1. Literature: locate any written account of Newman's f(5) = 2 and any upper
   bound for f(10) better than sqrt(10). Record exact citations.
2. Study why the f(17) construction works (a tilted square wedged between
   two corners in a hole of a near-optimal axis-parallel packing), and state
   explicitly whether that mechanism is available at n = 10, for every
   family of packings with sum 3 (the grid plus a vanishing square, the
   2 + 8 families, and any others found), not only near the 3 x 3 grid.
3. Do not use the brief's H1: it is false (two squares of side 1/2 and
   eight of side 1/4 give sum 3 far from the grid; see ../README.md). First
   classify, as far as you can, the packings of 10 squares with sum exactly
   3, starting from axis-parallel ones. If you propose a replacement
   stability statement covering all of them, state it precisely, try to
   break it with small explicit constructions and M1's data before relying
   on it, and label it as a hypothesis until proved.
4. Do not use the brief's H2 as written: the axis-parallel value is 3,
   equal to the target, so there is no slack to absorb a loss, and the loss
   from replacing a wedged tilted square is positive (the f(17)
   construction is such a case). Instead, state with explicit quantifiers a
   paired hypothesis before trying to prove it: (a) a loss estimate, for
   every packing with tilted squares, comparing it with an axis-parallel
   packing that leaves the corresponding hole; and (b) a deficiency
   (stability) estimate showing that an axis-parallel packing of 10 squares
   that leaves such a hole has sum below 3 by at least that loss. Say what
   about n = 10, as opposed to n = 17, would make (b) dominate (a). Then try
   to prove or refute it.
5. Write the result as a list of lemmas with proofs or with the precise gap.
   Mark each lemma proved, conjectured, or refuted.

## Mathematical success condition

A complete proof of f(10) <= 3, or a precise identification of the missing
lemma with evidence (numerical or structural) for or against it.

## Verification

A written proof checked by a second agent working independently; for any
numerical step, an exact certificate.

## Stop conditions

- If the literature shows the problem reduces to something known to be hard
  (e.g. it is equivalent to a still-open structural statement), stop and
  report.
- If every proof route found depends on an unproved hypothesis, stop and
  report the hypothesis and the evidence for and against it; do not present
  a conditional argument as a proof.
- Numerical work: Stage 0 pilot of at most 10 CPU-hours; more only with the
  requester's approval based on the pilot.

## Reporting

Commit SHAs, the lemma list, citations, status line for ../status.md.

## Constraints

As in M1.
