# Changes in next-v2: spider2__greenhouse001

Base: original original-71346dd82b1ce8c4 (tree 71346dd82b1c). change.json sha256 438921a4dee6. v2.1: task version `next-v2-e9c1bfc36eb5f22a`, archive `spider2__greenhouse001--next-v2-e9c1bfc36eb5f22a.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | env/project-overlay |
| C3 | T2 | solution |
| C4 | V2 | verifier |
| C5 | E1 | env/env.json |

## C1 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C2 (T1)

Our review's note: T2, missing locations. The phase-2 record says the input-built candidate "omits documented locations and exposes office_locations instead". Gold has the same column, so this is not a solution error. models/greenhouse.yml (byte-identical to dbt_greenhouse 0.6.0) documents a greenhouse__job_enhanced column `locations`. But the provided model int_greenhouse__job_info.sql:35 emits it as `job_office.locations as office_locations`, and greenhouse__job_enhanced selects `job.*`, so upstream and gold call it `office_locations`, with exactly the documented content (the job's offices' location names, '; '-separated). The docs are wrong, not gold. The fix renames that one docs entry to `office_locations`, keeping its description; gold stays unchanged. The docs then match every output column (besides _fivetran_synced), and the outputs are unchanged.

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Greenhouse tables with fivetran/dbt_greenhouse 0.6.0 greenhouse__job_enhanced, greenhouse__application_enhanced and greenhouse__application_history (Apache-2.0). The only edit is the one the task project made to every provided model: `var('<table>')` becomes `ref('stg_greenhouse__<table>')` (5 places in 2 files), because the project's dbt_project.yml drops the root var map. The release choice uses the inputs only. The project declares version 0.6.0 and pins greenhouse_source >=0.6.0,<0.7.0, which pairs only with 0.6.0. The job and application models are identical in 0.5.0 through 0.7.0; the result equals the public-SQL leads supplied on 2026-11-07 (job: same sha256 after the swap; application: unchanged). It scores native 1 twice with identical outputs and equals gold exactly (2, 2 and 0 rows; all columns and types). nop scores 0.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (3ad713179daf), `solution/gold.duckdb` (0f0f6df2ead5), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/greenhouse001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:greenhouse__application_enhanced, deliverables:greenhouse__application_history, deliverables:greenhouse__job_enhanced, workflow:greenhouse__application_enhanced, workflow:greenhouse__application_history, workflow:greenhouse__job_enhanced).
  - `main.greenhouse__application_enhanced`: 2 of 2 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "2 rows" in gold.
  - `main.greenhouse__job_enhanced`: 2 of 2 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "2 rows" in gold.
  - `main.greenhouse__application_history`: 0 of 0 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "0 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): greenhouse__application_enhanced, greenhouse__job_enhanced.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L18: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L24: "- Run `dbt run` to execute all models".

## C4 (V2)

next-v2 verifier port (our review verifier/PORTING.md c32e066b30d6; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: greenhouse__application_enhanced, greenhouse__job_enhanced, greenhouse__application_history in every gold column, against gold base tables. Native: test_dbt.py checks greenhouse__application_enhanced: 8 of 61 columns; greenhouse__job_enhanced: 8 of 31 columns; greenhouse__application_history: not checked. Built with tools/port_verifier.py on next-v2-spider-greenhouse001-7330bc323be6 (x86_64 build) and our review's official assembled tree (index-env.json 6809e12038d5, env-497ae6930b97f59e); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 6/6 as expected: real-solution, oracle score 1; extra-row-application-history-application-id, mut-application-enhanced-credited-to-user-id, mut-job-enhanced-requisition-id, tables-without-models score 0, and native alone accepts 4 of those (extra-row-application-history-application-id, mut-application-enhanced-credited-to-user-id, mut-job-enhanced-requisition-id, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 41.72 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The slowest case took 62 s in the verifier.

## C5 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from d1c09703deed to 10a8b529cfd5. Earlier citations now carry the new sha256: env/env.json in C2. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-55c514dbdf5c48d6`; archive `spider2__greenhouse001--next-v2-55c514dbdf5c48d6.tar.gz` (sha256 18e380772f80). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-greenhouse001-f834784d71d0"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-greenhouse001-f834784d71d0` (family `spider-greenhouse001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 a26e7e8bab14, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 d74795d2ed65), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-e9c1bfc36eb5f22a`; archive `spider2__greenhouse001--next-v2-e9c1bfc36eb5f22a.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |
| v2.1-5 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-2 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-3 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-4 (V2)

`tests/next-v2/task.json`: greenhouse__application_history must exist with its columns; its rows and values are not compared.

With this start data the application history's rows depend on a join the instruction leaves open, and some of its values on the time the models run, so its rows and values are no longer compared; it must still exist with its declared columns.

### v2.1-5 (T1)

`instruction.md` L5: one sentence states that the interview counts of `greenhouse__application_enhanced` and the `count_*` columns of `greenhouse__job_enhanced` are 0, not NULL, where there is nothing to count, and the job's `_fivetran_synced` is a TIMESTAMP, not text, as the reference already holds it; answers with NULL counts or a text timestamp there are still rejected, now on a stated rule.

The instruction now states that the interview counts of greenhouse__application_enhanced and the count_* columns of greenhouse__job_enhanced are 0, not NULL, where there is nothing to count, and that the job's _fivetran_synced is a TIMESTAMP, not text, as the reference holds it and the verifier already required; answers with NULL counts or a text timestamp there are still rejected, now on a stated rule.
