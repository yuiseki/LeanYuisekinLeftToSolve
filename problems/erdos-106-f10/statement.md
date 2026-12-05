# Statement

f(n) = sup { s_1 + ... + s_n : there are closed squares Q_1, ..., Q_n in
[0,1]^2, Q_i of side s_i > 0, arbitrary orientation, with pairwise disjoint
interiors }. (Whether degenerate squares of side 0 are allowed does not affect
the supremum for n >= k^2 + 1 here; a formal statement must fix it.)

Problem: is f(10) = 3?

## Lean

No statement in google-deepmind/formal-conjectures at 9097e2f (no
`ErdosProblems/106.lean`). A mission that proves either direction must first
write the statement and have it reviewed for faithfulness (orientation free,
interiors disjoint, containment in the closed unit square).
