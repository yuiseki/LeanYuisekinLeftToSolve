# Final Review Record: `leaps-spherical-covering-19-30-M1`

Date: 2026-12-06  
Reviewer: OpenAI Codex (self-review; **not independent**)  
Target repository: <https://github.com/yuiseki/LeanSphericalCovering>  
Target commit: `88ee37267da0c25aa68e46b648266cef1a1ff047`  
CI: <https://github.com/yuiseki/LeanSphericalCovering/actions/runs/47581307475>  
Governing mission: `missions/M1-integer-degree-certificates.md`  
Verdict: **REVISE — independent audit not issued**

## Independence disclosure

I contributed to `LeanGeodesy/Spherical/CoveringCertBatch19and25.lean` in
commit `bc2a1dc` (certificate definitions/checks and the N = 19 arccos
reduction). That commit is an ancestor of the target commit. The target
extends the same module with the final N = 19 and N = 25 degree theorems.
Therefore I have participated in the proof implementation and cannot certify
this as the independent audit required by the request. The technical checks
below are a transparent self-review and must not be treated as independent
attestation or approval for submission.

## Scope and evidence

- Target checkout was clean at the requested SHA; `origin/main` pointed to
  that same commit.
- GitHub Actions run `47581307475` completed successfully at the target SHA.
  The `lake build` step completed 2,953 jobs. Proof hygiene reported 48 Lean
  files checked, 19 intentional `Challenge.lean` holes, and no proof escapes.
- The public theorem axiom-guard module built successfully. It guards the
  lower-bound and external-match declarations with the expected
  `[propext, Classical.choice, Quot.sound]` output. The separate
  `axiom-audit` action was **skipped**, so the evidence is the repository's
  guarded `#print axioms` build, not that action.
- The regular Lake Comparator and the paranoid Comparator both passed.
  The paranoid replay reports acceptance by Lean4Lean, NanoDa, con-leche,
  con-ron, and the Lean kernel. This run exports and checks the existing seven
  lower bounds together with the twelve additions; no regression is visible
  in this CI run.
- `ExternalStatementMatch.lean` contains `Iff.rfl` matches for every new
  statement N = 19..30 against the fixed local snapshot of the Leaps in Bounds
  definitions. This is a definitional match in this standalone project, not a
  build of Leaps in Bounds itself. The source statement is pinned there to
  commit `8fbae472d77af02336086ca81633a93d7463b696`; the target project uses
  Lean/Mathlib 4.35.0 while the external project uses 4.36.0.

## Twelve statements and theorem wiring

The values below are the exact Challenge values (degrees); `Solution.lean`
wraps the corresponding `Geodesy.Spherical.leaps_sphericalCovering_radicalLower_*`
theorem for each row. The list representation is `[(numerator, 1)] / 100`,
so each reduces to the displayed exact rational number.

| N | Declaration | Exact lower bound | Existing Leaps lower bound (display) | Increase |
|---:|---|---:|---:|---:|
| 19 | `covering19_lower` | 29.51° | 29.3888903937° | 0.1211096063° |
| 20 | `covering20_lower` | 28.74° | 28.6196876710° | 0.1203123290° |
| 21 | `covering21_lower` | 28.03° | 27.9079893150° | 0.1220106850° |
| 22 | `covering22_lower` | 27.37° | 27.2469578398° | 0.1230421602° |
| 23 | `covering23_lower` | 26.75° | 26.6308442382° | 0.1191557618° |
| 24 | `covering24_lower` | 26.17° | 26.0547745202° | 0.1152254798° |
| 25 | `covering25_lower` | 25.63° | 25.5145853599° | 0.1154146401° |
| 26 | `covering26_lower` | 25.11° | 25.0066960166° | 0.1033039834° |
| 27 | `covering27_lower` | 24.63° | 24.5280074182° | 0.1019925818° |
| 28 | `covering28_lower` | 24.17° | 24.0758218444° | 0.0941781556° |
| 29 | `covering29_lower` | 23.74° | 23.6477784123° | 0.0922215877° |
| 30 | `covering30_lower` | 23.33° | 23.2418008119° | 0.0881991881° |

Static inspection found the twelve exact numerators in both `Challenge.lean`
and `Solution.lean`; the three certificate batch modules contain two checked
envelope certificates per N and connect them to the corresponding integer-
degree theorem. The successful build and Comparator run verify these bodies
at the target commit. The exact external equivalence declarations are present
for all twelve rows.

## Literature and registration status

The current Leaps in Bounds pages checked on 2026-12-06 list the 1943
Fejes Tóth result as the lower-bound evidence for each N = 19..30. For
example, see the entries for [N = 19](https://leapsinbounds.org/constants/spherical-covering-19/),
[N = 20](https://leapsinbounds.org/constants/spherical-covering-20/),
[N = 25](https://leapsinbounds.org/constants/spherical-covering-25/), and
[N = 30](https://leapsinbounds.org/constants/spherical-covering-30/); the
intermediate pages N = 21..24 and N = 26..29 show the same lower-bound
provenance. The Tarnai–Gáspár (1991) entries are construction/upper-bound
records, not stronger proved lower bounds. This supports the claim that the
twelve targets exceed the currently registered literature lower bounds by
approximately 0.0882°–0.1231°. It does not establish priority over every
unindexed source, and these Lean proofs have not been submitted to Leaps in
Bounds.

The repository literature survey also distinguishes the numerical
Tarnai–Gáspár (1991) configurations for N = 15..20 and selected N > 20 from
proved lower bounds; the paper describes conjectured configurations and
sporadic constructions ([Cambridge record](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/covering-a-sphere-by-equal-circles-and-the-rigidity-of-its-graph/2802A78A8A7D1BA86AEFF9FD230116F8)).
A 2025 paper on covering spherical convex domains gives upper bounds on the
number of circles needed for a prescribed domain, not a stronger lower bound
for the fixed-N whole-sphere covering radius ([Atia, Cohen, and Gul](https://doi.org/10.3390/math13152348)). No stronger proved fixed-N lower bound was identified in these checks; this is a bounded literature finding, not a proof that no such source exists.

The existing Palomar record is
[`PALOMAR-2026-12-03-000016`](https://delphi.science/r/palomar/PALOMAR-2026-12-03-000016),
which points to commit `c8d40e3` and records the earlier seven bounds
(N = 9, 11, 13, 15, 16, 17, 18). It does not include N = 19..30, so these
twelve declarations would be an additive extension rather than duplicates.
No Palomar record for this twelve-bound increment was found.

The `formalization.yaml` scope and alignment include all nineteen Challenge
theorems (the earlier seven plus these twelve), and its review section
correctly says no independent review was received. However,
`docs/PALOMAR_SUBMISSION.md` is stale and internally inconsistent: it says
“not submitted” and “no entry ID” despite the live seven-bound record; its
preparation summary, exact-declaration list, pinned proof commit, and CI
reference also describe only the earlier seven bounds. Before presenting
this 19-theorem package as Palomar-ready, update the document to link the
existing record, distinguish the twelve new N = 19..30 claims from the seven
already registered claims, and cite the target proof commit and CI run.

## Required before PASS / external submission

1. Obtain a fresh review from an auditor who did not implement any of the
   target proofs. This record is not a substitute.
2. Update `docs/PALOMAR_SUBMISSION.md` to identify the existing record
   `PALOMAR-2026-12-03-000016`, distinguish all 19 declarations from the
   twelve new claims, and cite target commit `88ee372...`, CI run
   `47581307475`, the current external statement snapshot, and remaining
   Palomar checks.
3. Reconcile the target-ledger progress note, which still says the N = 19
   target conversion is open, with the completed commit. Keep the distinction
   between formally proved bounds, Leaps registration, and Palomar review.

No proof source, Challenge/Solution statement, external service, or Palomar
submission was changed by this review.
