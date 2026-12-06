# Status

## Our progress

| Date | Event |
|---|---|
| 2026-12-06 | Pre-verification done (38 of 38 bounds computed); brief and M1 written; M1 DRAFT, awaiting the Audit Agent. |
| 2026-12-06 | Audit Agent approved M1 (PR #7, `5f29826`). |
| 2026-12-06 | M1 completed on fork `yuiseki/leaps-in-bounds` branch `agy/map-folding-blocks` (`13318a1eeacd8358a73a386e0a7e13f5455a1980`): `MapFoldingBlocks.lean` (302 lines, 16,404 bytes) and `MapFoldingBlocksBounds.lean` (330 lines, 16,760 bytes) prove all 38 exact `UpperBound m n N` theorems matching `map_folding_bounds.tsv`. `lake build` passed with 0 errors/warnings (2,685 jobs); `#print axioms` on all 38 theorems uses only `[propext, Classical.choice, Quot.sound]` (0 `sorry`, 0 `native_decide`). Literature check confirmed Lunnon (1968, 1971, 1981/Gardner 1983) gives 1D growth-rate bounds (`3.3868 <= lambda <= 3.9821`) and small exact counts (OEIS A001415-A001418), with no prior tighter explicit finite upper bounds for these 38 large rectangular sizes. Not yet submitted upstream. |
