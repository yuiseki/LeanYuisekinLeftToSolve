# Independent Audit and Re-Audit Record (2026-12-05)

Date: 2026-12-05
Auditor: Antigravity (`agy`)
Commits audited:
- Baseline missions: `31c48542ce1d20c44152ab8c978c651ab919704d`
- Revised missions: `54fe1e67a9b00624ee311069756e8f6077147cab`
- Main process check: `985e0c843746c2dbdf79c8d7e32242042aec9ddc`

---

## 1. Preserved Mathematical Counterexample (Erdős 106, `n = 10`, H1)

In baseline commit `31c4854`, `problems/erdos-106-f10/README.md` proposed
Hypothesis H1: any packing of 10 axis-parallel squares in `[0, 1]^2` with side
sum `> 3 - ε` is close to the `3 × 3` grid of side `1/3` plus one square of side
near `0`.

**Explicit counterexample (`2 × (1/2) + 8 × (1/4)`):**
- Two squares of side `1/2` tiling `[0, 1] × [0, 1/2]`:
  `[0, 1/2] × [0, 1/2]`, `[1/2, 1] × [0, 1/2]`.
- Eight squares of side `1/4` tiling `[0, 1] × [1/2, 1]` as a `4 × 2` grid:
  `[i/4, (i+1)/4] × [1/2 + j/4, 1/2 + (j+1)/4]` for `i ∈ {0, 1, 2, 3}`, `j ∈ {0, 1}`.

**Arithmetic verification:**
- Count: `2 + 8 = 10` squares, contained in `[0, 1]^2` with pairwise disjoint interiors.
- Area sum: `2 × (1/2)^2 + 8 × (1/4)^2 = 1/2 + 1/2 = 1`.
- Side-length sum: `2 × (1/2) + 8 × (1/4) = 1 + 2 = 3`.
- Distance from the `3 × 3` grid (`1/3` and `0`): each `1/2`-square differs from
  `1/3` by `|1/2 - 1/3| = 1/6` and from `0` by `1/2`.

H1 was withdrawn on `main` in commit `54fe1e6`.

---

## 2. Re-Audit of the 7 Revised Missions (at `54fe1e6` / `985e0c8`)

All 7 missions were substantially improved in `54fe1e6`: H1 was withdrawn, the
asymmetric pseudolinear-to-rectilinear reduction in `k28-M1` was corrected, SAT
encoding completeness validation was added, LP dual vs. exact ILP certification
in `k28-M3` was separated, the `t_D + δ` threshold error and enumeration
completeness gap in `tammes-17-M2` were fixed, and all missions were staged
behind a Stage 0 pilot.

Remaining subtle issues identified on re-audit (none of the 7 missions is yet
`READY`; all remain `DRAFT` awaiting formal per-mission review records):

| Mission | Re-Audit Assessment | Remaining Clarification / Risk to Check Before `APPROVE` |
|---|---|---|
| `erdos-106-f10-M1` | **Sound (ready for formal review)** | In Task 1, explicitly keep axis-parallel known values (`f_axis(n)`) distinct from general `f(n)` when validating against BKU24. |
| `erdos-106-f10-M2` | **Sound (ready for formal review)** | Task 4 properly asks to prove or find a counterexample to H2; ensure counterexample checks test tilted perturbations around non-grid sum-3 families (`2×(1/2) + 8×(1/4)`), not only the `3 × 3` grid. |
| `tammes-17-M1` | **Sound (ready for formal review)** | Well-scoped audit with `N = 13, 14` controls and paper-only fallback. |
| `tammes-17-M2` | **Minor clarification needed** | Task 3 states *"all edges of length `d`, all non-edges longer than `d`, and `d >= t_D`"*. Using strict inequality `> d` on non-edges requires explicitly noting that boundary configurations where a non-edge reaches distance `d` belong to a denser contact graph in the enumerated class (so pruning strict `> d` cannot drop a realizable optimum only if the enumeration covers every supergraph with extra contacts). |
| `rectilinear-crossing-k28-M1` | **Minor clarification needed** | Goal combines `no 7233 allowable sequence` with `cr̃(K_28) >= 7233`, while Task 2 filters `(<= k)`-edge vectors by "known bounds" at `cr = 7233`. Explicitly require verifying that every inequality used in Task 1–2 holds for **all allowable sequences (pseudolinear drawings)**, not only realizable point sets; otherwise an UNSAT proof would not rule out pseudolinear 7233 drawings. |
| `rectilinear-crossing-k28-M2` | **Sound (ready for formal review)** | Clear exactness criteria and pilot staging; failed search explicitly distinguished from proof. |
| `rectilinear-crossing-k28-M3` | **Minor clarification needed** | Task 1 asks to encode known valid inequalities as an ILP and "reproduce the optimum 7233". Clarify what to do if the linear inequalities alone give an ILP minimum `< 7233` (e.g. if arXiv:1102.5065's `7233` bound relies on non-linear/structural parity steps beyond the linear system). |

---

## 3. Audit of Main's Process Check (`scripts/check_ready.py` at `985e0c8`)

The process-only design introduced on `main` (`985e0c8`) is clean and avoids
regex-based mathematical judgment. Auditing it against approval invalidation,
review substantiveness, ledger consistency, and bypass vectors identified six
concrete gaps—all addressed in this PR by hardening `scripts/check_ready.py`
in place (no duplicate harness):

1. **Hash bypass via body `Status:` lines:** `mission_hash()` stripped *every*
   line starting with `Status:` anywhere in the file, so appending or editing
   body lines beginning with `Status:` left the hash unchanged.
   - *Fix:* Strip only the single header `Status:` line (before the first `## `).
2. **Duplicate header shadowing:** `re.search` inspected only the first `Status:`
   or `Verdict:` line, allowing a second contradicting line to slip past CI.
   - *Fix:* Parse metadata strictly from the header (before `## `) and reject
     duplicate `Status:`, `Verdict:`, `Reviewer:`, `Date:`, `Mission:`, or
     `Mission hash:` headers.
3. **Unknown `Status:` tokens:** Non-standard or misspelled tokens (e.g. `REDY`)
   were silently skipped as non-`READY`.
   - *Fix:* Validate the leading status token against the explicit allowlist.
4. **Vacuous / placeholder reviews and open required changes:** Any review with
   `Verdict: APPROVE`, a distinct `Reviewer`, and a matching hash passed even if
   `## Scope of the review` and `## Findings` were empty, left as `<...>`
   template placeholders, or `## Required changes` still listed unresolved items.
   - *Fix:* Require valid `YYYY-MM-DD` `Date`, non-placeholder `Reviewer`,
     non-empty/non-placeholder `## Scope of the review` and `## Findings`, and
     no open list items under `## Required changes` when `Verdict: APPROVE`.
5. **Ledger inconsistency (`PROBLEMS.md` vs. mission `Status:`):** On `main` at
   `985e0c8`, `STATUS.md` and all 7 missions were `DRAFT`, yet `PROBLEMS.md`
   still marked `rectilinear-crossing-k28`, `erdos-106-f10`, and `tammes-17` as
   `Our state = READY` (and `problems/*/status.md` still ended with `state READY`).
   - *Fix:* Add ledger consistency checking in `scripts/check_ready.py` so any
     problem marked `READY` in `PROBLEMS.md` must have at least one valid
     `READY` mission; update `PROBLEMS.md`, `docs/methodology.md`, and the three
     `problems/*/status.md` files accordingly.
6. **Orphan reviews and committed bytecode:** Orphan files in `problems/*/reviews/`
   were ignored, and `scripts/__pycache__/*.pyc` was committed in `985e0c8`.
   - *Fix:* Detect orphan reviews and validate non-`READY` review headers;
     remove `scripts/__pycache__/*.pyc` and add `.gitignore`.
