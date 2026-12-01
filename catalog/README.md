# catalog/

## Which split to use

**`splits-v3-s2-frozen-2026-11-17.json` is the train/test split of this release.** Its version is `v3-s2-frozen-2026-11-17` and its status `reviewed_frozen`. The published test results, the LoRA evaluation and the train rollout package all use it.

**`splits.json` is superseded.** It is the earlier `v2-family-reviewed-2026-11-05` split, which puts 12 of the 17 test tasks in train. It stays here byte for byte because code (`src/dbt_bench/catalog.py`, the reports) and records (`configs/difficulty-v1/split-rules*.json`, `release/files.sha256`) read it or cite its SHA256. Do not use it to choose evaluation tasks.

## The frozen split

- SHA256 `535584b60d5fd6a8cce5906bf648425952887ba2b73067b6a843f30408b98245`.
- Origin: a byte-for-byte copy of `catalog/splits.json` in the experiment owner's private experiment repository, where it replaced the v2 split on 2026-11-17. It was published here unchanged on 2026-12-01.
- Its `hash` field is `dbt_bench.io.digest` of all other fields, as for `splits.json`.
- It assigns all 135 catalog tasks (101 train, 34 test) and keeps the family groups of `splits.json`. The draw itself was over 66 candidates (49 train, 17 test), with seed 2026110801 and draw index 1830 of 10,000.
- The 17 test candidates are exactly the tasks of `measurement-tasks.json` that the split assigns to test. `release/manifests/test-v1.json` lists them with their measured versions.
- The 49 train candidates are the 49 tasks of the train rollout package (`release/manifests/train-v1.json`). They are the 50 tasks of `measurement-tasks.json` assigned to train, minus `deb__dbt-retail-task-01-channel-revenue`, which the split assigns to train but which is not a candidate.

The split cites five files by path and SHA256:

| Field | Path in the split | Here |
|---|---|---|
| `rules` | `configs/difficulty-v1/split-rules-v2.json` | Published, same SHA256 |
| `previous_split` | `catalog/history/pre-s2-freeze-20261117/splits.json` | Same bytes as `catalog/splits.json` |
| `previous_catalog` | `catalog/history/pre-s2-freeze-20261117/tasks.jsonl` | Same bytes as `catalog/tasks.jsonl` |
| `candidate_pool` | `catalog/populations/difficulty-population-v3-s2-20261117.json` | Not published |
| `review` | `catalog/reviews/s2-frozen-20261117/freeze.json` | Not published |

`tests/test_frozen_split.py` checks the SHA256, the self hash, the three published citations and the 17 test tasks.

## Other files

- `tasks.jsonl`, `import.json`: the 135-task catalog import, with the v2 split labels.
- `measurement-tasks.json`: the 67 task versions of the v1 measurement release, with their assets and Harbor config templates. Its `new_split_frozen: false` records the state on 2026-11-12, before the split was frozen.
- `phase3-*.json`, `phase4-*.json`: task-version selections from the qualification phases.
- `history/`, `legacy/`, `reviews/`: earlier splits and family reviews.
