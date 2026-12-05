# Mission tammes-17-M2: irreducible contact graphs for 17 points

Problem: [tammes-17](../README.md)
Written: 2026-12-05 by the main agent

## Goal

Enumerate the candidate irreducible contact graphs for 17 points on S^2 with
minimum distance at least Danzer's value, and eliminate all but the
conjectured one with rigorous bounds, proving T(17) = Danzer's value.

## Repository

`yuiseki/TammesContactGraphs` (the same as M1).

## Background to read first

- [../README.md](../README.md); M1's audit and pipeline as they become
  available.
- Musin-Tarasov's list of properties of irreducible contact graphs.

## Tasks

1. Derive the local properties at N = 17 for distance d >= 51.09 degrees:
   possible vertex degrees, face sizes (polygons with sides of length d on
   the sphere), angle constraints. Write each with its proof.
2. Enumerate planar graphs satisfying them (plantri with filters, or custom
   generation); report counts as they grow; compare with N = 13, 14, 15, 16
   counts from M1.
3. For each graph, decide realizability with all edges = d and non-edges
   > d at d slightly above Danzer's value, by interval branch and bound with
   exact certificates.
4. Characterize the surviving graph(s).

## Mathematical success condition

A proof, with checkable certificates, that no 17-point configuration has
minimum distance above Danzer's value, and the characterization of optimal
configurations.

## Verification

Two independent enumerations (different generators) agreeing on the graph
list; interval computations with outward rounding or exact arithmetic;
certificates re-checked by an independent checker.

## Stop conditions

Enumeration above about 10^6 graphs after pruning, or elimination cost above
about 2000 CPU-hours: stop and report counts and the pruning bottleneck.

## Reporting

Commit SHAs, counts, certificates, status line for ../status.md.

## Constraints

As in M1.
