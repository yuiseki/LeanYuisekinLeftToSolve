# Status

Last updated: 2026-12-11.

## Now

Temporary priority (2026-12-06, requester): more New bounds on Leaps in
Bounds. Survey and recommended portfolio in
[surveys/2026-12-06-leaps-new-bounds-portfolio.md](surveys/2026-12-06-leaps-new-bounds-portfolio.md);
pre-verification of the three routes in
[surveys/2026-12-06-leaps-preverification.md](surveys/2026-12-06-leaps-preverification.md):
- `leaps-spherical-covering-19-30`: M1 implemented (`88ee372`, CI `47581307475`), registered on Palomar (`PALOMAR-2026-12-03-000016` v2, 19 theorems = 7 earlier + 12 new), accepted by machine verification (`AGENTS.md`, section B; no independent AI implementation audit), and 12 attested certificates merged in upstream [daniel-munro/leaps-in-bounds#294](https://github.com/daniel-munro/leaps-in-bounds/pull/294) (`36eab64`, 2026-12-07). These are bound improvements only; the spherical covering problem itself remains open.
- `leaps-map-folding-blocks`: M1 approved (`READY`); not re-audited in this ledger reconciliation.
- `leaps-heilbronn-convex-position`: revised to 54 firm + 1 conditional candidates after `REVISE` (`DRAFT`, re-audit pending).

On the open-problem track, `tammes-17` is `ACTIVE` in `yuiseki/TammesContactGraphs` (`main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`): M1 Stage 0 pilot (`PASS`), M3 (`PASS`), M4 (`PASS`, local optimality only), and M5 mathematical success criteria SC1–SC3 (PR #13, CI run `48669293853`) are complete. The problem `tammes-17` itself remains **open**; M5 Task 4 numerical screening, M5 operational closure, M2 (`DRAFT`) re-evaluation/enumeration, and global optimality of `T(17)` are still pending.

## Priority candidates

| Priority | Problem | Why now | Main risk |
|---|---|---|---|
| 1 | [rectilinear-crossing-k28](problems/rectilinear-crossing-k28/) | Open, a gap of one crossing, a finite decision. Both answers have a concrete route: a 7233-point set (search) or the absence of a 7233 pseudolinear drawing (exhaustive combinatorial search with certificates). M1's answer also tells which direction is true. Asset fit: crossing and k-edge machinery in LeanComputationalGeometry. | Search space of allowable sequences on 28 elements; the lower-bound side may need a realizability argument. |
| 2 | [tammes-17](problems/tammes-17/) | Open, the first N not claimed; M1 Stage 0 pilot, M3 (exact Danzer), M4 (local optimality), and M5 (global necessary conditions SC1–SC3) are now proved in `TammesContactGraphs`, establishing `51.0903285516° <= T(17) < 53.1301023542°` in Lean and an `m <= 7` admissible family `AdmissibleL17`. | Enumeration and elimination scale under `m <= 7` (earlier `m <= 6` ~40B-graph / ~155 CPU-h estimate cannot be reused); independent enumerator completeness. |
| 3 | [erdos-106-f10](problems/erdos-106-f10/) | Open, the last case of Erdős 106's question after f(17) > 4; a finite question with exact LP structure for fixed angles; either a construction or a proof resolves it. | Searches so far found nothing above 3, and a proof must control tilted squares, which defeated the analogous claim at 17. |
| - | [circle-in-circle-21](problems/circle-in-circle-21/) | Investigating: cost of the 2026 methods at 21. | Compute scale. |

## Selection reasons in brief

Chosen: finite single instances, open as of today by a web check, with a
route to a complete answer that is not just "improve a bound", and work that
splits into independent missions. Not chosen: problems claimed in 2026 (to be
revisited only if an audit fails), problems with an active external project
and no route to exactness (s(20)), asymptotic problems without a route.

## Missions

Rules: [AGENTS.md](AGENTS.md#mission-review-and-ready). Approved mission hashes
are enforced by `scripts/check_ready.py`. `tammes-17-M2` remains `DRAFT`
(`REVISE`) and awaits revision after M5's `m <= 7` completeness results.

| Mission | Problem | State | Review | Execution note |
|---|---|---|---|---|
| [M0 foundations](problems/rectilinear-crossing-k28/missions/M0-foundations.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M0-foundations.md) | See `problems/rectilinear-crossing-k28/status.md` |
| [M1 pseudolinear 7233](problems/rectilinear-crossing-k28/missions/M1-pseudolinear-7233.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M1-pseudolinear-7233.md) | — |
| [M2 point-set search](problems/rectilinear-crossing-k28/missions/M2-point-set-search.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M2-point-set-search.md) | — |
| [M3 k-edge lower bound](problems/rectilinear-crossing-k28/missions/M3-kedge-lower-bound.md) | rectilinear-crossing-k28 | READY | [APPROVE](problems/rectilinear-crossing-k28/reviews/M3-kedge-lower-bound.md) | — |
| [M1 audit 15, 16](problems/tammes-17/missions/M1-audit-15-16.md) | tammes-17 | READY | [APPROVE](problems/tammes-17/reviews/M1-audit-15-16.md) | Stage 0 pilot PASS; Stage 1 unapproved |
| [M2 contact graphs 17](problems/tammes-17/missions/M2-contact-graphs-17.md) | tammes-17 | DRAFT | [REVISE](problems/tammes-17/reviews/M2-contact-graphs-17.md) | DRAFT unchanged; re-evaluate under M5 `m <= 7` |
| [M3 Danzer algebraic](problems/tammes-17/missions/M3-danzer-algebraic-characterization.md) | tammes-17 | READY | [APPROVE](problems/tammes-17/reviews/M3-danzer-algebraic-characterization.md) | PASS (`7db06b2`) |
| [M4 local optimality](problems/tammes-17/missions/M4-quantitative-local-optimality.md) | tammes-17 | READY | [APPROVE](problems/tammes-17/reviews/M4-quantitative-local-optimality.md) | PASS, local only (`6246136`) |
| [M5 global necessary conditions](problems/tammes-17/missions/M5-global-necessary-conditions.md) | tammes-17 | READY | [APPROVE](problems/tammes-17/reviews/M5-global-necessary-conditions.md) | SC1–SC3 mathematically complete (`d2d3248`, PR #13); Task 4 & operational closure pending |
| [M6 mathematical search-space reduction](problems/tammes-17/missions/M6-mathematical-search-space-reduction.md) | tammes-17 | DRAFT | pending | Surveyed (`2026-12-11`), DRAFT awaiting independent audit (`M6a`–`M6d`); no proof work started |
| [M1 search f(10)](problems/erdos-106-f10/missions/M1-search-f10.md) | erdos-106-f10 | READY | [APPROVE](problems/erdos-106-f10/reviews/M1-search-f10.md) | — |
| [M2 proof f(10)](problems/erdos-106-f10/missions/M2-proof-f10.md) | erdos-106-f10 | READY | [APPROVE](problems/erdos-106-f10/reviews/M2-proof-f10.md) | — |

## Research in progress

- **`tammes-17` (`ACTIVE`)**: `TammesContactGraphs` (`main` `d2d3248ecf43c500ca5091a9d93de4c69a7899b3`) has completed M1 Stage 0 pilot (`PASS`), M3 (`PASS`), M4 (`PASS`, local only), and M5 mathematical SC1–SC3 (PR #13, CI run `48669293853`). Search-space reduction survey ([surveys/2026-12-11-tammes-17-mathematical-pruning-strategy.md](surveys/2026-12-11-tammes-17-mathematical-pruning-strategy.md)) and [M6](problems/tammes-17/missions/M6-mathematical-search-space-reduction.md) (`DRAFT`, awaiting independent audit) are drafted. Remaining: M5 Task 4 numerical counterexample screening, M5 operational final closure, M6 audit/execution, M2 (`DRAFT`) redesign/audit/execution, and global optimality of `T(17)`.
- **`leaps-spherical-covering-19-30` (`ACTIVE` bound-improvement campaign)**: M1 (`N = 19..30`, 12 lower bounds) registered on Palomar (`PALOMAR-2026-12-03-000016` v2, 19 theorems) and merged into `daniel-munro/leaps-in-bounds` PR #294 (`36eab64`, 2026-12-07); historical self-review reconciled in `problems/leaps-spherical-covering-19-30/status.md`.

## Open items for the main agent

- `tammes-17`: decide operational closure / Task 4 scheduling for M5, and re-evaluate M2 (`DRAFT`) search plan and compute budget under M5's `m <= 7` completeness framework (without reusing the earlier `m <= 6` estimate).
- `unit-distance-22`: PARKED (two independent unrefereed computations claim u = 60; an audit would not resolve anything open).
- Next briefs, from the second sweep: `circle-in-circle-21`, `spherical-covering-9`, `circle-in-square-34` and `-35`.
- `circle-in-circle-21`: measure the 2026 branch-and-bound methods' cost.
- Second sweep: re-check the DISCOVERED rows on the web, starting with `spherical-covering-9` and `circle-in-square-34`.
