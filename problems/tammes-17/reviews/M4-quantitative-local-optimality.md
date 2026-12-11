# Review of tammes-17-M4

Mission: missions/M4-quantitative-local-optimality.md
Mission hash: aec3f43a8173a26c74124dcbf300375a60e121493183b67243000a3d80277a82
Reviewer: OpenAI ChatGPT (GPT-6.2), independent audit of 2026-12-08 (recorded at requester's direction; not the mission's author)
Date: 2026-12-08
Verdict: APPROVE

## Scope of the review

Audited revised `missions/M4-quantitative-local-optimality.md` (`LeanYuisekinLeftToSolve` commit `a76527287835a4ce5225a41bf3cb2b05fcf8b467` and `TammesContactGraphs` commit `7db06b2a8f3648ca4dc3bfd6da4e197da35a3993`), superseding the prior 2026-12-07 `REVISE` review on hash `edd3461d8c0741a840a220778f27c7ebfa0c95249ecf28946a857987bb7808e5`.

## Findings

1. Openness & role discipline: sound. Quantitative local optimality around Danzer's configuration `X_D` closes neighborhoods around `X_D` without conflating local optimality with global optimality of `T(17)`.
2. Explicit hypotheses & edge-count caveat: sound. Revised M4 adds `E.Nonempty` and `0 < w_min < 1` explicitly. Implementation note from audit: the normalized weights together with `0 < w_min < 1` force `|E| ≥ 2` when all edge weights obey `w e = 1` vs `∑ w = 1`, or in general theorems `|E| = 1` and `2 ≤ |E|` should be handled explicitly cleanly in Lean (no change to approved mathematical success conditions required).
3. Symmetry distinctions: sound. Separates fixed-label `SO(3)`, fixed-label `O(3)`, permuted `SO(3) × S_17`, and permuted `O(3) × S_17`, accounting for Danzer's `C_{2v}` mirror invariance.
4. Conservative isolation & rational constants: sound. Uses conservative explicit radius `r = min(1, κ / 2)` grounded on `‖v‖_2 ≥ (√3 / 2) ‖u‖_2` and quadratic remainder `-((1 + u_D) / 2) ‖u‖_2^2`; where theoretical formulas involve irrational quantities (`√|E|`, `κ`), certifying a positive rational lower bound cleanly constructs a verified rational radius `r > 0`.
5. Mandatory global-search bridge: sound. Requires an explicit Gram-matrix or pinned-box bridge into `SO(3) × S_17` / `O(3) × S_17` congruence as a blocking success condition.
6. Computability & verification: sound. Prioritizes rational/interval residual stresses (`η > 0`) and interval/matrix-inequality spectral bounds (float SVD used only to generate candidate certificates) under standard axioms, shared `app-tammes17research.slice` limits, and negative unit tests.

## Required changes (if REVISE or REJECT)

None.
