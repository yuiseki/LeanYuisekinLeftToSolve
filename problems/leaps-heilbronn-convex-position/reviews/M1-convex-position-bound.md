# Review of leaps-heilbronn-convex-position-M1

Mission: missions/M1-convex-position-bound.md
Mission hash: 8f6ec6d3b5750382136c8f5b3f4202abf244e0cb4165f743b9c73ec6c8ef502d
Reviewer: Audit Agent (Google Antigravity / Gemini 4 Neon), session of 2026-12-06; not the mission's author
Date: 2026-12-06
Verdict: REVISE

## Scope of the review

Read:
- `problems/leaps-heilbronn-convex-position/{README.md,missions/M1-convex-position-bound.md}` (commit `06921c5`)
- `surveys/2026-12-06-leaps-preverification.md` (Section R1) and `surveys/data/2026-12-06-preverification/heilbronn_bounds.tsv`
- `PROBLEMS.md` (Excluded/Parked entries for `heilbronn-square-9` and `heilbronn-square-10`)
- Checked upstream open PR `daniel-munro/leaps-in-bounds#174` ("Derive sharper Heilbronn square upper bounds from convex hull size", OPEN)
- Independently derived Trela's `32/h³` and `27/h³` bounds (including area normalization and asymmetric gauge orientation) and recomputed all 56 exact rational bounds in Python (`fractions.Fraction`).

## Findings

1. **Mathematical derivation & exact rational arithmetic: sound.**
   - *AM-GM product step:* With counterclockwise hull vertices `p_0..p_{h-1}`, edges `f_i = p_{i+1} - p_i`, `ℓ_i = ρ_D(f_i)`, `u_i = f_i / ℓ_i ∈ ∂D`, and `q_i = det(u_{i-1}, u_i) > 0`, each ear gives `2m ≤ ℓ_{i-1} ℓ_i q_i`, so `(2m)^h ≤ (∏ ℓ_i)^2 (∏ q_i) ≤ (p_D / h)^{2h} (2 area(D) / h)^h`, hence `m ≤ p_D^2 area(D) / h^3`.
   - *Square (`unitSquare`, area `1`):* symmetric L1 diamond `D` has `area(D) = 2` and `p_D ≤ 4`, giving `m ≤ 32/h^3`.
   - *Triangle (`unitTriangle` with vertices `(0,0),(1,0),(0,1)`, area `1/2`):* asymmetric triangle `D_T = conv{(1,0), (-1,1), (0,-1)}` has `area(D_T) = 3/2` and counterclockwise gauge perimeter `p_{D_T}(unitTriangle) = 3`, giving `m ≤ 3^2 · (3/2) / h^3 = (27/2) / h^3`, i.e., area fraction `m / area(unitTriangle) = 2m ≤ 27/h^3`. Note that `D_T` is **not** origin-symmetric (`ρ_{D_T}(1,0) = 1` whereas `ρ_{D_T}(-1,0) = 2`), so matching counterclockwise orientation of `P` and `unitTriangle` is essential for `p_{D_T}(P) ≤ 3`.
   - *Exact rational recomputation:* All 56 bounds (`28` square + `28` triangle, `n = 9..36`) in `heilbronn_bounds.tsv` match `max_{3≤h≤n} min(1/(2n-h-2), (8 or 9)/h^2, (32 or 27)/h^3)` with **0 mismatches**, and every value strictly improves on the current `HeilbronnHull.lean` bound.

2. **Individual feasibility assessment (Square vs. Triangle):**
   - **Square (`32/h³`):** **High formalization feasibility** (reuses symmetric L1 norm and existing L1 perimeter bound `p_D ≤ 4`), **but high external-overlap risk** (see Defect 3 below: 27 of 28 constants overlap open PR #174, and `n = 9, 10` conflict with our own ledger).
   - **Triangle (`27/h³`):** **Medium formalization feasibility** (requires formalizing the asymmetric directed gauge `ρ_{D_T}` and proving `p_{D_T}(P) ≤ 3` under convex cuts with counterclockwise orientation, which is not in `LeanComputationalGeometry`), **but zero overlap with PR #174** (all 28 constants `n = 9..36` are clean New-bound candidates).

3. **Ledger consistency & upstream PR #174 overlap: DEFECT (blocking).**
   - **Ledger inconsistency (`heilbronn-square-9` and `heilbronn-square-10`):**
     `PROBLEMS.md` already records `heilbronn-square-9` as **EXCLUDED (solved, Lean proof registered on Palomar `PALOMAR-2026-11-20-000006`)** and `heilbronn-square-10` as **PARKED (claimed optimal in 2026: `arXiv:2603.11107 v2`, `aixiv 2611.00609`)**. The mission lists all 28 square constants `n = 9..36` as New-bound targets without excluding `n = 9` or noting the `n = 10` status.
   - **Unmerged upstream PR #174 overlap (`daniel-munro/leaps-in-bounds#174`):**
     Open PR #174 (*"Derive sharper Heilbronn square upper bounds from convex hull size"*) already proposes the **exact same 27 square bounds** (`n = 9..35`: `1/10, 1/11, ..., 1/56`) from Trela Theorem 1.1 (`32/h³`) + triangulation (`1/(2n-h-2)`) in `notes/heilbronn-square.md` (note-only, no Lean proof). If PR #174 merges first, square `n = 9..35` will not count as New bounds (only `square-36` and the `28` triangle constants remain un-overlapped, i.e., **29** clean candidates rather than 56).
   - **Asymmetric gauge orientation (Task 3):**
     Task 3 should explicitly note that `D_T` is asymmetric and requires matching counterclockwise orientation for `Σ ρ_{D_T}(f_i) ≤ 3`.

4. **Verification, budget, and license hygiene: sound.**
   - Checking the Zenodo supplement (`10.5281/zenodo.24497708`) license before reading code and staging square vs. triangle separately are good practices.

## Required changes (if REVISE or REJECT)

1. **Reconcile `heilbronn-square-9` and `heilbronn-square-10` with `PROBLEMS.md`:**
   Drop `heilbronn-square-9` from New-bound counts (already solved with a Palomar Lean proof) and record the 2026 claim status of `heilbronn-square-10` (Parked in `PROBLEMS.md`).
2. **Account for open upstream PR #174 (`daniel-munro/leaps-in-bounds#174`):**
   Record the exact overlap on `heilbronn-square-9..35` (`27` constants), distinguish the **29** un-overlapped New-bound candidates (`28` triangle `n = 9..36` + `1` square `n = 36`) from the `27` PR #174-overlapped square constants, and state the stop/re-scope rule if PR #174 merges (e.g., prioritize the triangle route or treat square `n = 11..35` as Lean formalization of PR #174's bounds).
3. **Clarify asymmetric gauge orientation in Task 3:**
   Explicitly state that `D_T` is not origin-symmetric and that counterclockwise orientation consistency between `P` and `unitTriangle` is required for `Σ ρ_{D_T}(f_i) ≤ 3`.
