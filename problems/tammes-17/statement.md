# Statement

T(N) = max over x_1, ..., x_N in S^2 of min_{i<j} angle(x_i, x_j).
Problem: determine T(17) and the optimal configurations. Conjecture: T(17) is
attained by Danzer's configuration, ≈ 51.0903285516 degrees (Cohn's table
value, per Leaps in Bounds sources.yml `danzer-1963`).

## Lean

Leaps in Bounds (daniel-munro/leaps-in-bounds at 24de565069f4b826fc3807fa44330567146a90ed),
`formal/LeapsInBounds/Statements/Tammes.lean`, gives LowerBound / UpperBound
predicates in degrees. Exactness for 17 would be an UpperBound at the exact
algebraic value; the predicate's form for an irrational value was not checked
here.
