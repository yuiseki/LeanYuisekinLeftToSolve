# Mission rectilinear-crossing-k28-M1: does a pseudolinear drawing of K28 with 7233 crossings exist?

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent

## Goal

Decide whether some allowable sequence (equivalently, a generalized
configuration / pseudolinear drawing) on 28 elements has exactly 7233
crossings. A "no" settles cr̄(K_28) = 7234. A "yes" gives a candidate whose
realizability decides the problem.

## Repository

Create a new public research repository `yuiseki/RectilinearCrossingK28`
(code, data, logs). Lean work, if any, goes to a Lean project inside it or to
LeanComputationalGeometry on a branch; do not change existing libraries'
main branches without the requester's approval.

## Background to read first

- [../README.md](../README.md), [../approaches.md](../approaches.md).
- Ábrego et al., arXiv:1102.5065 (crossing identity in terms of (<= k)-edges,
  the bounds on E_{<=k}, Section 6 for n >= 28).
- Goodman-Pollack allowable sequences; Aichholzer-Krasser order type
  database papers for representations.
- Leaps in Bounds `notes/rectilinear-crossing.md` (at 24de565) for
  the existing point sets and searches.

## Tasks

1. From arXiv:1102.5065, write down exactly the identity cr = f(E_{<=0}, ...,
   E_{<=12}) for n = 28 and every known valid lower bound on E_{<=k}; verify
   with the 28-point set of 7234 crossings (compute its E_{<=k} exactly).
2. Compute the set of (<= k)-edge vectors compatible with the known bounds
   and with cr = 7233 (this should be very small; report it).
3. For each such vector, search allowable sequences realizing it, with strong
   pruning (local sequences of switches, halving-line counts, convex hull
   layer structure forced by E_{<=0} = 3 hull edges etc.). Prefer a SAT or
   exact search formulation with a checkable certificate of infeasibility
   (DRAT/LRAT) over ad hoc code.
4. If a pseudolinear 7233 drawing is found, test stretchability heuristically
   (numerical realization) and report.

## Mathematical success condition

Either (a) a proof, with a machine-checkable certificate, that no allowable
sequence on 28 elements has 7233 crossings, or (b) an explicit allowable
sequence with 7233 crossings (checked by an independent counter).

## Verification

Independent recount of crossings and (<= k)-edges by a second program; for
(a), a proof certificate checked by a standard checker (e.g. cake_lpr or
drat-trim) and a written reduction from the problem to the SAT instance that a
reviewer can audit.

## Stop conditions

- The search space after pruning exceeds about 10^4 CPU-hours: stop, report
  the counts and the pruning achieved.
- Step 1 shows that the known bounds already allow many (<= k)-edge vectors
  at 7233 (more than a few hundred): report before searching.

## Reporting

Commit SHAs, the exact identity and bounds used (with page numbers), counts of
candidate vectors, search logs, and a status line for ../status.md.

## Constraints

- Separate facts from inferences in all reports.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for heavy runs.
- No submissions to external services (Leaps in Bounds, Palomar, journals)
  without the requester's approval.
