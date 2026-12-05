# Status

## Our progress

| Date | Event |
|---|---|
| 2026-12-06 | Pre-verification done (12 of 12: secant condition exact, both certificates generated); brief and M1 written; M1 DRAFT, awaiting the Audit Agent. |
| 2026-12-06 | All 12 lower bounds (`N = 19..30`: `29.51°` down to `23.33°`) proved in Lean in `yuiseki/LeanSphericalCovering` (`0a53bec87cd701f5ba1184ea09a486ad0d893c55`): 24 kernel `decide` envelope certificates, `Challenge.lean`/`Solution.lean`/`ExternalStatementMatch.lean` (`Iff.rfl`), `check_proof_hygiene.py` (`48` files, `19` Challenge holes, 0 escapes), `#print axioms` (`[propext, Classical.choice, Quot.sound]` only), literature check found no proved lower bound above Fejes Tóth 1943 for `N = 19..30`. Not yet submitted to Palomar or Leaps in Bounds. |
