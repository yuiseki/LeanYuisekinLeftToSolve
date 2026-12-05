# Problem ledger

States are defined in [docs/methodology.md](docs/methodology.md). "Math
status" is the state in the literature as of the date given; "Our state" is
our own progress. Sources for each row are in `problems/<id>/` (for rows with
a brief), in [surveys/2026-12-05-shortlist-verification.md](surveys/2026-12-05-shortlist-verification.md),
or in [surveys/2026-12-05-breadth-survey.md](surveys/2026-12-05-breadth-survey.md).

Last updated: 2026-12-05.

## Briefed

| Id | Problem | Area | Math status | Our state | Notes |
|---|---|---|---|---|---|
| [rectilinear-crossing-k28](problems/rectilinear-crossing-k28/) | Is cr̄(K28) 7233 or 7234? | geometric graphs, crossings | open | INVESTIGATING | gap 1; three DRAFT missions awaiting independent review |
| [erdos-106-f10](problems/erdos-106-f10/) | Is f(10) = 3 (squares in a square, side sum)? | packing | open | INVESTIGATING | last case of Erdős 106's question after f(17) > 4; two DRAFT missions awaiting independent review |
| [tammes-17](problems/tammes-17/) | Tammes problem, 17 points | spherical codes | open | INVESTIGATING | 15, 16 claimed 2026; two DRAFT missions awaiting independent review |
| [circle-in-circle-21](problems/circle-in-circle-21/) | 21 unit circles in a circle | packing | open | INVESTIGATING | cost estimate of 2026 methods pending |
| [unit-distance-22](problems/unit-distance-22/) | u(22): 60 or 61 | distance geometry | claimed (u = 60, unrefereed) | INVESTIGATING | audit of the claims first |

## Discovered, not yet investigated

From the breadth survey; open per the snapshot sources, not re-checked on the
web.

| Id | Problem | Area | Math status | Our state | Notes |
|---|---|---|---|---|---|
| rectilinear-crossing-29 | cr̄(K29): 8421 to 8423 | crossings | open (LiB) | DISCOVERED | companion of k28 |
| spherical-covering-9 | Covering the sphere by 9 equal caps | covering | open (LiB: 43.616 to 45.879 deg; our Leaps lower bound 43.97) | DISCOVERED | strong asset fit (LeanSphericalCovering) |
| circle-in-square-34, -35 | 34, 35 circles in a square | packing | open (LiB) | DISCOVERED | Markót's method settled 31 to 33 |
| disk-covering-21 | Covering a disk by 21 equal disks | covering | open (LiB) | DISCOVERED | 11 to 20 settled 2026 per LiB |
| tammes-18..23 | Tammes 18 to 23 | spherical codes | open (LiB) | DISCOVERED | after 17 |
| equiangular-lines-42 | Equiangular lines in R^42: 276 to 288 | discrete geometry | open (LiB) | DISCOVERED | |
| no-three-in-line-75, -77 | 2n points, no three collinear, n = 75, 77 | combinatorial geometry | open (LiB) | DISCOVERED | only existence is reachable by search |
| erdos-213-n8 | 8 integral points in general position | distance geometry | open (FC) | DISCOVERED | search |
| erdos-szekeres-7 | ES(7) = 33? | convex position | open | DISCOVERED | SAT scale unknown |
| erdos-1082-small | Small counterexample search for Erdős 1082(i) | distances | open (FC) | DISCOVERED | |
| erdos-982 | Convex polygon vertex with floor(n/2) distances | distances | open (FC) | DISCOVERED | small counterexample search |
| rational-distance-square | Point at rational distance from a unit square's vertices | distance geometry | open | DISCOVERED | refutation needs arithmetic geometry |

## Parked

| Id | Problem | Math status | Reason | Reopen when |
|---|---|---|---|---|
| tammes-15, tammes-16 | Tammes 15, 16 | claimed 2026 (Zenodo preprints) | claimed elsewhere | the audit in tammes-17-M1 finds a gap |
| circle-in-circle-15..18, -20 | circles in a circle | claimed 2026 | claimed elsewhere | an audit finds a gap |
| heilbronn-triangle-8 | Heilbronn, 8 points in a triangle | claimed (numerical certification 2026) | claimed elsewhere | the certification is refuted |
| heilbronn-square-10 | Heilbronn, 10 points in a square | claimed (arXiv:2603.11107 v2; aixiv 2611.00609) | claimed elsewhere | a gap is found |
| square-packing-20 | Is s(20) = 5? | open | active external project; known method cannot reach 5; no route to exactness identified | a new idea for a matching lower bound |
| kissing-number-5 | tau(5) | open | no route to exactness | |

## Excluded

| Id | Problem | Reason |
|---|---|---|
| heilbronn-square-9 | Heilbronn, 9 points in a square | solved, with a Lean proof registered on Palomar (PALOMAR-2026-11-20-000006) |
| erdos-634-n19 | 19 congruent triangles tiling a triangle | resolved negatively by Beeson and Roşu, arXiv:2607.23453 v4 (Lean-formalized per abstract) |
| erdos-100-strong | Diameter >= n - 1 for distance-separated sets | asymptotic; no route visible (seen 2026-12-05 on lefttosolve.com) |
| (others) | Chromatic number of the plane, unit distance conjecture, Kepler, h(6), moving sofa, etc. | see "Excluded on sight" in the breadth survey |
