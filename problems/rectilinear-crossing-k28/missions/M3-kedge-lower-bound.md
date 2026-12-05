# Mission rectilinear-crossing-k28-M3: sharpen the (<= k)-edge program at n = 28

Problem: [rectilinear-crossing-k28](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: READY. Approved in [../reviews/M3-kedge-lower-bound.md](../reviews/M3-kedge-lower-bound.md)
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Try to prove cr̄(K_28) >= 7234 by finding valid inequalities on (<= k)-edge
vectors of 28-point sets that, added to the known ones, raise the minimum of
the crossing identity from 7233 to 7234.

## Repository

The same new repository as M1 (directory `kedge/`).

## Background to read first

- Ábrego et al., arXiv:1102.5065; Cetina et al., arXiv:1009.4736 (the
  3-decomposability argument that closed n = 30); Aichholzer, García, Orden,
  Ramos on (<= k)-edges lower bounds.
- M1's step 1 output if available.

## Tasks

1. Write the crossing identity and the known lower bounds on E_{<=k} for
   n = 28, and re-derive the following (reported by the independent review):
   the bounds sum to exactly 7233 and every coefficient of the identity is
   positive, so 7233 is attained only by the single vector
   b = (3, 9, 18, 30, 45, 63, 84, 108, 135, 167, 205, 249, 314) (a
   triangular hull, 64 halving lines). With independent lower bounds this is
   a short written argument; no integer program is needed. The task is then
   to show that b is not the (<= k)-edge vector of any 28-point set. This is
   M1's question approached by proof instead of search: M1 asks whether any
   allowable sequence has vector b; this mission looks for a property of
   realizable (or of all pseudolinear) configurations that excludes b.
2. Find what structure a point set (or allowable sequence) with vector b
   would need: hull size, halving lines, layers, the quantities forced in
   the identity of arXiv:1102.5065 (for example s(12, pi) and s(13, pi)).
3. Look for an inequality violated by b, provable for n = 28: from
   small-configuration enumeration, from the argument that closed n = 30,
   or from parity/integrality of halving lines. Inequalities derived from
   the database of realizable order types (9 or more points) hold only for
   point sets and must be labelled as using realizability.
4. Write any new inequality as a theorem with a proof a referee can check.

## Mathematical success condition

A proof that every 28-point set in general position has at least 7234
crossings, written so that it can be formalized.

## Verification

- LP relaxation bounds: exact rational dual solutions. These certify only
  the bound of the continuous relaxation.
- Integer claims: with independent lower bounds only, a written argument
  suffices (task 1). Once coupling constraints between different k are
  added, integer claims need an exact integer method with a checkable
  record, for example exact rational branch and bound with a verified
  certificate (such as VIPR from exact SCIP). LP duals alone are not
  accepted for integer claims.
- Each new inequality: a proof, and a statement of the class it holds for
  (all allowable sequences, or only realizable point sets). An inequality
  that uses realizability must say where.
- Independent re-derivation of each new inequality by a second agent.

## Stop conditions

- If M1 finds a pseudolinear 7233 drawing, stop work on inequalities valid
  for all pseudolinear drawings: they cannot succeed. Only inequalities that
  use realizability remain possible; report before continuing.
- Otherwise stop after the known inequality families are exhausted, and
  report the optimal vectors.
- Stage 0 (pilot, at most 10 CPU-hours): tasks 1 and 2, and a timing of
  inequality derivation from order types of at most 9 or 10 points, with a
  measured extrapolation. Any use of the 11-point order type database, and
  any larger run, only with the requester's approval based on the pilot.

## Reporting

Commit SHAs, LP models and certificates, the list of optimal vectors, and a
status line for ../status.md.

## Constraints

As in M1.
