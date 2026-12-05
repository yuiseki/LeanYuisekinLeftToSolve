# Status

## Mathematical status

Open: 7233 <= cr̄(K_28) <= 7234 (2026-12-05; sources in README).

## Our progress

| Date | Event |
|---|---|
| 2026-12-05 | Brief written; missions M1 to M3 drafted; state READY. |
| 2026-12-05 | M1–M3 revised after PR #1 audit to DRAFT (awaiting independent review); ledger state INVESTIGATING. |
| 2026-12-05 | PR #1 merged; the Audit Agent re-reviewed M1 to M3 (all APPROVE, READY). |
| 2026-12-05 | M0 (common Lean foundations, new library LeanGeometricGraphTheory) drafted; DRAFT, awaiting the Audit Agent. |
| 2026-12-05 | Audit Agent: M0 REVISE (PR #3). M0 revised (acyclicity, isomorphism, one-direction reductions, library boundaries, milestones A to C); DRAFT, back to the Audit Agent. |
| 2026-12-05 | Audit Agent: M0 APPROVE (PR #4, READY). Proof Agent completed Milestone A in `LeanGeometricGraphTheory` (`fe321d2`); Audit Agent independently verified and accepted Milestone A ([audit record](../../docs/audits/2026-12-05-k28-m0-milestone-a-audit.md)). Milestones B and C unstarted. |
| 2026-12-05 | Proof Agent completed Milestone B (`UpperBound 28 7234` from Aichholzer's `best028.asc`) in `LeanGeometricGraphTheory` (`d0a98fb`); Audit Agent independently verified and accepted Milestone B ([audit record](../../docs/audits/2026-12-05-k28-m0-milestone-b-audit.md)). Milestone C unstarted. |

## Mission dependencies (reorganized 2026-12-05)

Recorded here rather than in README.md or in M1 to M3, because editing those
files would invalidate the Audit Agent's approvals (their hash covers the
mission and the brief). The Audit Agent may fold this into the brief and
the missions in a later reviewed revision.

| Mission | Can start | Needs M0 for | M0 parts used |
|---|---|---|---|
| [M0](missions/M0-foundations.md) foundations | after the Audit Agent approves it | - | - |
| [M1](missions/M1-pseudolinear-7233.md) pseudolinear 7233 | now (Stage 0 pilot, independent of M0) | turning "no abstract order type with vector b" into `LowerBound 28 7234`; M1 must show its encoding accepts every acyclic uniform order type of M0 (or a superset with a proved reduction from point sets) | milestone A (items 2 to 5), milestone C |
| [M2](missions/M2-point-set-search.md) point-set search | now (Stage 0 pilot, independent of M0) | checking a 7233 point set in Lean, and equality with the lower bound | milestone B machinery, milestone C |
| [M3](missions/M3-kedge-lower-bound.md) k-edge program | now for the paper work; its task 1 (the forced vector b) is formalized by M0 item 4 | stating a new inequality for point sets so that it enters the uniqueness lemma | milestone A (items 4, 5), milestone C |

All reductions go from point sets to combinatorial objects; nothing in the
other direction (realizability) is needed (M0, "Scope").

Rule: no claim that cr̄(K_28) is resolved is made until the conclusion is a
Lean theorem over M0's definitions, equivalent to the Leaps in Bounds
`LowerBound` / `UpperBound` statements, with only the standard axioms.
Computational results of M1 and M2 before that are reported as results
with certificates, not as a resolution.
