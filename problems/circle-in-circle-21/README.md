# Packing 21 equal circles in a circle (circle-in-circle-21)

Ledger state: INVESTIGATING
Mathematical status: open (as of 2026-12-05)

## Statement

R(n) is the least radius of a circle containing n non-overlapping unit
circles. Determine R(21); the best known packing (Reis 1975, per Packomania)
has R ≈ 5.25231752. See [statement.md](statement.md).

## Sources

Leaps in Bounds `literature/bounds/circle-in-circle.csv`, `coverage.yml`
(reviewed 2026-12-03) and `sources.yml` at 24de565; minmaxarena.com problem
page for n = 21 (2026-11-29); refereed proofs for n <= 14 and 19 (Fodor and
earlier); 2026 claimed proofs for 15 to 18 and 20. [literature.md](literature.md).

## Why we believe it is open

LiB records upper 5.25231752 (Reis 1975) and no lower bound beyond Pirl 1969
(4.8535) for n = 21 (fact). minmaxarena.com (2026-11-29) lists proofs for
n = 1..14 and 19 only (fact). No claim for 21 was found in a search on
2026-12-05 (fact; not proof of absence).

## What counts as a complete resolution

A proof that every packing of 21 unit circles needs container radius at least
that of the conjectured optimal packing (and its identification), or a better
packing. Lean: lower bound proof formalized; the packing is an exact
certificate.

## Known results

- Proved (refereed): n <= 14 and n = 19 (Graham, Pirl, Fodor, and others; per
  LiB and Wikipedia).
- Claimed 2026, not refereed: 15, 16, 18 (Peleg Michael, Lean with
  native_decide, repository peleg773/circle-packing-lean at d2a2d68); 15 to 18
  and 20 (nor, exact arithmetic, LLM-assisted, repository
  norxornor/circle-packing at fd22878); 15 (Zii Fave).
- Monotonicity: R(21) >= R(20); if nor's R(20) = 5.122320737... holds, the
  gap for 21 is about 2.5 percent (inference from the numbers; LiB notes that
  no source states R(21) >= R(20) explicitly).

## Known strategies and their limits

Interval branch and bound over the positions of the centres with symmetry
reduction and contact-graph arguments (the 2026 proofs). Their cost growth
from 15 to 20 is unknown to us; 21's best packing (Reis) may be less rigid.

## Existing assets

LeanCirclePacking (Oler's inequality, packing predicates matching LiB);
LeanComputationalGeometry (`checkCirclePacking_sound`, exact circle-in-circle
values for n <= 7, reduction R(n) = 1 + 2/D_n). Michael's Lean development
(external) for 15, 16, 18.

## Missing foundations

A verified interval branch-and-bound framework in Lean that avoids
`native_decide`, or an accepted policy for it; contact-graph lemmas for
packings in a circle.

## Approaches

A: extend the 2026 branch-and-bound proofs (study their scaling first).
B: audit the 2026 claims (15 to 20), since 21 would build on them.

## Division of work

No mission yet. Next step for the main agent: obtain the 2026 repositories'
running times per n to estimate the cost at 21; then decide between a
mission and PARKED.

## First hypotheses to test

H1: the branch-and-bound cost grows at most by a modest factor per added
circle from 18 to 20, so 21 is feasible on our hardware.

## Continue / stop conditions

Park if the estimated cost exceeds about 10^4 CPU-hours.

## Facts vs inferences

Inferences: the 2.5 percent gap (depends on an unrefereed R(20)); H1.
