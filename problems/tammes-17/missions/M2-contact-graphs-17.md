# Mission tammes-17-M2: irreducible contact graphs for 17 points

Problem: [tammes-17](../README.md)
Written: 2026-12-05 by the main agent
Revised: 2026-12-05 after the audit in [PR #1](https://github.com/yuiseki/LeanYuisekinLeftToSolve/pull/1)
Status: DRAFT. Not to be handed out until an independent review is recorded
(see [AGENTS.md](../../../AGENTS.md#mission-review-and-ready)).

## Goal

Enumerate the candidate irreducible contact graphs for 17 points on S^2
with minimum distance at least Danzer's value t_D, and eliminate every graph
that cannot be realized with minimum distance >= t_D. Then determine, for
each surviving graph, the exact maximum minimum distance it allows. The
problem is resolved if that maximum is t_D for every survivor (then
T(17) = t_D, with the survivors as the optimal contact graphs), or if a
survivor allows more than t_D (then Danzer's configuration is not optimal).

More than one graph may survive. Eliminating a single conjectured
alternative, or failing to match Danzer's graph, does not by itself settle
T(17).

## Repository

`yuiseki/TammesContactGraphs` (the same as M1).

## Background to read first

- [../README.md](../README.md); M1's audit and pipeline as they become
  available.
- Musin-Tarasov's list of properties of irreducible contact graphs.

## Tasks

0. Fix the constants. State the exact algebraic description of t_D
   (Danzer's value, about 51.0903285516 degrees) that is used, and have it
   verified independently. Name the upper bound on T(17) that the local
   lemmas rely on: either the refereed Bachoc-Vallentin bound (about 51.69
   degrees), or a sharper preprint bound (Xia; Hashimoto 2026) only after
   its certificate is verified independently.
1. Derive the local properties at N = 17 for distance d >= t_D (about
   51.09 degrees): possible vertex degrees, face sizes (polygons with sides
   of length d on the sphere), angle constraints. Write each with its proof.
   State exactly which graph class the enumeration must cover. Isolated
   vertices (rattlers), cut vertices, disconnected graphs and graphs of low
   connectivity are included unless a proved lemma excludes them.
2. Enumerate a class of planar graphs that provably contains that class
   (plantri, custom generation, or both). If a generator only produces, for
   example, 2- or 3-connected graphs, add the missing cases separately and
   say how. Report counts as they grow; compare with N = 13, 14, 15, 16
   counts from M1.
3. For each graph, decide whether it can be realized with all edges of
   length d, all non-edges longer than d, and d >= t_D. Elimination
   criterion: a graph is eliminated only by a certificate that it has no
   realization with d >= t_D; every graph not so eliminated passes to
   task 4. The threshold is never above t_D: eliminating only at t_D + δ
   proves T(17) <= t_D + δ, not T(17) = t_D. Use interval branch and bound
   with outward rounding or exact arithmetic.
4. For each surviving graph, determine its global maximum d over its whole
   realization space: either an exact algebraic determination of that
   maximum, or a certified exclusion of d > t_D outside an explicit
   neighbourhood of each known realization together with a proved local
   uniqueness or rigidity estimate inside it. A local-optimality argument
   alone is not enough. Characterize the corresponding configurations.

## Mathematical success condition

A proof, with checkable certificates, that no 17-point configuration has
minimum distance above t_D (together with Danzer's configuration this gives
T(17) = t_D), and the list of all optimal contact graphs. Or an explicit
17-point configuration with minimum distance above t_D, certified exactly.

## Verification

Two independent enumerations (different generators) agreeing on the graph
list; interval computations with outward rounding or exact arithmetic;
certificates re-checked by an independent checker.

## Stop conditions

- Do not start before M1 reports: if N = 16 turns out to be open, the
  ledger changes first.
- Stage 0 (pilot, at most 10 CPU-hours): tasks 0 and 1, the enumeration at
  N = 13 and 14 as controls, a partial enumeration at 17, and timing of the
  elimination on a sample of graphs. Report counts, measured cost per graph
  and an extrapolation with its basis. Start the extrapolation from the
  N = 16 figures reported for the 2026 proof (about 4.3 * 10^9 candidate
  graphs, about 3.3 * 10^6 survivors; check them in M1), and include the
  cost of the second, independent enumeration in any budget request.
- Larger runs only after the requester approves a budget based on the
  pilot. Stop at the end of the approved budget and report the counts and
  the pruning bottleneck.

## Reporting

Commit SHAs, counts, certificates, status line for ../status.md.

## Constraints

As in M1.
