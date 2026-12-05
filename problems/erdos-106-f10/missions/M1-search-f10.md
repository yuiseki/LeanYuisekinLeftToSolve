# Mission erdos-106-f10-M1: search for 10 squares with side sum above 3

Problem: [erdos-106-f10](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: DRAFT. Previously approved in [../reviews/M1-search-f10.md](../reviews/M1-search-f10.md) under the mission-only hash; re-review required under dependent-document hashing (and after `../README.md` changed in `4a9eac3`)
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Find, or give strong structured evidence against, a packing of 10 squares in
the unit square with side sum > 3.

## Repository

Create `yuiseki/Erdos106SquarePacking` (public): search code, data, logs.

## Background to read first

- [../README.md](../README.md), [../approaches.md](../approaches.md).
- Sprite143/erdos-106-counterexample: `lp.py` (LP for fixed angles), `bku.py`
  (validation against axis-parallel values), `witness.py` (exact separating-axis
  checks).
- arXiv:2511.02864 Section 35 (AlphaEvolve's settings).

## Tasks

1. Reproduce f(17) > 4 with your own exact checker (separating axes in
   rational arithmetic) and the LP-in-angles solver; validate on the
   axis-parallel values for n <= 26.
2. Enumerate combinatorial types for n = 10: assignments of which squares are
   tilted (1, 2, 3), with angles from a grid refined adaptively, and contact
   patterns; solve the LP exactly for each.
3. Explore starting structures away from the 3 x 3 grid: Halász-style
   constructions for f(k^2 + 2c + 1), 2 x 2 or 2 x 3 blocks with leftovers.
4. Keep the top configurations per type and their LP duals (which constraint
   is binding).
5. Record every distinct packing family with side sum exactly 3 that the
   search meets (the 3 x 3 grid plus a vanishing square, two squares of
   side 1/2 plus eight of side 1/4, and any others). Packings with sum 3
   are not unique (see the withdrawn H1 in ../README.md), so a run that
   ends near sum 3 must not be read as "near the grid".

## Mathematical success condition

An explicit packing with exact (rational or algebraic) coordinates and side
sum > 3, verified by two independent exact checkers.

## Verification

Two exact checkers (separating-axis witnesses and exact polygon clipping);
the code and data public.

## Stop conditions

- Stage 0 (pilot, at most 10 CPU-hours): tasks 1 and a small slice of
  task 2. Report the measured throughput (LP solves per CPU-hour, types
  covered) and an estimate for the full enumeration before going further.
- Larger runs only after the requester approves a budget based on the
  pilot measurement. No budget figure in this mission is a prior estimate.
- At the end of the approved budget without a packing above 3: stop, report
  the best value per type, the binding-constraint patterns and the sum-3
  families found (input for M2).

## Reporting

Commit SHAs, best configurations, logs, status line for ../status.md.

## Constraints

- Separate facts from inferences.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for heavy runs.
- No posting to erdosproblems.com or other services without the requester's approval.
