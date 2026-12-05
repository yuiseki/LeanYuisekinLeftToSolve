# Most unit distances among 22 points (unit-distance-22)

Ledger state: INVESTIGATING
Mathematical status: claimed solved, unrefereed (u(22) = 60 claimed by two independent web projects, 2026); refereed literature: 60 <= u(22) <= 61

## Statement

u(n) is the largest number of pairs at distance exactly 1 among n points in
the plane. Determine u(22). See [statement.md](statement.md).

## Sources

Alexeev, Mixon, Parshall, arXiv:2412.11914 (v1 2024, v2 2025); Leaps in
Bounds unit-distance.csv and notes at 24de565; OEIS A186705 (read
2026-12-05: values to a(21), no a(22)); web reports artwaste.land (2026-09-06)
and totocaedres.fransys.io (undated in the snippet). [literature.md](literature.md).

## Why we believe it is open (or not)

- In the refereed or arXiv literature: 60 <= u(22) <= 61 (lower: Schade 1993;
  upper: Alexeev-Mixon-Parshall Theorem 1.1) (fact, per LiB).
- OEIS A186705 on 2026-12-05 lists values to a(21) only (fact).
- Two web projects claim u(22) = 60: "the only three candidate graphs with
  61 pairs cannot be drawn" (totocaedres.fransys.io) and "u(22) = 60, with
  checked certificates", reimplementing the Alexeev-Mixon-Parshall method
  (artwaste.land) (fact: they claim it; not checked by us).
So the problem is not cleanly open: its status depends on auditing these
claims.

## What counts as a complete resolution

Proof that no 22-point set has 61 unit distances (then u(22) = 60), or a
22-point set with 61. The claimed proofs reduce to: enumerating all 22-vertex
graphs with 61 edges avoiding the known forbidden subgraphs, and proving each
not realizable as a unit distance graph.

## Known results

u(n) exact for n <= 21 (Alexeev-Mixon-Parshall); upper bounds 61 to 110 for
22 <= n <= 30; lower bounds from Moser-lattice constructions (LiB certified
lower bounds for n <= 30 by exact points).

## Known strategies and their limits

Forbidden-subgraph enumeration plus a realizability solver
(Alexeev-Mixon-Parshall). Realizability certificates are real-algebraic and
awkward to formalize (inference).

## Existing assets

Leaps in Bounds `Statements/UnitDistance.lean`; LiB's Moser-lattice lower
bound certificates. Nothing in our Lean libraries.

## Missing foundations

A Lean framework for non-realizability certificates of unit distance graphs
(Gröbner bases / real Nullstellensatz certificates).

## Approaches

A: audit the two claims (obtain their certificates, re-check with an
independent implementation). If they hold, mark EXCLUDED (solved, pending
publication); if they fail, the problem is open and becomes READY with a
search-and-certify mission.

## Division of work

No mission yet; the audit is the next step (small).

## First hypotheses to test

H1: both claims rest on the same enumeration (three candidate graphs) and
their non-realizability certificates are independently checkable.

## Continue / stop conditions

If the certificates are not public, record that and leave the problem
INVESTIGATING with lower priority.

## Facts vs inferences

Inference: formalization difficulty of realizability certificates.
