# Mission erdos-106-f10-M1: search for 10 squares with side sum above 3

Problem: [erdos-106-f10](../README.md)
Written: 2026-12-05 by the main agent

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

## Mathematical success condition

An explicit packing with exact (rational or algebraic) coordinates and side
sum > 3, verified by two independent exact checkers.

## Verification

Two exact checkers (separating-axis witnesses and exact polygon clipping);
the code and data public.

## Stop conditions

About 300 CPU-hours without a packing above 3: stop, report the best value per
type and the binding-constraint patterns (input for M2's H1).

## Reporting

Commit SHAs, best configurations, logs, status line for ../status.md.

## Constraints

- Separate facts from inferences.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for heavy runs.
- No posting to erdosproblems.com or other services without the requester's approval.
