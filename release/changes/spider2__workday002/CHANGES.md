# Changes in next-v2: spider2__workday002

Base: next-v1-archive next-v1-0911e6af988258d1 (tree 4788d0790db2). change.json sha256 0ac85ae949f8. v2.1: task version `next-v2-eecb8bcccc1a9fbb`, archive `spider2__workday002--next-v2-eecb8bcccc1a9fbb.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T2 | solution |
| C2 | V2 | verifier |
| C3 | E1 | instruction.md |

## C1 (T2)

The shipped oracle (solution/solve.sh d836f544c370, the Spider gold copy) copies the gold tables into the task database and leaves the dbt project as it starts. Under the ported verifier it scores 0: native 1, and the added layer fails checks, deliverables, workflow (evidence/shipped-oracle.json, on our review's official tree, index-env.json 863082586766). The trusted rebuild runs the agent's project, and the start project's dbt run exits 0 (Found 49 models, 65 data tests, 21 sources, 714 macros Done. PASS=49 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=49) but does not make the deliverables, so they are missing after the rebuild (workday__job_overview: no source file for the model under the model paths). The instruction asks for the models to be completed and run with dbt, so the oracle is what is wrong, not the audit's reading (our review's rule, 2026-11-25). solution/ is now the validated reference submission: request 58f326d4e854b541b10b0e2028c566e0b4eb77e9f725297602f1f0c51dd85e6f (our review's copy of the request the validated run's audit rebuilt), trial spider2__workday002--phase3-blin__FovDjUQ (id c655f193-30c5-47f1-8bd0-87483b3ae040, result.json e83cde4f345d9ea58e67f96d05e4a8677d42cb5aee152513bb9bb2297fc001a3, native reward 1), the phase-3 audit record (8404c7448dc3f7d599cc216e27733cd625a0d1827390670bab2cc7d47c0d154b). solve.sh installs its 87 files byte for byte and runs its recorded commands (dbt deps, then dbt run). our review replayed this request on the next-v2 image next-v2-spider-workday002-1bfcf47b4d91 (x86_64 build): reward 1, outputs equal to the ARM run (evidence/solution/replay.json).

### Replaced reference (C1, T2): the original solution

- **What:** `solution/config.json` (02f71d8310b6), `solution/gold.duckdb` (8162772cedf8), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/workday002/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks:workday__job_overview, deliverables:workday__job_overview, workflow:workday__job_overview).
  - `main.workday__job_overview`: 5 of 5 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "5 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): workday__job_overview.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L18: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L24: "- Run `dbt run` to execute all models".

## C2 (V2)

next-v2 verifier port (our review verifier/PORTING.md e760e288edcb; validated audit port; f1011 pattern: interface and grain in port.json, the audited content check in verifier/checks.py). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: workday__job_overview (job_profile_id, source_relation, job_profile_code, job_title, private_title, job_summary, job_description, job_family_codes, job_family_summaries, job_family_group_codes, job_family_group_summaries): interface and grain in port.json, then verifier/checks.py (the audited table check) against the rows derived from the start DB by verifier/derive.py. Native: test_dbt.py checks workday__job_overview: 5 of 11 columns (job_profile_id, job_profile_code, job_title, job_summary, job_description). Built with tools/port_verifier.py on next-v2-spider-workday002-1bfcf47b4d91 (x86_64 build) and our review's own assembly of this change set (env-be8c4a5f15a29608) with our review's tools/assemble.py, because our review's index does not have it yet; the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 19/19 as expected: extra-column, lists-as-empty-arrays, lists-as-empty-text, lists-as-json-text, model-as-view, private-title-as-text, rows-reordered, oracle score 1; duplicate-row, family-code-invented, family-group-code-invented, family-list-not-text, job-code-changed, job-title-renamed, job-titles-rotated, private-title-invented, profile-invented, source-relation-filled, tables-without-models score 0, and native alone accepts 8 of those (family-code-invented, family-group-code-invented, family-list-not-text, job-title-renamed, job-titles-rotated, private-title-invented, source-relation-filled, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 44.47 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Ported from the phase-3 audit workday2_phase3_audit_v1.py: derive.py runs its derive() unchanged (vendored with the asana-workday002-v1 workday_audit_v1.py and common_io_v1.py, and phase3_support_v1.py, in verifier/audit/, MANIFEST.json) and writes the four family lists as JSON arrays; checks.py ports the phase-3 inspect() and members(), unchanged in logic: each list is read as its sorted members (NULL, '', JSON array text and VARCHAR[] alike), the key is source_relation and job_profile_id, and private_title may be of any type while NULL. Run on this host with the real audit_tables, the audit's derive() gives the port's expected rows exactly (evidence/verifier/derived-vs-audit.json: 5 rows). The 11 negatives break each of the 10 requirements of the phase-3 contract (case.json names the requirement), each on the rule it targets (evidence/verifier/case-targets.json). R-deleted-profiles is not observable on the start data, which has no deleted profile (the contract: 'not detection on the original dataset'), so profile-invented tries its rule, output keys exactly the nondeleted raw profiles, with a cloned profile id. The equivalents are representations the audit accepts: the lists as VARCHAR[] arrays, as '' and as JSON text where the reference has NULL, private_title as a NULL VARCHAR, the rows reordered, an extra column and a view. The audit's 23 old validation cases (our review research/validation/spider2/workday002/cases) ran as they are, group by group, with their negatives' names in verifier/case-expectations.json, and are named, uncounted evidence (our review, 2026-11-25; evidence/verifier/old-cases.json, with each run's summary.json under evidence/verifier/old-cases/): the 21 engine cases stop before building, because their first check needs the raw inputs to hash to the value recorded in the original validation runs, which this image cannot give (its duckdb 1.2.2 encodes them differently; past that, 20 would need dbt deps from dbt Hub, and the 14 fixtures rewrite raw tables, which the inputs component rejects); build-from-inputs scores 1, as expected; key-title-permutation scores 1, which is moot: it edits the built table after dbt run, and next-v2 rebuilds from the project, so such edits are discarded (PORTING rule 2). The port's own job-titles-rotated and private-title-invented make those errors in the project, where next-v2 grades them, and score 0. The slowest case took 140 s in the verifier.

## C3 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The old bullet "Run `dbt deps` first if there's a `packages.yml` file (to install dependencies)" becomes our review's sentence of 2026-11-25, in the same form as the other sets of the index: "The dbt packages this project uses are already installed, and there is no network access." Our review's ruling of 2026-12-02 (through our review) applied it to our review's 14 audit sets, which still carried the old bullet. `dbt deps` works offline with the store, so there is no "do not run" line. It has no packages.yml; dbt_packages/ already holds dbt_utils and fivetran_utils.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-4b3eda39726abe19`; archive `spider2__workday002--next-v2-4b3eda39726abe19.tar.gz` (sha256 5e04122153e9). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-workday002-4d890b0f554b"`, the environment's id (was `next-v1-spider-workday002-b0c6cdf0168f.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-workday002-4d890b0f554b` (family `spider-workday002`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 22ac4edc89d4, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 df03a3cf3faf), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-eecb8bcccc1a9fbb`; archive `spider2__workday002--next-v2-eecb8bcccc1a9fbb.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: a list holding only NULL counts as empty.

A job family group list holding only NULL now reads as an empty list, like NULL, '' and []; a member that is present must still be text.
