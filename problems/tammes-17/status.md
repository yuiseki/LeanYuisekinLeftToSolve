# Status

## Mathematical status

Open: 51.0903285516 <= T(17) <= 51.54865 degrees (2026-12-05). N = 15 and 16
claimed solved in 2026 preprints, not refereed.

## Our progress

| Date | Event |
|---|---|
| 2026-12-05 | Brief written; missions M1, M2 drafted; state READY. |
| 2026-12-05 | M1, M2 revised after PR #1 audit to DRAFT (awaiting independent review); ledger state INVESTIGATING. |
| 2026-12-07 | Recorded 8-library asset audit, Danzer N = 17 algebraic/rigidity pre-analysis, 7-gon triangle-area counterexample, and Hashimoto d = 13 SDP compatibility audit in [surveys/2026-12-07-tammes-17-assets-and-strategy.md](../../surveys/2026-12-07-tammes-17-assets-and-strategy.md) (`28b05e1`). |
| 2026-12-07 | Drafted Option B primary-track missions [M3](missions/M3-danzer-algebraic-characterization.md), [M4](missions/M4-quantitative-local-optimality.md), and [M5](missions/M5-global-necessary-conditions.md) as `Status: DRAFT` (`68b80a7`), awaiting independent Audit Agent review. |
| 2026-12-07 | Completed approved `tammes-17-M1` Stage 0 pilot (~0.25 CPU-hours < 10 CPU-hour cap) in [yuiseki/TammesContactGraphs](https://github.com/yuiseki/TammesContactGraphs) (`e1f7028d7ec07ece5b132bae5826c824f57b38cf`): provenance recorded, `n = 8..12` independent C filter matches `plantri_md5 -p -f6`, `N = 15` (`n = 12, 13`) matches `mt0-svg` SHA-256 bit-for-bit (`5`, `441`), `N = 16` (`n = 12, 13, 14`) matches Kępiński Table 3.1 (`1`, `19`, `5,215`) with 100% independent Python planar-code check, and Stage 0 audit verdicts & Stage 1 budget estimates recorded in `docs/M1_STAGE0_AUDIT.md`. |
| 2026-12-07 | Hardened `tammes-17-M1` Stage 0 in [yuiseki/TammesContactGraphs](https://github.com/yuiseki/TammesContactGraphs) (`4163271f39de40d14ee2c77e809460f9d9832365`): converted `independent_planar_check.py` to single-pass streaming (no `read_bytes()`), added `N16_n14` verification to `run_m1_stage0_controls.sh`, enforced shared cgroup `app-tammes17research.slice` (`MemoryMax=8G`, `MemorySwapMax=0`, `CPUQuota=400%`) with `memory.peak`/`cpu.stat`/disk/OOM telemetry, separated record-consistency vs. small live reproduction tests (`Ran 6 tests` OK, ~0.252 CPU-hours cumulative Stage 0 / 10 CPU-hours shared cap), and documented remaining open audit issues in `docs/M1_STAGE0_AUDIT.md`. |
| 2026-12-07 | Revised [M3](missions/M3-danzer-algebraic-characterization.md), [M4](missions/M4-quantitative-local-optimality.md), and [M5](missions/M5-global-necessary-conditions.md) (all kept `Status: DRAFT`) and paused proof implementation pending independent audit by OpenAI ChatGPT (GPT-6.2). |
