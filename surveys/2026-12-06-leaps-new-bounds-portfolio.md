# Survey: research routes to more New bounds on Leaps in Bounds

Date: 2026-12-06, by the main agent (Claude Code, Opus 5.5).
Request: raise the contributor count "New bounds" of `yuiseki` on Leaps in
Bounds from 77 to about 110 (33 more), preferring routes where one
mathematical result improves several constants. This is a survey only: no
Lean code was changed, nothing was proved or submitted, and no large
computation was run. The research plans of the problems already in the
ledger are unchanged.

Data: `daniel-munro/leaps-in-bounds` at upstream commit `50fe7c0`
(2026-12-05), processed locally with its own `scripts/process_data.py`. The
processed contributor table gives `yuiseki` exactly 77 New bounds, matching
the live page, so the snapshot is current. The open targets with their
current bounds are in
[data/2026-12-06-leaps-open-targets.tsv](data/2026-12-06-leaps-open-targets.tsv)
(Leaps in Bounds data, MIT License).

Update (same day): the routes were pre-verified in
[2026-12-06-leaps-preverification.md](2026-12-06-leaps-preverification.md).
R1 now uses Trela's convex-position bound (32/h³, 27/h³), which is stronger
than the sine bound below. All 106 candidates of R1 to R3 were checked.
Sections 4 to 6 below are kept as written.

Facts and inferences are separated: every number in sections 1 to 3 was read
from the data or the code. The estimates in sections 4 to 6 are mine. They
are marked as estimates and must be checked by the Audit Agent and in
Stage 0 pilots before any mission is made READY.

## 1. How Leaps in Bounds counts New bounds

Read from `scripts/process_data.py` (`list_certificates`, `in_literature`,
`list_contributors`) and `certificates/README.md`:

- A certificate is the discovery of a bound when no earlier source or
  certificate has a bound as strong on the same side. Its role is then
  `discovery`. A certificate for a bound already recorded has role
  `evidence` and counts under "Bounds verified", not "New bounds".
- New bounds counts the discovery certificates of a contributor
  (`submitted_by`) for constants with some non-trivial literature bound on
  either side. Discoveries for constants with no literature bound are
  "unstudied" and are not counted.
- Only verified or attested certificates enter the data. A pull request with
  a certificate awaiting verification counts for nothing until a maintainer
  verifies it.
- A discovery that is later improved on still counts: the code counts every
  certificate whose role is `discovery`, current or not.
- The count can go down. If someone later adds a literature source dated
  before the certificate with a bound at least as strong, that source
  becomes the discovery and the certificate becomes evidence. A source
  dated the same day as the certificate does not displace it.
- Each family improves one side by witness (a construction) and the other
  by a Lean proof (`improve_lower_with` / `improve_upper_with` in the open
  targets). A Lean certificate is either a proof in the Leaps in Bounds
  `formal/` project (Lean v4.36.0, at most 500 kB, verified there), or an
  attested proof in an external project, for example through Palomar.
  Palomar registers only results it judges to be of research interest, and
  may refuse a proof that follows easily from a known bound.

### Three kinds of results, kept apart in this survey

| Class | What it is | Effect on the count |
|---|---|---|
| A. New mathematics | A new inequality or argument, giving bounds no source has. | New bounds, with low risk of being displaced. |
| B. A known theorem at new parameters | A published general theorem or method, evaluated at parameters where the recorded literature is weaker. All 15 circle-in-circle bounds (Oler's inequality) are of this kind. | New bounds by the site's rules, but the mathematics is not new. A source that already printed the same numbers would displace them. |
| C. Formalization of a recorded bound | A Lean proof of a bound the site already records, for example K28 M0 milestone B (`UpperBound 28 7234`) or the Tammes 18 Bachoc–Vallentin proof. | Bounds verified, not New bounds. |

Class C is valuable for the ledger, but it does not move the New bounds
count. Classes A and B both count; B is labelled as such below.

## 2. Snapshot of the site

There are 43 families with 1718 constants. 788 of them are known exactly,
and 930 are open targets. 225 certificates so far are counted as New bounds,
from all contributors, on either side.

The 77 New bounds of `yuiseki` are all Lean certificates on the Lean side:

| Family | Count | Side | Evidence | Argument |
|---|---:|---|---|---|
| heilbronn-triangle | 28 | upper | verified, `Proofs/HeilbronnHull.lean` | triangulation count plus small-ear bound |
| heilbronn-square | 27 | upper | verified, `Proofs/HeilbronnHull.lean` | the same |
| circle-in-circle | 15 | lower | attested (Palomar), LeanCirclePacking | Oler's inequality (class B) |
| spherical-covering | 7 | lower | attested (Palomar), LeanSphericalCovering | integer-degree triangulation bound (class A) |

`yuiseki` also has one Bounds verified, for tammes-18 (class C).

### All families

"Lean side" is the side a Lean proof can improve. "Discoveries" counts the
discovery certificates for constants in the literature, on either side
(all contributors / `yuiseki`). The last column is my assessment of fit with
our libraries for the Lean side, explained in section 3.

| Family id (Leaps in Bounds name) | Constants | Exact | Open | Lean side | Discoveries (all / ours) | Current Lean-side bounds come from | Fit |
|---|---:|---:|---:|---|---:|---|---|
| `ramsey` (Ramsey numbers) | 76 | 9 | 67 | upper | 10 / 0 | Angeltveit–McKay flag/LP computations, recurrences | low |
| `square-packing` (Packing unit squares in a square) | 100 | 52 | 48 | lower | 0 / 0 | Hosono 2026 computer proofs | low |
| `busy-beaver-shift` / `busy-beaver-ones` | 7 / 7 | 5 / 5 | 2 / 2 | upper | 0 / 0 | none | none |
| `kissing-number` (Kissing numbers) | 24 | 6 | 18 | upper | 0 / 0 | SDP (de Laat et al., 2026 preprints) | low |
| `degree-diameter` (Degree-diameter problem) | 162 | 7 | 155 | upper | 6 / 0 | Moore bound minus defects (Feria-Purón–Miller–Pineda 2010, Bannai–Ito 1981) | low |
| `cage` (Cages) | 253 | 83 | 170 | lower | 10 / 0 | Moore bound plus nonexistence (Bannai–Ito, Biggs–Ito, ...) | low |
| `debruijn-newman` | 1 | 1 | 0 | - | 0 / 0 | closed | - |
| `van-der-waerden` (Van der Waerden numbers) | 53 | 7 | 46 | upper | 12 / 0 | Gowers 2001 tower bound for all 46 | medium (k = 3 only), hard |
| `stamp-folding` (Stamp folding) | 29 | 29 | 0 | - | 0 / 0 | closed | - |
| `map-folding` (Map folding) | 87 | 49 | 38 | upper | 18 / 0 | the trivial (mn)! for all 38 | high |
| `disk-covering` (Covering a disk with disks) | 25 | 20 | 5 | lower | 0 / 0 | trivial area bound for n = 22 to 25; Barria 2026 LP for n = 21 | medium |
| `circle-in-equilateral` | 15 | 15 | 0 | - | 0 / 0 | closed | - |
| `circle-in-circle` (Circle packing in a circle) | 36 | 20 | 16 | lower | 15 / 15 | our Oler certificates (22 to 36), Pirl 1969 (21) | medium |
| `circle-in-square` (Circle packing in a square) | 36 | 34 | 2 | lower | 0 / 0 | Markót 2021 interval computation | low |
| `minimal-superpermutation` | 9 | 6 | 3 | lower | 0 / 0 | 2026 computer searches | low |
| `affine-line-arrangements` | 12 | 8 | 4 | upper | 12 / 0 | 3^C(n+1,3), the trivial chirotope count, for n = 10 to 12 | medium, hard |
| `affine-line-arrangements-general-position` | 12 | 9 | 3 | upper | 7 / 0 | exact pseudoline counts | low |
| `golomb-ruler` (Optimal Golomb rulers) | 30 | 28 | 2 | lower | 2 / 0 | exhaustive search | low |
| `schur` (Schur numbers) | 14 | 5 | 9 | upper | 10 / 0 | from R_k(3) via R_4(3) <= 62 | low |
| `weak-schur` (Weak Schur numbers) | 14 | 4 | 10 | upper | 22 / 0 | Lean certificates by others | low |
| `snake-in-the-box` | 13 | 8 | 5 | upper | 0 / 0 | 2^(n-1) - 1 from Huang's sensitivity theorem (Taylor 2026) | low (see 6) |
| `coil-in-the-box` | 12 | 7 | 5 | upper | 0 / 0 | Solov'eva 1987, Lukito 1998 | low |
| `cap-set` (Cap sets) | 8 | 6 | 2 | upper | 0 / 0 | computer proofs | low |
| `no-three-in-line` | 78 | 76 | 2 | upper | 0 / 0 | trivial 2n | low (needs huge SAT) |
| `isosceles-set` | 12 | 12 | 0 | - | 0 / 0 | closed | - |
| `sorting-network-size` / `-depth` | 32 / 32 | 12 / 17 | 20 / 15 | lower | 0 / 0 | 2026 and 2015 computer proofs | low |
| `rectilinear-crossing` | 96 | 24 | 72 | lower | 10 / 0 | Ábrego et al. 2011 (arXiv:1102.5065) for 68 of 72 | medium (K28 program), hard |
| `multicolor-ramsey-triangle` | 7 | 1 | 6 | upper | 5 / 0 | recurrence from R_4(3) <= 62 | low |
| `book-ramsey` (Book Ramsey numbers) | 65 | 55 | 10 | upper | 24 / 0 | Rousseau–Sheehan 1978, flag algebras | low |
| `chromatic-number-space` | 11 | 0 | 11 | lower | 0 / 0 | 2026 unit-distance graph constructions | low |
| `moving-sofa` | 1 | 1 | 0 | - | 0 / 0 | closed | - |
| `lebesgue-universal-cover` | 1 | 0 | 1 | lower | 0 / 0 | Xie 2026 | low |
| `moser-worm` | 1 | 0 | 1 | lower | 0 / 0 | Keller 2026 | low |
| `tammes` (Tammes problem) | 29 | 15 | 14 | upper | 0 / 0 | three-point SDP (Hashimoto 2026) for 16 to 23, Robinson 1961 for 25 to 30 | medium |
| `spherical-covering` (Covering a sphere with equal caps) | 29 | 10 | 19 | lower | 7 / 7 | our certificates (9, 11, 13, 15 to 18), Fejes Tóth 1943 for 19 to 30 | high |
| `heilbronn-square` | 34 | 6 | 28 | upper | 27 / 27 | our certificates (10 to 36), Kung 1970 (9) | high |
| `heilbronn-triangle` | 34 | 5 | 29 | upper | 28 / 28 | our certificates (9 to 36), Chen–Zeng–Zhou 2013 (8) | high |
| `equiangular-lines` | 42 | 41 | 1 | upper | 0 / 0 | SDP (Barg–Yu 2013) | low |
| `unit-distance` (Erdős unit distance problem) | 29 | 20 | 9 | upper | 0 / 0 | Alexeev–Mixon–Parshall 2024 computations | low |
| `binary-code` (Binary codes) | 98 | 58 | 40 | upper | 0 / 0 | SDP (Schrijver, Gijswijt et al.) | low |
| `ternary-covering-code` | 52 | 12 | 40 | lower | 0 / 0 | various, mostly computational | low |

A propagation check (monotonicity and standard recurrences applied to the
recorded bounds) found few gaps. They are listed in section 6, with the
reason each one does not give a Lean certificate on its own.

## 3. Reusable Lean assets

The repositories under `yuiseki/` that matter here, with the modules and
theorems a route would build on:

| Repository (toolchain) | Relevant modules and theorems | Used by routes |
|---|---|---|
| LeanComputationalGeometry (v4.35.0) | `Extremal/HeilbronnHull.lean`: `exists_small_ear_of` (generic over a norm), `hexn_perimeter_le`, `abs_cross_le_hexn`, `square_le_hull`, `triangle_le_hull`, `le_of_check`, `square_upperBound_hull`, `triangle_upperBound_hull`. `Extremal/Triangulation*.lean`, `Extremal/ConvexPolygon.lean`, `Extremal/Ear.lean`, `Polygon/Winding*.lean`. `Extremal/Packing/Oler.lean`: `abs_cross_eq_sin_angle_mul_norms`, `abs_orient_eq_dist_mul_sin_angle`. `Extremal/Packing/AngularOrder.lean`, `OlerComplex`, `OlerPolygon`, `MomentBound`, `CircleInCircleAngularBound`. `Extremal/KEdge*.lean`, `OrderType.lean`, `Crossing.lean`. `VoronoiCover.lean`, `Delaunay.lean`, `Interval/BranchBound.lean`. | R1, R5, R6, R7 |
| LeanCirclePacking (v4.35.0) | Port of the packing modules; `Challenge.lean`/`Solution.lean` for circle-in-circle 22 to 36 (`unit_disk_packing_count_bound`, `packingN_lower`). | R6 |
| LeanGeodesy (v4.35.0) | `Spherical/IntegerDegreeGeneral.lean`: `integer_degree_secant_le`, `no_triangulation_of_two_affine_bounds`, `covering_lower_arccos_of_two_affine_bounds`. `ConvexHullTriangulation`, `VertexAngleSum`, `CoveringTriangulationBridge`, `GeneralPositionReduction`, `FejesTothBound` (`fejesToth_covering_lower_bound`), `CoveringCert*`, Girard and lune area. `Delsarte.lean` (`delsarte_bound`, `tammes_12_optimal`), `BachocVallentin*.lean`, `Tammes18BV8*.lean`, `KissingNumber3.lean`. | R3, R4 |
| LeanSphericalCovering (v4.35.0) | Port of the covering chain, Challenge/Solution for N = 9, 11, 13, 15 to 18; untrusted generator `scripts/research/gen_envelope_cert.py`; Palomar submission notes. | R3 |
| LeanGeometricGraphTheory (v4.35.0) | K28: `AbstractOrderType`, `AllowableSequence`, `C1LowerBound`, `K28Arithmetic`, `K28UpperBound` (milestones A and B audited PASS), `LeapsBridge`. | R7, R9 |
| Leaps in Bounds `formal/` (v4.36.0, not ours, but where our verified certificates live) | `Statements/Folding.lean` (`IsFolding`, `count`); `Proofs/MapFoldingFactorial`, `StampFoldingSmall.count_le`, `StampFoldingCount`/`Eight`/`Nine`, `MapFoldingParallel` (exact 3 × 4 and 3 × 5), `MapFoldingEnumeration`/`Packed` (exact 2 × 2 to 2 × 8, 3 × 3, 4 × 4); `Proofs/HeilbronnHull.lean`; `DiskCoveringArea`, `DiskCoveringSmall`. | R1, R2, R5 |
| LeanGeospatial, LeanSpatialStatistics, LeanSymbolEmergence, FizzBuzzFormalMethodsEdition, LeanRigidBodyDynamics (empty) | Nothing found that bears on an open Lean-side target. | - |

## 4. Candidate routes

Estimates of New bounds are candidates (constants a full success would
improve), followed by my estimate of the realistic yield. Difficulty is low,
medium or high.

| Route | Leaps in Bounds families (official names) | Constants and current Lean-side bounds | Reused repositories and theorems | Missing foundations | Proof strategy | New bounds: candidates / estimate | Math | Formalization | Novelty uncertainty | Class |
|---|---|---|---|---|---|---|---|---|---|---|
| R1. Sharper ear lemma for Heilbronn | Heilbronn triangle problem in a square; ... in a triangle | square n = 9 to 36: 1/8 (n = 9, Kung) and our 1/10 to 1/50; triangle n = 9 to 36: our 1/8 to 1/49 | `HeilbronnHull` (all of it), `abs_cross_eq_sin_angle_mul_norms`, `hexn_perimeter_le`, Mathlib `Real.geom_mean_le_arith_mean_weighted`, `ConcaveOn.le_map_sum`, `strictConcaveOn_sin_Icc` | exterior angles of a convex polygon sum to 2π (or consecutive edge directions are in angular order around a full turn); for the triangle, the quadratic norm Q(x, y) = √(x² + xy + y²) with Q ≤ hexn and \|det(u, v)\| = (2/√3) Q(u) Q(v) sin θ; rational upper bounds on sin(2π/h) for h ≤ 36 | the smallest ear is at most the geometric mean of the ears, which is at most ½ (P/h)² sin(2π/h) by AM-GM and Jensen for sin, with P ≤ 4 (Euclidean ≤ L1 perimeter) in the square and P ≤ 3 in Q (Q ≤ hexn) in the triangle; then max over h of min(1/(2n − h − 2), ear bound) as now | 56 / 50 to 56 | low | low to medium | low | A |
| R2. Block decomposition for map folding | Map folding | all 38 open: 3 × 16 to 7 × 18, upper bound (mn)! | `Statements/Folding.lean`, `MapFoldingFactorial`, exact Lean counts for 2 × 2 to 2 × 8, 3 × 3, 3 × 4, 3 × 5, 4 × 4 and strips up to 9 | the restriction of a folding to a sub-rectangle is a folding of that sub-rectangle (parities shift together, `Cross` is invariant under order-preserving relabelling); counting permutations by their restrictions to the blocks of a partition (multinomial times the product of the counts) | count(m, n) ≤ (mn)! · ∏_B count(B) / \|B\|! for any partition into sub-rectangles B; choose the tiling per (m, n) | 38 / 30 to 38 | low | medium | low to medium (an elementary bound that may appear in Lunnon 1971 or Koehler 1968; check before submitting) | A or B |
| R3. Integer-degree bound for spherical covering, N = 19 to 30 | Covering a sphere with equal caps | 12 constants, lower bound Fejes Tóth 1943 (29.3889° at 19 down to 23.2418° at 30) | LeanGeodesy `IntegerDegreeGeneral`, `CoveringTriangulationBridge`, `CoveringCert*`; LeanSphericalCovering port and Palomar route | per-N envelope certificates; possibly three affine pieces if two are not enough | the same secant contradiction as for N = 9 to 18; 6 − 12/N is not an integer for any N in 19..30, so integrality still helps | 12 / 6 to 12 | low to medium | low (the pipeline exists) | low | A |
| R4. Tammes N = 25 to 30 | Tammes problem | 6 constants, upper bound Robinson 1961 (42.79907° at 25 down to 39.06087° at 30) | LeanGeodesy `BachocVallentin*`, `Tammes18BV8*` (SDP certificate checker), triangulation chain from R3 | either a three-point SDP solution beating Robinson (unknown whether one exists at these N; Hashimoto 2026 covered 16 to 23), or a packing analogue of the integer-degree bound beating Robinson's Theorem Ba, which already uses non-triangular faces | SDP certificate checked in Lean, or the integer-degree argument on Delaunay triangulations | 6 / 0 to 6 | medium | medium to high | medium | A or B |
| R5. Disk covering N = 22 to 25 | Covering a disk with disks | 4 constants with the trivial lower bound 1/√N (0.2132 at 22) against upper bounds near 0.25 | Leaps in Bounds `DiskCoveringArea`, `DiskCoveringSmall`; LeanComputationalGeometry `VoronoiCover` | a per-disk trade-off between the boundary arc covered and the area inside the unit disk; areas of disk–disk intersections | an LP relaxation of that trade-off (the method of Barria 2026, which stops at 21), or a Fejes Tóth hexagon-type bound | 4 / 2 to 4 | medium | medium to high | medium (Barria's method; check for a later version reaching 22 to 25) | B |
| R6. Beyond Oler for circle-in-circle | Circle packing in a circle | 16 constants: our Oler bounds 4.9 to 6.3 (22 to 36), Pirl 1969 (21) | LeanComputationalGeometry `Oler*`, `MomentBound`, `RadialDistance`, `CircleInCircleAngularBound`; LeanCirclePacking | a stronger counting inequality with a boundary layer for disk containers | to be found | 16 / 0 to 16 | medium to high | medium | medium | A |
| R7. K28 and k-edge lower bounds | Rectilinear crossing number of the complete graph | rectilinear-crossing-28 (7233 to 7234) and the lower bounds for n = 28 to 100 from arXiv:1102.5065 | LeanGeometricGraphTheory (K28 M0), LeanComputationalGeometry k-edges | M0 milestone C (the bounds L_k), M1 to M3 | as in the K28 missions; a new k-edge inequality would raise all lower bounds above some n at once | 1 short term, up to about 70 if a new inequality is found / 0 to 1 near term | high | high | low | A |
| R8. Explicit k = 3 van der Waerden bounds | Van der Waerden numbers | W(5..10, 3): 6 constants with Gowers' tower bound | none of ours; Mathlib's Roth theorem goes through the triangle removal lemma (tower-type, no use) | an explicit-constant density increment (Roth) or a Kelley–Meka bound with explicit constants | r_3(N) ≤ N/(c log log N) with explicit c gives W(r, 3) ≤ exp(exp(C r)), far below Gowers | 6 / 0 to 6 | low (known mathematics) | high | medium (explicit forms may exist in the literature) | B |
| R9. Local sequences for line arrangements | Arrangements of lines in the affine plane | n = 10 to 12, upper bound 3^C(n+1,3) | LeanGeometricGraphTheory `AbstractOrderType`, `AllowableSequence` | that the local sequences (the order of crossings along each line, with ties and parallel classes) determine the combinatorial type of the Leaps in Bounds statement | count the local sequences: about (1.4 × 10^7)^10 ≈ 3 × 10^71 for n = 10 against 3^165 ≈ 10^78, and similar gains for 11 and 12 | 3 / 0 to 3 | medium | high | medium | B |

### R1 in more detail

The current certificates use, for a convex h-gon with edge vectors e_i, the
bound ear_i = ½ \|det(e_i, e_{i+1})\| ≤ ½ ‖e_i‖₁ ‖e_{i+1}‖₁ and the
perimeter ‖·‖₁ ≤ 4, giving a smallest ear of at most 8/h². Keeping the sine
of the exterior angle gives

    min_i ear_i ≤ (∏ ear_i)^(1/h) ≤ ½ (P/h)² · ((1/h) Σ sin θ_i) ≤ ½ (P/h)² sin(2π/h),

since Σ θ_i = 2π with θ_i in (0, π) and sin is concave there. In the unit
square P ≤ 4 (Euclidean perimeter at most the L1 perimeter), which gives
8 sin(2π/h)/h². In the triangle, measuring in Q, where Q ≤ hexn so that
`hexn_perimeter_le` gives P ≤ 3, gives (18/√3) sin(2π/h)/h² of the triangle's
area. Both are kept together with the old bounds (take the minimum).

Estimated bounds (floating point; a certificate would use a rational upper
bound slightly above these):

| n | square now | square, R1 | triangle now | triangle, R1 |
|---:|---:|---:|---:|---:|
| 9 | 1/8 | 1/9.00 | 1/8 | 1/8.71 |
| 10 | 1/10 | 1/11.00 | 1/9 | 1/10.00 |
| 12 | 2/25 | 1/14.00 | 1/12 | 1/13.00 |
| 16 | 1/18 | 1/21.00 | 1/18 | 1/20.00 |
| 20 | 2/49 | 1/27.98 | 1/24 | 1/27.00 |
| 24 | 1/31 | 1/35.00 | 1/30 | 1/34.00 |
| 30 | 2/81 | 1/45.46 | 1/40 | 1/44.00 |
| 36 | 1/50 | 1/56.47 | 1/49 | 1/55.00 |

Every n from 9 to 36 improves, by 8 to 14 percent, in both families. An
idealized ear bound (a regular polygon of perimeter π) would add only 3 to
9 percent more, so this lemma captures most of what the hull argument can
give. The triangulation term 1/(2n − h − 2) is then the limit.
`notes/heilbronn-square.md` on the site already says that sharper ear bounds
would improve every n.

### R2 in more detail

Under `Statements/Folding.lean` a folding is an `Equiv` from cells to
levels, with no normalization, and the no-crossing condition compares
creases of the same parity. The relative order of the cells of any
sub-rectangle is then a folding of that sub-rectangle, and a permutation is
determined by the set of levels of each block and the relative order within
each block. Rough gains, using only the Lean-proved exact counts listed
above: a factor of about 10^20 at 3 × 16, 10^16 at 4 × 13, 10^17 at 5 × 11,
10^23 at 6 × 9, 10^15 at 7 × 8 and 10^45 at 7 × 18. These are not marginal
improvements. The bound fits in the Leaps in Bounds `formal/` project like
the factorial certificates, so it can be verified there, with no attestation.

### R3 in more detail

`docs/research/INTEGER_DEGREE_COVERING_BOUND.md` in LeanSphericalCovering
records numerical two-affine ceilings only up to N = 18, and the gain at
N = 13 to 18 was 0.05° to 0.14° over Fejes Tóth. For N = 19 to 30 the
ceiling has not been computed. A Stage 0 pilot should compute the ceilings
with the existing untrusted generator before a mission is written. That is
a cheap computation.

## 5. Recommended routes, in order

1. R2, map folding (38 candidates). One general theorem, improvements by
   15 to 45 orders of magnitude, and the constants are not ours yet. It also
   fits the requested preference best: one result, many constants.
2. R1, Heilbronn ear lemma (56 candidates). One lemma, and every n
   improves. These replace our own certificates of 2026-11-30 by about
   10 percent. The site's rules count them, and its notes invite the
   improvement. Submit the strongest version of the lemma at once, not a
   sequence of small steps.
3. R3, spherical covering N = 19 to 30 (12 candidates). Start with the
   Stage 0 ceilings.
4. As backups: R5 (disk covering, 4), R4 (Tammes, 6), R6 (circle-in-circle,
   16).
5. Long-term research, not counted on for the target: R7 (K28 and
   k-edges), R8 (van der Waerden), R9 (line arrangements).

## 6. Portfolio for 33 more New bounds

| Route | Candidates | My success estimate | Expected | Notes |
|---|---:|---:|---:|---|
| R2 map folding | 38 | 0.8 | 30 | all or nothing on one counting lemma |
| R1 Heilbronn, square | 28 | 0.85 | 24 | the L1 trick avoids perimeter monotonicity |
| R1 Heilbronn, triangle | 28 | 0.75 | 21 | needs the Q-norm comparison |
| R3 spherical covering | 12 | 0.6 | 7 | depends on the Stage 0 ceilings |
| R5 disk covering | 4 | 0.4 | 2 | backup |
| Total | 110 | | about 84 | |

Either R2 alone or R1 alone would exceed 33 if fully successful. The
portfolio runs R2 and R1-square first, which together give 66 candidates.
That leaves a margin for partial failure and for maintainer pushback on R1,
which replaces our own fresh certificates. R1-triangle and R3 are the hedge.
Reaching 110 (33 more) looks realistic. A larger total is possible but
should not be the aim: the count should follow from genuine improvements.

Risks:

- Concentration. R1 replaces our own certificates, which the rules allow
  (a discovery that is later improved still counts), but maintainers may see
  a wave of 10-percent improvements of week-old bounds differently from new
  ground. R2 and R3 have no such issue.
- Retroactive displacement. Class B results (R2 perhaps, R5, R8, R9) can
  lose their discovery role if an earlier source with the same numbers is
  added. Search Lunnon 1971, Koehler 1968 and the OEIS entries before
  submitting R2.
- Attestation. R3 goes through Palomar like the first seven covering bounds.
  Palomar may decline results it considers easy consequences. R1 and R2 can
  be verified directly in the site's `formal/` project (Lean v4.36.0).
- Competition. Map folding has active contributors (18 discoveries by
  others). R2 is not in the site's notes, but someone may find it first.
- Process. Each route needs a DRAFT mission, Audit Agent approval and
  implementation by the Proof Agent. Submissions to Leaps in Bounds and to
  Palomar need the requester's approval.

Findings checked and set aside:

- rectilinear-crossing-100: the recorded lower bound 1,459,912 is below
  ⌈100 · cr̄(99)/96⌉ = 1,461,388 from the recorded n = 99 bound and the
  averaging recurrence. A Lean certificate would first need the n = 99
  bound in Lean (an extension of K28 M0 milestone C). Class B, one constant,
  long-term.
- binary-code-19-4: A(19, 4) ≤ 2 A(18, 4) gives 13,102 against the recorded
  13,104, but A(18, 4) is an SDP bound with no Lean proof, and published
  tables may already have the smaller value. One constant, set aside.
- heilbronn-square-9, heilbronn-triangle-9 and circle-in-circle-21:
  monotonicity in n would give better values from n = 8 or n = 20. However,
  those bounds rest on computer searches or optimality proofs with no Lean
  proof. R1 improves n = 9 anyway.
- snake-in-the-box n = 9 to 13: older explicit upper bounds (for example
  Snevily's) may already beat 2^(n−1) − 1 at these n. A Lean proof would
  then be class C in substance, so this is not counted. Recheck the
  literature first.
- Not counted toward the target, as class C: K28 M0 milestone B
  (`UpperBound 28 7234`, a recorded bound) and milestone C (the recorded
  lower bounds L_k).

## 7. Next steps (not started)

- Stage 0 for R3: compute the two-affine ceilings for N = 19 to 30 with the
  existing generator (minutes of CPU).
- Literature checks: published upper bounds on map foldings (R2); later
  versions of Barria 2026 (R5); three-point SDP values for Tammes N = 25 to
  30 (R4).
- If the requester agrees, DRAFT missions for R2, R1 and R3 in the ledger,
  for the Audit Agent.

## Reproduction

The table data come from `scripts/process_data.py` of Leaps in Bounds at
`50fe7c0`, run in a virtual environment with its `requirements.txt`. That
writes `_data/contributors.yml`, `_data/open_targets.yml`,
`_data/certificates.yml` and `_data/constants.yml`. The R1 estimates
evaluate max over h of min(1/(2n − h − 2), old ear bound, new ear bound) in
floating point. The R2 gains are log10(|B|!) − log10(count(B)), summed over
a simple tiling.
