# Mission leaps-heilbronn-convex-position-M1: 32/h³ and 27/h³ in the hull argument

Problem: [leaps-heilbronn-convex-position](../README.md)
Written: 2026-12-06 by the main agent
Status: DRAFT

## Goal

Prove in Lean the convex-position bound in the two containers. Combine it
with the existing triangulation argument, and obtain `UpperBound` for the
56 constants with the exact values of the pre-verification table.

## Repository

Develop in LeanComputationalGeometry (Lean and Mathlib v4.35.0) next to
`Extremal/HeilbronnHull.lean`, on a branch, following that repository's Git
rules. Then port to a fork of Leaps in Bounds, under
`formal/LeapsInBounds/Proofs/` (Lean v4.36.0), as was done for
`HeilbronnHull`. Statements are not to be changed.

## Background to read first

- Trela, arXiv:2611.33233 v1, Sections 2 and 3 (Theorem 2.2 and its
  proof; Theorem 3.1 for the triangle). The Zenodo supplement
  (10.5281/zenodo.24497708) has a Lean formalization of the square bound in
  a polygon model. Check its license before reading code from it, and
  record the result.
- `LeanComputationalGeometry/Extremal/HeilbronnHull.lean`:
  `exists_small_ear_of`, `hexn_perimeter_le`, `square_le_hull`,
  `triangle_le_hull`, `le_of_check`, `square_upperBound_hull`,
  `triangle_upperBound_hull`.
- `Extremal/ConvexPolygon.lean`, `Polygon/Winding*.lean`,
  `Extremal/Packing/AngularOrder.lean`.
- [../../../surveys/2026-12-06-leaps-preverification.md](../../../surveys/2026-12-06-leaps-preverification.md),
  section R1, and `surveys/data/2026-12-06-preverification/heil2.py`,
  `heilbronn_bounds.tsv`.

## Tasks

1. Directions. For a strictly convex polygon with vertices p_0..p_{h−1}
   counterclockwise and edges f_i = p_{i+1} − p_i, and a convex polygon D
   with 0 in its interior and gauge ρ_D: the points u_i = f_i/ρ_D(f_i) lie
   on ∂D in counterclockwise cyclic order, going around once.
2. Sector bound. For such points, Σ_i det(u_{i−1}, u_i) ≤ 2 area(D).
3. Gauge perimeter. Square: D is the L1 diamond (area 2), and Σ ρ_D(f_i)
   ≤ 4 follows from the existing L1 perimeter bound. Triangle: D_T =
   conv{(1, 0), (−1, 1), (0, −1)} (area 3/2 in `unitTriangle` coordinates),
   with Σ ρ_{D_T}(f_i) ≤ 3 for convex polygons in `unitTriangle`. This is
   the directed analogue of `hexn_perimeter_le`; `hexn` itself gives only
   54/h³.
4. Product step. Combine 2 m ≤ ρ(f_{i−1}) ρ(f_i) det(u_{i−1}, u_i) over
   all i by AM-GM, giving h³ m ≤ p_D² area(D): 32/h³ in the square and
   27/h³ of the area in the triangle.
5. Combination. Extend `square_upperBound_hull` / `triangle_upperBound_hull`
   and `le_of_check` with the third term, and prove the 56 instances with
   the values of the table by `decide`.

## Mathematical success condition

Lean theorems `UpperBound unitSquare n v_n` (n = 9..36) and `UpperBound
unitTriangle n (w_n/2)` (n = 9..36), with v_n and w_n the values of the
table (or smaller). Axioms only `propext`, `Quot.sound`, `Classical.choice`,
no `sorry`, no `native_decide`.

## Verification

- `lake build` and `#print axioms` in both repositories; the site's
  certificate checker run locally on draft certificate files.
- The Audit Agent reviews the statements of tasks 1 to 4 against Trela's
  theorems and the final theorems against `Statements/Heilbronn.lean`.

## Stop conditions

- Stage 0: tasks 1 to 4 for the square, and the instance n = 36. Stop and
  report if task 1 or 2 needs foundations beyond about two weeks of work.
- If the triangle's directed gauge (task 3) is out of reach, report the
  square results; the triangle can fall back to the sine route of the
  survey (weaker values, listed in the table) only with the requester's
  approval.
- If the Zenodo supplement's license does not allow reuse, do not copy from
  it; prove independently.

## Reporting

Commit SHAs, axiom output, build times, the proved constants with values,
the license finding, and a status line for ../status.md.

## Constraints

- Separate facts from inferences in all reports.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds.
- No pull request to Leaps in Bounds and no other external submission
  without the requester's approval. Cite Trela in the certificate notes.
  Submit the strongest version at once.
- Only the Proof Agent implements this mission, after the Audit Agent
  approves it (see [AGENTS.md](../../../AGENTS.md)).
