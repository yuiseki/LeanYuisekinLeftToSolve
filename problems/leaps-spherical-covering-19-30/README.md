# Spherical covering lower bounds for N = 19 to 30 (leaps-spherical-covering-19-30)

Ledger state: BRIEFED
Kind: bound-improvement campaign for Leaps in Bounds, not an open problem to
resolve. It is in the ledger because the requester set more New bounds as a
temporary priority on 2026-12-06.

## Target

Leaps in Bounds family "Covering a sphere with equal caps",
`spherical-covering-N` for N = 19 to 30: 12 constants. The best recorded
lower bound is L. Fejes Tóth 1943 (29.3889° at N = 19 down to 23.2418° at
N = 30; upstream 50fe7c0, 2026-12-05).

## Statement used

`formal/LeapsInBounds/Statements/SphericalCovering.lean` and `Radical.lean`
(trusted), unfolded into Mathlib as in LeanSphericalCovering's
`Challenge.lean`.

## Claim to be proved

r(N) ≥ target(N) for the targets of the pre-verification table (29.51° at
N = 19 to 23.33° at N = 30). The proof is the integer-degree secant
contradiction already formalized for N = 9 to 18, with two envelope
certificates per N.

## Evidence so far

[../../surveys/2026-12-06-leaps-preverification.md](../../surveys/2026-12-06-leaps-preverification.md),
section R3. For every N, the ceiling was recomputed, the secant condition was
checked in exact rational arithmetic, and the untrusted generator built both
certificates. They have not been checked by the Lean kernel. The parameters
are in
[../../surveys/data/2026-12-06-preverification/r3_results.json](../../surveys/data/2026-12-06-preverification/r3_results.json).
