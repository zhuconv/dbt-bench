# Changes in next-v2: spider2__workday001

Base: next-v1-archive next-v1-e56c932437865c5b (tree 17e79c1b2b57). change.json sha256 9b19103bb974. v2.1: task version `next-v2-f3427b530e5a9bf5`, archive `spider2__workday001--next-v2-f3427b530e5a9bf5.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T2 | solution |
| C2 | V2 | verifier |
| C3 | E1 | instruction.md |

## C1 (T2)

The shipped oracle (solution/solve.sh d836f544c370, the Spider gold copy) copies the gold tables into the task database and leaves the dbt project as it starts. Under the ported verifier it scores 0: native 1, and the added layer fails checks, deliverables, workflow (evidence/shipped-oracle.json, on our review's official tree, index-env.json 863082586766). The trusted rebuild runs the agent's project, and the start project's dbt run exits 0 (Found 49 models, 64 data tests, 21 sources, 714 macros Done. PASS=49 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=49) but does not make the deliverables, so they are missing after the rebuild (workday__organization_overview: no source file for the model under the model paths). The instruction asks for the models to be completed and run with dbt, so the oracle is what is wrong, not the audit's reading (our review's rule, 2026-11-25). solution/ is now the validated reference submission: request 38a40971807453c3055fe202a3547211f7ea512fd669165a1a79155a48a38b8a (our review's copy of the request the validated run's audit rebuilt), trial spider2__workday001--phase3-blin__cnPC5Vj (id 07a57132-6902-4bfd-a71e-eb7f097ce1b5, result.json 7551f3ffa295af0f11b627ade935d5aedf1da7356cdff6dda057267a8a0cb3ac, native reward 1), the phase-3 audit record (484abe9ada0f89be5ab28ae5d8fe824fd68791f4e979c5e131fa80c110f79fa7). solve.sh installs its 87 files byte for byte and runs its recorded commands (dbt deps, then dbt run). our review replayed this request on the next-v2 image next-v2-spider-workday001-9626543d8221 (x86_64 build): reward 1, outputs equal to the ARM run (evidence/solution/replay.json).

### Replaced reference (C1, T2): the original solution

- **What:** `solution/config.json` (d60e10b19cf5), `solution/gold.duckdb` (8162772cedf8), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/workday001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks:workday__organization_overview, deliverables:workday__organization_overview, workflow:workday__organization_overview).
  - `main.workday__organization_overview`: 5 of 5 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "5 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): workday__organization_overview.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L18: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L24: "- Run `dbt run` to execute all models".

## C2 (V2)

next-v2 verifier port (our review verifier/PORTING.md e760e288edcb; validated audit port; f1011 pattern: interface and grain in port.json, the audited content check in verifier/checks.py). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: workday__organization_overview (organization_id, organization_role_id, position_id, worker_id, source_relation, organization_code, organization_name, organization_type, organization_sub_type, superior_organization_id, top_level_organization_id, manager_id, organization_role_code): interface and grain in port.json, then verifier/checks.py (the audited table check) against the rows derived from the start DB by verifier/derive.py. Native: test_dbt.py checks workday__organization_overview: 10 of 13 columns (organization_id, organization_role_id, organization_code, organization_name, organization_type, organization_sub_type, superior_organization_id, top_level_organization_id, manager_id, organization_role_code). Built with tools/port_verifier.py on next-v2-spider-workday001-9626543d8221 (x86_64 build) and our review's own assembly of this change set (env-23a240216724b6f1) with our review's tools/assemble.py, because our review's index does not have it yet; the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 14/14 as expected: extra-column, model-as-view, oracle score 1; duplicate-row, manager-invented, organization-name-renamed, organization-names-rotated, position-link-erased, role-code-changed, role-id-invented, source-relation-filled, superior-organization-changed, tables-without-models, worker-invented score 0, and native alone accepts 7 of those (organization-name-renamed, organization-names-rotated, position-link-erased, role-id-invented, source-relation-filled, tables-without-models, worker-invented); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 42.13 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Ported from the phase-3 audit workday1_phase3_audit_v1.py: derive.py runs its derive() unchanged (vendored with workday_audit_v1.py and common_io_v1.py in verifier/audit/, MANIFEST.json), and checks.py ports the workday_audit_v1 inspect() and policy() that the phase-3 audit uses unchanged, with its grain (source_relation, organization_id, organization_role_id, position_id, worker_id). Run on this host with the real audit_tables, the audit's derive() gives the port's expected rows exactly (evidence/verifier/derived-vs-audit.json: 5 rows). The clock: our review's scan found current_date and current_timestamp in int_workday__worker_details.sql and int_workday__worker_position_enriched.sql, and asked for a two-clock run in the port, since the compared organization_overview has no date or day-count column (research/clock-scan.md). The validated reference, built twice in the task image with every process's clock pinned to 2026-11-17T07:58:15Z and then to 2031-06-15T12:00:00Z (our review's pinclock shim, inputs/sha256/1c30f416...), gives the same workday__organization_overview rows (5, dump sha256 951e95f9e4b3...), and dbt's own log times (07:58:17 and 12:00:01) show the pin reached each dbt command (evidence/verifier/two-clock-run.json), so the port pins no clock. The negatives break the 11 requirements of the phase-3 contract one each (case.json names the requirement), each on the rule it targets (evidence/verifier/case-targets.json); the equivalents are an extra column and a view. The slowest case took 93 s in the verifier.

## C3 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The old bullet "Run `dbt deps` first if there's a `packages.yml` file (to install dependencies)" becomes our review's sentence of 2026-11-25, in the same form as the other sets of the index: "The dbt packages this project uses are already installed, and there is no network access." Our review's ruling of 2026-12-02 (through our review) applied it to our review's 14 audit sets, which still carried the old bullet. `dbt deps` works offline with the store, so there is no "do not run" line. It has no packages.yml; dbt_packages/ already holds dbt_utils and fivetran_utils.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-af2795eb7fbb235e`; archive `spider2__workday001--next-v2-af2795eb7fbb235e.tar.gz` (sha256 01591dd73ad3). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-workday001-2235b85931ed"`, the environment's id (was `next-v1-spider-workday001-e896785d5b70.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-workday001-2235b85931ed` (family `spider-workday001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 725c008d5c16, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 0d2fa01d9320), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-f3427b530e5a9bf5`; archive `spider2__workday001--next-v2-f3427b530e5a9bf5.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

`tests/next-v2/checks.py`: the organization overview also accepts position_id NULL in every row (the upstream model's reading).

The organization overview also passes with position_id NULL in every row, the reading the upstream workday model gives when the position's organization link is not a role assignment; every other column is compared as before.
