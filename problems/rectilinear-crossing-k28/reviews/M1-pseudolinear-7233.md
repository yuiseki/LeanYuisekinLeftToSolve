# Review of rectilinear-crossing-k28-M1

Mission: missions/M1-pseudolinear-7233.md
Mission hash: 948c7c2b2ffd836ec7d357ed93857b862a33f5298ee83c93f0187f381dde05df
Reviewer: independent reviewer agent (Antigravity / agy), session of 2026-12-05; not the mission's author
Date: 2026-12-05
Verdict: APPROVE

## Scope of the review

Read: `missions/M1-pseudolinear-7233.md`, dependent documents
`problems/rectilinear-crossing-k28/README.md` and
`problems/rectilinear-crossing-k28/approaches.md`, and the prior review
(`716e754`).

## Findings

1. Openness: sound. `7233 <= cr̄(K_28) <= 7234` remains open as of 2026-12-05
   across Leaps in Bounds (`24de565`), TheoremDB P2800, and the literature.
2. Source faithfulness: sound. Correctly cites Ábrego et al. (`arXiv:1102.5065`),
   Goodman-Pollack allowable sequences, Aichholzer-Krasser order types, and
   Leaps in Bounds `best028.asc`.
3. Logical reduction: sound. Explicitly separates the asymmetric outcomes:
   - UNSAT for 7233 allowable sequences + `cr̃(K_28) >= 7233` + `cr̃ <= cr̄ <= 7234`
     implies `cr̄(K_28) = 7234`.
   - A single stretchable 7233 drawing settles `cr̄(K_28) = 7233`, whereas a
     single non-stretchable drawing settles nothing without exhaustive
     enumeration (explicitly deferred to a separate mission).
   Non-blocking note: in Task 1–2, verify explicitly that every `(<= k)`-edge
   lower bound used to filter candidate vectors holds for *all* allowable
   sequences (pseudolinear drawings), not only realizable point sets.
4. Hypotheses: sound. Does not assume any unproven structural hypothesis as a
   proof premise.
5. Completeness and exactness: sound. Recognizes that DRAT/LRAT checking alone
   certifies only CNF unsatisfiability, and requires a written equisatisfiability
   proof (including symmetry breaking/pruning), small-`n` reproductions, and a
   second independent encoder.
6. Computability and budget: sound. Stage 0 pilot (`<= 10 CPU-hours`) covers
   Tasks 1, 2, 5 and timing on one candidate vector before any budget request.

## Required changes (if REVISE or REJECT)

None.
