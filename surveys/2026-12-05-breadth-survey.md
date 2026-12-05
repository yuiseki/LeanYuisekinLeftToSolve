# Breadth survey of open problems in geometry (2026-12-05)

Purpose: candidates for the research-topic ledger, whose aim is the complete resolution (proof or disproof, then Lean formalization) of an open problem. Improving bounds, formalizing known theorems and shortening proofs are not goals, so each row is judged by whether a complete answer has a visible route.

## Sources and how they were read

| Tag | Source | Revision | How used |
| --- | --- | --- | --- |
| FC | google-deepmind/formal-conjectures | commit 9097e2f90e66d2f6244209cb1c07f7120d17ec53 (2026-11-24) | Every `@[category research open, ...]` declaration with AMS 51, 52 or 68, plus a keyword pass over docstrings (points, plane, distance, convex, circle, sphere, packing, covering, triangle, polygon, tiling, ...). 313 hits, about 150 geometric after reading docstrings. File paths below are relative to `FormalConjectures/`. |
| OMA | open-math-agents, ref `upstream/main` | commit bee32f8a421bffbfa8a1d9fb2d7777fee5ed7ee5 (2026-12-05) | `data/catalog.json` (erdosState field), `data/status_overrides.json`, `data/settled_elsewhere/*.json`, `data/extra.json`, `data/sources/opg.json`, and presence of `proofs/<id>.lean`. Used only to discover candidates and to see what the site marks as solved or claimed. |
| LiB | Leaps in Bounds, ref `upstream/main` | commit 24de565069f4b826fc3807fa44330567146a90ed (2026-12-04) | `literature/bounds/*.csv` (best lower and upper bound per constant, computed by a script that evaluates the LaTeX values), `literature/coverage.yml`, `notes/*.md`. Lean statements for each family are in `formal/LeapsInBounds/Statements/`. |
| EP | erdosproblems.com | retrieved 2026-12-05 (the tag page came back as a cached copy marked "accessed 2026-10-16") | `https://www.erdosproblems.com/tags/geometry` (list of problem numbers only, no status), and pages 106, 528, 589, 634, 662, 1208. |

Not used: the Open Problem Garden web site itself (only the OMA copy of its metadata, titles and areas, no statements), and the GitHub API.

Conventions in the tables.

- "Known (per source)" restates what the cited source says. It is a fact about the source, not a verified fact about mathematics. In this repository's world several 2026 results (AI-assisted proofs, OpenAI manuscript releases, Palomar registrations) appear in the sources; I report them as the sources state them and did not check them.
- "Fin" is F when the problem is a single finite instance (one specific n), I when it is infinite or asymptotic, and F* when it is an infinite family whose next open case is a finite instance.
- "Route" is my inference, not a source fact. "CA" means computer-assisted case analysis; "BB" interval branch-and-bound; "SAT" a SAT/CSP search; "search" a counterexample or construction search; "none" means no route visible to me.
- Flags: L = Lean statement exists (FC, LiB, or OMA statement); S = the site data claims solved or disproved (with the evidence named); C = an announced but unverified claim per OMA status overrides; M = statement possibly mis-formalized or misfiled.

## 1. Finite extremal configurations (packing, covering, Heilbronn, crossing)

These come mostly from LiB, where a constant whose best lower and upper bounds differ is an open exact-value problem.

| id | Short name | Statement | Source | Known (per source) | Fin | Route | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| rectilinear-crossing-28 | Rectilinear crossing number of K28 | Determine the minimum number of crossings in a straight-line drawing of K28. | LiB `literature/bounds/rectilinear-crossing.csv`, `notes/rectilinear-crossing.md` | 7233 <= cr(K28) <= 7234 (lower from Aichholzer page 2009, upper from a 2007 point set). n = 26, 27, 30 exact. | F | CA over order types or an improved k-edge lower bound for one value (gap 1); or a search for a 7233-crossing set | L (LiB) |
| rectilinear-crossing-29 | Rectilinear crossing number of K29 | Same for K29. | same | 8421 <= cr <= 8423 | F | as above, gap 2 | L (LiB) |
| rectilinear-crossing-31..35 | Rectilinear crossing numbers n = 31..35 | Same for n = 31 to 35. | same | gaps 5 to 12 (e.g. 11207..11213 for n = 31, 12830..12835 for n = 32 with Chappell 2026 sets) | F | harder than 28, 29 | L (LiB) |
| unit-distance-22 | Max unit distances among 22 points | Determine u(22), the maximum number of unit-distance pairs among 22 points in the plane. | LiB `bounds/unit-distance.csv`, `notes/unit-distance.md` | 60 <= u(22) <= 61 (Schade 1993; Alexeev-Mixon-Parshall 2024). u(n) exact for n <= 21. | F | CA: extend Alexeev-Mixon-Parshall's forbidden-subgraph enumeration plus embedding solver by one vertex; or find a 61-edge configuration outside the Moser lattice | L (LiB) |
| unit-distance-23..30 | Max unit distances n = 23..30 | Same for n = 23 to 30. | same | gaps 2 (n = 23) to 17 (n = 30) | F | as above, gaps grow quickly | L (LiB) |
| heilbronn-triangle-8 | Heilbronn problem, 8 points in a triangle | Maximize the minimum triangle area among 8 points in a triangle (as a fraction of its area). | LiB `bounds/heilbronn.csv`, `notes/heilbronn-triangle.md` | 0.0677892 (Cantrell 2006) <= H <= 35555/2^19 (Chen-Zeng-Zhou 2013); conjectured twice a root of a septic; certified numerically by Sudermann-Merx (arXiv 2607.15021) and by Hendren's AI-assisted branch and bound (Nov 2026), not independently checked. | F | BB with rigorous interval arithmetic, then Lean reflection | L (LiB); possibly S soon (Hendren) |
| heilbronn-square-9 | Heilbronn problem, 9 points in a square | Maximize the minimum triangle area among 9 points in the unit square. | LiB `bounds/heilbronn.csv`, `notes/heilbronn-square.md` | (9 sqrt 65 - 55)/320 (Comellas-Yebra 2002) <= H(9) <= 1/8 (Kung 1970). n <= 8 exact (n = 8 by Dehbi-Zeng 2022). | F | BB as Dehbi-Zeng did for 8; search space larger by one point | L (LiB) |
| heilbronn-square-10..19, triangle-9..19 | Heilbronn small n | Same for larger n. | same | lower bounds from searches, upper bounds only from a hull argument (Lean, 2026-11-30); relative gaps 58 to 75 percent | F | none practical beyond n = 9 or 10 | L (LiB) |
| tammes-17 | Tammes problem N = 17 | Maximize the minimal angular distance of 17 points on the sphere. | LiB `bounds/tammes.csv` | 51.0903 deg (Danzer 1963) <= t <= 51.54865 deg (Hashimoto 2026). N <= 15 and 24 exact (N = 15 per a 2026 source `tammes-15-2026`). | F | CA: Musin-Tarasov contact-graph enumeration (used for 13, 14) | L (LiB) |
| tammes-16, 18..23, 25..30 | Tammes N = 16 and 18..30 | Same for other N. | same | relative gaps 0.9 to 2.7 percent (N = 20: 47.431 .. 47.903) | F | as above, cost grows with N | L (LiB) |
| spherical-covering-9, 11, 13, 15..30 | Covering the sphere by N equal caps | Minimize the cap radius for which N caps cover the sphere. | LiB `bounds/spherical-covering.csv` | N <= 8, 10, 12, 14 exact; N = 9: 43.616 .. 45.879 deg | F | BB plus contact-graph enumeration; lower bounds are still Fejes Toth 1943 for N = 9 | L (LiB) |
| circle-in-circle-21 | 21 unit circles in a circle | Minimal radius of a circle containing 21 non-overlapping unit circles. | LiB `bounds/circle-in-circle.csv`, `coverage.yml` | upper 5.2523 (Reis 1975), lower only 4.8535 (Pirl 1969). n = 15..20 claimed exact in 2026 (Michael's Lean proofs with native_decide for 15, 16, 18; nor's exact-arithmetic proofs; not peer reviewed). | F | BB in the style of the 2026 proofs for 15..20 | L (LiB, FC has n = 15 only) |
| circle-in-circle-22..36 | Circles in a circle n = 22..36 | Same for larger n. | same | upper bounds from 1975 to 1998 packings, no lower bounds recorded | F | as above, harder | L (LiB) |
| circle-in-square-34, 35 | 34 and 35 circles in a square | Minimal side of a square containing n unit circles (equivalently max separation). | LiB `bounds/circle-in-square.csv` | n <= 33 and 36 exact (Markot 2021 for 31..33); 34, 35 have lower bound only from n = 33 | F | BB (Markot-Csendes method) extended by one or two circles | L (LiB) |
| square-packing-in-square-20 | 20 unit squares in a square | Smallest square containing 20 unit squares; is s(20) = 5? | LiB `bounds/square-packing.csv`, `coverage.yml` | 393/80 (Hosono 2026-10-08) <= s(20) <= 5. s(21) = 5 (2026-09-28), s(22) = 5 (Bentz 2016), s(23), s(24) = 5. | F | CA: same method as the 2026 proofs of s(21) = 5 and s(12) = 4 | L (LiB) |
| square-packing-in-square-18, 19, 26, 28, 29 | Square packing n = 18, 19, 26, 28, 29 | Same for these n. | same | gaps 1.4 to 2.6 percent, upper bounds are irrational packings (e.g. s(18) <= 2 + 2 sqrt 2, s(19) <= 7/2 + sqrt 2) | F | harder: optimum is a tilted packing, no clean target | L (LiB) |
| Erdos106 (f(10)) | Sum of side lengths of 10 squares in a square | Is f(10) = 3, where f(n) is the max total side length of n interior-disjoint squares in the unit square? | EP page 106 (retrieved 2026-12-05) | f(5) = 2 known; f(17) > 4 (Claude Opus 5, disproving f(k^2+1) = k in general); f(10) = 3 not known. | F | CA: case analysis on square sizes; or a search for f(10) > 3 analogous to the f(17) packing | L? (FC 106 file has no open declaration; not checked further) |
| disk-covering-21..24 | Covering the unit disk by n equal disks | Minimal radius of n disks covering a unit disk. | LiB `bounds/disk-covering.csv`, `notes/disk-covering.md` | n <= 20 exact (VonEquinox 2026 for 11..20); n = 21: 0.2477 .. 0.2628 | F | BB; hard | L (LiB) |
| equiangular-lines-42 | Equiangular lines in R^42 | Maximum number of equiangular lines in R^42. | LiB `bounds/equiangular-lines.csv`, `notes/equiangular-lines.md` | 276 <= N(42) <= 288 (only open value in the table if djaljapayan-et-al-2026 holds); 288 is the relative bound at angle arccos(1/7) | F | search for more than 276 lines at arccos(1/7) (Lin-Yu found 248), or CA to show 276 is maximal; both look hard | L (LiB) |
| no-three-in-line-75, 77 | No-three-in-line on 75x75 and 77x77 | Is there a set of 2n points in the n x n grid with no three collinear, for n = 75 and 77? | LiB `bounds/no-three-in-line.csv`, `notes/no-three-in-line.md` | 2n attained for every n <= 74 and n = 76, 78 (SAT with symmetry, 2026); no solution known for 75, 77 or n >= 79. | F | SAT with rct4 symmetry (search); proving impossibility would need a full search, not done for any n | L (LiB, FC Green72 for asymptotic) |
| kissing-number-5 | Kissing number in dimension 5 | Determine tau(5). | LiB `bounds/kissing-number.csv` | 40 <= tau(5) <= 43 (Tomar 2026) | F | SDP bounds are not close; no route to exactness | L (LiB) |
| moser-worm | Moser's worm constant | Least area of a set containing a congruent copy of every unit-length curve. | FC `Wikipedia/MoserWorm.lean`; LiB `bounds/moser-worm.csv` | 0.239 (Keller 2026) <= A <= 0.24633 (Keller 2026) | I (single constant, no finite candidate shape) | none for exact value | L (FC, LiB) |
| lebesgue-universal-cover | Lebesgue universal covering | Least area of a convex set containing a congruent copy of every set of diameter 1. | LiB `bounds/lebesgue-universal-cover.csv`; OMA extra.json `wp-lebesgue-s-universal-covering-problem` | 0.833 (Xie 2026) <= A <= 0.8440935944 (Gibbs 2018) | I | none for exact value | L (LiB) |
| chromatic-number-space-2 | Chromatic number of the plane | Is chi(R^2) 6 or 7? | FC `ErdosProblems/508.lean`; LiB `bounds/chromatic-number-space.csv`; OMA status_overrides `Erdos508.HadwigerNelsonProblem` | 6 <= chi <= 7; the lower bound 6 is from OpenAI's release of 6 Oct 2026, marked claimed, not independently verified | I | none visible | L (FC); C |

## 2. Distances and unit distances (Erdős distance family)

| id | Short name | Statement | Source | Known (per source) | Fin | Route | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Erdos213 | Integral point sets in general position | For every n >= 4, are there n points in the plane, no three collinear and no four concyclic, with all distances integers? | FC `ErdosProblems/213.lean` | Best construction has n = 7 (Kreisel-Kurz). | F* (next case n = 8) | search for n = 8 (Kurz-style exhaustive search over integer triangles); a disproof for large n has no route | L |
| Erdos217 | Distances with multiplicities 1..n-1 | For which n are there n points in general position with n-1 distinct distances of multiplicities 1, 2, ..., n-1? | FC `ErdosProblems/217.lean` | Docstring states only the question. From memory (not checked against the file): constructions are known for small n (Palasti, n <= 8), and Erdős expected failure for large n. | F* | search for the first unknown n; full answer has no route | L |
| Erdos506.small_n | Minimum number of circles, n <= 393 | Minimum number of circles determined by n points, not all on a line or a circle, for n <= 393. | FC `ErdosProblems/506.lean` | Elliott's formula holds only for n > 393; small n open. OMA erdosState "decidable". | F (many) | CA per n, but each n is a real-algebraic optimization over configurations; route unclear beyond tiny n | L |
| Erdos103 | Many minimal-diameter configurations | Does the number h(n) of incongruent n-point sets with minimum distance 1 minimizing the diameter tend to infinity? Even h(n) >= 2 for large n is open. | FC `ErdosProblems/103.lean` | as stated | I | none | L |
| Erdos99 | Equilateral triangle in minimal-diameter sets | For large n, must an n-point set with min distance 1 and minimal diameter contain a unit equilateral triangle? | FC `ErdosProblems/99.lean` | as stated | I | none | L |
| Erdos91 / Erdos668 | Non-uniqueness of extremal sets | Are there at least two non-similar n-point sets minimizing distinct distances (91), and does the number of sets maximizing unit distances tend to infinity (668)? | FC `ErdosProblems/91.lean`, `668.lean` | as stated | I | none | L |
| Erdos89 | Distinct distances n / sqrt(log n) | Does every n-point set determine >> n / sqrt(log n) distinct distances? | FC `ErdosProblems/89.lean` | Guth-Katz gives n / log n (well known) | I | none | L |
| Erdos604 | Pinned distances | Must some point have >> n / sqrt(log n) distinct distances to the others? | FC `ErdosProblems/604.lean` | OMA erdosState "open (Lean)" | I | none | L |
| Erdos98 / 1082 / 654 / 655 | Distinct distances in general position | Variants: h(n)/n -> infinity in general position (98); at least floor(n/2) distances with no three collinear (1082.i); some point with (1/3 + c)n distances (654); (1+c)n/2 distances (655). | FC `ErdosProblems/98.lean`, `1082.lean`, `654.lean`, `655.lean` | 1082 marked "falsifiable" by OMA | I | 1082.i: counterexample search for a small n is conceivable | L |
| Erdos982 | Convex polygon, vertex with floor(n/2) distances | In a convex n-gon some vertex has at least floor(n/2) distinct distances to the others. | FC `ErdosProblems/982.lean` | OMA erdosState "falsifiable" | I | small-n counterexample search; proof has no route | L |
| Erdos97 | Equidistant vertices in convex polygons | Does every convex polygon have a vertex with no 4 other vertices equidistant from it? | FC `ErdosProblems/97.lean` | OMA catalog erdosState "disproved"; `proofs/Erdos97.erdos_97.lean` present upstream | I | already claimed | L; S |
| Erdos96 | Unit distances in convex polygons O(n) | Convex n-gon has O(n) unit-distance pairs. | FC `ErdosProblems/96.lean` | erdosState "disproved"; proof file present | I | already claimed | L; S |
| Erdos660 | Distances among polyhedron vertices | Vertices of a convex polyhedron in R^3 determine at least (1 - o(1)) n/2 distances. | FC `ErdosProblems/660.lean` | as stated | I | none | L |
| Erdos661 | Bipartite distinct distances | Are there 2n points with o(n / sqrt(log n)) distances between the two halves? | FC `ErdosProblems/661.lean` | as stated | I | none | L |
| Erdos657 | Isosceles-free sets | An isosceles-free n-point set determines at least f(n) n distances with f -> infinity. | FC `ErdosProblems/657.lean` | as stated | I | none | L |
| Erdos653 / 959 / 1087 / 1086 / 1083 | Distance statistics | Distinct R(x_i) values (653); max f(d1) - f(d2) (959); degenerate 4-sets n^(3+o(1)) (1087); equal-area triangles (1086); distinct distances in R^d (1083). | FC `ErdosProblems/653.lean`, `959.lean`, `1087.lean`, `1086.lean`, `1083.lean` | as stated | I | none | L |
| Erdos1085.upper_d3 | Unit distances in R^3 | Is n^(4/3) log log n also an upper bound for unit distances in R^3? | FC `ErdosProblems/1085.lean` | as stated | I | none | L |
| Erdos1066 / 1070 | Independent sets in unit distance graphs | Lim g(n)/n for penny graphs (1066); lim f(n)/n with f(n) >= n/4? (1070) | FC `ErdosProblems/1066.lean`, `1070.lean` | 1066 higher-dimensional variant disproved by a proof file on OMA (`proofs/Erdos1066.erdos_1066.variants.higher_dim.lean`, Kerdock configuration) | I | none for the planar limits | L; S (variant only) |
| Erdos670 | Separated distances, diameter n^2 | n points in R^d with pairwise distances differing by >= 1 have diameter (1 + o(1)) n^2? | FC `ErdosProblems/670.lean` | OMA proof file present: "fixed-dimensional counterexample" (Tripodo) | I | already claimed | L; S |
| Erdos1088 | Distinct-distance subsets in high dimension | For fixed n >= 3, f_d(n) = 2^(o(d))? | FC `ErdosProblems/1088.lean` | OMA proof file present (port of an AI-agent proof, H0W4RD-dev) | I | already claimed | L; S |
| Erdos1208 | Distinct-distance subsets in fixed dimension | Estimate F_d(n). | EP page 1208 | n^(1/3)/(log n)^(1/3) << F_2(n) << n^(1/2 - c) (Lee-Pohoata-Zhu) | I | none | N (OMA extra.json only) |
| Erdos956 | Unit distances among convex translates | n disjoint convex translates with n^(1+c) unit distances? | OMA status_overrides `erdos-956` | Lean proof registered on Palomar, claimed | I | already claimed | C |
| Erdos662 | Short distances among separated points | Number of distances <= t among points with min distance 1 versus the triangular lattice. | EP page 662 | Site says the problem as written does not make sense | I | none | M |
| RationalDistanceProblem | Point at rational distances from a unit square's vertices | Is there a point at rational distance from all four vertices of the unit square? | FC `Wikipedia/RationalDistanceProblem.lean` | open per source | I (single existence question) | search can only find, not refute; refutation would need arithmetic geometry (rational points on a surface) | L |
| Erdos212 / ErdosUlamProblem | Dense rational distance set | Is there a dense subset of the plane with all distances rational? | FC `ErdosProblems/212.lean`, `Wikipedia/ErdosUlamProblem.lean` | Solymosi-de Zeeuw partial results | I | none (conditional results only) | L |

## 3. Lines, incidences, convex position

| id | Short name | Statement | Source | Known (per source) | Fin | Route | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Erdos107 | Erdős-Szekeres happy ending | f(n) = 2^(n-2) + 1 for all n. | FC `ErdosProblems/107.lean`; OMA extra `wp-solving-the-happy-ending-problem-for-arbitrary-n`, `opg-erdos-szekeres-conjecture` | known for n <= 6 (f(6) = 17, Szekeres-Peters, well known); OMA erdosState "falsifiable" | F* (next case f(7) = 33) | SAT over signotopes/order types for n = 7 (the n = 6 SAT proof exists, n = 7 is far larger); general n has no route | L |
| opg-point-sets-with-no-empty-pentagon / generalised empty hexagon | Empty polygons | Variants of the empty hexagon theorem (h(6) = 30 is known). | OMA `data/sources/opg.json`, extra.json | titles only in OMA | F* | SAT, as for h(6) | N |
| Green72 / NoKInLine | No-three-in-line asymptotics | For large N, is 2N points in [N]^2 with no three collinear impossible? | FC `GreensOpenProblems/72.lean` | k > 10^37 settled (GK2025) for no-k-in-line | I | none for the asymptotic; see the finite n = 75, 77 rows | L |
| Green75 | Kupitz-Perles balanced line | Every planar n-set has a line through two points with sides differing by at most 100 (or some constant C). | FC `GreensOpenProblems/75.lean` | as stated | I | none | L |
| Green70 / opg-big-line-or-big-clique | Big-line-big-clique | Either k collinear or l mutually visible points, for n >= n0(k, l). | FC `GreensOpenProblems/70.lean`; OMA extra | known small cases not stated in the docstring | I (with finite subcases) | small (k, l) by SAT on order types is plausible but these are not the open core | L |
| Green69 / Elekes-Szabo | Many collinear triples imply a cubic | Many 3-rich lines with at most k per line forces cn points on a cubic. | FC `GreensOpenProblems/69.lean` | as stated | I | none | L |
| Green68 | Arcs in F_p^2 lie on a cubic | Arcs (no three collinear) in F_p^2 have all but o(p) points on a cubic; also f_4(p) = o(p^3) and blocking sets with at most 1000 points per line. | FC `GreensOpenProblems/68.lean` | as stated | I | none | L |
| Erdos1159 | Blocking sets with bounded intersections | In every finite projective plane, a point set meeting each line in 1..C points? | FC `ErdosProblems/1159.lean` | as stated | I | none | L |
| Erdos101 / 588 / 102 / 669 | Rich lines | 4-rich lines o(n^2) with no 5 on a line (101) and general k (588); h_c(n) -> infinity (102); lim F_k(n)/n^2 (669). | FC `ErdosProblems/101.lean`, `588.lean`, `102.lean`, `669.lean` | OMA has 1670 sub-goal proof files under Erdos101 but none for the top statement | I | none | L |
| wp-orchard-planting-problem | Orchard planting | Max number of 3-point lines among n points, exact values. | OMA extra.json | title only | F (per n) | CA for small n is plausible | N |
| wp-dirac-motzkin / opg-diracs-conjecture | Dirac-Motzkin, Dirac | Ordinary lines; a point on n/2 - c lines. | OMA extra.json, opg.json | titles only | I | none | N |
| Erdos838 | Number of convex subsets | lim log f(n) / (log n)^2 for n points with no three collinear. | FC `ErdosProblems/838.lean` | as stated | I | none | L |
| Erdos211.one_sixth / Erdos733 | Line counts | (1 + o(1)) kn/6 lines (211); line-compatible sequence counts (733). | FC `ErdosProblems/211.lean`, `733.lean` | OMA erdosState "proved (Lean)" for both; 211 has a proof file | I | already claimed | L; S |
| Erdos827 / 831 / 104 | Circles through point triples | Distinct radii (827, 831); unit circles through 3 points o(n^2) (104). | FC `ErdosProblems/827.lean`, `831.lean`, `104.lean` | as stated | I | none | L |
| wp-mcmullen-problem | McMullen projective convex position | Largest n such that any n points in general position in R^d can be made convex by a projective map. | OMA extra.json | title only | F* per d | known for small d; next d unclear | N |

## 4. Triangles, areas, Heilbronn asymptotics

| id | Short name | Statement | Source | Known (per source) | Fin | Route | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Green77 | Heilbronn n^(-2+o(1)) | Must n points in the unit disc span a triangle of area at most n^(-2+o(1))? | FC `GreensOpenProblems/77.lean` | OMA proof file present: "Green 77 is false", via OpenAI's Heilbronn power lower bound (openai/math, family 191) | I | already claimed | L; S |
| Erdos507 | Heilbronn alpha(n) | Estimate alpha(n). | FC `ErdosProblems/507.lean` | upper n^(-7/6+o(1)) (Cohen-Pohoata-Zakharov, settled_elsewhere); lower variant has an OMA proof file (same OpenAI construction) | I | "estimate" has no complete form | L; M (vague target) |
| Erdos352 | Area-1 triangle in a set of large measure | Is there c with every measurable A of measure >= c containing a triangle of area 1? | FC `ErdosProblems/352.lean` | as stated | I | none visible | L |
| Green85 | Large axis-parallel rectangle | Open A in [0,1]^2 of measure alpha has 4 points forming an axis-parallel rectangle of area > c alpha^2? | FC `GreensOpenProblems/85.lean` | as stated | I | none | L |
| Erdos173 | Monochromatic triangles in 2-colourings | In every 2-colouring of the plane, all triangles but possibly one have a monochromatic congruent copy. | FC `ErdosProblems/173.lean` | settled_elsewhere/registries: Lean proof on Palomar (plasma-ai/erdos-173), 2026-10-19 | I | already claimed | L; S |
| Erdos634 | Triangles cut into n congruent triangles | Find all n such that some triangle can be cut into n congruent triangles; in particular n = 19. | EP page 634 | squares, 2n^2, 3n^2, 6n^2, n^2 + m^2 work; 7 and 11 do not (Beeson); 19 unknown | F* (n = 19) | CA in Beeson's style (angle and edge-length case analysis) or a tiling search for 19 | N (OMA extra.json `erdos-634`, no statement) |

## 5. Colouring, Ramsey, geometric graph theory

| id | Short name | Statement | Source | Known (per source) | Fin | Route | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Erdos706 | Multi-distance graph chromatic number | Is L(r) <= r^(O(1))? | FC `ErdosProblems/706.lean` | 5 <= L(1) <= 7 quoted in docstring | I | none | L |
| Erdos704.ii | lim chi(R^n)^(1/n) | Does the limit exist? | FC `ErdosProblems/704.lean` | as stated | I | none | L |
| Erdos188 | Red unit-distance-free, blue AP-free | Smallest k such that the plane can be 2-coloured with no red unit pair and no blue k-term AP. | FC `ErdosProblems/188.lean` | as stated (AMS 5 only) | F (single integer) | colouring constructions plus finite obstruction search; unclear | L |
| Erdos174 | Euclidean Ramsey sets | Characterise Ramsey sets; Graham: spherical sets are Ramsey; LRW: subtransitive. | FC `ErdosProblems/174.lean` | OMA proof files for all three, including a 12-point spherical counterexample to Graham's conjecture ported from openai/math | I | already claimed | L; S |
| Green76 | Weak epsilon-nets for rectangles | n/2 points hitting every axis-parallel rectangle with 1000 points; weak nets of size O(1/eps). | FC `GreensOpenProblems/76.lean` | as stated | I | none | L |
| Green88 | 2-comparable sets in [N]^3 | Is the size of S at most N^(2 - delta)? | FC `GreensOpenProblems/88.lean` | as stated | I | none | L |
| VCDimConvex | VC_n dimension of convex sets | Convex sets in R^3 have VC_2 dimension <= 2; general bounds. | FC `Other/VCDimConvex.lean` | OMA proof files for all three statements | I | already claimed | L; S |
| opg-the-crossing-number-of-the-complete-bipartite-graph / wp-turan-s-brick-factory-problem | Zarankiewicz crossing conjecture | cr(K_{m,n}) = Z(m,n). | OMA opg.json, status_overrides | OpenAI release (6 Oct 2026, family 165) claims it; not verified | I (smallest open case is finite) | finite cases (e.g. K_{7,11}) by CA in principle; full claim pending | C |
| opg-the-crossing-number-of-the-hypercube | Crossing number of Q_n | Determine cr(Q_n). | OMA opg.json | title only | F* | small n by CA | N |
| opg-edge-colouring-geometric-complete-graphs | Geometric complete graph edge colouring | Edge chromatic number of geometric K_n with crossing edges distinct. | OMA opg.json | title only | F* | unknown | N |
| opg-3-colourability-of-arrangements-of-great-circles | Great-circle arrangements | Are arrangements of great circles (no three concurrent) 3-colourable? | OMA opg.json | title only | I | counterexample search over arrangements | N |
| opg-chromatic-number-of-associahedron | Chromatic number of the associahedron graph | Determine it. | OMA opg.json | title only | F* | small cases by computer | N |

## 6. Convex bodies, polytopes, tilings, continuous problems

| id | Short name | Statement | Source | Known (per source) | Fin | Route | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Borsuk.borsuk_conjecture.four | Borsuk in dimension 4 | Can every bounded set in R^4 be split into 5 sets of smaller diameter? | FC `Wikipedia/BorsukConjecture.lean` | smallest open dimension per source; OMA has sub-goal proof files (`...four.eight_parts`, `...nine_parts`) but no top-level proof | I | none visible | L |
| InscribedSquare | Toeplitz square peg | Every Jordan curve has an inscribed square (and rectangles of every aspect ratio). | FC `Wikipedia/InscribedSquare.lean` | as stated | I | none | L |
| Mathoverflow34145 | Rectangles 1/(n+1) x 1/(n+2) | Can the unit square be packed (covered) with all rectangles of size 1/(n+1) x 1/(n+2)? | FC `Mathoverflow/34145.lean` | packings into slightly larger squares are stated as other theorems in the file | I | none | L |
| Green41 | Rotated pyjama sets | Minimal number of rotations of the eps-pyjama set that cover the plane; polynomial bound? | FC `GreensOpenProblems/41.lean` | double-exponential variant has an OMA proof file (unrefereed source, also claims quasi-polynomial) | I | if the quasi-polynomial claim holds, polynomial is the remaining question; no route | L; S (variant) |
| Erdos769.growth_rate | Cube tilings cutoff growth | Does lim log c(n) / (n log n) exist? | FC `ErdosProblems/769.lean` | erdosState "open (Lean)" | I | none | L |
| WeakTiling / Fuglede | Fuglede's conjecture in dimensions 1, 2 | Spectral iff tiles, for bounded sets in R and R^2. | FC `Wikipedia/Fuglede.lean`, `Paper/WeakTiling.lean` | dim 2 variant has an OMA proof file | I | none for dim 1 | L; S (dim 2) |
| opg-kneser-poulsen-conjecture | Kneser-Poulsen | Contracting a configuration of balls does not increase the volume of the union. | OMA opg.json | title only | I | none | N |
| opg-d-urers-conjecture / wp-shephard | Durer / Shephard | Every convex polytope has a net (edge unfolding). | OMA opg.json, extra.json | title only | I | none | N |
| wp-reinhardt-s-conjecture | Reinhardt | Smoothed octagon has least maximal packing density. | OMA status_overrides | 430-page proof posted (Fei Xue, arXiv 2611.21470), claimed | I | already claimed | C |
| wp-mahler-s-conjecture | Mahler volume product | Minimal volume product. | OMA status_overrides | OpenAI family 087 claim, unverified | I | already claimed | C |
| wp-ehrhart-s-volume-conjecture | Ehrhart volume | Sharp volume bound for convex bodies with one interior lattice point. | OMA settled_elsewhere/community_reports | OpenAI ten-proofs repository Lean theorem, accepted by community review | I | already claimed | S |
| wp-kusner-conjecture, wp-in-parallelohedron, wp-hadwiger-conjecture, wp-covering-problem-of-rado, wp-danzer-set, wp-ulam-s-packing-conjecture, wp-tripod-packing, wp-holyhedron, wp-more-than-seven-faces, wp-connellys-blooming-conjecture, wp-dissection-into-orthoschemes, wp-convex-uniform-5-polytopes | Wikipedia geometry list | Various classical problems. | OMA `data/extra.json` (titles and links only) | not read | mostly I | none checked | N |
| wp-kobon-triangle-problem | Kobon triangles | Max number of non-overlapping triangles in an arrangement of k lines. | OMA extra.json | title only; from general knowledge, exact values are known for small k only | F (per k) | CA/SAT over line arrangements for the first open k | N |
| OeisA64313.conjecture | Lattice points in a polygon of perimeter n | Max lattice points (or area) for a lattice polygon with perimeter n is floor(n^2/(4 pi) - pi/12)? | FC `OEIS/64313.lean` | "Usually (perhaps always?)" per OEIS | I (but falsifiable per n) | counterexample search over n by computing the sequence | L; M (hedged source statement) |
| AtiyahSutcliffe.conjecture_one | Atiyah-Sutcliffe configuration polynomials | Linear independence of configuration polynomials. | FC `Arxiv/1102.4662/AtiyahSutcliffe.lean` | OMA proof file present | I | already claimed | L; S |

## Shortlist suggestions

These are inferences. Each looks like a single finite statement where a complete answer has a concrete computational route, and none is marked solved in the site data I read. In every case the main risk is that someone else finishes first (the 2026 sources show fast AI-assisted progress on exactly this kind of problem), so check the cited source again before starting.

1. rectilinear-crossing-28 (cr(K28) in {7233, 7234}). The gap is one crossing. Route: either a point set with 7233 crossings (local search from Aichholzer's or Chappell's sets), or a proof that 7234 is optimal. The known exact values for n = 27 and 30 came from lower bounds on the number of (<= k)-edges (Abrego et al., Cetina et al.); a one-crossing improvement for n = 28 may come from a sharper k-edge inequality, or from CA over abstract order types restricted by the k-edge vectors that can reach 7233. Risk: the lower-bound side may need ideas, not just computing; an order-type enumeration at n = 28 is far out of reach without strong pruning.

2. unit-distance-22 (u(22) in {60, 61}). Route: Alexeev-Mixon-Parshall settled n <= 21 by enumerating graphs free of 74 forbidden subgraphs and testing embeddability. Extending to 22 vertices with 61 edges is one more step of the same pipeline, and a positive answer would come from a configuration (LiB notes suggest looking outside the Moser lattice). Risk: the enumeration may blow up at 22 vertices; the embedding test produces real-algebraic certificates that are awkward to replay in Lean.

3. heilbronn-triangle-8. The gap is 0.04 percent and the conjectured optimum is algebraic (a septic root). Route: interval branch and bound over 8 points in a triangle, with exact algebraic verification of the optimum. Risk: LiB notes that Hendren's AI-assisted branch and bound (Nov 2026) already certifies it numerically; if that is checked, the problem is effectively done, leaving only a Lean formalization (not a goal).

4. heilbronn-square-9. Route: Dehbi-Zeng's branch and bound for n = 8, extended to 9 points, target (9 sqrt 65 - 55)/320. Risk: the upper bound recorded is still 1/8, so no one has pushed the method here; the search region grows quickly with n and symmetric degenerate configurations make pruning hard.

5. tammes-17 (gap 0.9 percent). Route: Musin-Tarasov's enumeration of irreducible contact graphs, which settled N = 13 and 14, with the 2026 source for N = 15 as a model. Risk: graph counts grow fast in N; 16 might be the more economical first target even with a larger relative gap, and the 2026 activity (Hashimoto's bounds, the N = 15 result) suggests others are on it.

6. square-packing-in-square-20 (is s(20) = 5?). Route: the 2026 proofs of s(21) = 5 and s(12) = 4 (one of them with Lean proofs per LiB coverage notes) establish a method for showing that n^2 - k squares need side n; k = 5 for n = 5 is the next case. Risk: the gap 393/80 versus 5 is only 1.75 percent, and if the true value is below 5 the problem becomes a hard search for an irregular packing; Nagamochi-type arguments get weaker as k grows.

7. circle-in-square-34 and 35. Route: Markot's interval methods solved 31 to 33 (2021); 34 and 35 are the next instances and have best known packings with closed forms (4 + 2 sqrt 2 + 2 sqrt 6 and 8 + sqrt 2 + sqrt 6 in the CSV normalization), which are the natural targets. Risk: compute time of the interval method grows steeply; the published method is not open-source as far as I know (not checked).

8. circle-in-circle-21. Route: the same computer-assisted approach as the 2026 claimed proofs for 15 to 20 (Michael, nor), whose code is referenced in LiB coverage. Risk: those proofs are not peer reviewed, so building on them inherits their risk; 21 may have a less rigid optimum.

9. Erdős 634 at n = 19 (can 19 congruent triangles tile a triangle?). Route: Beeson's case analysis for 7 and 11 (angle sums at vertices, edge-length arithmetic) extended to 19, or a search for a tiling. Finite and combinatorial once the triangle shape is constrained. Risk: Beeson's proofs for 7 and 11 are long; 19 may require new lemmas, and there is no FC statement yet, so the statement itself must be written and checked.

10. Erdős 106 at n = 10 (is f(10) = 3?). Route: since f(17) > 4 was found by a packing, first search for f(10) > 3; if none is found, a case analysis on the sizes of the largest squares in the spirit of Newman's f(5) = 2. Risk: Praton's equivalence shows the whole family hinges on f(k^2 + 1); f(10) = 3 might be true but hard, as f(5) = 2 already needed a nontrivial argument.

Runners-up: no-three-in-line-75 or 77 (SAT search for a 2n-point configuration; only a positive answer is reachable), Erdős 213 at n = 8 (exhaustive search for 8 integral points in general position), Erdős-Szekeres f(7) = 33 (SAT, very large), equiangular-lines-42.

## Excluded on sight

| Problem | Reason |
| --- | --- |
| Chromatic number of the plane (general, 6 vs 7), Erdős 508 | No visible route; the lower bound 6 itself is only a 2026 claim per OMA. |
| Erdős unit distance conjecture (Erdős 90) | Disproved per FC (research solved, 2026, Sawin and Alon et al.). |
| Kepler conjecture, sphere packing in dimensions 8 and 24 | Solved (Hales; Viazovska), well known. |
| Empty hexagon h(6) = 30 | Solved (Heule-Scheucher, SAT), well known. |
| Moving sofa | Solved per LiB (Baek 2024) and FC (ambidextrous variant marked solved upstream per OMA settled_elsewhere/registries). |
| Square packing s(11), s(17), circle packings 15 in a circle and 21 in a square (FC `Wikipedia/SquarePacking.lean`) | FC labels them open, but LiB records s(11) and s(17) as settled in 2026 (Ahmed, Fitzharding), 15 in a circle as settled (Michael 2026) with an OMA proof file, and OMA settled_elsewhere/libraries records 21 in a square as solved by Nurmela-Ostergard 1999. Mislabelled open in FC. |
| Rupert property for every convex polyhedron | Disproved (Steininger-Yurkevich noperthedron) per OMA settled_elsewhere. |
| Convex fair partitions | Proved (Akopyan-Avvakumov-Karasev) per OMA settled_elsewhere. |
| Isosceles sets in R^9..R^12 | Settled by Yi 2026 per LiB (not peer reviewed). |
| Disk covering n <= 20, Tammes n <= 15, spherical covering n <= 8, 10, 12, 14 | Exact per LiB. |
| Erdős 160 (FC, AMS 5 51) | Not geometric: colourings of {1..n} against 4-term APs; AMS 51 is a misfiling. Also "better upper/lower bound" statements are bound improvements, which are not goals. |
| Constant14, OptimizationConstants-style "can the bound be improved" statements | Bound improvements, not goals. |
| Erdős 507 (estimate alpha(n)), 838, 669, 1083 and other "estimate" questions | The target is an asymptotic formula with no finite complete form; not suitable for complete resolution. |
| Kakeya, Falconer, Mahler, Reinhardt, Zarankiewicz crossing (Turán brick factory), Carathéodory | Claimed in 2026 manuscripts per OMA status_overrides; either already claimed or out of reach. |
| Inscribed square, Borsuk in R^4, Kneser-Poulsen, Dürer's unfolding, Hadwiger covering, kissing numbers beyond 4, Lebesgue universal cover, Moser worm (exact value), dense rational distance sets | Famous, open, and no concrete route to a complete answer visible. |
| Erdős 662 | Site says the statement does not make sense as written. |
| Erdős 528, 529 (self-avoiding walks) | Tagged geometry on OMA, but they ask for connective constants with no closed form expected; out of scope. |
| Affine line arrangement counts (LiB affine-line-arrangements-9..12) | Enumeration counts, not open geometric questions in the ledger's sense; route is brute-force enumeration far beyond current size. |

## What could not be checked

- erdosproblems.com statuses: the tag page returned a cached list of numbers without open/solved marks, so open status for Erdős problems comes from FC categories and OMA's `erdosState`, which the brief says not to trust. Only pages 106, 528, 589, 634, 662 and 1208 were read directly.
- Open Problem Garden statements were not fetched; OPG rows rest on titles and area tags in OMA.
- The OMA proof files were identified by name and their headers read; none was compiled or audited, so "S" means "claimed by the site", not "verified".
- The LiB best-bound computation evaluated LaTeX with a small script; a few entries with nested radicals or trigonometric forms failed to parse and were checked by eye (circle-in-circle-15 is exact per its CSV rows).
- Statements for Erdős 213 and 217 small-case knowledge come partly from memory where flagged.
