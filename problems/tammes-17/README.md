# Tammes problem for 17 points (tammes-17)

Ledger state: READY
Mathematical status: open (as of 2026-12-05; N = 15 and 16 claimed in 2026, see below)

## Statement

Find the largest t such that 17 points can be placed on the unit sphere S^2
with every pair at angular distance at least t, and an optimal configuration.
Conjectured optimum: Danzer's configuration, t ≈ 51.0903285516 degrees.

## Sources

Leaps in Bounds `literature/bounds/tammes.csv` and `sources.yml` at 24de565;
Cohn's table of spherical codes (as cited by Hass and Schlafly,
arXiv:2612.01131, 2026-12-01); Musin and Tarasov (N = 13, 14); the 2026
preprints for N = 15 and 16. Details: [literature.md](literature.md).

## Why we believe it is open

- Leaps in Bounds (2026-12-04) records 51.0903285516 <= T(17) <= 51.54865
  (lower: Danzer 1963 via Tarnai-Gáspár 1983; upper: Hashimoto 2026, exact
  rational SDP certificates) (fact).
- Hass and Schlafly (arXiv:2612.01131, 1 Dec 2026) write that Cohn's table
  marks N = 15 and 16 as solved "on the strength of recent computer-assisted
  preprints", and nothing beyond (fact, per that paper). So 17 is the first
  value not claimed.

## What counts as a complete resolution

A proof that every 17-point set on S^2 has minimum angular distance at most
Danzer's value (with the configuration attaining it, up to isometry), or a
17-point set beating it. For Lean: the upper bound proof formalized; the
lower bound is a configuration (algebraic coordinates) checkable exactly.

## Known results

- Exact: N <= 14 and N = 24 (classical; N = 13 and 14 by Musin and Tarasov
  via irreducible contact graphs).
- Claimed 2026, not refereed: N = 15 (mt0-svg, Zenodo
  doi:10.5281/zenodo.23450670; repository mt0-svg/tammes-15, where the value
  is attained by exactly two configurations of Buddenhagen and Kottwitz with
  non-isomorphic contact graphs); N = 16 (K. Kępiński, "a computer-assisted
  proof candidate", Zenodo doi:10.5281/zenodo.23312436).
- Upper bounds for 17: 51.69 (Bachoc-Vallentin 2008, SDP), 51.56993 (Xia
  2026), 51.54865 (Hashimoto 2026).

## Known strategies and their limits

- Linear and semidefinite programming bounds (Delsarte; Bachoc-Vallentin;
  Hashimoto 2026) are not sharp at N = 17 (gap about 0.46 degrees).
- Irreducible contact graphs (Musin-Tarasov): an optimal configuration's
  contact graph is "irreducible" with strong local properties (degrees,
  face shapes, angle sums); enumerate all planar graphs with these
  properties for N points and rule out every graph except the conjectured one
  by geometric optimization with rigorous bounds. Cost grows quickly with N;
  the 2026 claims for 15 and 16 indicate it is feasible one step further.

## Existing assets

- LeanGeodesy (branch `agy`): `delsarte_general`, Bachoc-Vallentin SDP
  certificate checkers (BVCert5/6/8), `kissingNumber_three_exact`,
  `tammes_12_optimal`, `tammes_18_strict_upper_317_500`.
- LeanSphericalCovering: Girard's theorem, triangulation of the sphere by
  hull facets, angle sums 2π at vertices, interval arithmetic for sin, cos,
  arctan (`checkEnvelope_sound`).
- Leaps in Bounds: `formal/LeapsInBounds/Statements/Tammes.lean`.
(See [docs/research-assets.md](../../docs/research-assets.md).)

## Missing foundations

- Contact graphs on the sphere: definitions exist (`contactGraph`) but no
  theorems; irreducibility, planarity of contact graphs, local lemmas.
- A rigorous geometric optimizer (interval branch and bound) for "this graph
  cannot be realized with edge length >= t".

## Approaches

See [approaches.md](approaches.md): A, reproduce and audit the N = 15 and 16
pipelines, then run the same pipeline at N = 17; B, a sharper SDP with
additional constraints derived from contact-graph structure, to bring the
upper bound down to Danzer's value (less likely to be sharp).

## Division of work

- [M1](missions/M1-audit-15-16.md): audit and reproduce the N = 15 and 16
  computer-assisted proofs (needed foundation; also settles their
  reliability).
- [M2](missions/M2-contact-graphs-17.md): irreducible contact graph
  enumeration at N = 17. Depends on M1's pipeline but its graph enumeration
  can start at once.

## First hypotheses to test

1. H1: the 2026 pipelines for N = 15 and 16 are correct and reusable
   (M1).
2. H2: the number of irreducible contact graphs at N = 17 with edge length
   near 51.09 degrees is small enough (thousands, not millions) for rigorous
   elimination (M2, enumeration first).

## Continue / stop conditions

- If M1 finds a gap in the N = 16 proof, the next target is 16, not 17:
  re-scope M2.
- If M2's enumeration explodes beyond about 10^6 graphs after the known
  pruning rules, stop and look for stronger local lemmas.

## Facts vs inferences

Inferences: feasibility one step beyond 16; H2.
