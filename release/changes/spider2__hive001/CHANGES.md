# Changes in next-v2: spider2__hive001

Base: next-v1-archive next-v1-e25cc144ac96a545 (tree d948822e869a). change.json sha256 c1ff7711edcc. v2.1: task version `next-v2-8a3f70127b1d05df`, archive `spider2__hive001--next-v2-8a3f70127b1d05df.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T2 | solution |
| C2 | V2 | verifier |
| C3 | E1 | instruction.md |

## C1 (T2)

The shipped oracle (solution/solve.sh d836f544c370, the Spider gold copy) copies the gold tables into the task database and leaves the dbt project as it starts. Under the ported verifier it scores 0: native 1, and the added layer fails checks, deliverables, workflow (evidence/shipped-oracle.json, on our review's official tree, index-env.json c74508ae6a53). The trusted rebuild runs the agent's project, and the start project's dbt run exits 0 (Nothing to do. Try checking your model configs and model specification args) but does not make the deliverables, so they are missing after the rebuild (covid_cases: no source file for the model under the model paths; stg_covid__cases: no source file for the model under the model paths). The instruction asks for the models to be completed and run with dbt, so the oracle is what is wrong, not the audit's reading (our review's rule, 2026-11-25). solution/ is now the validated reference submission: request a1abadd83a31c2b9e4949bd7fabe30e41a1e402a31d29b05da8657f100265fb3 (our review's copy of the request the validated run's audit rebuilt), trial spider2__hive001--phase3-prompt__T3sCGko (id 59f67324-fea9-4047-ba82-66539d73a370, result.json b7221e11e582c0055f78eda55761a6c39585b2eda0da54fb891b467f9eb96115, native reward 1), the phase-3 audit record (6ac8ef88cdf565201eb87982c8f0314d3c6ec79aac135c234ddde0ea56131fb0). solve.sh installs its 7 files byte for byte and runs its recorded commands (dbt deps, then dbt run). our review replayed this request on the next-v2 image next-v2-spider-hive001-4773e539dd43 (x86_64 build): reward 1, outputs equal to the ARM run (evidence/solution/replay.json).

### Replaced reference (C1, T2): the original solution

- **What:** `solution/config.json` (cbfac9a47dd3), `solution/gold.duckdb` (c10ed173cbb8), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/hive001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks:covid_cases, checks:stg_covid__cases, deliverables:covid_cases, deliverables:stg_covid__cases, workflow:covid_cases, workflow:stg_covid__cases).
  - `main.stg_covid__cases`: 510 of 510 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "510 rows" in gold.
  - `main.covid_cases`: 558 of 558 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "558 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): stg_covid__cases, covid_cases.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C2 (V2)

next-v2 verifier port (our review verifier/PORTING.md 1271112b1157; validated audit port; f1011 pattern: interface and grain in port.json, the audited content check in verifier/checks.py). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: stg_covid__cases (date_rep, cases, deaths, geo_id): interface and grain in port.json, then verifier/checks.py (the audited table check) against the rows derived from the start DB by verifier/derive.py; covid_cases (cases, deaths, country, report_date): interface and grain in port.json, then verifier/checks.py (the audited table check) against the rows derived from the start DB by verifier/derive.py. Native: test_dbt.py checks stg_covid__cases: 4 of 4 columns (date_rep, cases, deaths, geo_id); covid_cases: 3 of 4 columns (cases, deaths, country). Built with tools/port_verifier.py on next-v2-spider-hive001-4773e539dd43 (x86_64 build) and our review's own assembly of this change set (env-c7584871530317b0) with our review's tools/assemble.py, because our review's index does not have it yet; the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 14/14 as expected: counts-as-bigint, extra-column, models-as-views, oracle score 1; country-join-wrong-code, country-matches-deduplicated, covid-cases-null, covid-countries-rotated, covid-geo-id-as-country, staging-cases-plus-one, staging-cases-rotated, staging-date-left-as-text, staging-date-null, tables-without-models score 0, and native alone accepts 3 of those (covid-countries-rotated, staging-cases-rotated, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 48.13 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Ported from the phase-3 audit hive_phase3_audit_v2.py: derive.py runs its derive() unchanged (vendored with hive_audit_v1.py and common_io_v1.py in verifier/audit/, MANIFEST.json), and checks.py ports the hive_audit_v1 inspect() it uses, with the common_io_v1 helpers. Run on this host with the real audit_tables, the audit's derive() gives the port's expected rows exactly (evidence/verifier/derived-vs-audit.json: 510 and 558 rows). The negatives break the 10 requirements of the phase-3 contract one each (case.json names the requirement), including rotated values that keep each column's bag and a deduplicated country join; the equivalents are an extra column, views and BIGINT counts. The slowest case took 14 s in the verifier.

## C3 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The old bullet "Run `dbt deps` first if there's a `packages.yml` file (to install dependencies)" becomes our review's sentence of 2026-11-25, in the same form as the other sets of the index: "The dbt packages this project uses are already installed, and there is no network access." Our review's ruling of 2026-12-02 (through our review) applied it to our review's 14 audit sets, which still carried the old bullet. `dbt deps` works offline with the store, so there is no "do not run" line. The project has no packages.yml and no dbt_packages/; the sentence is kept for its statement that there is no network, as in the other sets without packages.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-fd5b988392564360`; archive `spider2__hive001--next-v2-fd5b988392564360.tar.gz` (sha256 8784e9eb9ff7). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-hive001-08c896849133"`, the environment's id (was `next-v1-spider-hive001-c7e7b147a503.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-hive001-08c896849133` (family `spider-hive001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 53eaf1719936, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 141d03a31b16), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-8a3f70127b1d05df`; archive `spider2__hive001--next-v2-8a3f70127b1d05df.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
