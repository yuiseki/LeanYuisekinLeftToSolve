# Problem ledger

States are defined in [docs/methodology.md](docs/methodology.md). "Math
status" is the state in the literature as of the date given; "Our state" is
our own progress. Sources for each row are in `problems/<id>/` (for rows with
a brief), in [surveys/2026-12-05-shortlist-verification.md](surveys/2026-12-05-shortlist-verification.md),
or in [surveys/2026-12-05-breadth-survey.md](surveys/2026-12-05-breadth-survey.md).

Last updated: 2026-12-11 (reconciled spherical covering PR #294 merge, tammes-17 M1–M5 progress, and M6 mathematical pruning survey/DRAFT).

## Briefed

| Id | Problem | Area | Math status | Our state | Notes |
|---|---|---|---|---|---|
| [rectilinear-crossing-k28](problems/rectilinear-crossing-k28/) | Is cr̄(K28) 7233 or 7234? | geometric graphs, crossings | open | READY | gap 1; M0, M1, M2, M3 approved by the Audit Agent |
| [erdos-106-f10](problems/erdos-106-f10/) | Is f(10) = 3 (squares in a square, side sum)? | packing | open | READY | last case of Erdős 106's question after f(17) > 4; M1, M2 approved by independent review; H1 withdrawn |
| [tammes-17](problems/tammes-17/) | Tammes problem, 17 points | spherical codes | open | ACTIVE | Lean-proved 51.0903285516° <= T(17) < 53.1301023542° (literature SDP upper bound 51.54865° not Lean-checked); M1 Stage 0 pilot PASS; M3 PASS; M4 PASS (local only); M5 mathematical SC1–SC3 complete (PR #13, CI 48669293853; Task 4 & operational closure pending); M6 DRAFT (mathematical pruning strategy surveyed, awaiting independent audit); M2 DRAFT (unchanged; revise after M6); global optimality open |
| [circle-in-circle-21](problems/circle-in-circle-21/) | 21 unit circles in a circle | packing | open | INVESTIGATING | 2026 method public and cheap (exact rational branch and bound, minutes for 15 to 20); nothing on 21 yet; next brief |

## Bound-improvement campaigns (Leaps in Bounds, temporary priority from 2026-12-06)

Not open problems to resolve: campaigns for new recorded bounds, set by the
requester. Survey: [surveys/2026-12-06-leaps-new-bounds-portfolio.md](surveys/2026-12-06-leaps-new-bounds-portfolio.md);
pre-verification: [surveys/2026-12-06-leaps-preverification.md](surveys/2026-12-06-leaps-preverification.md).

| Id | Target | Constants | Our state | Notes |
|---|---|---:|---|---|
| [leaps-map-folding-blocks](problems/leaps-map-folding-blocks/) | Map folding upper bounds below (mn)! | 38 | READY | block decomposition; all 38 integers verified; M1 approved by Audit Agent (Lunnon 1971 check required before submission) |
| [leaps-heilbronn-convex-position](problems/leaps-heilbronn-convex-position/) | Heilbronn square n = 10 to 36, triangle n = 9 to 36 | 55 | BRIEFED | Trela's 32/h³ and 27/h³ verified; M1 REVISE by Audit Agent, revised 2026-12-06 (square 9 excluded, square 10 conditional, PR #174 is our own note-only PR and adds no literature row; 54 firm + 1 conditional); DRAFT, re-audit pending |
| [leaps-spherical-covering-19-30](problems/leaps-spherical-covering-19-30/) | Spherical covering lower bounds, N = 19 to 30 | 12 | ACTIVE | integer-degree method; M1 implemented (88ee372, CI 47581307475); Palomar PALOMAR-2026-12-03-000016 v2 registered (19 theorems: 7 earlier + 12 new); 12 attested certificates merged in upstream PR #294 (36eab64, 2026-12-07); accepted by machine verification (not an independent AI audit); bound improvements only, spherical covering problem itself remains open |

## Discovered, not yet investigated

Rows re-checked on the web on 2026-12-05 in
[surveys/2026-12-05-second-sweep.md](surveys/2026-12-05-second-sweep.md),
which has the sources.

| Id | Problem | Area | Math status | Our state | Notes |
|---|---|---|---|---|---|
| rectilinear-crossing-29 | cr̄(K29): 8421 to 8423 | crossings | open (LiB) | DISCOVERED | companion of k28; revisit after the k28 Stage 0 pilots |
| spherical-covering-9 | Covering the sphere by 9 equal caps | covering | open (LiB: 43.616 to 45.879 deg; our Leaps lower bound 43.97) | INVESTIGATING | Wimmer 2017 (DCG 57) reportedly fixes the combinatorial type of the optimum (paper not read); strong asset fit |
| circle-in-square-34, -35 | 34, 35 circles in a square | packing | open (LiB) | INVESTIGATING | Markót 2021 expects similar cost (31 to 33 took 13 to 61 CPU-hours each); code not public |

## Parked

| Id | Problem | Math status | Reason | Reopen when |
|---|---|---|---|---|
| tammes-15, tammes-16 | Tammes 15, 16 | claimed 2026 (Zenodo preprints) | claimed elsewhere | the audit in tammes-17-M1 finds a gap |
| circle-in-circle-15..18, -20 | circles in a circle | claimed 2026 | claimed elsewhere | an audit finds a gap |
| heilbronn-triangle-8 | Heilbronn, 8 points in a triangle | claimed (numerical certification 2026) | claimed elsewhere | the certification is refuted |
| heilbronn-square-10 | Heilbronn, 10 points in a square | claimed (arXiv:2603.11107 v2; aixiv 2611.00609) | claimed elsewhere | a gap is found |
| square-packing-20 | Is s(20) = 5? | open | active external project; known method cannot reach 5; no route to exactness identified | a new idea for a matching lower bound |
| kissing-number-5 | tau(5) | open | no route to exactness | |
| [unit-distance-22](problems/unit-distance-22/) | u(22): 60 or 61 | claimed u = 60 by two independent unrefereed computations (artwaste.land, Zenodo 10.5281/zenodo.23273602; fransys-code/unit-distances-22-points bc92b19) | claimed elsewhere; what remains is an audit, not a resolution | the two implementations' surviving (22,61) candidates (4 vs 3) are reconciled and a gap is found |
| unit-distance-23, -24 | u(23) = 64, u(24) = 68 | claimed by artwaste.land, depending on its u(22) | claimed elsewhere | as for u(22) |
| disk-covering-21..26 | Covering a disk by 21 to 26 equal disks | claimed (GitHub Liyang1145, with reservations by the author) | claimed elsewhere | the claim is withdrawn or a gap is found |
| tammes-18..23 | Tammes 18 to 23 | open (LiB) | wait for the cost measured in the tammes-17 pilot | the tammes-17 pilot gives a cost model |
| equiangular-lines-42 | Equiangular lines in R^42: 276 to 288 | open | no route to an exact value | |
| no-three-in-line-75, -77 | 2n points, no three collinear | open | only one direction reachable by search; Heule and Prellberg active | |
| erdos-213-n8 | 8 integral points in general position | open | only one direction reachable; exhaustive search to diameter 30000 found one 7-point set | |
| erdos-szekeres-7 | ES(7) = 33? | open | several external SAT projects active; total scale unknown | an external project publishes a scale estimate |

## Excluded

| Id | Problem | Reason |
|---|---|---|
| heilbronn-square-9 | Heilbronn, 9 points in a square | solved, with a Lean proof registered on Palomar (PALOMAR-2026-11-20-000006) |
| erdos-634-n19 | 19 congruent triangles tiling a triangle | resolved negatively by Beeson and Roşu, arXiv:2607.23453 v4 (Lean-formalized per abstract) |
| erdos-1082 | Erdős 1082 | (ii) already disproved by an 8-point construction; (i) claimed for n <= 19 (Henriksson, Zenodo 23845778, unrefereed) |
| erdos-982 | Convex polygon vertex with floor(n/2) distances | statement for all n; no route |
| rational-distance-square | Point at rational distance from a unit square's vertices | needs rational points on a surface of general type; no route |
| erdos-100-strong | Diameter >= n - 1 for distance-separated sets | asymptotic; no route visible (seen 2026-12-05 on lefttosolve.com) |
| (others) | Chromatic number of the plane, unit distance conjecture, Kepler, h(6), moving sofa, etc. | see "Excluded on sight" in the breadth survey |
