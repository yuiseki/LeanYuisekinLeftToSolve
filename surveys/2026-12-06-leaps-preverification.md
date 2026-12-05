# Pre-verification of routes R1, R2, R3 for Leaps in Bounds New bounds

Date: 2026-12-06, by the main agent (Claude Code, Opus 5.5).
Follows [2026-12-06-leaps-new-bounds-portfolio.md](2026-12-06-leaps-new-bounds-portfolio.md).
The requester asked for literature checks, exact derivations and numerical
checks of the three recommended routes, with at most 1 CPU-hour of
computation. No Lean code was changed, nothing was proved in Lean, and
nothing was submitted. About 8 CPU-minutes were used in total.

Scripts and raw outputs are in
[data/2026-12-06-preverification/](data/2026-12-06-preverification/).
Facts are separated from inferences throughout. Nothing below is a Lean
theorem yet.

## Summary

| Route | Constants checked | Result of the pre-verification | Mission |
|---|---:|---|---|
| R2 map folding | 38 of 38 | Restriction lemma checked by brute force against the exact Leaps in Bounds definition; exact integer upper bounds computed for all 38, each 20 to 58 orders of magnitude below the current (mn)!. No prior upper bound found in the sources read. | [leaps-map-folding-blocks M1](../problems/leaps-map-folding-blocks/missions/M1-block-decomposition.md), DRAFT |
| R1 Heilbronn | 56 of 56 | A stronger ear inequality was found in the literature: Trela (arXiv:2611.33233, 2026-11-24) proves 32/h³ for convex position in a square, and 27/h³ (as a fraction of area) in a triangle. Combined with the existing triangulation count, all 56 bounds improve by 9 to 25 percent, with exact rational values. Gronchi–Longinetti and our own sine bound are weaker. | [leaps-heilbronn-convex-position M1](../problems/leaps-heilbronn-convex-position/missions/M1-convex-position-bound.md), DRAFT |
| R3 spherical covering | 12 of 12 | The integer-degree ceiling was recomputed independently; it matches the recorded values for N = 9, 13 and 18 within 0.005°. For N = 19 to 30 it lies 0.108° to 0.139° above Fejes Tóth. For every N, two affine bounds were designed, the secant condition was checked in exact rational arithmetic, and the existing generator built both envelope certificates. | [leaps-spherical-covering-19-30 M1](../problems/leaps-spherical-covering-19-30/missions/M1-integer-degree-certificates.md), DRAFT |

Verified candidates: 38 + 56 + 12 = 106, against the target of 33 more New
bounds. "Verified" here means: the inequality chain was checked
mathematically, the numbers were computed exactly (R1, R2) or with
generator-checked certificates (R3), and no stronger recorded bound exists.
It does not mean that a Lean proof exists.

## R2: map folding

### Literature

- Koehler 1968 (J. Combin. Theory 5) and Lunnon 1968 (Math. Comp. 22) treat
  strips of stamps: characterization, counts and growth rate. Legendre 2014
  (Australas. J. Combin. 58), the review read here, mentions no upper bound
  for maps.
- Lunnon 1971 (Computer J. 14, 75–80) gives counts for maps. Its full text
  is paywalled and was not read. This is a gap.
- OEIS A001415, A001416 and A001418 (read 2026-12-06) give counts and no
  upper-bound formula. A001416 now has 3 × n up to n = 14.
- The growth-rate literature (meander constants: Reeds–Shepp,
  Albert–Paterson) concerns strips, not maps.
- Leaps in Bounds records (mn)! as the best upper bound for all 38 open
  maps (`MapFoldingFactorial`), and its notes do not mention block bounds.

Inference: no published upper bound for m × n maps stronger than (mn)! was
found. The block bound is elementary, so it may be folklore. Before
submission, Lunnon 1971 should be read.

### Restriction lemma, against the exact definition

`Statements/Folding.lean`: a folding is `ℓ : Fin m × Fin n ≃ Fin (m n)`
with `IsFolding ℓ`. That predicate says: for two row creases whose upper
rows have the same parity (and likewise for columns), the intervals of
levels do not cross (`Cross`).

Claim: for a sub-rectangle with offset (r0, c0) and size r × s, the
relative order of its cells (ranks within the block) is a folding of the
r × s map.

- Parity: a crease of the block between relative rows i and i + 1 is the
  crease between absolute rows r0 + i and r0 + i + 1. Two such creases
  have equal relative parity iff they have equal absolute parity.
- Order: `Cross` depends only on the relative order of the four levels,
  which ranking preserves.
- So every pair of creases that the block's `IsFolding` constrains is a
  pair constrained by the map's `IsFolding`.

Brute-force check (`brute.py`, an exact mirror of `IsFolding`): all foldings
of 1 × 4, 1 × 5, 2 × 2, 2 × 3, 2 × 4 and 3 × 3 were enumerated (16, 50, 8,
60, 320 and 1368, matching OEIS). Every restriction to every sub-rectangle
is a folding: 0 failures.

### The bound

A permutation of the mn cells is determined by (i) the set of levels used
by each block, a multinomial choice, and (ii) the relative order within
each block. Hence, for a partition of the cells into sub-rectangles B:

    count(m, n) ≤ (mn)! / ∏_B |B|! · ∏_B U(B),

where U(B) is any proved upper bound on the count of B, with count(r, s) =
count(s, r) by transposition. The multinomial is an integer, so the bound
is an exact integer.

U(B) uses only Lean-verified Leaps in Bounds certificates: maps 2 × 2 to
2 × 8, 3 × 3, 3 × 4, 3 × 5, 4 × 4 (exact) and strips 1 × 1 to 1 × 9 (the
verified upper bounds 462 for 7 and 4536 for 9 are not exact, and are used
as they are). The best guillotine partition was found by dynamic
programming (`blocks.py`). Checks: the bound is at least the known exact
count for 3 × 6, 3 × 7, 3 × 14, 4 × 8, 5 × 8 and 6 × 7. The exact integers
are in `map_folding_bounds.tsv`.

| Constant | Current upper | New upper, log10 | Orders of magnitude gained | Blocks (count × size) |
|---|---|---:|---:|---|
| map-folding-3-16 | (48)! | 40.66 | 20.4 | 1×(1x3) + 3×(3x5) |
| map-folding-3-17 | (51)! | 44.67 | 21.5 | 1×(2x3) + 3×(3x5) |
| map-folding-3-18 | (54)! | 48.46 | 22.9 | 1×(1x8) + 1×(2x8) + 2×(3x5) |
| map-folding-4-13 | (52)! | 44.2 | 23.7 | 1×(1x4) + 3×(4x4) |
| map-folding-4-14 | (56)! | 49.22 | 25.6 | 1×(2x4) + 3×(4x4) |
| map-folding-4-15 | (60)! | 53.9 | 28.0 | 1×(3x4) + 3×(4x4) |
| map-folding-4-16 | (64)! | 57.73 | 31.4 | 4×(4x4) |
| map-folding-4-17 | (68)! | 64.85 | 31.5 | 1×(1x4) + 4×(4x4) |
| map-folding-4-18 | (72)! | 70.32 | 33.5 | 1×(2x4) + 4×(4x4) |
| map-folding-5-11 | (55)! | 49.14 | 24.0 | 1×(1x8) + 1×(3x5) + 2×(4x4) |
| map-folding-5-12 | (60)! | 54.67 | 27.2 | 4×(3x5) |
| map-folding-5-13 | (65)! | 62.19 | 28.7 | 1×(2x2) + 1×(2x8) + 3×(3x5) |
| map-folding-5-14 | (70)! | 69.31 | 30.8 | 1×(1x8) + 2×(3x5) + 2×(4x4) |
| map-folding-5-15 | (75)! | 74.99 | 34.4 | 1×(2x7) + 1×(2x8) + 3×(3x5) |
| map-folding-5-16 | (80)! | 82.79 | 36.1 | 1×(1x3) + 2×(2x8) + 3×(3x5) |
| map-folding-5-17 | (85)! | 90.78 | 37.7 | 1×(2x5) + 1×(2x7) + 1×(2x8) + 3×(3x5) |
| map-folding-5-18 | (90)! | 96.95 | 41.2 | 1×(2x7) + 1×(2x8) + 4×(3x5) |
| map-folding-6-9 | (54)! | 47.16 | 24.2 | 1×(1x6) + 1×(2x8) + 2×(4x4) |
| map-folding-6-10 | (60)! | 53.76 | 28.2 | 1×(2x6) + 1×(2x8) + 2×(4x4) |
| map-folding-6-11 | (66)! | 62.42 | 30.3 | 1×(1x3) + 1×(2x8) + 1×(3x5) + 2×(4x4) |
| map-folding-6-12 | (72)! | 70.34 | 33.5 | 1×(2x4) + 1×(2x8) + 3×(4x4) |
| map-folding-6-13 | (78)! | 77.93 | 37.1 | 1×(2x8) + 2×(3x5) + 2×(4x4) |
| map-folding-6-14 | (84)! | 88.42 | 38.1 | 1×(2x4) + 1×(2x6) + 1×(2x8) + 3×(4x4) |
| map-folding-6-15 | (90)! | 96.18 | 42.0 | 1×(2x7) + 1×(2x8) + 1×(3x4) + 3×(4x4) |
| map-folding-6-16 | (96)! | 103.0 | 47.0 | 2×(2x8) + 4×(4x4) |
| map-folding-6-17 | (102)! | 114.28 | 47.7 | 1×(1x6) + 2×(2x8) + 4×(4x4) |
| map-folding-6-18 | (108)! | 122.46 | 51.7 | 1×(2x6) + 2×(2x8) + 4×(4x4) |
| map-folding-7-8 | (56)! | 49.89 | 25.0 | 1×(1x8) + 1×(2x8) + 2×(4x4) |
| map-folding-7-9 | (63)! | 59.04 | 28.3 | 2×(1x1) + 1×(2x8) + 3×(3x5) |
| map-folding-7-10 | (70)! | 68.67 | 31.4 | 1×(2x4) + 2×(3x5) + 2×(4x4) |
| map-folding-7-11 | (77)! | 78.75 | 34.4 | 2×(1x1) + 1×(2x7) + 1×(2x8) + 3×(3x5) |
| map-folding-7-12 | (84)! | 88.29 | 38.2 | 1×(2x3) + 2×(3x5) + 3×(4x4) |
| map-folding-7-13 | (91)! | 99.55 | 40.6 | 2×(1x1) + 1×(2x8) + 1×(3x4) + 3×(3x5) + 1×(4x4) |
| map-folding-7-14 | (98)! | 109.59 | 44.4 | 1×(2x3) + 1×(2x7) + 2×(3x5) + 3×(4x4) |
| map-folding-7-15 | (105)! | 119.58 | 48.5 | 1×(3x4) + 3×(3x5) + 3×(4x4) |
| map-folding-7-16 | (112)! | 130.49 | 51.8 | 1×(1x3) + 3×(3x5) + 4×(4x4) |
| map-folding-7-17 | (119)! | 142.13 | 54.6 | 1×(2x7) + 1×(3x4) + 3×(3x5) + 3×(4x4) |
| map-folding-7-18 | (126)! | 153.41 | 58.0 | 1×(1x3) + 1×(2x7) + 3×(3x5) + 4×(4x4) |

The bounds remain far above the truth. They are new upper bounds, not
estimates of the counts.

## R1: Heilbronn

### Literature

- Trela, "The smallest vertex triangle in a fixed polygon", arXiv:2611.33233
  v1, 2026-11-24, not refereed. It has a Lean supplement on Zenodo
  (10.5281/zenodo.24497708) whose license has not been checked.
  - Theorem 2.2: if a convex n-gon P lies in a convex polygon K, then
    n³ m(P) ≤ p_D(P)² area(U) ≤ p_D(K)² area(D). Here m is the least
    vertex-triangle area, p_D the gauge perimeter, and U the hull of the
    normalized edge directions.
  - Theorem 1.1: in the unit square, m(P) ≤ 32/n³. Theorem 3.1 with s = 3
    gives m(P) ≤ 27 area(T)/n³ in a triangle T.
  - The proof was read and checked. Each ear gives 2m ≤ ℓ_{i−1} ℓ_i q_i,
    with q_i = det(u_{i−1}, u_i). AM-GM is applied to the lengths and to
    the q_i. The q_i sum to 2 area(U), and U ⊂ D. The gauge perimeter
    decreases under convex cuts.
  - Section 5 applies 32/h³ to the hull vertices of Heilbronn
    configurations, but derives no upper bounds on H(n). Its supplement
    formalizes the square bound in a polygon model.
- Gronchi and Longinetti, Discrete Comput. Geom. 39 (2008) 273–297: the
  ratio of the smallest ear to the polygon area is at most (4/n) sin²(π/n),
  equal only for affinely regular polygons (as restated by Trela,
  Proposition 4.1). Asymptotically 4π²/h³ ≈ 39.5/h³: weaker than 32/h³ and
  27/h³.
- Our sine bound from the first survey, 8 sin(2π/h)/h² ≈ 50.3/h³, is the
  weakest of the three. It is kept only as a fallback.

### Bound and values

Hull vertices of a Heilbronn configuration are in convex position, and all
their triangles have area at least b. With h hull vertices,

    b ≤ min(1/(2n − h − 2), 8/h², 32/h³)    (square),
    b ≤ min(1/(2n − h − 2), 9/h², 27/h³)    (triangle, as a fraction of its area),

and H(n) ≤ max over h = 3..n of the right side. Every term is rational, so
the certificate values are exact: no trigonometric bounds are needed
(`heil2.py`). All 56 improve on the current bounds. The current values
reproduce exactly from the old two terms.

| n | square now | square new | h | gain % | triangle now | triangle new | h | gain % |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 1/8 | 1/10 | 6 | 20.0 | 1/8 | 1/10 | 6 | 20.0 |
| 10 | 1/10 | 1/11 | 7 | 9.1 | 1/9 | 1/12 | 6 | 25.0 |
| 11 | 1/11 | 1/13 | 7 | 15.4 | 1/11 | 1/13 | 7 | 15.4 |
| 12 | 2/25 | 1/15 | 7 | 16.7 | 1/12 | 1/15 | 7 | 20.0 |
| 13 | 1/14 | 1/16 | 8 | 12.5 | 9/121 | 1/17 | 7 | 20.9 |
| 14 | 8/121 | 1/18 | 8 | 16.0 | 1/15 | 27/512 | 8 | 20.9 |
| 15 | 1/17 | 1/20 | 8 | 15.0 | 1/16 | 1/20 | 8 | 20.0 |
| 16 | 1/18 | 1/22 | 8 | 18.2 | 1/18 | 1/22 | 8 | 18.2 |
| 17 | 1/20 | 1/23 | 9 | 13.0 | 1/19 | 1/24 | 8 | 20.8 |
| 18 | 8/169 | 1/25 | 9 | 15.5 | 1/21 | 1/26 | 8 | 19.2 |
| 19 | 1/23 | 1/27 | 9 | 14.8 | 1/22 | 1/27 | 9 | 18.5 |
| 20 | 2/49 | 1/29 | 9 | 15.5 | 1/24 | 1/29 | 9 | 17.2 |
| 21 | 1/26 | 1/31 | 9 | 16.1 | 1/25 | 1/31 | 9 | 19.4 |
| 22 | 1/28 | 1/32 | 10 | 12.5 | 1/27 | 1/33 | 9 | 18.2 |
| 23 | 1/29 | 1/34 | 10 | 14.7 | 9/256 | 1/35 | 9 | 18.7 |
| 24 | 1/31 | 1/36 | 10 | 13.9 | 1/30 | 1/37 | 9 | 18.9 |
| 25 | 1/32 | 1/38 | 10 | 15.8 | 1/32 | 1/38 | 10 | 15.8 |
| 26 | 1/34 | 1/40 | 10 | 15.0 | 1/33 | 1/40 | 10 | 17.5 |
| 27 | 1/36 | 32/1331 | 11 | 13.4 | 1/35 | 1/42 | 10 | 16.7 |
| 28 | 1/37 | 1/43 | 11 | 14.0 | 1/36 | 1/44 | 10 | 18.2 |
| 29 | 1/39 | 1/45 | 11 | 13.3 | 1/38 | 1/46 | 10 | 17.4 |
| 30 | 2/81 | 1/47 | 11 | 13.8 | 1/40 | 1/48 | 10 | 16.7 |
| 31 | 1/42 | 1/49 | 11 | 14.3 | 1/41 | 27/1331 | 11 | 16.8 |
| 32 | 1/44 | 1/51 | 11 | 13.7 | 1/43 | 1/51 | 11 | 15.7 |
| 33 | 8/361 | 1/53 | 11 | 14.9 | 9/400 | 1/53 | 11 | 16.1 |
| 34 | 1/47 | 1/54 | 12 | 13.0 | 1/46 | 1/55 | 11 | 16.4 |
| 35 | 1/49 | 1/56 | 12 | 12.5 | 1/48 | 1/57 | 11 | 15.8 |
| 36 | 1/50 | 1/58 | 12 | 13.8 | 1/49 | 1/59 | 11 | 16.9 |

The columns "sine route" and "GL route" in `heilbronn_bounds.tsv` give the
two weaker alternatives for comparison.

### Difference from the existing Lean theorems

`LeanComputationalGeometry/Extremal/HeilbronnHull.lean` (ported as Leaps in
Bounds `Proofs/HeilbronnHull.lean`) proves the two old terms:
`square_le_hull`, `triangle_le_hull` and `exists_small_ear_of` with the L1
norm and with `hexn`. The final step is `le_of_check` with `decide`. The new
term needs:

1. Normalized edge directions: for a strictly convex polygon listed
   counterclockwise, the normalized edge vectors lie on ∂D in
   counterclockwise cyclic order and go around once.
2. Σ det(u_{i−1}, u_i) ≤ 2 area(D) for such points, by splitting D into
   the sectors between consecutive u_i.
3. In the square, D is the L1 diamond (area 2), and the existing L1
   perimeter bound gives p_D ≤ 4. In the triangle, the gauge of the
   asymmetric triangle D_T = conv{(1, 0), (−1, 1), (0, −1)} (area 3/2 in
   the coordinates of `unitTriangle`) is needed, with p_{D_T} ≤ 3. The
   existing `hexn` is its symmetrization and would give only 54/h³.
4. The AM-GM step on the h products (Mathlib
   `Real.geom_mean_le_arith_mean_weighted`), and `le_of_check` extended by
   the third term.

### Novelty

Trela's inequality is published (class B in the portfolio survey). The
combination with the triangulation count and the resulting numbers are not
in Trela's paper or on the site. The risk is that Trela or another author
publishes the same numbers first. The certificates would replace our own
2026-11-30 certificates. They should be submitted once, as the strongest
version.

## R3: spherical covering N = 19 to 30

### Method

The generator in LeanSphericalCovering certifies affine bounds
Area(T) ≤ a + bα for given (qMax, a, b). It does not compute ceilings, so
`ceiling.py` recomputes them:

1. For a triangle inscribed in a circle of parameter q, with central angles
   t₁ + t₂ + t₃ = 2π: Area = Σ f_q(t_i), where
   f_q(t) = 2 arctan(q sin t/(1 + q cos t)). The angle between arcs t₁ and
   t₂ is β(t₁) + β(t₂), where β(t) = (f_q(t) + π − t)/2. These are the
   definitions of `isoscelesAreaFunction` and `signedBaseAngle`.
2. Take the concave envelope Â of the largest area at a given angle. Then
   h(d) = d · Â(2π/d) is the best affine vertex bound.
3. Let k = ⌊6 − 12/N⌋. The ceiling is the largest q with
   n_k h(k) + n_{k+1} h(k+1) < 12π, the integer-degree condition.

Validation against `INTEGER_DEGREE_COVERING_BOUND.md`:

| N | Recorded ceiling | Recomputed |
|---:|---:|---:|
| 9 | 43.9847° | 43.9804° |
| 13 | 35.8814° | 35.8819° |
| 18 | 30.3630° | 30.3613° |

The q values agree to four or five digits.

For each N = 19 to 30:

- the target is the ceiling minus at least 0.01°, rounded down to 1/100°;
- qMax is a rational at or above the q of the target angle;
- two affine bounds (a₁, b₁), (a₂, b₂) are chosen to minimize the vertex
  bound at degrees k + 1 and k;
- the a values are rounded up with a margin of 2 × 10⁻⁴.

Then `covering_lower_arccos_of_two_affine_bounds`'s hypotheses were checked
in exact rational arithmetic with π enclosed in [3.141592653, 3.141592654]:
a₁ ≤ c_sec ≤ a₂ and (6N − 12) c_sec + N e_sec < 12π. Finally
`gen_envelope_cert.py` was run for both lines. N = 28 failed the secant
check at 24.18° (margin −0.0014) and passed at 24.17°.

| N | Fejes Tóth (°) | numerical ceiling (°) | target (°) | gain (°) | qMax | L1: a, b | L2: a, b | secant margin | generator |
|---:|---:|---:|---:|---:|---|---|---|---:|---|
| 19 | 29.3889 | 29.528 | 29.51 | 0.1211 | 13873/200000 | 2733/10000, 9/100 | 4459/10000, -3/50 | 0.032 | both lines built |
| 20 | 28.6197 | 28.7591 | 28.74 | 0.1203 | 32819/500000 | 33/125, 2/25 | 17/40, -3/50 | 0.02977 | both lines built |
| 21 | 27.908 | 28.0452 | 28.03 | 0.122 | 1947/31250 | 2567/10000, 7/100 | 4063/10000, -3/50 | 0.0248 | both lines built |
| 22 | 27.247 | 27.3821 | 27.37 | 0.123 | 59291/1000000 | 2407/10000, 7/100 | 779/2000, -3/50 | 0.01278 | both lines built |
| 23 | 26.6308 | 26.7633 | 26.75 | 0.1192 | 7067/125000 | 473/2000, 3/50 | 3743/10000, -3/50 | 0.0091 | both lines built |
| 24 | 26.0548 | 26.1842 | 26.17 | 0.1152 | 2161/40000 | 146/625, 1/20 | 901/2500, -3/50 | 0.00989 | both lines built |
| 25 | 25.5146 | 25.6401 | 25.63 | 0.1154 | 51743/1000000 | 1107/5000, 1/20 | 1739/5000, -3/50 | 0.00173 | both lines built |
| 26 | 25.0067 | 25.1291 | 25.11 | 0.1033 | 49597/1000000 | 21/100, 1/20 | 42/125, -3/50 | 0.02478 | both lines built |
| 27 | 24.528 | 24.6468 | 24.63 | 0.102 | 2383/50000 | 2101/10000, 1/25 | 1627/5000, -3/50 | 0.02009 | both lines built |
| 28 | 24.0758 | 24.1908 | 24.17 | 0.0942 | 45843/1000000 | 501/2500, 1/25 | 1577/5000, -3/50 | 0.03937 | both lines built |
| 29 | 23.6478 | 23.7592 | 23.74 | 0.0922 | 44179/1000000 | 479/2500, 1/25 | 383/1250, -3/50 | 0.02324 | both lines built |
| 30 | 23.2418 | 23.3499 | 23.33 | 0.0882 | 42623/1000000 | 969/5000, 3/100 | 2979/10000, -3/50 | 0.02569 | both lines built |

All 24 envelope certificates were built by the untrusted generator. They
have not been checked by the Lean kernel; that is the first task of the
mission. The generator mirrors the Lean checker's integer interval
arithmetic exactly, by its own documentation.

### Literature

Leaps in Bounds records Fejes Tóth 1943 as the best lower bound for N = 19
to 30, after a complete literature review. The covering literature notes in
LeanSphericalCovering (`docs/research/COVERING_LITERATURE.md`, compiled
2026-11-28 by delegated agents, partly from secondary sources) found no
proved lower bound beyond the Fejes Tóth density bound for the N it
examined (9, 11, 13). They do not cover N = 19 to 30 individually, so a
targeted search for N = 19 to 30 remains a task of the mission. The method
is ours (class A).

## Not changed

The existing problem plans (K28, Tammes 17, Erdős 106, circle-in-circle
21) are unchanged. The three new missions are DRAFT and await the Audit
Agent.

## Update after the Audit Agent's review (2026-12-06)

The audit (PR #7) approved R2 and R3 and returned R1 with REVISE.

R1 changes:

- Square n = 9 is excluded. H(9) is solved, with a Lean proof registered on
  Palomar (PALOMAR-2026-11-20-000006), as already recorded in PROBLEMS.md.
- Square n = 10 is conditional. Optimality was claimed in 2026 by
  arXiv:2603.11107 v2 and aixiv 2611.00609, and neither is a literature
  upper bound on the site. If one is added with an earlier date, the n = 10
  certificates stop counting, including our 2026-11-30 one.
- Upstream PR #174 is the requester's own pull request. Its current diff
  touches only `notes/heilbronn-square.md`, where it keeps the square
  derivation for n = 9..35 as a pending result. The maintainer asked for
  Lean certificates instead of literature rows, to keep the credit with the
  derivation's authors, and the rows were removed.
- Re-checked against `scripts/process_data.py`: notes are not data, so
  merging the PR adds no bound and does not by itself remove any candidate.
  The audit's count of 29 assumed literature rows.
- The remaining risks are a literature row added later, or another
  contributor certifying first, since the note is public. The revised M1
  checks both before submission.
- Candidates are now 54 firm (square 11..36, triangle 9..36) and 1
  conditional (square 10).
