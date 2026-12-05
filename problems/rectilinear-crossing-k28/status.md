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

## Mission dependencies (reorganized 2026-12-05)

Recorded here rather than in README.md or in M1 to M3, because editing those
files would invalidate the Audit Agent's approvals (their hash covers the
mission and the brief). The Audit Agent may fold this into the brief and
the missions in a later reviewed revision.

| Mission | Can start | Needs M0 for | M0 parts used |
|---|---|---|---|
| [M0](missions/M0-foundations.md) foundations | after the Audit Agent approves it | - | - |
| [M1](missions/M1-pseudolinear-7233.md) pseudolinear 7233 | now (Stage 0 pilot, independent of M0) | turning a "no vector-b chirotope" result into a Lean theorem `LowerBound 28 7234` | tasks 1 (chirotopes), 4 (uniqueness of b), 5c (7233), 6 (M1 interface) |
| [M2](missions/M2-point-set-search.md) point-set search | now (Stage 0 pilot, independent of M0) | checking a 7233 point set in Lean, and equality with the lower bound | tasks 3 (kernel crossing count), 5c, 6 (M2 interface) |
| [M3](missions/M3-kedge-lower-bound.md) k-edge program | now for the paper work; its task 1 (the forced vector b) is formalized by M0 task 4 | stating any new inequality so that it plugs into the uniqueness theorem | tasks 4, 5, 6 (M3 interface) |

Rule: no claim that cr̄(K_28) is resolved is made until the conclusion is a
Lean theorem over M0's definitions, equivalent to the Leaps in Bounds
`LowerBound` / `UpperBound` statements, with only the standard axioms.
Computational results of M1 and M2 before that are reported as results
with certificates, not as a resolution.

