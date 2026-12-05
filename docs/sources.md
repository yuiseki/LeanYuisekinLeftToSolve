# Sources

Each survey records the version it read. Versions used so far:

| Source | Access | Version read |
|---|---|---|
| google-deepmind/formal-conjectures | local clone | 9097e2f90e66d2f6244209cb1c07f7120d17ec53 (2026-11-24) |
| lefttosolve2/open-math-agents (lefttosolve.com) | local clone, remote-tracking `upstream/main` | bee32f8a42 (2026-12-05) |
| daniel-munro/leaps-in-bounds (leapsinbounds.org) | local fork, `upstream/main` | 24de565069f4b826fc3807fa44330567146a90ed (2026-12-05) |
| Erdős Problems, https://www.erdosproblems.com/ | web | retrieval dates in each survey |
| Open Problem Garden, http://www.openproblemgarden.org/ | web | retrieval dates in each survey |
| Web checks (arXiv, Zenodo, GitHub, erdosproblems.com, TheoremDB, Palomar, OEIS, project sites) | TinyFish search and fetch | retrieval date 2026-12-05 unless stated; see surveys/2026-12-05-shortlist-verification.md |
| Original papers and surveys | cited per problem | bibliographic data per problem |

## Cautions

- open-math-agents: used only to discover candidates. Its open/solved status
  lags its own repository: on 2026-12-05 it handed out `mo-417498` as open
  although `proofs/mo-417498.lean` was already on its main branch. Its field
  labels are unreliable: `mo-417498`, labelled Convex & Discrete Geometry, is
  linear algebra. Its GitHub repository has tens of thousands of open pull
  requests and the GitHub API for it returned GraphQL errors and HTTP 429 on
  2026-12-05; avoid API use.
- formal-conjectures: `research open` is the maintainers' label at the pinned
  commit. Check the literature after that date.
- Leaps in Bounds: bounds tables are curated literature summaries; an
  unrefereed computer-assisted result may be listed (marked there).
