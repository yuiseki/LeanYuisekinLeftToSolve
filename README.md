# LeanYuisekinLeftToSolve

A research-topic workbench. Its aim is to find open problems in geometry that
can be completely resolved, by a proof or a disproof, and then formalized in
Lean 4, and to hand them to research agents with enough detail to start.

This repository is not a mathematics library. Proofs, searches and Lean
formalizations live in separate repositories; this one records what was
surveyed, what was chosen and why, what was rejected and why, the research
plans, and links to results (with commit SHAs).

Not goals in themselves: improving known bounds, formalizing known theorems,
shortening existing proofs, growing a library, scores on external services.
They count only as steps towards resolving an open problem.

## Where to look

- [STATUS.md](STATUS.md): what is being surveyed now, the priority candidates,
  research in progress.
- [PROBLEMS.md](PROBLEMS.md): the ledger of every candidate and its state.
- [ROADMAP.md](ROADMAP.md): the survey plan.
- [AGENTS.md](AGENTS.md): roles, working rules, prohibitions.
- [docs/](docs/): strategy, methodology, selection criteria, sources, and the
  inventory of existing Lean libraries ([docs/research-assets.md](docs/research-assets.md)).
- [problems/](problems/): one directory per candidate with statement,
  literature, status, approaches and research missions.
- [surveys/](surveys/): cross-cutting surveys by area or source.
- [logs/](logs/): dated records of the survey and of decisions.
- [templates/](templates/): the research brief and research mission formats.

## Current research targets

Ready for research (2026-12-05): the rectilinear crossing number of K28,
the Tammes problem for 17 points, and Erdős Problem 106 at n = 10. See
[STATUS.md](STATUS.md).

## License

Apache-2.0 for the text written here. Quoted problem statements keep their
sources' licences and are attributed where they appear.
