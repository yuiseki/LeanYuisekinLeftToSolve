# Mission rectilinear-crossing-k28-M2: search for 28 points with 7233 crossings

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: DRAFT. Previously approved in [../reviews/M2-point-set-search.md](../reviews/M2-point-set-search.md) under the mission-only hash; re-review required under dependent-document hashing
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Find a set of 28 points in general position with 7233 crossings, which would
settle cr̄(K_28) = 7233, using starting structures not tried before.

## Repository

The same new repository as M1, `yuiseki/RectilinearCrossingK28`
(directory `search/`), or create it if M1 has not.

## Background to read first

- Leaps in Bounds `notes/rectilinear-crossing.md` at 24de565: what was
  tried (annealing reached 7237; local search from page sets; 3-fold
  symmetric annealing reached the optimum for 24, 27, 30) and the fast O(n)
  per-move update.
- Aichholzer's archived `best027.asc`, `best028.asc`, `best030.asc`
  (archive URLs in the LiB notes) and Chappell's rcn-records.
- Cetina et al. arXiv:1009.4736 on 3-decomposable sets.

## Tasks

1. Reimplement exact crossing counting with 64/128-bit orientation tests and
   an independent checker (triangle-containment count).
2. Reproduce 7234 from `best028.asc`.
3. Search from new structures: (i) 3-fold symmetric orbits plus one fixed
   point at the centre (9 orbits + 1); (ii) 3-fold symmetric with one orbit
   removed from the 30-point optimum and one point added; (iii) the 27-point
   optimum plus a point placed at every cell of its line arrangement (exact
   enumeration of cells, not random placement); (iv) the 29-point best set
   minus each point, followed by local search.
4. Record every 28-point set with 7234 found, their (<= k)-edge vectors and
   hull layer sizes (useful for M1 and M3).

## Mathematical success condition

An explicit 28-point set with integer coordinates, in general position, with
7233 crossings, confirmed by two independent counters.

## Verification

Two independent counters; general position checked exactly; coordinates
published. If found, a Lean `decide`-style check of the count is a follow-up.

## Stop conditions

- Stage 0 (pilot, at most 10 CPU-hours): tasks 1 and 2 and a short run of
  each structure in task 3. Report measured moves per CPU-hour, the exact
  number of cells in (iii), and a budget proposal with its basis.
- Larger runs only after the requester approves a budget based on the
  pilot.
- At the end of the approved budget without a 7233 set: stop and report the
  structures explored, the number of distinct 7234 sets and their k-edge
  vectors. A failed search is evidence, not a proof of 7234.

## Reporting

Commit SHAs, the best sets per structure, logs, and a status line for
../status.md.

## Constraints

As in M1.
