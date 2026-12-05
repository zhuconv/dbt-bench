# Changes in next-v2: spider2__activity001

Base: original original-39e9c870091a5aee (tree 39e9c870091a). change.json sha256 471b63c2f671. v2.1: task version `next-v2-75377d220592c8dc`, archive `spider2__activity001--next-v2-75377d220592c8dc.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | D2 | env/duckdb |
| C2 | E1 | env/dbt-packages, env/project-overlay |
| C3 | E1 | env/project-overlay |
| C4 | E1 | instruction.md |
| C5 | T2 | solution |
| C6 | V2 | verifier |
| C7 | E1 | env/env.json |

## C1 (D2)

The initial activity.duckdb holds the upstream integration-test fixtures output__aggregate_after_1 and output__aggregate_all_ever_1. These are the expected outputs of the task's two deliverables, dataset__aggregate_after_1 and dataset__aggregate_all_ever_1 (documented in models/aggregate_after/ and models/aggregate_all_ever/, no SQL). The phase-1 record found every required row equal to gold. Replacement DB: the base file with both tables dropped and a CHECKPOINT (env/duckdb/drop_answer_fixtures.py, DuckDB 1.2.2). The other 27 relations keep their names, kinds, column types and row bags: the inputs (example__activity_stream and the nine input__ streams) and the 17 fixtures of the provided models. The provided models' fixtures stay, because they are not answers to this task and document what the package produces. A repeat run gives the same content but 50 different bytes; the stored file is the first run.

## C2 (E1)

Outside our review's note. Every provided model calls dbt_activity_schema.dataset(...), but the image has only dbt_utils and the project has no packages.yml, so no model can compile; the task cannot be done as intended. The project is the integration_tests/ project of tnightengale/dbt_activity_schema: all 30 model and YAML files are byte-identical to release 0.4.1 and differ from 0.3.0-0.4.0. Upstream, it reached the package through `local: ../`, which was not shipped. Fix: install dbt_activity_schema 0.4.1 from the hub release archive (inputs store), without integration_tests/. That directory holds this task's deliverable SQL and expected outputs, and no package macro refers to it. Add packages.yml declaring dbt_utils 1.0.0 (the vendored copy: its CHANGELOG head is v1.0, the version the upstream integration tests pin) and dbt_activity_schema 0.4.1, so our review can lock both. Check with C1 and C3: all 17 provided models build, and each passes the upstream test, dbt_utils 1.0.0 equality against its fixture, run as SQL (0 failures each).

## C3 (E1)

Outside our review's note. Even with the package, the project does not parse. The provided models ref() the activity streams (example__activity_stream and seven input__ tables), which were seeds upstream. The seed CSVs were never shipped, only their tables in activity.duckdb, so dbt stops with "depends on a node named 'input__nth_ever' which was not found". The phase-1 record has this as an environment_agent gap: 'compilation stopped at a missing node: input__aggregate_before'. The fix uses project files only. The 17 such refs become source("activity", "<table>"). The new models/activity_sources.yml declares the ten streams in schema main, including input__aggregate_after and input__aggregate_all_ever, which the deliverables read. The YAML tests are left as they were; their ref("output__...") targets do not resolve, so dbt disables them with a warning, as it does today.

## C4 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C5 (T2)

Replace the copy-gold solve.sh with a real input-based solution. The project is dbt_activity_schema 0.4.1's integration-test project (report 2, finding 4). The two deliverables are that release's integration_tests/models/aggregate_after/dataset__aggregate_after_1.sql and aggregate_all_ever/dataset__aggregate_all_ever_1.sql (GPL-3.0, like the whole package: see D3), from the hub archive in the inputs store (05624411...). The only edit is the one C3 made to every provided model: ref("input__...") becomes source("activity", "input__..."). Each is one call to dbt_activity_schema.dataset, with signed up (all_ever) as the primary activity and visit page appended by aggregate_after() or aggregate_all_ever(). With C1-C3 it scores native 1 twice with identical outputs and equals gold exactly (2 and 2 rows; all columns and types). nop scores 0.

### Replaced reference (C5, T2): the original solution

- **What:** `solution/config.json` (c8d14873e372), `solution/gold.duckdb` (b1c3af57a1bd), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/activity001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:dataset__aggregate_after_1, deliverables:dataset__aggregate_all_ever_1, workflow:dataset__aggregate_after_1, workflow:dataset__aggregate_all_ever_1).
  - `main.dataset__aggregate_after_1`: 2 of 2 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "2 rows" in gold.
  - `main.dataset__aggregate_all_ever_1`: 2 of 2 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "2 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): dataset__aggregate_after_1, dataset__aggregate_all_ever_1.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L18: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L24: "- Run `dbt run` to execute all models".

## C6 (V2)

next-v2 verifier port (our review verifier/PORTING.md a3ad67d04c39; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: dataset__aggregate_after_1, dataset__aggregate_all_ever_1 in every gold column, against gold base tables. Native: test_dbt.py checks dataset__aggregate_after_1: 5 of 5 columns; dataset__aggregate_all_ever_1: 5 of 5 columns. Built with tools/port_verifier.py on next-v2-spider-activity001-81c18dc8eb5c (x86_64 build) and our review's official assembled tree (index-env.json 6809e12038d5, env-7aea7589d3549363); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 5/5 as expected: real-solution, oracle score 1; mut-aggregate-after-1-activity-id, mut-aggregate-all-ever-1-activity-id, tables-without-models score 0, and native alone accepts 1 of those (tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 42.3 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The slowest case took 10 s in the verifier.

## C7 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from 58bc7018f8cb to af37e04269b6. Earlier citations now carry the new sha256: env/env.json in C1 and C3. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-5c59e51eb04bf1a5`; archive `spider2__activity001--next-v2-5c59e51eb04bf1a5.tar.gz` (sha256 d7d94e7fb4b5). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-activity001-86ed174dd92b"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-activity001-86ed174dd92b` (family `spider-activity001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 61cc9bbab395, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 d5f6ffcd27e6), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-75377d220592c8dc`; archive `spider2__activity001--next-v2-75377d220592c8dc.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.
