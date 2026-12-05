# Independent Audit Record: `LeanGeometricGraphTheory` Milestone A (`rectilinear-crossing-k28-M0`)

Date: 2026-12-05
Auditor: Audit Agent (Google Antigravity / Gemini 4 Neon)
Target repository: `https://github.com/yuiseki/LeanGeometricGraphTheory`
Target commit: `fe321d27369306a7091c17daa9310c8ccfbbe175`
Governing mission: `problems/rectilinear-crossing-k28/missions/M0-foundations.md` (approved at `af53ac1`)
Verdict: **PASS (Milestone A accepted)**

---

## 1. Scope and Independent Verification Commands

All tracked Lean files at `fe321d27369306a7091c17daa9310c8ccfbbe175` were read
and independently verified under the repository resource limits
(`systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400%`):

1. `git grep -n -E '\b(sorry|native_decide|axiom)\b' -- '*.lean'` → **0 matches**.
2. `diff -u` and `sha256sum` comparing `LeapsInBounds/Statements/RectilinearCrossing.lean`
   against `leaps-in-bounds` at `962d70e853bd153cf2ac43e1d198bb0f1b79c2c0`:
   - Byte-identical (`diff` empty), SHA-256:
     `442eefac4cf7425b1e095101c0184b6b803e721fc99c50bc69c103d0b149bdea`.
3. `compat/leaps-in-bounds-v4.36/run.sh` (Lean `v4.36.0`):
   - Build succeeded (3,481 jobs); all five `Iff.rfl` / `rfl` checks
     (`generalPosition_iff`, `crossingPairs_eq`, `crossings_eq`,
     `lowerBound_iff`, `upperBound_iff`) passed with standard axioms only
     (`[propext, Classical.choice, Quot.sound]`).
4. `lake build LeanGeometricGraphTheory` (Lean `v4.35.0`, Mathlib `v4.35.0`,
   `LeanComputationalGeometry` pinned to `4b1c929238ea582d956a5de8214277f9c467db0a`):
   - Build completed successfully (2,913 jobs).
5. `lake env lean LeanGeometricGraphTheory/Axioms.lean`:
   - All 32 audited declarations depend exclusively on standard axioms
     `[propext, Classical.choice, Quot.sound]` (with
     `k28_crossing_expression_at_lower_bounds` depending on no axioms).

---

## 2. Verification Against Approved M0 Milestone A Criteria

| M0 Milestone A Item | Verified Declarations (`fe321d2`) | Audit Finding |
|---|---|---|
| **Item 1**: Bridge to `LeapsInBounds.RectilinearCrossing` | `LeapsBridge.lean`: `pairToPoint`, `pairToPointAffine`, `leaps_generalPosition_iff`, `leaps_mem_crossingPairs_iff`, `leaps_crossings_eq`; `compat/leaps-in-bounds-v4.36/Check.lean` | **PASS.** Exact byte-for-byte statement copy verified by SHA-256 and `Iff.rfl` on Lean `v4.36.0`; `GeneralPosition` and `crossings` bridges proved cleanly against `LeanComputationalGeometry`. |
| **Item 2**: Acyclic uniform rank-3 abstract order types & one-way reduction | `AbstractOrderType.lean`: `AbstractOrderType`, `AbstractOrderType.ofPointSet`, `leftCount_ofPointSet`, `edgeLevel_ofPointSet`, `kEdges_ofPointSet`, `ek_ofPointSet`, `ekLe_ofPointSet` | **PASS.** Includes alternation, uniformity, three-term Grassmann-Plücker relations, and the 4-element acyclicity condition (proved for real point sets via `orient_four`). No converse realizability is assumed or claimed. |
| **Item 3**: Invariance under relabelling and global negation only | `AbstractOrderType.lean`: `relabel`, `reflect`, `ek_relabel`, `ekLe_relabel`, `ek_reflect`, `ekLe_reflect` | **PASS.** Single-element reorientation is excluded. Invariance of abstract `ek` and `ekLe` under permutation and global negation is proved cleanly via double-counting (`two_mul_ek`). |
| **Item 4**: Uniqueness of vector `b` at `n = 28`, `crossings = 7233` | `K28Arithmetic.lean`: `k28LowerBounds`, `k28Weighted`, `k28LowerBounds_weighted`, `k28_unique_edge_vector`, `k28_cumulative_summation_identity`, `k28_pointSet_unique_edge_vector`, `k28_pointSet_crossings_lower_bound` | **PASS.** Re-derives in Lean that every coefficient `25 - 2i` (`i : Fin 13`) is strictly positive, the weighted lower-bound sum is `9690`, and `9690 - 2457 = 7233` via `crossings_add_sum_ek` and `sum_ek` (`3 * C(28, 4) = 61425`, `169 * C(28, 2) = 63882`, `63882 - 61425 = 2457`). Takes `L_0..L_12` explicitly as hypotheses with paper references (`arXiv:1102.5065`). |
| **Item 5**: M1 / M2 / M3 interfaces without `sorry` or `axiom` | `K28Interfaces.lean`: `IsVectorB`, `decideIsVectorB`, `M2Has7233PointSet`, `lowerBound_7234_of_no_realized_vectorB`, `m1_lowerBound_7234`, `m2_target_iff_euclidean`, `m3_lowerBound_7234` | **PASS.** All three interfaces type-check and are proved without `sorry` or custom axioms, cleanly chaining `LeapsInBounds.RectilinearCrossing.LowerBound 28 7234` and `M2Has7233PointSet`. |
| **Stage 0 & Scope discipline** | `docs/design.md`, `research/SmallWitnessTiming.lean` | **PASS.** No `n = 28` computation or Milestone C proof was started prematurely; Stage 0 `n = 12` timing (`14.95s` wall, `3.86 GiB` peak RSS) and extrapolation are properly reported for requester decision before Milestone B. |

---

## 3. Non-Blocking Observation

- `decideIsVectorB` in `K28Interfaces.lean` currently derives its `Decidable`
  instance via `inferInstance` (depending on `[propext, Classical.choice,
  Quot.sound]`), which satisfies Milestone A's specification. No change is
  required for Milestone A acceptance; if a future M1 proof needs kernel-reducible
  evaluation of `IsVectorB` without `Classical.choice`, the underlying
  `leftCount`/`kEdges` definitions are already finite and computable.

---

## 4. Conclusion

`LeanGeometricGraphTheory` at commit `fe321d27369306a7091c17daa9310c8ccfbbe175`
satisfies all completion, faithfulness, and axiom-hygiene requirements of
**`rectilinear-crossing-k28-M0` Milestone A**. Milestones B (`UpperBound 28
7234`) and C (`LowerBound 28 7233`) remain unstarted and await the requester's
go-ahead per the Stage 0 stop conditions.
