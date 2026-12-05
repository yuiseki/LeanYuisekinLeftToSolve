# Mission leaps-heilbronn-convex-position-M1: 32/h³ and 27/h³ in the hull argument

Problem: [leaps-heilbronn-convex-position](../README.md)
Written: 2026-12-06 by the main agent
Revised: 2026-12-06 after the Audit Agent's REVISE review in [../reviews/M1-convex-position-bound.md](../reviews/M1-convex-position-bound.md)
Status: DRAFT

## Goal

Prove in Lean the convex-position bound in the two containers, combine it
with the existing triangulation argument, and obtain `UpperBound`
certificates for the candidate constants of the brief: square n = 10 to 36
and triangle n = 9 to 36. Square n = 9 is excluded. The work has two stages,
S (square) and T (triangle), which are implemented, reviewed and reported
separately.

## Relation to upstream PR #174

`daniel-munro/leaps-in-bounds#174` is the requester's own pull request
(author `yuiseki`, opened 2026-12-01, open as of 2026-12-06). It derives
the square values for n = 9 to 35 from Trela's Theorem 1.1 and the
triangulation count, in `notes/heilbronn-square.md` only (2 lines added,
1 deleted). The maintainer asked for these values to be submitted as Lean
certificates extending `LeapsInBounds.Proofs.HeilbronnHull`, because
literature rows would credit Trela's paper with a derivation it does not
contain. The requester then removed the literature rows and the source
entry, and kept the derivation in the note as a pending result.

This mission is the formal proof plan that PR #174 announces:

- PR #174 records the derivation as a note; stage S proves it in Lean for
  square n = 10 to 36, and adds n = 36, which the note does not list.
- Stage T extends the same argument to the triangle family, which PR #174
  does not touch.
- When the stage S certificates are submitted, the note should change from
  "pending" to a reference to the certificates. That edit belongs to the
  certificate pull request or to PR #174, and needs the requester's
  approval.
- PR #174 must not reintroduce literature rows for these values. A literature
  row dated before the certificates would take the discovery and turn the
  certificates into evidence.

Effect on the count, re-checked against the site's code: `notes/` files are
not data. `scripts/process_data.py` reads them only to link each family's
notes from the open targets. Discoveries come from `literature/bounds/*.csv`
rows and certificates (`list_certificates`, `in_literature`). Merging the
note-only PR #174 adds no bound to any constant's history, so it does not by
itself stop the stage S certificates from counting as New bounds. The
review's finding that a merge of PR #174 would leave only 29 candidates
assumed literature rows that PR #174 no longer contains. The remaining risks
are listed under Stop conditions.

## Repository

Develop in LeanComputationalGeometry (Lean and Mathlib v4.35.0) next to
`Extremal/HeilbronnHull.lean`, on a branch, following that repository's Git
rules. Port each stage to a fork of Leaps in Bounds under
`formal/LeapsInBounds/Proofs/` (Lean v4.36.0), extending
`LeapsInBounds.Proofs.HeilbronnHull` as the maintainer asked. Statements
are not to be changed.

## Background to read first

- Trela, arXiv:2611.33233 v1, Sections 2 and 3 (Theorem 2.2 and its proof;
  Theorem 3.1 for the triangle).
- Trela's Zenodo supplement (10.5281/zenodo.24497708). As the requester
  found while working on PR #174, it proves a `SquareSweep` theorem in a
  polygon model, leaves the conversion from arbitrary convex polygons to
  paper, and has no license. Do not copy or adapt its code. The proof here
  is independent.
- `LeanComputationalGeometry/Extremal/HeilbronnHull.lean`:
  `exists_small_ear_of`, `hexn_perimeter_le`, `square_le_hull`,
  `triangle_le_hull`, `le_of_check`, `square_upperBound_hull`,
  `triangle_upperBound_hull`. Also `Extremal/ConvexPolygon.lean`,
  `Polygon/Winding*.lean`, `Extremal/Packing/AngularOrder.lean`.
- `notes/heilbronn-square.md` and PR #174 on the site.
- [../../../surveys/2026-12-06-leaps-preverification.md](../../../surveys/2026-12-06-leaps-preverification.md),
  section R1, and `surveys/data/2026-12-06-preverification/heil2.py`,
  `heilbronn_bounds.tsv`.

## Common foundation (used by both stages)

Notation: P is a strictly convex polygon with vertices p_0, ..., p_{h−1}
listed counterclockwise, h ≥ 3, and edges f_i = p_{i+1} − p_i (cyclic). D
is a convex polygon with 0 in its interior, and
ρ_D(x) = inf{t > 0 : x ∈ tD} is its gauge. The gauge is positively
homogeneous and subadditive, but not even unless D = −D.

1. Directions. The points u_i = f_i / ρ_D(f_i) lie on ∂D in
   counterclockwise cyclic order and go around once, and
   q_i = det(u_{i−1}, u_i) > 0.
2. Sector bound. For such points, Σ_i q_i ≤ 2 area(D), by splitting D into
   the sectors between consecutive u_i.
3. Product step. Since 2m ≤ ρ_D(f_{i−1}) ρ_D(f_i) q_i for every ear, AM-GM
   (Mathlib `Real.geom_mean_le_arith_mean_weighted`) gives
   h³ m ≤ p_D(P)² area(D), where p_D(P) = Σ ρ_D(f_i).

## Stage S: square (stage 1)

- D is the L1 diamond conv{(±1, 0), (0, ±1)}, of area 2. It is symmetric,
  so orientation does not affect the perimeter. The existing L1 perimeter
  bound gives p_D(P) ≤ 4 for convex P in `unitSquare`. Hence m ≤ 32/h³.
- Extend `square_upperBound_hull` and `le_of_check` with the third term
  32/h³. Prove the 27 instances n = 10 to 36 with the values of the table by
  `decide`.
- Success condition S: Lean theorems `UpperBound unitSquare n v_n` for
  n = 10..36, with v_n from `heilbronn_bounds.tsv` (or smaller).

## Stage T: triangle (stage 2, after stage S is reported)

- D_T = conv{(1, 0), (−1, 1), (0, −1)}: the hull of the counterclockwise
  edge vectors of `unitTriangle` = (0, 0), (1, 0), (0, 1). Its area is 3/2,
  and its centroid is the origin, which lies in its interior.
- Orientation condition. D_T is not symmetric about the origin:
  ρ(1, 0) = 1 but ρ(−1, 0) = 2. The perimeter bound p_{D_T}(P) ≤ 3 holds
  only when P and `unitTriangle` are both traversed counterclockwise, so
  that the edge vectors of `unitTriangle` are exactly the vertices of D_T,
  each of gauge 1.
  - Traversed clockwise, `unitTriangle` itself has gauge perimeter 6, since
    each reversed edge has gauge 2. This was checked in exact arithmetic.
  - The Lean statement must therefore fix the counterclockwise listing
    (positive signed area) for the hull polygon. It must use ρ_{D_T}, not
    ρ_{−D_T} or the symmetrized `hexn`. `hexn` gives only 54/h³.
- Perimeter monotonicity. For convex P ⊂ `unitTriangle`, both
  counterclockwise: p_{D_T}(P) ≤ p_{D_T}(unitTriangle) = 3. Proof: cut the
  triangle successively by the half-planes of the sides of P. Each cut
  replaces a counterclockwise boundary chain by the chord with the same
  vector sum, and subadditivity of ρ_{D_T} shows that the perimeter does not
  increase. This is the directed analogue of `hexn_perimeter_le` and is not
  in LeanComputationalGeometry.
- Hence m ≤ 9 · (3/2)/h³ in `unitTriangle` coordinates, that is a fraction
  27/h³ of its area. Extend `triangle_upperBound_hull` and `le_of_check`,
  and prove the 28 instances n = 9..36. In the statement's coordinates the
  value is w_n/2, as in `triangle_upper_9 : UpperBound unitTriangle 9 (1/8/2)`.
- Success condition T: Lean theorems `UpperBound unitTriangle n (w_n/2)`
  for n = 9..36, with w_n from the table (or smaller).

## Mathematical success condition

S and T as above. For every theorem: axioms only `propext`, `Quot.sound`
and `Classical.choice`, no `sorry`, no `native_decide`. Stage S alone is a
complete deliverable. Stage T is partial completion if it stops early.

## Verification

- `lake build` and `#print axioms` in both repositories, and the site's
  certificate checker run locally on draft certificate files.
- The Audit Agent reviews the common foundation and stage S against
  Trela's Theorem 2.2 and `Statements/Heilbronn.lean` before stage S is
  claimed. The same review is repeated for stage T, including the
  orientation condition.

## Stop conditions

- Stage 0 (within stage S): common foundation tasks 1 to 3 for the
  diamond, and the instance n = 36. Stop and report if task 1 or 2 needs
  foundations beyond about two weeks of work.
- Before submitting stage S, check `notes/heilbronn-square.md`,
  `literature/bounds/heilbronn.csv` and the open pull requests of the site:
  - if a literature row for these square values has appeared (from PR #174
    or anyone else), or another contributor has submitted certificates for
    them, stop and report. The stage S theorems would then be evidence, not
    New bounds;
  - for square n = 10, check whether arXiv:2603.11107 v2 (MINLP
    certification) or aixiv 2611.00609 (computer-assisted proof) has been
    entered as a literature upper bound. If it has, n = 10 no longer
    counts, and neither does our existing 2026-11-30 certificate for n = 10.
    Report it rather than submit.
- If stage T's directed gauge is out of reach, report stage S. The sine
  route of the survey, which gives weaker values, may replace it only with
  the requester's approval.
- Builds within 3 CPU-hours per stage unless the requester approves more.

## Reporting

Per stage: commit SHAs, axiom output, build times, the proved constants
with values, the result of the pre-submission checks, and a status line for
../status.md.

## Constraints

- Separate facts from inferences in all reports.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds.
- No pull request to Leaps in Bounds, no change to PR #174 and no other
  external action without the requester's approval. Cite Trela in the
  certificate notes. Submit each stage once, in its strongest form.
- Only the Proof Agent implements this mission, after the Audit Agent
  approves it (see [AGENTS.md](../../../AGENTS.md)).
