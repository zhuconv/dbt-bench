# Changes in next-v2: spider2__qualtrics001

Base: original original-4b0bb1bf04b8db45 (tree 4b0bb1bf04b8). change.json sha256 d40ca303eafe. v2.1: task version `next-v2-a608ef00a8fdcce8`, archive `spider2__qualtrics001--next-v2-a608ef00a8fdcce8.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | env/project-overlay |
| C2 | E1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T2 | solution |
| C5 | V2 | verifier |
| C6 | E1 | env/env.json |

## C1 (E1)

As shipped, `dbt run` on DuckDB 1.2.2 (the pinned Spider stack) fails in 3 of the 39 provided models. qualtrics__survey fails with 'Aggregate Function with name percentile_cont does not exist', from fivetran_utils' default percentile macro. qualtrics__distribution and qualtrics__contact fail with 'Referenced column "second"/"day" not found': fivetran_utils' default timestamp_diff passes the date part unquoted. The deliverable is qualtrics__directory (documented in qualtrics.yml, no SQL); these three are provided models. The fix uses project files only (env/project-overlay, relative to the dbt project root). macros/duckdb_compat.sql adds two root-project dispatch overrides: duckdb__percentile (quantile_cont over the same partition) and duckdb__timestamp_diff (dbt.datediff, which quotes the date part). The package store is untouched. With those fixed, the same three models stop on 'Could not convert string ... to INT32'. Each joins a VARCHAR id to a staging id column that is typed INTEGER and entirely NULL (parent_distribution_id, distribution_contact.response_id, survey.creator_user_id), and DuckDB casts the VARCHAR side. One cast of that column to the string type in each model keeps the join semantics: qualtrics__distribution, qualtrics__contact and intermediate/int_qualtrics__survey. After the fix all 39 models build, and the 54 relations already in the initial DB are rebuilt exactly equal (rows and types). The three fixed models are not in the initial DB; their values are checked against gold after the real solution.

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (T1)

The instruction asks for "new contacts from the last 30 days" but does not say what the 30 days are measured back from. The upstream model and gold measure from the run time (`dbt.current_timestamp()`). The data ends in 2020 (contacts) and 2023 (survey sends), so with any clock after 2023-05-25 every 30-day count is 0, as in gold. Measured back from the latest date in the data instead (case t1-30d-from-latest-data), count_contacts_created_30d becomes 2; the other 30-day counts stay 0, because no unsubscribe date is set and no distribution contact joins a directory contact. Both readings score native 1, because count_contacts_created_30d is not checked. Per the T1 rule, gold's reading is written under the task question, so gold stays unchanged: "Measure each 30-day window back from the time the models run (the current timestamp), not from the latest date in the data."

## C4 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Qualtrics tables with fivetran/dbt_qualtrics 0.2.0 qualtrics__directory.sql (Apache-2.0), byte-identical to upstream, on top of C1. The release choice uses the inputs only. The task project declares version '0.2.0' and pins qualtrics_source 0.2.x, which pairs only with 0.2.0. Every task model and macro file matches 0.2.0; only dbt_project.yml and docs.md differ. The deliverable is identical in 0.1.0 through 0.4.0. There is no public-SQL lead for this task. With C1 it scores native 1 with the clock pinned to 2024-09-08 (twice, identical outputs) and with the real clock (2026-11-25). Each run equals gold exactly (1 row; all columns and types). nop scores 0.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/config.json` (247e3f00a9c2), `solution/gold.duckdb` (97e6792bc9da), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/qualtrics001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:qualtrics__directory, workflow:qualtrics__directory).
  - `main.qualtrics__directory`: 1 of 1 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "1 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): qualtrics__directory.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C5 (V2)

next-v2 verifier port (our review verifier/PORTING.md c32e066b30d6; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: qualtrics__directory in every gold column, against gold base tables. Native: test_dbt.py checks qualtrics__directory: 16 of 23 columns. Built with tools/port_verifier.py on next-v2-spider-qualtrics001-d725dba6d5f1 (x86_64 build) and our review's official assembled tree (index-env.json 6809e12038d5, env-91a06ddfd708418f); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 4/4 as expected: real-solution, oracle score 1; mut-directory-count-contacts-created-30d, tables-without-models score 0, and native alone accepts 2 of those (mut-directory-count-contacts-created-30d, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 33.61 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The slowest case took 11 s in the verifier.

## C6 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from 427dfdc6ac9f to c692aaa9fa66. Earlier citations now carry the new sha256: env/env.json in C1. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-f53427d3ad8a976f`; archive `spider2__qualtrics001--next-v2-f53427d3ad8a976f.tar.gz` (sha256 0a5a5e669dd5). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-qualtrics001-8e5ad4757a64"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-qualtrics001-8e5ad4757a64` (family `spider-qualtrics001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 7783129de617, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 3cc7975852b1), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a608ef00a8fdcce8`; archive `spider2__qualtrics001--next-v2-a608ef00a8fdcce8.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/qualtrics__directory.empty-null.jsonl`, `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/task.json` and one new file in `tests/next-v2/expected/`: the directory's eight empty counts may be NULL instead of 0, all together.

No line states the empty form of the directory's counts over empty sets (the six 30-day contact counts, total_count_unsubscribed_contacts and count_surveys_sent_30d), and native accepts NULL there. They may now be NULL instead of 0, all eight together.
