# Archive

These files were moved here from `scripts/` and `docs/` on 2026-12-01 because nothing live refers to them. No code, test, document, workflow, patch, ledger file or release record in this repository names them. Neither does any published release asset: the GPU kit, the task archives and the qualification records were checked. They are kept unchanged for the record. The only edits are the relative links in the Markdown files, which now resolve from the new location.

- `scripts/`: 43 versioned (`_vN`) copies of difficulty-measurement, phase-4 and reconciliation scripts from the measurement phases. They still resolve repository paths from their old location, so copy one back into `scripts/` before running it.
- `docs/`: 7 phase-era status, plan and history documents. They are `gh-dev-smoke.md`, `phase1-ade-deb-handoff-20261107.md`, `phase3-status.md`, `phase4-difficulty-plan.md`, `phase4-status.md`, `readme-history-before-final-review.md` and `run-results-first-deb.md`.

Versioned scripts and phase documents that something live still cites stay where they were. For example, `scripts/build_spider_v3.py` is cited by `patches/spider-duckdb122-vendored-v3/metadata.json`, and `docs/phase1-completion.md` by `docs/decisions.md`.

`release/source-export.json` lists the original paths of the initial export. Recorded measurement results are unaffected: the importer checks a result's code identity against the tree of the commit that prepared it. Batches prepared after this move get a new code identity, because `scripts/` changed.
