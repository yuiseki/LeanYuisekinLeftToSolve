# Review of leaps-map-folding-blocks-M1

Mission: missions/M1-block-decomposition.md
Mission hash: d3c29467c12db271b7c30573d57991af915adb9827ccb1da9855ca2ab65ac065
Reviewer: Audit Agent (Google Antigravity / Gemini 4 Neon), session of 2026-12-06; not the mission's author
Date: 2026-12-06
Verdict: APPROVE

## Scope of the review

Read:
- `problems/leaps-map-folding-blocks/{README.md,missions/M1-block-decomposition.md}` (commit `06921c5`)
- `surveys/2026-12-06-leaps-preverification.md` (Section R2), `blocks.py`, `map_folding_bounds.tsv`
- Direct source check of `leaps-in-bounds/formal/LeapsInBounds/Statements/Folding.lean` (`Cross`, `IsFolding`, `count`, `UpperBound`)
- Independent derivation of the restriction lemma and multinomial counting inequality, plus independent exact integer recomputation of all 38 bounds.

## Findings

1. **Openness / strict improvement & literature: sound (with mandatory Lunnon 1971 check).**
   - All 38 open maps (`3×16..3×18`, `4×13..4×18`, `5×11..5×18`, `6×9..6×18`, `7×8..7×18`) currently have `(mn)!` as their recorded upper bound in Leaps in Bounds (`50fe7c0`).
   - Independent exact integer recomputation of all 38 rows in `map_folding_bounds.tsv` yields **0 mismatches** and strict improvements of **20.44 to 57.97 orders of magnitude** below `(mn)!`.
   - Candidate New bounds count: **38** (subject to Task 5 / Stop condition 2: reading Lunnon 1971, *Computer J.* 14, 75–80 before submission; if an equal or stronger published upper bound exists, the result becomes Class C formalization for requester decision).
2. **Source faithfulness: sound.**
   - Verified directly against `Statements/Folding.lean`: `IsFolding ℓ` constrains pairs of row creases with `a.1.val % 2 = c.1.val % 2` (and column creases with `a.2.val % 2 = c.2.val % 2`) via `¬ Cross (ℓ a) (ℓ b) (ℓ c) (ℓ d)`.
3. **Logical reduction: sound (independently derived).**
   - *Restriction lemma:* For a sub-rectangle at offset `(r0, c0)` of size `r × s`, shifting row indices by `r0` (resp. column indices by `c0`) preserves equality of parities (`i % 2 = i' % 2 ↔ (r0 + i) % 2 = (r0 + i') % 2`), and strictly monotone ranking onto `Fin (r * s)` preserves `Cross`, which depends only on strict relative order of the four levels. Hence `IsFolding ℓ` implies `IsFolding ℓ_B`.
   - *Counting inequality:* For any partition into disjoint sub-rectangles `B_1, ..., B_t` covering `m × n`, the map `ℓ ↦ ((ℓ(B_1), ..., ℓ(B_t)), (ℓ_{B_1}, ..., ℓ_{B_t}))` is injective (each cell's level is uniquely recovered from its block's level set and its rank within that set), yielding `count(m, n) * ∏ |B_q|! ≤ (mn)! * ∏ count(B_q)`. Guillotine cuts (recursive binary splits using binomial coefficients) suffice to prove the exact same bound cleanly in Lean.
4. **Hypotheses: sound.**
   - No unproven conjecture is assumed; all block upper bounds `U(B)` come from existing Lean-verified Leaps in Bounds certificates.
5. **Completeness and exactness: sound.**
   - Requires `lake build`, `#print axioms` (standard axioms only, no `sorry`, no `native_decide`), local `scripts/check_certificates.py`, and Audit Agent review of the restriction and counting lemmas before any claim.
6. **Computability and budget: sound.**
   - Stage 0 (Tasks 1–2 + `3 × 16`) and total build cap (`<= 2 CPU-hours`, proof files `< 500 kB`) are realistic and well-bounded.

## Required changes (if REVISE or REJECT)

None.
