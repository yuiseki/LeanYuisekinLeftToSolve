# Independent Audit Record: `LeanGeometricGraphTheory` Milestone B (`UpperBound 28 7234`)

Date: 2026-12-05
Auditor: Audit Agent (Google Antigravity / Gemini 4 Neon)
Target repository: `https://github.com/yuiseki/LeanGeometricGraphTheory`
Target commit: `d0a98fbfa97de7600e581a587a578c868aa8e2e1`
Governing mission: `problems/rectilinear-crossing-k28/missions/M0-foundations.md` (approved at `af53ac1`)
Verdict: **PASS (Milestone B accepted)**

---

## 1. Independent Verification Summary

All Milestone B Lean files (`Best028Data.lean`, `Best028CountBase.lean`,
`Best028PairRow00.lean`..`Best028PairRow27.lean`, `K28UpperBound.lean`,
`Axioms.lean`) and witness provenance at commit
`d0a98fbfa97de7600e581a587a578c868aa8e2e1` were independently verified under
the repository resource limits
(`systemd-run --user --scope -q -p MemoryMax=8G -p MemorySwapMax=0 -p CPUQuota=400%`):

| Audit Criterion | Independent Check & Evidence | Result |
|---|---|---|
| **Coordinate provenance** | `research/rectilinear-crossing-28-upper-7234.yml` matches `leaps-in-bounds` (`962d70e`) `certificates/rectilinear-crossing/rectilinear-crossing-28-upper-7234.yml` (Aichholzer's `best028.asc`) byte-for-byte with SHA-256 `145a342b86b07a43c4eed3011772a9bd7bc0eeb40a4efc96e416fa49e4e4e955`. All 28 integer points in `Best028Data.lean` (`best028`) match the YAML 28/28 exactly. | **PASS** |
| **General position** | Independent Python exact-integer verification over `best028`: 28 distinct points, all `C(28, 3) = 3,276` triples have nonzero orientation (`0` collinear). In Lean: `best028_generalPosition : gpI best028 = true` (`decide`), `best028_injective` (`decide`), and `best028Pair_generalPosition : GeneralPosition best028Pair` via `leaps_generalPosition_iff` and `noThreeCollinear_of_gpI`. | **PASS** |
| **Split-kernel completeness** | `Best028CountBase.lean` formally proves `countI_eq_sum_by_first_two : countI z = ∑ a : Fin n, ∑ b : Fin n, countIByFirstTwo z a b` via `Finset.sum_product` (no gaps or double-counting possible). All 28 row modules `Best028PairRow00.lean`..`Best028PairRow27.lean` prove `countIByFirstTwo best028 (Fin.ofNat 28 r) b = best028PairCounts (Fin.ofNat 28 r) b` by `fin_cases b <;> decide` (kernel `decide` only; no `native_decide`). `K28UpperBound.lean` sums all 28 rows in `best028_first_counts` and `best028_crossings : countI best028 = 7234`. | **PASS** |
| **Crossing count (independent recount)** | Independent Python exact-integer recount directly from `Best028Data.lean` over all `C(28, 4) = 20,475` 4-tuples gives **7234** convex 4-subsets, matching `best028_crossings` and `research/K28IndependentRecount.txt`. | **PASS** |
| **Statement faithfulness (`UpperBound 28 7234`)** | `LeapsInBounds/Statements/RectilinearCrossing.lean` remains byte-identical to `leaps-in-bounds` `962d70e` (SHA-256 `442eefac4cf7425b1e095101c0184b6b803e721fc99c50bc69c103d0b149bdea`, verified by `Iff.rfl` on Lean `v4.36.0` in Milestone A). `upperBound_28_7234` proves `LeapsInBounds.RectilinearCrossing.UpperBound 28 7234` directly via `leaps_crossings_eq` and `crossings_eq_countI`. | **PASS** |
| **Axiom & build hygiene** | `git grep -n -E '\b(sorry\|native_decide\|axiom)\b' -- '*.lean'` → **0 matches**. `lake build LeanGeometricGraphTheory` succeeded (2,944 jobs). `lake env lean LeanGeometricGraphTheory/Axioms.lean` confirmed `LeanGeometricGraphTheory.upperBound_28_7234` and all 32 other audited declarations depend exclusively on `[propext, Classical.choice, Quot.sound]` (or no axioms). | **PASS** |

---

## 2. Conclusion

`LeanGeometricGraphTheory` at commit `d0a98fbfa97de7600e581a587a578c868aa8e2e1`
fully satisfies all completion, faithfulness, and verification requirements of
**`rectilinear-crossing-k28-M0` Milestone B**, establishing a kernel-checked Lean
4 proof of `LeapsInBounds.RectilinearCrossing.UpperBound 28 7234` from
Aichholzer's `best028.asc` witness. Milestone C (`LowerBound 28 7233`) remains
unstarted.
