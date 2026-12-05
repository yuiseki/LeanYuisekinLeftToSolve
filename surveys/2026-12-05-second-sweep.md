# Second sweep: DISCOVERED and INVESTIGATING rows (2026-12-05)

Scope: every DISCOVERED row of [PROBLEMS.md](../PROBLEMS.md) and the two
INVESTIGATING rows (unit-distance-22, circle-in-circle-21), checked against
primary sources on the web on 2026-12-05, after the lesson of
[2026-12-05-shortlist-verification.md](2026-12-05-shortlist-verification.md)
that results in this area often appear first on GitHub, Zenodo, arXiv or
Palomar.

This survey proposes ledger changes; it does not make them. PROBLEMS.md,
problem folders and missions are unchanged.

## Method and sources

- Web: TinyFish search and fetch, all retrievals on 2026-12-05. No rate limit
  or server error was met. One fetch with a CSS selector on PMC returned empty
  content and was repeated without the selector.
- Leaps in Bounds (LiB): local fork, `upstream/main` at
  `24de565069f4b826fc3807fa44330567146a90ed` (fetched again on 2026-12-05; no
  newer commit). Files read: `literature/bounds/*.csv`,
  `literature/coverage.yml`, `literature/sources.yml`, `notes/*.md`. LiB
  constant pages fetched on the web where noted.
- Git commit SHAs of external repositories were read with `git ls-remote` on
  2026-12-05 (HEAD).
- open-math-agents / lefttosolve.com was not used.

Conventions: "Fact" lines carry a source. "Inference" lines are our judgment.
"Proposed" is the ledger change we suggest.

## Summary of proposals

| Id | Math status found (2026-12-05) | Proposed ledger state |
|---|---|---|
| unit-distance-22 | claimed solved twice, by two separate implementations with certificates; unrefereed | PARKED (claimed elsewhere) |
| circle-in-circle-21 | open; method of the 2026 claims for 15-18, 20 is public and cheap | keep INVESTIGATING, write a brief next |
| rectilinear-crossing-29 | open, 8421 to 8423 | keep DISCOVERED; revisit after the k28 Stage 0 pilots |
| spherical-covering-9 | open; Wimmer 2017 determined the combinatorial type of the optimum | INVESTIGATING |
| circle-in-square-34, -35 | open; Markót 2021 expects them within reach of his method | INVESTIGATING |
| disk-covering-21 | claimed (Liyang1145, hedged by the repository itself) | PARKED (claimed elsewhere) |
| tammes-18..23 | open | PARKED until the tammes-17 pilot measures cost |
| equiangular-lines-42 | open, 276 to 288 | PARKED (no route to exactness) |
| no-three-in-line-75, -77 | open | PARKED (one direction only; strong active competition) |
| erdos-213-n8 | open | PARKED (one direction only; exhaustive search to diameter 30000 found only one 7-point set) |
| erdos-szekeres-7 | open | PARKED (active external SAT campaigns; scale unknown) |
| erdos-1082-small | (ii) false (8-point construction); (i) open, checked for n <= 19 (claimed) | EXCLUDED |
| erdos-982 | open | EXCLUDED |
| rational-distance-square | open | EXCLUDED |

New rows suggested for the Parked table: unit-distance-23 and unit-distance-24
(claimed, see below) and disk-covering-22..26 (claimed, same repository as
disk-covering-21).

## 1. INVESTIGATING rows

### 1.1 unit-distance-22: u(22) = 60 or 61

Facts:

- Refereed literature: 60 <= u(22) <= 61 (Alexeev, Mixon, Parshall,
  arXiv:2412.11914). OEIS A186705 still lists values to a(21) only, with no
  comment on 22 (https://oeis.org/A186705, retrieved 2026-12-05). LiB still
  records the upper bound 61 (`literature/bounds/unit-distance.csv` at 24de565).
- Claim A, Artificial Wasteland ("artwaste.land"):
  - Page "The Sixty-First Distance", https://artwaste.land/strata/the-sixty-first-distance/
    (dated 2026-09-06, retrieved 2026-12-05). Claims u(22) = 60.
  - Method as stated: AMP's method reimplemented. Canonical augmentation (nauty)
    of graphs free of the 74 Globus-Parshall forbidden subgraphs, from
    10-vertex seeds, with a "reach table" bounding edge counts per level; a
    minimum-degree-5 lemma (all 18,689 ways of adding a degree-4 vertex to
    AMP's five extremal 21-vertex graphs contain a forbidden subgraph); six
    "totally unfaithful" gadgets (AMP's five and one of their own) applied at
    every level from 12 vertices on (the hereditary argument: the target graph
    may be taken to be the full unit-distance graph). Level 13 cut into 48
    slices, run on 14 four-core cloud machines; about 165 machine-hours against
    AMP's estimate of 15,000 CPU-hours.
  - Result as stated: four forbidden-free (22, 61) graphs survive (about 341
    million graphs in the tree); each contains gadget 0 with its forced pair
    non-adjacent, and each is also refuted algebraically; both certificate sets
    accepted by their "blind checker" `check/udcheck.py`.
  - Certificates and code: GitHub `artwasteland/Maths`, directory
    `unit-distance-22/` (HEAD `ee336ef016731909f324055f65e104dcc6e7c024`),
    research files from their commit `0ff57d1f2f14baf8177e34b8bb54fd4c18d09618`;
    Zenodo dataset 10.5281/zenodo.23273602 (published 2026-10-10, version
    2026-10-09; new version of 10.5281/zenodo.22468977). `RECHECK.sh --quick`
    re-checks the lower-bound embedding, the 18,689 degree-4 maps and both
    refutation sets; `--full` replays one named slice against archived hashes.
  - Stated limits: not refereed outside the project; rests on AMP's u(21), its
    extremal graphs and upper bound, the Globus-Parshall list and nauty;
    deleted intermediate enumeration files cannot be re-proved from summaries;
    "nine unresolved original-summary entries" disclosed in NOTICE.md. A
    "second derivation" of the (22, 61) case over 1,920 slices was run inside
    their u(23) programme (same project, different slicing and extra filters).
    The README calls the checks "independently implemented" but they are the
    project's own.
  - The same project claims u(23) = 64 ("The Sixty-Fifth Distance",
    2026-10-08: one 65-edge survivor refuted by a 15-node rhombus/triangle
    certificate) and u(24) = 68 ("The Sixty-Ninth Distance"), both resting on
    their u(22) = 60.
- Claim B, Totocaèdres ("totocaedres.fransys.io"):
  - Page "Distances unité d'Erdős : 22 points, au plus 60 paires",
    https://totocaedres.fransys.io/en/pistes/distances-unite/notre-travail
    (retrieved 2026-12-05; news item dated 2026-11-25 on the home page).
    Claims u(22) = 60.
  - Code and data: GitHub `fransys-code/unit-distances-22-points` (HEAD
    `bc92b197c530442511aa7463929651e817c78893`), MIT code, CC BY 4.0 data.
  - Method as stated: AMP's method rewritten from scratch ("their code is not
    public"); canonical augmentation with nauty 2.8.9, a reachability table on
    (vertices, edges, minimum degree), the totally-unfaithful filter at every
    level (same hereditary argument). Validation: identical counts to AMP's
    Table 1 without the filter for n = 5 to 19 and with it for n = 17 to 21;
    (22, 62) gives no graph, as in AMP.
  - Result as stated: (22, 61) visits 607,851,252 nodes in 64 parts, 242
    core-hours; 3 graphs survive (`results/survivors_22_61.g6`). Each is
    refuted by an exact "rhombus certificate": a rational combination of 12 to
    15 rhombus equations (every unit 4-cycle is a rhombus) forcing two vertices
    to coincide; `verification/rhombus_certificate.py` re-checks them in exact
    arithmetic.
  - Stated limits: "single implementation" of the enumeration; "no independent
    second enumeration of the 61-edge case"; not checked by a third party;
    relies on the published forbidden list and AMP's six patterns.
- Independent checks: a web search on 2026-12-05 found no third-party
  verification of either claim (only mirrors such as scholarbro.com). Neither
  page cites the other.

Inferences:

- The two claims are separate implementations of the same method (different
  authors, code, slicing and extra pruning: Claim A adds the degree-5 lemma
  and a sixth gadget; Claim B uses a degree-aware reach table), and they agree
  on the conclusion. Their survivor counts (4 and 3) and node counts (about
  341 million and 608 million) differ, which is consistent with the different
  pruning but has not been reconciled by anyone.
- Both rest on the same external inputs (AMP's u(21) and extremal graphs, the
  Globus-Parshall list, nauty), so a common-mode error there would not be
  caught by their agreement.
- For our purpose the problem is no longer a good target: a resolution has
  been claimed twice, with public certificates. What remains is audit work
  (for example: canonical forms of both survivor sets compared against each
  other's filters; replay of a few slices of each) and possibly a Lean
  formalization of a known result, which our rules do not count as resolving
  an open problem.

Proposed: PARKED, math status "claimed (u = 60) by two unrefereed computer
proofs (artwaste.land, Zenodo 10.5281/zenodo.23273602; fransys-code at
bc92b19)". Reopen when an audit finds a gap. Add unit-distance-23 (claimed
64) and unit-distance-24 (claimed 68) as PARKED rows, both dependent on the
artwaste u(22) claim.

### 1.2 circle-in-circle-21: 21 unit circles in a circle

Facts:

- Best known packing: Packomania common radius 0.19039214684905351196880897305
  in a unit circle (via https://minmaxarena.com/en/problems/circle-circle-packing/p02-n21-v1,
  retrieved 2026-12-05); LiB upper bound R(21) ~ 5.252317476 (Reis 1975),
  lower bound only Pirl 1969 (~4.8535) (`circle-in-circle.csv` at 24de565).
  minmaxarena's page still says proofs are known only for n = 1..14 and 19,
  which is stale.
- nor, "Optimal packings of 15-20 equal circles in a circle",
  https://nor-blog.pages.dev/posts/2026-10-11-circle-in-circle-packing-15-20/
  (2026-10-11), paper and code mirrored at GitHub `norxornor/circle-packing`
  (HEAD `fd228786cc5dd15a33971a8265eee0f802a91d66`). Claims optimality of the
  classical packings for 15, 16, 17, 18 and 20 ("resolves optimal radii for
  all n <= 20"). Method as described:
  1. Radial projection: points within a margin of the boundary are pushed to
     the boundary without decreasing distances; points are then outer or inner.
  2. Angular counting: outer points need angular gaps; inner points need gaps
     to outer points depending on their radius; this leaves finitely many
     (outer, inner) count pairs, cut to one to three per n by a certified
     preliminary search.
  3. Finite branch and bound over intervals of inner radii and cyclic orders,
     with pairwise minimum-angle tests at box corners and a longest-path
     (Floyd-Warshall) cycle test; boxes are excluded or fall into target
     neighbourhoods of the known packing.
  4. Quantitative rigidity: a positive equilibrium stress and an approximate
     inverse of the rigidity matrix with exactly bounded error show any
     configuration near the known packing equals it (an odd-cycle argument
     replaces this step for n = 15).
  5. Undo the projection to recover the original configuration.
  All arithmetic exact rational; floating point only proposes angle tables and
  approximate inverses, which are checked exactly.
- Reported cost: the largest case (17 circles, 10 on the boundary) looks at
  about 15 million boxes; "the full verification takes about eight minutes".
  For n = 20 the free inner disk is handled by matching 19 of the 20 points.
  The proofs were found by an LLM ("GPT-6 Astra") with the author's steering;
  the author writes the approach "seems generalizable, and there was no reason
  to stop at 20 other than it being a nice round number", and expects "more
  LLM-discovered proofs for higher n". Nothing specific is said about 21.
- Peleg Michael, GitHub `peleg773/circle-packing-lean` (HEAD
  `d2a2d68281b7b2e1fd4e1258ade2013c1318d139`): Lean 4 + Mathlib proofs for
  15, 16, 18 (theorems `circle_packing_15`, `_16`, `_18`); method "push-out
  lemma, exact boundary counting, branch and bound, local uniqueness";
  branch-and-bound certificates evaluated with `native_decide`. Reported cost:
  "With 20 threads, the n = 15 and 16 proofs take about 50 minutes; the n = 18
  certificates take about 6 hours more." No statement about 21. No licence
  chosen ("all rights reserved").
- Zii Fave (`ziifave/unequal-circle-proof`) proved 15 (per LiB sources.yml).
- LiB coverage (reviewed 2026-12-03) lists the 15-18, 20 lower bounds as
  resting on these unrefereed 2026 proofs; AI Proof Watch
  (https://aiproofwatch.com/problems/equal-circles-in-a-circle, retrieved
  2026-12-05) lists nor's result (2026-10-11) and nothing later. A search for
  n = 21 or 22 proofs after 2026-10-11 found none.

Inferences:

- The method is public, exact and cheap (minutes to hours). Extending it to
  21 is the obvious next step for nor, Michael and others, so the main risk is
  being overtaken, not compute. Six weeks have passed since 2026-10-11 with no
  public 21.
- Unknowns for 21: the number of (outer, inner) pairs that survive the
  angular count, whether the Reis packing has a free (rattler) disk like 20
  (which forces the "match all but one" variant), and whether the rigidity
  step works for its contact graph. These can be measured in a Stage 0 pilot
  of well under 10 CPU-hours by running nor's verifier structure on n = 21.
- Formalization route: Michael's pipeline shows Lean with `native_decide`
  certificates is feasible at this scale; a kernel-only check would cost more.

Proposed: keep INVESTIGATING and write the brief next (cost estimate done:
nor's pipeline, minutes per case for n <= 20). The first mission should be a
Stage 0 pilot that reruns nor's `verify.py` for 15-20 and records the
(outer, inner) count pairs and box counts that n = 21 would need, with a
web check for a 21 result on the day it starts.

## 2. DISCOVERED rows

### 2.1 rectilinear-crossing-29: cr̄(K29) in 8421..8423

Facts: LiB constant page https://leapsinbounds.org/constants/rectilinear-crossing-29
(retrieved 2026-12-05): lower 8421 (Ábrego et al., arXiv:1102.5065, 2011;
literature), upper 8423 (Aichholzer's page, 2007-04; certificate checked by
LiB 2026-11-12). LiB notes: a 2026-12-04 local search matched 8423 but did not
beat it; Chappell's 2026 records (GitHub, 2026-08-04) improve only n = 32 and
above. A web search found no 2026 result for 29.

Resolution requires either a 29-point set with 8421 or 8422 crossings, or a
proof that every set has at least 8423 (two more than the best lower bound).

Inference: the three k28 approaches (constructive search, pseudolinear
decision, sharper (<= k)-edge LP) transfer directly, but the gap is 2 instead
of 1, so a lower-bound proof must gain more. It is a natural follow-on that
should reuse whatever the k28 Stage 0 pilots learn rather than start in
parallel.

Proposed: keep DISCOVERED; revisit when the k28 missions report Stage 0 costs.

### 2.2 spherical-covering-9: 9 equal caps covering the sphere

Facts:

- LiB https://leapsinbounds.org/constants/spherical-covering-9 (retrieved
  2026-12-05): lower 43.97 degrees (our certificate, Lean proof checked by
  Palomar, 2026-12-03), upper ~45.8788878 degrees (Jucovič 1960 configuration,
  checked construction).
- Wimmer, "Covering the Sphere with Equal Circles", Discrete Comput. Geom. 57
  (2017) 763-781, doi:10.1007/s00454-017-9891-x. Abstract (Springer page,
  retrieved 2026-12-05): "the problem is solved for n = 8 and the
  combinatorial type of the solution for n = 9 is determined." Full text
  paywalled, not read. References include plantri (Brinkmann-McKay), i.e. a
  graph enumeration.
- OEIS A401549 (Pfoertner, 2026-11-17; https://oeis.org/A401549, retrieved
  2026-12-05): "For n = 9 Wimmer determined the combinatorial type of the
  solution. The remaining terms are conjectural." LiB coverage (reviewed
  2026-11-30): lower bounds for n = 9 come only from Fejes Tóth 1943; "Wimmer
  2017 determines only the combinatorial type of the solution for n = 9."
- Searches for 2026 claims on n = 9 (arXiv, Zenodo, GitHub, Palomar) found
  none.

What a resolution needs: a matching lower bound 45.8788878... degrees,
i.e. that no 9 caps of smaller radius cover the sphere.

Inferences:

- If Wimmer's determination is a theorem (any optimal covering has the stated
  combinatorial type), then the remaining problem is an optimization over
  coverings of one fixed combinatorial type: a finite-dimensional problem with
  a fixed system of contact equations, the kind that interval branch and bound
  and rigidity certificates (as used for disk covering n = 11-20 and circle in
  circle n = 15-20 in 2026) handle well. Why Wimmer stopped there is unknown
  until the paper is read; the remaining step may be exactly the hard part.
- Asset fit is the best in the ledger: LeanSphericalCovering (Girard, cap and
  lune areas, triangulation, interval certificates; our 43.97 bound).
- No one else is visibly working on it, unlike most finite instances in this
  sweep.

Proposed: INVESTIGATING. First step: obtain and read Wimmer 2017 (what exactly
is proved for n = 9, and what remains), and Jucovič 1960 for the conjectured
configuration.

### 2.3 circle-in-square-34, circle-in-square-35

Facts:

- LiB https://leapsinbounds.org/constants/circle-in-square-34 (search snippet,
  2026-12-05) and `circle-in-square.csv` at 24de565: n = 34 upper
  4 + 2 sqrt 2 + 2 sqrt 6 (~11.72741, CSV normalization), n = 35 upper
  8 + sqrt 2 + sqrt 6; lower bounds for both only s(33) ~ 11.4639440325 by
  monotonicity (Markót 2021).
- Markót, "Improved interval methods for solving circle packing problems in
  the unit square", J. Global Optim. 81 (2021) 773-803, open access
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8550790/ (retrieved 2026-12-05):
  31, 32, 33 solved in 26, 61 and 13 CPU hours (single core, 2-core laptop,
  C++ with C-XSC); the older method's estimate was 3-6 CPU months. The
  conclusions say "It is strongly believed that with simple modifications of
  the current method, the instances [34, 35] can also be tackled with similar
  computing efforts", which "would close the gap" up to 36. "Data sharing not
  applicable"; no code is published.
- Status pages: Cairn Commons (2026-10-03) "Open. Optimal packings are proven
  for n <= 33 ... and n = 36"; minmaxarena (2026-11-15) lists 34 as open. A
  search for 2022-2026 results on 34 or 35 found none.

What a resolution needs: interval-certified proof that no packing of 34
(resp. 35) points beats the known one (a matching lower bound).

Inferences:

- The route is concrete and was judged near-feasible by the method's author
  five years ago, yet nothing has appeared. Either Markót did not pursue it,
  or the "simple modifications" were harder than expected. Reimplementing his
  method (interval polygons, tile combinations with bitset search, symmetry
  filtering) is a substantial software project, larger than for circle in
  circle, because no code is public.
- The 2026 AI-assisted groups have attacked circle in circle and disk covering
  but not, as far as found, circle in square beyond 33; square-packing groups
  (squaremath.org, jlevy/squares) cite Markót's timings.

Proposed: INVESTIGATING. First step: read Markót 2021 and Markót-Csendes 2005
in full and estimate the reimplementation size; check whether Markót is
working on 34/35 (recent talks or preprints).

### 2.4 disk-covering-21: 21 equal disks covering a disk

Facts:

- LiB (`disk-covering.csv`, coverage reviewed 2026-11-24): upper
  ~0.26284507240358458065 (Tan 2018 covering, stated precisely by
  Liyang1145), lower 0.247678867 (Barría, Preprints.org 2026091317, LP
  relaxation). n <= 20 exact per VonEquinox/DiskCoveringSolve (September 2026;
  HEAD `b913e884f748509f35b9f6e2c64f468001cb9610`).
- GitHub `Liyang1145/DiskCoveringProofs` (HEAD
  `95d04404e97014affac768c8f2b34e25b00a6536`; Zenodo 10.5281/zenodo.23344751),
  retrieved 2026-12-05: claims global source proofs for n = 11, 12, 14 and
  21-26 with exact root definitions; for 21 and 22 the status column reads
  "Historical complete global delivery, recheck scope retained"; 23-25
  "accepted global source proof"; 26 "independent exact global proof
  replayed" (2026-11-12); 27, 28 only bounds. The README says external peer
  review and complete formalization are not claimed, and that full-chain
  replay depends on a "100 GB-scale historical workspace" with some missing
  assets.

Inference: n = 21 is claimed, with hedging by the claimant; it is not a clean
open target. Auditing it is possible but is not a resolution by us.

Proposed: PARKED (claimed elsewhere, hedged). Reopen if an audit of the
Liyang1145 n = 21 package finds a gap. Add disk-covering-22..26 as PARKED with
the same reason.

### 2.5 tammes-18..23

Facts:

- Cohn's table https://cohn.mit.edu/spherical-codes/ (retrieved 2026-12-05):
  in dimension 3, N = 7-16 and 24 are marked optimal (15 and 16 on the
  strength of the 2026 Zenodo preprints of mt0-svg and Kępiński); N = 17-23
  are not. N = 19, 20 and 23 have rattlers (1, 2, 1).
- Upper bounds (LiB at 24de565): Hashimoto 2026 (Zenodo
  10.5281/zenodo.24815980, 2026-12-04) gives exact-rational three-point SDP
  bounds for N = 16-23, e.g. N = 18: 50.21937 vs best known 49.5566547684;
  N = 20: 47.90283 vs 47.4310362267; N = 23: 44.64047 vs 43.7099642052.
  Relative gaps 0.9 to 2.1 percent.
- Searches for 2026 claims for N = 18-23 found none.

What a resolution needs: for each N, a lower-bound proof matching the best
known configuration (Musin-Tarasov style enumeration of irreducible contact
graphs plus elimination, as for 13, 14 and the 2026 claims for 15, 16).

Inference: cost grows steeply with N, and rattlers (19, 20, 23) complicate the
contact-graph method. Until the tammes-17 Stage 0 pilot measures how the
graph counts grow, there is no basis for choosing among 18-23.

Proposed: PARKED, reason "waiting for the tammes-17 pilot to measure cost";
reopen with tammes-18 first if the pilot shows the method scales.

Side note (fact): the shortlist verification survey cites Hass-Schlafly,
arXiv:2612.01131, as the source for Cohn's table marking 15 and 16 solved.
That paper's abstract (retrieved 2026-12-05) is about maximal packings of
regular spherical polygons and does not mention the Tammes problem; Cohn's
table itself cites the two Zenodo preprints directly. The citation should be
re-checked.

Main agent's check (2026-12-05): the citation is correct. The abstract does
not mention Tammes, but the introduction of the HTML full text
(arxiv.org/html/2612.01131v1) says: "Cohn's table of spherical codes [7]
keeps an up-to-date list of these cases ... As of November 2026 it also
marks N=15 and N=16 as solved, on the strength of recent computer-assisted
..." No change made.

### 2.6 equiangular-lines-42: 276 <= N(42) <= 288

Facts: LiB `equiangular-lines.csv` and notes at 24de565: lower 276 (Taylor
1971), upper 288 (Barg-Yu 2013, the relative bound at angle arccos(1/7)); a
better lower bound needs more than 276 lines at angle arccos(1/7) (Lin-Yu found
248). LiB says it is the only open value up to d = 43 if Djaljapayan-Liao-Yu
(arXiv:2611.34855, unrefereed) holds. arXiv:2603.02469 (2026) still states
276 <= N(42) <= 288 (search snippet, 2026-12-05). MathWorld lists "bounds in
dimension 42 (Pegg, pers. comm., Nov. 27, 2026)" (search snippet).

What a resolution needs: either 277 or more equiangular lines in R^42 (at angle
arccos(1/7), by the LiB note), or a proof that no set of 277 to 288 lines
exists at that angle.

Inference: no concrete route found. The upper side would need a
classification of Seidel matrices with smallest eigenvalue -7 of
multiplicity n - 42 for 277 <= n <= 288, far beyond the 2026
characteristic-polynomial and lattice-embedding methods, which work in
dimensions up to about 20. The lower side is an unguided search in a space
where Lin-Yu's structured search stopped at 248.

Proposed: PARKED, reason "no route to exactness identified".

### 2.7 no-three-in-line-75, -77

Facts: Flammenkamp's page http://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html
(retrieved 2026-12-05) records 2026 records by Prellberg (constraint
satisfaction, GPU code by Riley) and Heule (SAT, June-August 2026); the
records table was not re-read today, but LiB coverage (reviewed 2026-11-22)
says Flammenkamp's table updated 2026-10-28 leaves 75 and 77 empty, and fohn.app
(2026-10-30) and Scientific American (2026-11-18) say 75 and 77 are the only
open sizes up to 78. A search after 2026-10-15 found no 2n-point solution for 75
or 77.

What a resolution needs: a 2n-point configuration (resolves the instance
positively), or an exhaustive proof that none exists (never done for any n
outside single symmetry classes).

Inference: only the positive direction is reachable, and the people best
placed to find it (Heule with a new SAT solver, Prellberg with an HPC cluster)
are actively on it. A negative result of our search decides nothing.

Proposed: PARKED, reason "one direction only, strong active competition".

### 2.8 erdos-213-n8: 8 integral points in general position

Facts: https://www.erdosproblems.com/213 (retrieved 2026-12-05): best
construction n = 7 (Kreisel-Kurz 2008); no solution recorded. Kreisel-Kurz,
DCG 2008 (arXiv:0804.1303): their 7-point set "is the only example with at most
30000 in diameter", and larger diameters were out of reach of their exhaustive
search (search snippet). erdosproblems.ai (2026-10-08) records that the 8-point
question is open.

What a resolution needs: an explicit 8-point set (positive), or a
nonexistence proof (no route: tied to Bombieri-Lang-type finiteness, cf.
Ascher-Braune-Turchet).

Inference: only existence is reachable, and the only 7-point example up to
diameter 30000 must extend; an 8-point set would have very large diameter if
it exists. Low chance of success per CPU-hour.

Proposed: PARKED, reason "one direction only; exhaustive searches to diameter
30000 found a single 7-point set".

### 2.9 erdos-szekeres-7: ES(7) = 33?

Facts: https://www.erdosproblems.com/107 (retrieved 2026-12-05) states the
conjecture with no resolution. Dumitru, arXiv:2512.24061 (2025-12-30): SAT
encoding (578,336 variables, 16,670,808 clauses) with UNSAT certificates only
for anchored subfamilies, heavy-tailed runtimes. erdosproblemaday.com report
107 (2026-07-28): a smaller signotope encoding (46,376 variables, 4,926,769
clauses), unresolved; anchored subinstances in Dumitru's runs took about 0.7 to
633 core-hours each, with no exhaustive partition; UNSAT would prove
ES(7) = 33, SAT would decide nothing (non-realizable signotopes). ProblemHive
and a 2026 ResearchGate preprint ("One-Sided Parity Compression for Certified
SAT Attacks on the 33-Point Erdős-Szekeres Problem") also work on it.

What a resolution needs: a checked UNSAT proof (DRAT/LRAT) of a complete
encoding, plus the formalized reduction; or a realizable 33-point set with no
convex 7-gon.

Inference: total cost unknown and possibly far beyond our budget; several
groups are already on it; and if the signotope relaxation is satisfiable at
33 the SAT route fails without a realizability theory.

Proposed: PARKED, reason "active external SAT campaigns; total scale
unknown; relaxation may be too weak".

### 2.10 erdos-1082-small

Facts:

- https://www.erdosproblems.com/1082 (retrieved 2026-12-05): (i) do n points,
  no three on a line, determine at least floor(n/2) distinct distances?
  (ii) must one point have floor(n/2) distinct distances? (ii) "has a
  negative answer": Harborth's 8-point configuration (Erdős-Fishburn 1997,
  Fishburn 2002) where every point has 3 distances; also Xichuan's 42 points
  with 20 distances per point.
- Henriksson, "Nine distinct distances among eighteen or nineteen planar points
  with no three collinear", Zenodo 10.5281/zenodo.23845778 (2026-10-31): a
  computer-assisted proof that 18 or 19 such points determine at least 9
  distances (and 16, 17 at least 8), so (i) holds for n <= 19 if correct; not
  independently reviewed; uses the Szöllősi-Östergård enumeration as input.
- Kominers (2026-07-25 preprint on scottkom.com) states that the all-pairs
  form of Szemerédi's conjecture remains open.

Inference: (ii) is settled negatively; (i) is a statement about all n with no
finite instance whose resolution resolves it, and small cases are now checked
to 19. A counterexample search at n >= 20 has no evidence pointing to a
counterexample (regular polygons are tight, and Altman's theorem gives (i)
for convex position).

Proposed: EXCLUDED, reason "(ii) already disproved; (i) is an all-n statement
with no visible route, small cases claimed to n = 19".

### 2.11 erdos-982

Facts: https://www.erdosproblems.com/982 (retrieved 2026-12-05): open; best
bound (13/36 + 1/22701)n - O(1) (Nivasch-Pach-Pinchasi-Zerbib 2013).
Kominers (2026-07-25, preprint) improves the additive term to 3/5270 and notes
that the method cannot exceed 5n/12. erdosproblems.ai (2026-10-19) records a
check of two symmetric polygon families for m <= 32. No resolution found.

Inference: an all-n statement; the regular polygon is tight, so small
counterexamples are implausible and a proof has no visible route.

Proposed: EXCLUDED, reason "all-n statement, no route; bound improvements only".

### 2.12 rational-distance-square

Facts: open (unsolvedproblems.org, MathOverflow 460755, Zenodo 19613981
"Rational-Distance Points in the Unit Square: Research Archive": "No complete"
solution, search snippets 2026-12-05). The only claimed solution found is on
rxiv.org (2605.0013), a non-moderated archive, not credible on its face.

Inference: refutation amounts to determining the rational points of a surface
of general type (Bombieri-Lang territory); existence searches have been run
for decades. No route.

Proposed: EXCLUDED, reason "needs rational points on a surface of general
type; no route".

## 3. Ranked candidates for the next research brief

At most five, by expected value of a complete resolution per unit of our
effort.

1. circle-in-circle-21 (already INVESTIGATING). Reason: open, with a public,
   exact, cheap method (nor: minutes for n <= 20; Michael: Lean with
   `native_decide`, hours) that has just settled every case below 21 (claimed);
   a Stage 0 pilot can measure 21 in a few CPU-hours. Main risks: being
   overtaken by the same authors (nor says he expects more cases); the
   structure of the 21 packing (possible free disk, more count pairs) may need
   new ideas; dependence on an unrefereed 2026 pipeline.
2. spherical-covering-9 (propose INVESTIGATING). Reason: Wimmer 2017 already
   fixes the combinatorial type of the optimum, so the remaining problem may
   be a fixed-type optimization suited to interval and rigidity certificates;
   best asset fit (LeanSphericalCovering); no visible competition. Main risks:
   Wimmer's paper not yet read, and the step he left open may be the hard part;
   spherical trigonometry in certificates is heavier than planar.
3. circle-in-square-34 and -35 (propose INVESTIGATING). Reason: concrete route
   with an author estimate of tens of CPU-hours (Markót 2021); untouched by the
   2026 wave as far as found. Main risks: no public code, so a large
   reimplementation; Markót may finish first; five years of silence may mean
   the modifications are not simple.
4. rectilinear-crossing-29 (keep DISCOVERED). Reason: shares all machinery
   with the READY k28 missions, so it costs little extra once k28's pilots
   run. Main risks: gap 2 instead of 1; decades of search found nothing below
   8423; the lower-bound side needs genuinely new inequalities.
5. tammes-18 (propose PARKED for now, first in line after tammes-17). Reason:
   the contact-graph method has just worked at 15 and 16 (claimed) and
   tammes-17 is READY; 18 has no rattler, unlike 19, 20, 23. Main risks:
   graph counts may grow too fast; the 2026 SDP bounds leave a 1.3 percent
   gap; several groups work on Tammes.

Not ranked: unit-distance-22, whose remaining value is an audit (comparing the
two implementations' survivors) rather than a resolution.
