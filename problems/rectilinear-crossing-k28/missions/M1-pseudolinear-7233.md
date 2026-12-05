# Mission rectilinear-crossing-k28-M1: does a pseudolinear drawing of K28 with 7233 crossings exist?

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: DRAFT. Previously approved in [../reviews/M1-pseudolinear-7233.md](../reviews/M1-pseudolinear-7233.md) under the mission-only hash; re-review required under dependent-document hashing
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Decide whether some allowable sequence (equivalently, a generalized
configuration / pseudolinear drawing) on 28 elements has exactly 7233
crossings.

The two answers are not symmetric. Write cr̃(K_28) for the pseudolinear
crossing number. Every rectilinear drawing is pseudolinear, so
cr̃(K_28) <= cr̄(K_28).

- A "no", together with the proved lower bound cr̃(K_28) >= 7233 (see
  ../README.md), gives cr̃(K_28) >= 7234. Hence cr̄(K_28) >= 7234, and with
  the known upper bound cr̄(K_28) <= 7234, cr̄(K_28) = 7234.
- A "yes" does not decide the problem. One stretchable 7233 drawing settles
  cr̄(K_28) = 7233. One non-stretchable drawing settles nothing, because
  another 7233 drawing may be stretchable. To conclude 7234 from the
  pseudolinear side, every 7233 pseudolinear drawing (up to isomorphism)
  would have to be enumerated and shown non-stretchable. That is a separate
  mission, to be written only after this one reports.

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
   (numerical realization) and report. Record whether the search was
   exhaustive for 7233 drawings or stopped at the first one; only an
   exhaustive list can support a later non-stretchability argument.
5. Validate the encoding before trusting an UNSAT answer at n = 28: run the
   same encoder at small n where the pseudolinear crossing numbers or the
   numbers of allowable sequences are known, and reproduce them; write the
   correspondence between allowable sequences and satisfying assignments
   (including every symmetry-breaking and pruning constraint) as a proof a
   reviewer can check; and have a second, independently written encoder
   agree on the small cases.

## Mathematical success condition

Either (a) a proof, with a machine-checkable certificate, that no allowable
sequence on 28 elements has 7233 crossings, or (b) an explicit allowable
sequence with 7233 crossings (checked by an independent counter).

## Verification

Independent recount of crossings and (<= k)-edges by a second program. For
(a), both of the following, since a checked DRAT/LRAT proof only shows that
the generated CNF is unsatisfiable:

- a proof certificate checked by a standard checker (e.g. cake_lpr or
  drat-trim);
- evidence that the CNF is satisfiable whenever a 7233 allowable sequence
  exists: the written correspondence proof (task 5), the small-n
  reproductions, and the agreement of the two encoders.

## Stop conditions

- Stage 0 (pilot, at most 10 CPU-hours): tasks 1, 2 and 5 and a timing run
  of the search on one candidate vector. Report the measured cost and an
  extrapolation with its basis. Larger runs only after the requester
  approves a budget based on that measurement.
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
