# Mission leaps-spherical-covering-19-30-M1: integer-degree certificates for N = 19 to 30

Problem: [leaps-spherical-covering-19-30](../README.md)
Written: 2026-12-06 by the main agent
Status: READY. Approved in [../reviews/M1-integer-degree-certificates.md](../reviews/M1-integer-degree-certificates.md)

## Goal

Prove in Lean, for each N = 19 to 30, the lower bound r(N) ≥ target(N) of
the pre-verification table, by the integer-degree method of LeanGeodesy,
and package the 12 theorems in the Challenge/Solution form of
LeanSphericalCovering.

## Repository

LeanGeodesy (Lean and Mathlib v4.35.0): a new module modelled on
`LeanGeodesy/Spherical/CoveringCertBatch13to18.lean`. Then a port to
LeanSphericalCovering (`Challenge.lean`, `Solution.lean`,
`ExternalStatementMatch.lean`), following that repository's procedure.

## Background to read first

- `LeanGeodesy/Spherical/IntegerDegreeGeneral.lean`
  (`covering_lower_arccos_of_two_affine_bounds`),
  `EnvelopeCertificate.lean`, `EnvelopeCertificateSound.lean`,
  `CoveringCertBatch13to18.lean`.
- LeanSphericalCovering `docs/research/INTEGER_DEGREE_COVERING_BOUND.md`,
  `ENVELOPE_CERTIFICATE_CHECKER.md`, `docs/PALOMAR_SUBMISSION.md`,
  `scripts/research/gen_envelope_cert.py`.
- [../../../surveys/2026-12-06-leaps-preverification.md](../../../surveys/2026-12-06-leaps-preverification.md),
  section R3, and `surveys/data/2026-12-06-preverification/r3_results.json`,
  `design.py`, `batch.py`.

## Tasks

1. Regenerate the 24 envelope certificates with `gen_envelope_cert.py` from
   the (qMax, a, b) of `r3_results.json`, and check each with
   `checkEnvelope … = true := by decide`.
2. For each N, apply `covering_lower_arccos_of_two_affine_bounds` with
   k = 5 (⌊6 − 12/N⌋ = 5 for all N in 19..30) and prove the secant
   hypotheses (a₁ ≤ c_sec ≤ a₂ and (6N − 12) c_sec + N e_sec < 12π).
3. Prove (180/π) arccos((1 − qMax)/(1 + qMax)) ≥ target(N), and the
   `RadicalLowerBound` form used by the site, as for N = 13 to 18.
4. Port to LeanSphericalCovering and run its Comparator checks (regular and
   paranoid).
5. Literature check for N = 19 to 30: look for any proved lower bound above
   Fejes Tóth 1943 (Sloane's tables, Tarnai–Gáspár 1991, G. Fejes Tóth 1969,
   later work), and record the result.

## Mathematical success condition

Twelve Lean theorems stating r(N) ≥ target(N) in the site's form, axioms
only `propext`, `Quot.sound`, `Classical.choice`, no `sorry`, no
`native_decide`.

## Verification

- `lake build`, `#print axioms`, and the repository's Comparator scripts.
- The Audit Agent reviews the Challenge statements against the site's
  statement (`Iff.rfl` match) before any claim.

## Stop conditions

- Stage 0: N = 19 and N = 25 (the smallest secant margin, 0.0017) end to
  end in LeanGeodesy. Stop and report if a certificate fails in Lean; a
  lower target (by 0.01°) may then be tried without asking.
- Stop if the literature check finds a proved bound at least as strong for
  some N; drop that N.
- Builds within 3 CPU-hours unless the requester approves more.

## Reporting

Commit SHAs, axiom output, build times, the proved targets, the literature
finding, and a status line for ../status.md.

## Constraints

- Separate facts from inferences in all reports.
- `systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400% -- <cmd>` for builds.
- No Palomar submission and no pull request to Leaps in Bounds without the
  requester's approval.
- Only the Proof Agent implements this mission, after the Audit Agent
  approves it (see [AGENTS.md](../../../AGENTS.md)).
