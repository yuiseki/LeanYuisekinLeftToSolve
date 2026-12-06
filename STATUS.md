# Status

Last updated: 2026-12-06.

## Now

Temporary priority (2026-12-06, requester): more New bounds on Leaps in
Bounds. Survey and recommended portfolio in
[surveys/2026-12-06-leaps-new-bounds-portfolio.md](surveys/2026-12-06-leaps-new-bounds-portfolio.md);
pre-verification of the three routes in
[surveys/2026-12-06-leaps-preverification.md](surveys/2026-12-06-leaps-preverification.md)
(map folding 38 and spherical covering 12 approved by the Audit Agent;
spherical covering 12 registered on Palomar (000016 v2) and submitted as
upstream PR #294;
Heilbronn revised to 54 firm + 1 conditional candidates after REVISE,
re-audit pending; see PROBLEMS.md).
The problem plans below are unchanged.

Initial survey (mission 1) is complete: inventory of existing Lean libraries
([docs/research-assets.md](docs/research-assets.md)), breadth survey of about
90 candidates, web verification of the shortlist, five research briefs, seven
research missions for three problems. Nothing has been handed to a spare
agent yet.

## Priority candidates

| Priority | Problem | Why now | Main risk |
|---|---|---|---|
| 1 | [rectilinear-crossing-k28](problems/rectilinear-crossing-k28/) | Open, a gap of one crossing, a finite decision. Both answers have a concrete route: a 7233-point set (search) or the absence of a 7233 pseudolinear drawing (exhaustive combinatorial search with certificates). M1's answer also tells which direction is true. Asset fit: crossing and k-edge machinery in LeanComputationalGeometry. | Search space of allowable sequences on 28 elements; the lower-bound side may need a realizability argument. |
| 2 | [tammes-17](problems/tammes-17/) | Open, the first N not claimed; the method (irreducible contact graphs) has just worked at 15 and 16. Strong asset fit (LeanGeodesy spherical codes, LeanSphericalCovering spherical triangulation and interval arithmetic). Auditing 15 and 16 is useful in itself. | Graph counts at 17; reliance on unrefereed 2026 pipelines. |
| 3 | [erdos-106-f10](problems/erdos-106-f10/) | Open, the last case of Erdős 106's question after f(17) > 4; a finite question with exact LP structure for fixed angles; either a construction or a proof resolves it. | Searches so far found nothing above 3, and a proof must control tilted squares, which defeated the analogous claim at 17. |
| - | [circle-in-circle-21](problems/circle-in-circle-21/) | Investigating: cost of the 2026 methods at 21. | Compute scale. |

## Selection reasons in brief

Chosen: finite single instances, open as of today by a web check, with a
route to a complete answer that is not just "improve a bound", and work that
splits into independent missions. Not chosen: problems claimed in 2026 (to be
revisited only if an audit fails), problems with an active external project
and no route to exactness (s(20)), asymptotic problems without a route.

## Missions

Revised on 2026-12-05 after the audit in
[PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1) and `4a9eac3`,
then independently re-reviewed under the dependent-document hash
(`mission_hash_for_path`; records in `problems/<id>/reviews/`). Six missions
are `READY`; `tammes-17-M2` remains `DRAFT` (`REVISE`) until the candidate
disproof vs. complete resolution conflation is fixed.
Rules: [AGENTS.md](AGENTS.md#mission-review-and-ready). Nothing has been
handed out yet.

| Mission | Problem | State | Review |
|---|---|---|---|
| [M0 foundations](problems/rectilinear-crossing-k28/missions/M0-foundations.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M0-foundations.md) |
| [M1 pseudolinear 7233](problems/rectilinear-crossing-k28/missions/M1-pseudolinear-7233.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M1-pseudolinear-7233.md) |
| [M2 point-set search](problems/rectilinear-crossing-k28/missions/M2-point-set-search.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M2-point-set-search.md) |
| [M3 k-edge lower bound](problems/rectilinear-crossing-k28/missions/M3-kedge-lower-bound.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M3-kedge-lower-bound.md) |
| [M1 audit 15, 16](problems/tammes-17/missions/M1-audit-15-16.md) | tammes-17 | READY | [APPROVE](problems/tammes-17/reviews/M1-audit-15-16.md) |
| [M2 contact graphs 17](problems/tammes-17/missions/M2-contact-graphs-17.md) | tammes-17 | DRAFT | [REVISE](problems/tammes-17/reviews/M2-contact-graphs-17.md) |
| [M1 search f(10)](problems/erdos-106-f10/missions/M1-search-f10.md) | erdos-106-f10 | READY | [APPROVE](problems/erdos-106-f10/reviews/M1-search-f10.md) |
| [M2 proof f(10)](problems/erdos-106-f10/missions/M2-proof-f10.md) | erdos-106-f10 | READY | [APPROVE](problems/erdos-106-f10/reviews/M2-proof-f10.md) |

## Research in progress

None.

## Open items for the main agent

- unit-distance-22: PARKED (two independent unrefereed computations claim u = 60; an audit would not resolve anything open).
- Next briefs, from the second sweep: circle-in-circle-21, spherical-covering-9, circle-in-square-34 and -35.
- circle-in-circle-21: measure the 2026 branch-and-bound methods' cost.
- Second sweep: re-check the DISCOVERED rows on the web, starting with
  spherical-covering-9 and circle-in-square-34.
