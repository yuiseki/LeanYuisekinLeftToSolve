# Research assets: Lean 4 / Mathlib libraries for open problems in geometry

An inventory of the sibling Lean libraries that can be reused when attacking open problems in
discrete, computational, convex, extremal, spherical and distance geometry, and in packing and
covering. It records what each library formalizes, which headline theorems are actually proved
(with exact Lean names and repo-relative file paths), which machinery is reusable, and what is
missing.

Snapshot taken 2026-12-05 by reading the working trees (no build was run). Every theorem name
below was checked with grep to exist as a `theorem` or `lemma` declaration at the recorded commit.
Statements marked "inference" are this inventory's judgement, not something a library claims.

Conventions:

- Paths are relative to the root of the library's own repository.
- "Files" and "lines" count tracked `*.lean` files (`git ls-files`), including examples, audits
  and vendored ports, so they are approximate.
- "sorry" is an approximate count: `grep -w sorry` over tracked `.lean` files, dropping lines
  that start with `--`. Docstrings that mention the word are still counted, so the raw number is
  an upper bound; the breakdown says how many are real holes.

## Summary table

| Library | GitHub | HEAD (date) | Toolchain | Files / lines | sorry (approx.) | Relevance to open geometry problems |
| --- | --- | --- | --- | --- | --- | --- |
| LeanComputationalGeometry | https://github.com/yuiseki/LeanComputationalGeometry | `4b1c929` (2026-12-05) | v4.35.0 | 162 / 52,253 | 0 | High: planar predicates, hulls, triangulations, Heilbronn, crossing numbers, Oler, circle-in-circle, interval B&B |
| LeanGeodesy | https://github.com/yuiseki/LeanGeodesy | `a73ae85` main (2026-12-02); branch `agy` `b5d26aa` (2026-12-02) | v4.35.0 | 186 / 44,605 (main) | 0 | High for spherical codes: Delsarte LP, Bachoc-Vallentin SDP, K(3) = 12, Tammes 12 and 18, covering certificates |
| LeanSphericalCovering | https://github.com/yuiseki/LeanSphericalCovering | `c8d40e3` (2026-12-02) | v4.35.0 | 45 / 18,416 | 9 raw, 7 intentional (Challenge), 0 in proofs | High for spherical covering: Girard, cap/lune area, hull-facet triangulation, envelope certificates, 7 new lower bounds |
| LeanCirclePacking | https://github.com/yuiseki/LeanCirclePacking | `bd26ea5` (2026-12-05) | v4.35.0 | 73 / 31,523 | 23 raw, 19 intentional (Challenge), 0 in proofs | High for planar packing: standalone Oler / Folkman-Graham port with Mathlib-only statements |
| LeanSpatialStatistics | https://github.com/yuiseki/LeanSpatialStatistics | `8b20c34` (2026-11-30) | v4.35.0 | 35 / 5,796 | 0 | Low: separation vs covering measure bounds, hard-core thinning |
| LeanGeospatial | https://github.com/yuiseki/LeanGeospatial | `87a8489` (2026-12-01) | v4.35.0 | 92 / 18,290 | 0 | Low: qualitative topology (RCC8, DE-9IM), spherical cube partitions |
| LeanSymbolEmergence | https://github.com/yuiseki/LeanSymbolEmergence | `45ff887` (2026-11-29) | v4.34.0 | 48 / 10,532 | 0 | None for geometry (finite Markov chains, Bayesian inference) |
| leaps-in-bounds (fork, statement source only) | https://github.com/yuiseki/leaps-in-bounds | `962d70e` (2026-12-03) | v4.36.0 (`formal/`) | 141 / 31,901 | 1 raw (a docstring) | Statement predicates for 35 constant families, many geometric |

Full SHAs: LeanComputationalGeometry `4b1c929238ea582d956a5de8214277f9c467db0a`; LeanGeodesy main
`a73ae859790c9a6568bdc87068c9edc46173647e`, `agy` `b5d26aa162a2200d738eef50b4bacd0ff8a8ff7b`;
LeanSphericalCovering `c8d40e3e78c140c05797cd34ba5dbb7c2ae7bfd9`; LeanCirclePacking
`bd26ea5d9e569b260d3321903116ad6ed423a9fc`; LeanSpatialStatistics
`8b20c34a3e2205d4c52beaecc1c95ccf0150faa4`; LeanGeospatial
`87a8489624ea0c28fdf7ea65a410383bc885a215`; LeanSymbolEmergence
`45ff887fb4a09dca710fbdd4c2c73adf1b1f12e4`; leaps-in-bounds
`962d70e853bd153cf2ac43e1d198bb0f1b79c2c0`.

Interoperability: every library except LeanSymbolEmergence and the Leaps fork pins the same
Mathlib revision (`56a00585...`) on Lean v4.35.0, and the plane is the same type in all of them
(`EuclideanSpace ℝ (Fin 2)`, a reducible abbreviation named `Point2D`, `Geospatial.Point2D`,
`Geodesy.E2`). LeanCirclePacking and LeanSphericalCovering are standalone module-system ports
(no package dependency) of 64 LeanComputationalGeometry modules and 40 LeanGeodesy modules
respectively. All libraries state that their theorems depend only on `propext`,
`Classical.choice` and `Quot.sound`, and keep `Axioms.lean` audit files.

## 1. LeanComputationalGeometry

Main definitions:

- Orientation and predicates: `orient`, `cross`, `Segment`, `Triangle`, `RawPolygon`,
  `RawPolygon.IsSimple`, winding numbers (`edgeContribution`, `RawPolygon.windingNumber`), closed
  and open regions, ears, diagonals, `IsTriangulation`, DCEL, half-plane clipping.
- Exact layers: `IPoint` (integers) and `QPoint` (rationals) with `orientI`, `inCircleI`,
  `orientQ`, `lineInterQ`, `circumcenterQ`, all proved equal to the real constructions.
- Simulation of Simplicity for the orientation test (`orientSoS`).
- Extremal layer (`Extremal/`): `IsSpread` (score of `k` points), `IsSep K δ x`
  (δ-separated configurations in a metric space), Heilbronn constants, order types, k-edges,
  rectilinear crossing counts, `supportFn` / `widthFn`, `IsBallPacking K r x`, `erodedRegion`,
  `IsCircleInCirclePacking`, `maxSeparation`, `maxPackingRadius`, `PlanarSimplicialComplex`
  with `area`, `perimeter`, `eulerCharacteristic`, `olerFunctional`.
- Interval arithmetic: `Ival` (rational endpoints, exact), `IExpr` (constants, variables, `+`,
  `-`, `×`, square only).
- First steps beyond the plane: `Foundation.lean` (`PointN n`, `orientN`), `Space3D/`
  (`orient3d`, InSphere, ray-triangle, AABBs, Kuhn decomposition), `Sphere/` (spherical
  orientation, gnomonic projection, spherical hulls and Voronoi cells), `SpatialIndex/`.

Headline theorems (all files under `LeanComputationalGeometry/`):

| Result | Lean name | File |
| --- | --- | --- |
| Oler / Folkman-Graham inequality for finite planar simplicial complexes with unit-separated vertices | `PlanarSimplicialComplex.oler_global_bound` | `Extremal/Packing/OlerComplex.lean` |
| Oler in a disk, any position: `n ≤ (2/√3)πρ² + πρ + 1` | `PlanarSimplicialComplex.oler_bound_in_disk` | `Extremal/Packing/OlerComplex.lean` |
| Oler with hull area and hull side lengths, no three collinear only | `generalPosition_oler_bound_by_hull_sides` | `Extremal/Packing/OlerComplex.lean` |
| Perturbation to general position | `exists_close_generalPosition_configuration` | `Extremal/Packing/OlerComplex.lean` |
| Unit-circle packing count bound; rational radius thresholds `n = 22..36` | `PlanarSimplicialComplex.oler_unit_circle_packing_bound`, `PlanarSimplicialComplex.oler_unit_circle_packing_radius_gt_rational_threshold` | `Extremal/Packing/OlerComplex.lean` |
| Longest-edge three-case split; an edge lies in at most two triangles | `exists_longest_edge_incidence_cases`, `incidentTriangles_card_le_two` | `Extremal/Packing/OlerComplex.lean`, `Extremal/Packing/SimplicialComplex.lean` |
| Exact circle-in-circle optima for `n = 1..7`, with attaining configurations | `exists_circleInCirclePacking_one_iff` ... `exists_circleInCirclePacking_seven_iff` | `Extremal/Packing/CircleInCircleOptimal.lean` |
| Optimal radius `R(n) = 1 + 2/Dₙ` via unit-disk maximum separation | `exists_circleInCirclePacking_iff_unitDiskOptimalRadius`, `unitDiskMaxPackingRadius_eq_maxSeparation_div_add_two` | `Extremal/Packing/CircleInCircleReduction.lean` |
| Area bound `R ≥ √n`; second-moment bound `R ≥ 1 + √(2(n-1)/n)` | `sqrt_card_le_of_circleInCirclePacking`, `moment_separation_bound` | `Extremal/Packing/CircleInCircleReduction.lean`, `Extremal/Packing/MomentBound.lean` |
| Angular (chord) lower bounds | `circleInCircle_chord_lower_bound`, `angular_lower_bound_of_circleInCirclePacking` | `Extremal/Packing/CircleInCircleAngularBound.lean` |
| Existence of optimal ball packings in compact regions | `exists_optimal_ballPacking`, `exists_optimal_sep` | `Extremal/Packing/Compactness.lean`, `Extremal/Configuration.lean` |
| Heilbronn: `H(n) ≤ 1/(n-1)` for `n ≥ 7`, `Δ(n) ≤ 1/(n-1)` for `n ≥ 15` | `square_upperBound_sub_one`, `triangle_upperBound_sub_one` | `Extremal/Heilbronn.lean` |
| Heilbronn hull bounds `min(1/(2n-h-2), 8/h²)` turned into numbers by `decide` | `le_of_check`, `square_upperBound_hull`, `triangle_upperBound_hull`, `square_upper_36`, `triangle_upper_9` | `Extremal/HeilbronnHull.lean` |
| Heilbronn in a triangle, 4 points: `Δ(4) = 1/3` | `triangle_eq_4` | `Extremal/HeilbronnFour.lean` |
| Triangulation of a general-position point set: `2n - h - 2` triangles, edge-to-edge, areas sum to the hull measure | `exists_triangulation`, `exists_triangulation_full` | `Extremal/Triangulation.lean`, `Extremal/TriangulationFaces.lean` |
| Small triangle in a convex region via fans | `exists_fan`, `exists_small_triangle`, `exists_fan_pocket_or_convex` | `Extremal/Fan.lean` |
| Rectilinear crossing: Klein, `cr̄(K₇) = 9`, `cr̄(K₈) ≥ 18` | `klein`, `rectilinearCrossing_seven`, `crossings_eight_ge_eighteen`, `crossings_eight_eq` | `Extremal/Crossing.lean`, `Extremal/KEdgeHull.lean` |
| Crossings vs k-edges identity; `e₀ = h` | `crossings_add_sum_ek`, `ek_zero_eq_hullCount`, `ekLe_one_ge` | `Extremal/KEdge.lean`, `Extremal/KEdgeHull.lean` |
| Order types; four points convex iff one crossing | `orient_plucker`, `convexPosition4_iff` | `Extremal/OrderType.lean` |
| Cauchy-type perimeter formula for convex polygons; perimeter `≤ 2π·radius` | `strictlyConvexSeq_perimeter_eq_integral_width`, `strictlyConvexSeq_perimeter_le_two_pi_mul_radius` | `Extremal/Width.lean` |
| Width: total variation of a functional is twice the width | `sum_abs_lf_eq_two_width`, `rect_perimeter_eq` | `Extremal/Width.lean` |
| No four equidistant points in the plane | `no_four_equidistant_points_in_plane` | `Extremal/Packing/MomentBound.lean` |
| Monotone chain hull, sound and complete, `n⌈log₂ n⌉ + 5n` comparisons | `monotoneChainI_correct`, `convexHullI_complete`, `monotoneChainCost_le`, `extremePoints_monotoneChainI` | `MonotoneChain/` |
| Ear clipping: `n - 2` triangles, disjoint interiors, exact cover | `IsSimple.length_earClip`, `IsSimple.pairwise_disjoint_earClip`, `IsSimple.mem_region_iff_earClip` | `Polygon/EarClip.lean` |
| Simulation of Simplicity | `orientSoS_spec`, `orientSoS_ne_zero` | `Perturbation.lean` |
| Exact covering radius of a convex polygon by finitely many sites | `covers_coverRadSqQ`, `coverRadius_eq` | `VoronoiCover.lean` |
| Voronoi / Delaunay duality | `circumcenter_mem_voronoiCell`, `emptyCircle_iff_voronoi` | `Voronoi.lean`, `Delaunay.lean` |

Reusable machinery:

- Certificate checkers proved sound: `checkHullI_sound` (`ExactHull.lean`),
  `checkTriangulationI_sound` (`ExactPolygon.lean`), `checkDelaunayI_sound` (`ExactVoronoi.lean`),
  `checkCirclePacking_sound` (`Extremal/Packing/Certificate.lean`, common-denominator integer
  witnesses for circle-in-circle upper bounds, plus a Python converter
  `scripts/convert_circle_packing_witness.py`).
- Interval arithmetic and bisection: `IExpr.ieval_mem` (`Interval/Arith.lean`),
  `provePos_sound`, `proveNonneg_sound`, `lowerBound_le`, `min_bracket`
  (`Interval/BranchBound.lean`). Polynomial expressions only.
- Generic extremal infrastructure: `IsSep.le_of_cover`, `IsSep.cover_of_maximal`,
  `exists_cover_of_not_isSep`, `IsSep.isometry`, `IsSep.smul` (`Extremal/Configuration.lean`);
  `IsBallPacking` equivalences and dilation (`Extremal/Packing/Basic.lean`); area additivity
  `sum_volume_le`, `exists_area_le` (`Extremal/Area.lean`).
- Euler characteristic of a planar simplicial complex under deletions
  (`eulerCharacteristic_deleteInteriorEdgePair` and siblings,
  `Extremal/Packing/SimplicialComplex.lean`), only in the Oler setting.
- Angle and polar tools: `AngularOrder.lean` (cyclic order of directions, gap sums equal `2π`),
  `RadialDistance.lean` (`dist_eq_two_mul_radius_sin_half_angle`), `RegularPolygon.lean`.
- Leaps in Bounds bridges: `Extremal/Packing/LeapsInBounds.lean` (`radicalLowerBound_four`,
  `radicalLowerBound_six`, `radicalLowerBound_seven` against a restated copy of the statements).
- Research scripts (untrusted): `research/extremal/heilbronn_search.py`, `no3_bench.py`.

Plausible uses (inference):

- Optimality of circle packings in a circle for a specific `n ≥ 8`: available are the packing
  predicate, the exact `R(n) = 1 + 2/Dₙ` reduction, upper-bound witnesses via
  `checkCirclePacking_sound`, Oler, area and moment lower bounds. Missing: a sound
  configuration-space branch-and-bound (the interval module proves positivity of one polynomial
  on one box, it does not subdivide `n`-point configuration spaces), contact-graph or local
  rigidity arguments, interval enclosures for `sqrt` and trigonometric terms.
- Heilbronn upper bounds for specific `n`: the hull/triangulation route is in place and turns
  into numbers by `decide`. Missing: the executable lower-bound checker (roadmap step 4 in
  `docs/EXTREMAL_ROADMAP.md`), interval proofs over neighbourhoods of a configuration.
- Rectilinear crossing numbers `cr̄(K₈) = 19`, `cr̄(K₉) = 36`: the k-edge identity is in place.
  Missing: the general `E_{≤k} ≥ 3 C(k+2, 2)` bound (needs allowable sequences) or a verified
  order-type enumeration.
- Covering problems in convex polygons (disk covering of a square): exact covering radius of
  given sites gives upper bounds; no lower-bound method for coverings by `n` disks.

Known gaps (from `README.md`, `docs/EXTREMAL_ROADMAP.md`, `docs/research/PLANAR_PACKING_PLAN.md`):

- Oler with the convex hull's own area and perimeter for arbitrary (collinear, repeated)
  configurations is open; the arbitrary-position result exists only in disk form.
- Triangulations of degenerate inputs (three collinear, repeated points) are not covered.
- Delaunay: `checkDelaunayI` is a local check only and does not check that triangles tile the
  hull; tiling and fast construction are listed as later.
- Perturbed InCircle and propagation of SoS through whole algorithms are not formalized.
- Order types: chirotope axioms beyond the three-term relation and realizability are not
  formalized. `E_{≤1} ≥ 9` is not proved for `h = 4`.
- Heilbronn: `H(5..8)` exact values are not done; the convex-chain candidate lemma is unproved.
- No-three-in-line: validity and `2n` only; the SAT encoding is not formalized.
- Lower bounds `Ω(n log n)`, interval-tree and k-d tree complexity bounds are not formalized.

## 2. LeanGeodesy

Most of the library is geodesy and GIS (ellipsoids, projections, CRS, tiles, HEALPix, H3, S2).
The research-relevant part is `LeanGeodesy/Spherical/`. Branch `agy` is strictly ahead of
`main` (the merge base is `main`'s HEAD) and adds 14 spherical-covering modules; those are the
modules ported into LeanSphericalCovering (section 3).

Main definitions (`LeanGeodesy/Spherical/Packing.lean`, `Topology.lean`, `GramCode.lean`):
`UnitSphere`, `geoDist`, `chordDist`, `openCap`, `closedCap`, `IsSphericalCode`, `IsSeparated`,
`IsCovering`, `contactGraph`, `coveringRadius`, `IsCodeIn` (codes in any real inner product
space), `IsPDKernel`, `PosSumKernel`, Delsarte and Bachoc-Vallentin certificate structures
(`DelsarteCert`, `BVCert5`, `BVCert6`, `BVCert8`).

Headline theorems (files under `LeanGeodesy/Spherical/`):

| Result | Lean name | File |
| --- | --- | --- |
| Tammes optimal for `N = 2..6` | `tammes_2_optimal`, `tammes_3_optimal`, `tammes_4_optimal`, `tammes_5_optimal`, `tammes_6_optimal` | `Packing.lean` |
| Tammes optimal for `N = 12` (Delsarte LP) | `tammes_12_optimal` | `Delsarte.lean` |
| Kissing number in dimension 3 is 12 (three-point SDP certificate) | `kissingNumber_three_exact`, `kissingNumber_three_upper`, `kissingNumber_three_lower` | `KissingNumber3.lean` |
| `A(3, 317/500) ≤ 17`, so `T(18) < 50.655°`, improving Robinson 1961 | `sphericalCode_three_upper_317_500`, `tammes_18_strict_upper_317_500`, `tammes_18_lt_50_655_deg`, `robinson18_strict_improvement` | `Tammes18BV8.lean` |
| The same in Leaps in Bounds' statement form | `tammes18_upperBound_leapsInBounds` | `Tammes18LeapsInBounds.lean` |
| Delsarte LP bound for every positive kernel in every dimension; LP and SDP weak duality | `delsarte_general`, `lp_weak_duality`, `sdp_weak_duality`, `posSemidef_of_ldlOK` | `Certificate.lean` |
| Degree-4 Legendre Delsarte bound | `delsarte_bound` | `Delsarte.lean` |
| Covering optima `N = 2, 3, 4` | `covering_2_optimal`, `covering_3_optimal`, `covering_4_optimal` | `CoveringLowerBound.lean` |
| Covering certificate (box subdivision of the cube faces, exact rationals) | `checkCover_sound`, `isCovering_of_checkCover`, `coveringRadius_le_of_checkCover` | `CoveringCert.lean` |
| Existence of optimal packings and coverings; monotonicity in `N` | `exists_optimal_packing`, `exists_optimal_covering`, `optimalCoveringRadius_succ_le` | `Topology.lean` |
| `cos(coveringRadius) = min_u max_i ⟪pᵢ, u⟫` | `cos_coveringRadius_eq_configMinimumSupport` | `CoveringSupport.lean` |
| Codes in dimension `d` are PSD unit-diagonal matrices of rank `≤ d` | `exists_code_iff_gram_rank`, `simplex_bound` | `GramCode.lean` |

Reusable machinery: kernel-decidable rational certificate verifiers with soundness theorems
(`DelsarteCert.sound`, `BVCert5.sound`, `BVCert6.sound`, `BVCert8.sound`), each with negative
tests that reject malformed certificates; Legendre polynomials to `P₁₆` with PSD addition
theorems (`Legendre12.lean`, `Legendre16.lean`); three-point Gram geometry (`ThreePoint.lean`);
Bernstein-basis nonpositivity checks; Jucovič's 9-point configuration with exact radius
(`Jucovic9.lean`, `coveringRadius_jucovicStar`) and a 9-point reduction framework
(`NinePoint.lean`, `NinePointReduce.lean`, `NinePointElim.lean`).

Plausible uses (inference):

- Upper bounds for Tammes `N` and spherical codes `A(3, s)`: the full pipeline exists for `S²`
  (SDP certificate generated outside, checked by `decide`). New `N` needs new certificates and
  possibly higher-degree Legendre PSD lemmas.
- Kissing numbers and codes in dimension `d ≥ 4`: the general Delsarte theorem is dimension-free,
  but only the degree-2 Gegenbauer kernel (`isPDKernel_gegenbauer2`) is proved PSD for general
  `d`; higher-degree Gegenbauer positivity is missing, as are three-point kernels beyond `S²`.
- Tammes lower bounds (explicit constructions): no generic separation-certificate checker for
  normalized rational vectors was found (`checkCover` handles coverings).

Known gaps: `docs/COVERING.md` and `docs/research/` record the 9-point covering optimality as
open (`TTPHarmonic` is an unproved hypothesis); `docs/REFERENCE.md` describes cap-area computation
as open on `main` (it is done on `agy`, see section 3). `contactGraph` is defined but has almost
no theory (2 occurrences in the library).

## 3. LeanSphericalCovering

A standalone port of 40 LeanGeodesy modules (branch `agy`, commit `b5d26aa`) with a Mathlib-only
Challenge/Solution interface (`Challenge.lean` has 7 intentional `sorry` holes; `Solution.lean`
proves them).

Main definitions: spherical surface measure on `UnitSphere`, caps, hemispheres, lunes, vertex
spherical triangles, `IsFacet` (hull facets), `InGeneralPosition`, `isoscelesAreaFunction`,
`SphericalInscribedTriangulation`, `EnvelopeCertificate` with interval arithmetic on scaled
integers (`addI`, `mulI`, `divPosI`, `sinSmallI`, `cosSmallI`, `arctanNonnegI`).

Headline theorems (files under `LeanGeodesy/Spherical/` unless stated):

| Result | Lean name | File |
| --- | --- | --- |
| New lower bounds for spherical covering, N = 9, 11, 13, 15, 16, 17, 18 (43.97°, 39.25°, 35.86°, 33.31°, 32.23°, 31.24°, 30.33°) | `LeanSphericalCovering.covering9_lower` ... `covering18_lower` (Challenge/Solution); `covering_nine_lower_arccos_837_1163`, `covering_eleven_lower_arccos_17457_22543`, `covering_thirteen_lower_arccos` etc. | `Challenge.lean`, `Solution.lean`; `CoveringCert9Sharp.lean`, `CoveringCert11.lean`, `CoveringCertBatch13to18.lean` |
| Girard's theorem for positively oriented spherical triangles | `surfaceAreaMeasure_vertexSphericalTriangle_girard` | `TriangleAngle.lean` |
| Lune area | `surfaceAreaMeasure_sphericalLune` | `Lune.lean` |
| Cap area | `surfaceAreaMeasure_openCap_acute` and companions | `CapAreaAll.lean`, `CapArea.lean` |
| Hull facets of a covering configuration triangulate the sphere, areas sum to `4π` | `sum_surfaceAreaMeasure_facets_eq_four_pi`, `exists_facet_mem_openVertexSphericalTriangle` | `ConvexHullTriangulation.lean` |
| Vertex angle sums equal `2π` | `sum_vertexInteriorAngle_eq_two_pi` | `VertexAngleSum.lean` |
| Perturbation of a covering into general position | `exists_generalPosition_perturb`, `exists_generalPosition_covering_lt` | `GeneralPositionReduction.lean`, `CoveringTriangulationBridge.lean` |
| Fejes Tóth's 1943 lower bound for all `N > 2`; optimality for `N = 6, 12` | `fejesToth_covering_lower_bound`, `covering_6_optimal`, `covering_12_optimal` | `FejesTothBound.lean` |
| Envelope certificate checker soundness | `checkEnvelope_sound` | `EnvelopeCertificateSound.lean` |
| Two affine area-angle bounds plus integer degrees exclude a triangulation | `no_triangulation_of_two_affine_bounds`, `covering_lower_arccos_of_two_affine_bounds` | `IntegerDegreeGeneral.lean` |
| Face count `F = 2N - 4` derived algebraically from area `4π` and angle sums | (in `IntegerDegreeBound.lean`, structure field `hF` and its derivation) | `IntegerDegreeBound.lean` |

Reusable machinery: the whole chain "covering below r implies a general-position inscribed
triangulation with circumradius parameter at most `q`, whose areas and angles must satisfy
certified affine inequalities" is generic in `N`; a new `N` needs only a new pair of envelope
certificates (`cert*_L1`, `cert*_L2`) produced by the untrusted generator in
`scripts/research/`. Rigorous polynomial bounds for sin, cos and arctan
(`EnvelopeCertificateSound.lean`) are the only transcendental interval arithmetic found in any
of the libraries.

Plausible uses (inference): further spherical covering lower bounds for `N = 19..30` (listed as
open targets in `docs/research/SPHERICAL_COVERING_TARGETS.md`); the area-angle-degree method
might transfer to spherical packing (Tammes lower-level arguments of Robinson type) and to
point-on-sphere energy problems that reduce to triangulations, provided the analogous local
inequalities are certified.

Known gaps (`docs/research/COVERING_GLOBAL_PLAN.md`, partly older than `FejesTothBound.lean`):
no combinatorial Euler formula for polytopes or sphere triangulations (the face count is
recovered algebraically instead); no general facet structure of 3-dimensional convex hulls for
degenerate configurations (handled by perturbation); the fixed-circumradius extremal theorem for
arbitrary (non-isosceles, circumcenter outside) spherical triangles is open; exact optimality
for `N = 9` remains open. These are lower bounds only, not optima; the README states no
independent review or Palomar run has confirmed them.

## 4. LeanCirclePacking

A standalone port of 64 LeanComputationalGeometry modules (commit `4b1c929`) packaging Oler's
inequality with Mathlib-only statements. The library-level proofs are the same as in section 1.

Headline theorems (namespace `LeanCirclePacking`, `Challenge.lean` / `Solution.lean`):
`folkman_graham_oler_inequality`, `oler_inequality_in_disk`, `unit_disk_packing_count_bound`,
`unit_disk_packing_radius_lower_bound`, and fifteen numeric bounds `packing22_lower` through
`packing36_lower` (`R(n) ≥ 4.9 ... 6.3`, far from optimal). Bridges in
`LeanCirclePacking/Oler.lean`: `oler_packing_radius_lower_bound`,
`oler_packing_radius_gt_rational_threshold`.

Reusable machinery: the Challenge/Solution/`StatementSanity.lean`/`ExternalStatementMatch.lean`
pattern (statements checked by `Iff.rfl` against snapshots of Leaps in Bounds definitions), proof
hygiene and comparator scripts (`scripts/check_proof_hygiene.py`, `scripts/run_comparator.py`,
`scripts/gen_statements.py`), and Leaps certificate YAML for `n = 4, 6, 7, 22..36` under
`certificates/leaps-in-bounds/`. The angular proofs of `R(4) ≥ 1 + √2`, `R(6) ≥ 3`, `R(7) ≥ 3`
are in `certificates/leaps-in-bounds/formal/`, outside this build.

Known gaps (`docs/PROOF.md`, `formalization.yaml` `status.scope`): Oler with the hull's own area
and perimeter is proved only for points with no three collinear
(`generalPosition_oler_bound_by_hull_sides`); Oler for convex containers other than disks is not
formalized; how closely the edge-flip step follows Folkman and Graham has not been checked
against the paper.

Plausible uses (inference): circle packing in squares, triangles or other convex containers
needs Oler for general convex regions (missing) plus container predicates (absent here; the
Leaps fork has statements and a few small proofs).

## 5. LeanSpatialStatistics

Spatial statistics foundations (Moran's I, variograms, kriging, Gaussian conditioning). Geometry
content is small: `card_mul_le_of_minSep` (`PointProcess/Basic.lean`, measure bound for
separated point sets), `measure_le_card_mul_of_covers`, `covers_minSep_bound`
(`PointProcess/Design.lean`, fill distance against separation), `thin_maximal`
(`PointProcess/HardCore.lean`, greedy hard-core thinning). Plausible use (inference): elementary
volume-counting bounds for packings and coverings in normed spaces; the same facts partly
overlap `Extremal/Configuration.lean` in LeanComputationalGeometry. Known limits are in
`docs/LIMITATIONS.md`.

## 6. LeanGeospatial

Qualitative spatial reasoning: RCC8 composition and path consistency, DE-9IM and Simple Features,
GeoSPARQL, a JSON prover executable, region topology, `Circle/` (RCC8 on the circle),
`Spaces/SphericalPartition.lean` (cube-face hierarchical partition of `S²` with gnomonic face
coordinates). No metric extremal results. Plausible use (inference): none direct for open
geometry problems; possibly the hierarchical sphere partition as a cell structure for
subdividing `S²` in a branch-and-bound.

## 7. LeanSymbolEmergence

Bayesian inference, Metropolis-Hastings, Doeblin convergence of finite Markov chains, naming
games. Uses Mathlib revision `5ed29652...` and Lean v4.34.0, unlike the others. No geometry
content was found (matches for "geometric" refer to geometric convergence rates). Not a research
asset for this purpose.

## 8. Leaps in Bounds fork (statement source, not our library)

`formal/LeapsInBounds/Statements/` defines statement predicates for 35 constant families. The
geometric ones are `CircleInCircle`, `CircleInSquare`, `CircleInTriangle`, `SquarePacking`,
`DiskCovering`, `SphericalCovering`, `Tammes`, `KissingNumber`, `Heilbronn`, `NoThreeInLine`,
`RectilinearCrossing`, `UnitDistance`, `ChromaticNumberSpace`, `EquiangularLines`,
`IsoscelesSet`, `LineArrangement`, `LebesgueCover`, `MoserWorm`, `MovingSofa`. Each typically
defines a configuration predicate (for example `IsPacking`, `IsSeparated`, `Covers`, `IsSpread`,
`IsKissingConfiguration`, `unitDistanceGraph`, `IsMovingSofa`) and `LowerBound`, `UpperBound`,
`RadicalLowerBound`, `RadicalUpperBound`. Our libraries match some of these by `Iff.rfl` against
snapshots (circle-in-circle, spherical covering, Tammes 18, Heilbronn). The fork's own
`Proofs/` holds small results (for example `CircleInSquare3.lean`, `CircleInSquare4.lean`,
`CircleInSquare6.lean`, `CircleInSquare12.lean`, `DiskCoveringArea.lean`, `HeilbronnHull.lean`,
`MoserWormKeller.lean`). Its `formal/` uses Lean v4.36.0 and a different Mathlib revision
(`fc4f59e5...`), so statements must be copied or re-matched rather than imported.

## 9. Cross-cutting gaps

Searched with case-insensitive grep over tracked `.lean` files of all seven libraries. "Absent"
means no relevant match; false positives (for example "quadratic" for DRAT) were inspected and
discarded.

| Foundation | Observed state |
| --- | --- |
| Configuration-space branch-and-bound (subdivide the space of `n`-point configurations with sound pruning) | Absent. `Interval/BranchBound.lean` bisects boxes for one polynomial `IExpr`; `CoveringCert.lean` subdivides the sphere's directions, not configurations. |
| General interval arithmetic with `sqrt`, trigonometric and inverse trigonometric functions | Only inside `EnvelopeCertificate*.lean` (sin, cos, arctan, problem-specific). `IExpr` has no division, `sqrt` or transcendental nodes. |
| SAT / DRAT / LRAT certificate import | Absent (no matches). The no-three-in-line SAT encoding is explicitly not formalized. |
| Rigidity (infinitesimal, stress certificates), contact graphs | Absent. "rigid" matches only rigid motions (`Camera.rigid`); `contactGraph` is defined in LeanGeodesy with no theorems. |
| Delaunay triangulation as a tiling; constrained Delaunay; Voronoi diagram as a complex | Partial: Voronoi cells, empty-circle duality, local Delaunay checker; tiling explicitly not done. Spherical Voronoi cells exist (`sphVoronoiCell_eq`, LeanGeodesy `voronoiCell`). |
| Combinatorial Euler formula for planar graphs, polytopes, sphere triangulations | Absent as a general theorem. Only the Oler simplicial-complex `eulerCharacteristic` and the algebraic `F = 2N - 4` in spherical covering. |
| 3D convex hulls / polytope face lattices | Only hull facets of spherical covering configurations in general position (`IsFacet`). No general polytope theory. |
| Minkowski sums, mixed volumes, Brunn-Minkowski, isoperimetric inequality, Steiner symmetrization | Absent (support and width functions of polygons exist in `Extremal/Width.lean`). |
| Unit-distance graphs, chromatic number of the plane, distinct distances | Absent (statements only in the Leaps fork). |
| Lattice packings, sphere packing in dimension `≥ 3`, higher-degree Gegenbauer positivity | Absent beyond `isPDKernel_gegenbauer2` and Legendre on `S²`. |
| Oriented matroids, chirotope realizability, allowable sequences | Absent (explicitly not formalized). |
| Packing in non-disk containers (square, triangle, general convex) | Absent in our libraries; Oler only for disks. |
| Continuous motion problems (moving sofa, Moser worm, Lebesgue universal cover) | Absent; statements only in the Leaps fork. |
| Degenerate-input handling for triangulations and Oler | Partial: perturbation lemmas exist (`exists_close_generalPosition_configuration`, `exists_generalPosition_perturb`, `orientSoS_spec`), but triangulation theorems assume no three collinear. |

Strongest reusable patterns across libraries (inference): exact rational certificates checked by
`decide` with soundness theorems and negative tests (hulls, triangulations, Delaunay, circle
packings, Delsarte, Bachoc-Vallentin, envelope inequalities, spherical coverings); untrusted
Python generators outside the trust boundary; Mathlib-only Challenge/Solution statements matched
to Leaps in Bounds by `Iff.rfl`.
