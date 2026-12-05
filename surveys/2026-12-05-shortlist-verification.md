# Shortlist verification (2026-12-05)

The breadth survey ([2026-12-05-breadth-survey.md](2026-12-05-breadth-survey.md))
relied mostly on local snapshots (formal-conjectures at 9097e2f, Leaps in
Bounds at 24de565, open-math-agents at bee32f8). Its shortlist was then
checked against the web on 2026-12-05 (TinyFish search and fetch). Several
items had been settled or claimed after, or outside, those snapshots.

| Shortlist item | Finding on 2026-12-05 | Source | Decision |
|---|---|---|---|
| rectilinear-crossing-28 | Still open: 7233 to 7234 | LiB notes (2026-12-04); TheoremDB P2800 (status 2026-07-31) | READY, brief written |
| unit-distance-22 | u(22) = 60 claimed by two web projects, with certificates; not refereed; OEIS lists values to a(21) only | artwaste.land (2026-09-06); totocaedres.fransys.io; OEIS A186705 | INVESTIGATING (audit) |
| heilbronn-triangle-8 | Certified numerically: Sudermann-Merx arXiv:2607.15021 (v2, "certified optimal configurations for n <= 8" in the unit right triangle) and Hendren's AI-assisted branch and bound (Nov 2026, per LiB); also "A record-winning optimization algorithm ... with AI assistance", arXiv:2611.38364 | arXiv; LiB notes | PARKED (claimed) |
| heilbronn-square-9 | Solved: Palomar entry PALOMAR-2026-11-20-000006 (registered, trust high; Lean proof vltanh/lean4-heilbronn at a405d9b) proves H_9 = (9 sqrt 65 - 55)/320 with uniqueness; also arXiv:2603.11107 (MINLP certification) and arXiv:2512.14505 | Palomar data JSON; arXiv | EXCLUDED (solved) |
| heilbronn-square-10 (not in shortlist; TheoremDB lists it) | Claimed: arXiv:2603.11107 v2 solves n = 10 by MINLP; aixiv 2611.00609 claims an exact computer-assisted proof (2026-11-13) | arXiv; aixiv.online | PARKED (claimed) |
| tammes-17 | Open. N = 15 and 16 are marked solved in Cohn's table on the strength of 2026 preprints (Zenodo 23450670, mt0-svg; Zenodo 23312436, Kępiński, "proof candidate") | Hass-Schlafly arXiv:2612.01131 | READY, brief written; tammes-15, tammes-16 PARKED (claimed) |
| square-packing-20 | Open: 393/80 <= s(20) <= 5, but an active external project (squaremath.org) is working on it, and its covering method cannot reach 5 by construction (ceiling below 5) | squaremath.org case page (fetched) | PARKED: no route to exactness identified |
| circle-in-square-34, 35 | Not re-checked on the web | - | DISCOVERED |
| circle-in-circle-21 | Open; proofs listed for 1..14 and 19; 15 to 18 and 20 claimed in 2026 | minmaxarena.com (2026-11-29); LiB | INVESTIGATING, brief written |
| Erdős 634 at n = 19 | Resolved (negatively) as a special case of Beeson and Roşu, arXiv:2607.23453 v4 (2026-11-10): a triangle tiled by N congruent triangles with N prime has N = 2, 3 or N ≡ 1 (mod 4); all proofs formalized in Lean (per abstract). erdosproblems.com/634 still says 19 is unknown (page text retrieved 2026-12-05) | arXiv abstract; erdosproblems.com | EXCLUDED for n = 19 (claimed with Lean); the general Erdős 634 remains open but is not a finite target |
| Erdős 106 at n = 10 | Open per erdosproblems.com/106 (retrieved 2026-12-05); the f(17) > 4 repository reports a fruitless search at n = 10 | erdosproblems.com; GitHub Sprite143/erdos-106-counterexample | READY, brief written |

## Lessons for later surveys

- In this area, results move weekly and appear first on GitHub, Zenodo,
  aixiv, Palomar or personal sites, often before Leaps in Bounds, OEIS or
  erdosproblems.com reflect them. Every candidate needs a web check on the
  day it is chosen.
- Many AI-assisted groups work the same finite instances (Leaps in Bounds
  contributors, TheoremDB, ProblemHive, erdosproblemaday.com,
  squaremath.org, Palomar registrants). A candidate's value depends on
  having a route others have not taken, not only on being open.
