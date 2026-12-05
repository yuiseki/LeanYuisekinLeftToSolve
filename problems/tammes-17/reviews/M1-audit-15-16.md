# Review of tammes-17-M1

Mission: missions/M1-audit-15-16.md
Mission hash: 335b60374a1c317c13d61144c121d90bdef9b6051a0a0a677edb3ec91dc62481
Reviewer: independent reviewer agent (Antigravity / agy), session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read: `missions/M1-audit-15-16.md`, dependent document
`problems/tammes-17/README.md`, and the prior review (`716e754`).

## Findings

1. Openness: sound. Correctly treats the 2026 Zenodo preprints for `N = 15`
   and `N = 16` as unrefereed claims requiring independent audit before relying
   on them or treating `N = 16` as settled.
2. Source faithfulness: sound. Names exact Zenodo DOIs
   (`doi:10.5281/zenodo.23450670`, `doi:10.5281/zenodo.23312436`), the GitHub
   repository `mt0-svg/tammes-15`, and Musin-Tarasov's `N = 13, 14` papers.
3. Logical reduction: sound. The audit classifies each claim as correct as
   stated, correct with repairable gaps, or incorrect with the failing step,
   and notes that the ledger updates if `N = 16` turns out to be open.
4. Hypotheses: sound. Tests H1 (whether the 2026 pipelines are correct and
   reusable) without assuming it.
5. Completeness and exactness: sound. Explicitly audits graph enumeration
   completeness against `N = 13, 14` controls, checks outward-rounding /
   exactness of numerical elimination, and requires an independent
   re-implementation of at least the graph enumeration step.
6. Computability and budget: sound. Stage 0 pilot (`<= 10 CPU-hours`) obtains
   the material and runs the `N = 13, 14` controls before estimating and
   requesting budget for `N = 15, 16`, with a clear paper-only fallback.

## Required changes (if REVISE or REJECT)

None.
