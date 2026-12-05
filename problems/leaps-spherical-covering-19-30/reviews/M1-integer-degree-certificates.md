# Review of leaps-spherical-covering-19-30-M1

Mission: missions/M1-integer-degree-certificates.md
Mission hash: 8448c36b7d553edca75fa39add4e07b63a64cf7b750bee771823e8b9b4f86493
Reviewer: Audit Agent (Google Antigravity / Gemini 4 Neon), session of 2026-12-06; not the mission's author
Date: 2026-12-06
Verdict: APPROVE

## Scope of the review

Read:
- `problems/leaps-spherical-covering-19-30/{README.md,missions/M1-integer-degree-certificates.md}` (commit `06921c5`)
- `surveys/2026-12-06-leaps-preverification.md` (Section R3) and `surveys/data/2026-12-06-preverification/r3_results.json`
- Direct source check of `LeanSphericalCovering/LeanGeodesy/Spherical/IntegerDegreeGeneral.lean` (`integer_degree_secant_le`, `no_triangulation_of_two_affine_bounds`, `covering_lower_arccos_of_two_affine_bounds`)
- Independent Python verification of all 12 parameter sets (`N = 19..30`).

## Findings

1. **Openness / strict improvement: sound.**
   - All 12 targets (`29.51°` at `N = 19` down to `23.33°` at `N = 30`) strictly improve on the Fejes Tóth 1943 lower bounds recorded in Leaps in Bounds (`50fe7c0`) by `+0.0882°` to `+0.1230°`.
   - Candidate New bounds count: **12** (subject to Task 5's individual literature check for `N = 19..30`, which drops any `N` with a stronger proved bound).
2. **Source faithfulness & existing Lean compatibility: sound.**
   - Verified directly against `IntegerDegreeGeneral.lean`: with `k = ⌊6 - 12/N⌋ = 5` for all `N ∈ 19..30`, `L₁ d = a₁ * d + 2π b₁`, `L₂ d = a₂ * d + 2π b₂`, `cSec = L₁(6) - L₂(5)`, `eSec = 6 L₂(5) - 5 L₁(6)`.
   - Independent recomputation across all 12 cases confirms:
     - `a₁ ≤ cSec ≤ a₂` holds for all 12 cases;
     - `(6N - 12) cSec + N eSec < 12π` holds with strictly positive margin for all 12 cases, matching `r3_results.json` to 5 decimal places;
     - Angle inequality direction `(180/π) arccos((1 - qMax)/(1 + qMax)) ≥ target(N)` holds for all 12 cases (margins `+0.00004°` to `+0.00024°`);
     - `N = 25` has the smallest secant margin (`+0.001735`), properly included in Stage 0 with an explicit `0.01°` fallback if kernel verification fails;
     - `N = 28` target reduction from `24.18°` (failed secant margin `-0.0014`) to `24.17°` (`θ(qMax) = 24.17024° ≥ 24.17°`, secant margin `+0.039367`) is sound.
3. **Logical reduction: sound.**
   - Reuses the already-proved generic theorem `covering_lower_arccos_of_two_affine_bounds` and `checkEnvelope` without requiring new unproved lemmas.
4. **Hypotheses: sound.**
   - No unproven conjecture is assumed; all 24 envelope certificates must pass kernel `decide` in Lean.
5. **Completeness and exactness: sound.**
   - Requires `lake build`, `#print axioms` (standard axioms only, no `sorry`, no `native_decide`), Comparator checks (regular and paranoid), and Audit Agent `Iff.rfl` review of Challenge statements.
6. **Computability and budget: sound.**
   - Stage 0 (`N = 19` and `N = 25` end-to-end) and total build cap (`<= 3 CPU-hours`) are well-bounded.

## Required changes (if REVISE or REJECT)

None.
