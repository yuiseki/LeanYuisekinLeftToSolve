# Statement

R(n) = min { R : there are c_1, ..., c_n in R^2 with |c_i| <= R - 1 and
|c_i - c_j| >= 2 for i != j }. Problem: determine R(21).

## Lean

Leaps in Bounds `formal/LeapsInBounds/Statements/CircleInCircle.lean` at
24de565 (IsPacking with closed unit disks in the closed disk of radius R and
pairwise disjoint open disks; LeanCirclePacking matches it by Iff.rfl, see
that repository's `ExternalStatementMatch.lean`).
