# Changes in next-v2: deb__dbt-inventory-analysis

Base: variant phase4-instruction-9372499d14911074 (tree 7637b997f2c1). change.json sha256 e7f018668963. v2.1: task version `next-v2-d791a60f332e91d0`, archive `deb__dbt-inventory-analysis--next-v2-d791a60f332e91d0.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/stockless-warehouse-kept |

## C1 (V2)

Port of the validated audit (phase4_v1, audit-overlay-v1.json 13be4681c470..., checker phase4-dbt-inventory-analysis-explicit-names-v3, category patched_pass; contract 3c6534e73877...; code validation/deb/dbt-inventory-analysis/phase4_v1/check_v3.py f2031ed25894... over check_v1.py and audit_phase2_v1/check_v2.py b18afa22a35a..., with audit_phase2_v1/derive_expected.py 2d7df5baf547..., workflow.py's workflow_check() and phase4_v1/project_workflow_v2.py c69f19ef16d6...) to the next-v2 added layer, so the reward is native AND audit. Audited instruction 9372499d1491..., the tree's. Expected rows come from the audited derive(), copied unchanged, over the capture's columns of INVENTORY.INVENTORY_LEVELS and INVENTORY.WAREHOUSES (each projection equal to the audited capture byte for byte): the lines with on-hand quantity above 0 (line 44; 241 of the 2562 lines are not), strings trimmed and numerics coalesced (line 60), one row per warehouse that holds stock (5 of 6), the total quantity, the value as the sum of quantity x unit cost, the distinct variants, the weighted average cost (value / quantity, line 71), the largest line value and its share of the value (lines 65-73). The port compares inventory_analytics.fct_warehouse_inventory by warehouse_id (NOT NULL; the 11 listed columns by name, line 88, matched case-insensitively; extra columns allowed; a BASE TABLE built as a table or incremental model, line 75). Money at round_places 2 and the concentration at round_places 4, from their exact values (PORTING rule 3: derive() rounds half up; at an exact tie either neighbour passes; there is none here). Types: the instruction declares none, so values only (the type rule, our review, 2026-11-25): distinct_product_count integral in any numeric type. checks.py: the model under models/marts/ at any depth (line 63 names the folder, our review's folder reading; the audit required models/marts/fct_warehouse_inventory.sql exactly), built; the two staging roles found by their declared sources, defined in sources.yml, names free, under models/staging/, upstream of the fact table, in inventory_analytics under their own names (lines 48, 57-61); their staged values the cleaned source values (line 60; no string has edge whitespace and no numeric is NULL on this data, so the trim and COALESCE cannot show, and the staged-values negative maps a staged value to the wrong source column instead); no NULL in any column of the fact table (line 79). Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile dbt_project, type duckdb, schema inventory_analytics (lines 29, 34, 55); no schema in dbt_project.yml (line 86). Not enforced: line 42 (explore the tables): a working tip. Dropped as moot in next-v2: the backend-echo check (line 7: DB_TYPE is pinned to duckdb); capture hashes and the process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the project itself, threads 1); the profile path and DBT_PROFILES_DIR literals (line 30: the rebuild runs the agent's own profiles.yml from the project directory, project mode). Column labels case-insensitive (3c). No wall-clock columns. Cases: 17/17 as expected at --cpus 1 and normal load (highest 1-minute load 55.89 on 64 cores), Harbor's oracle included; each of the 12 negatives failed where its expect_failed names. Native alone scored 1 on 8 of them (fct-as-view, fct-extra-column-null, fct-off-folder, levels-available-mismapped, levels-hard-coded, profile-name-wrong, schema-in-dbt-project, sources-in-other-file); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. One case was corrected after the first run and the port re-run: the incremental equivalent is now keyed by warehouse_id, because without a key native's second dbt run (its idempotency test) appended the rows again. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as extra:staging:<role> or project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 30 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-inventory-analysis.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: stockless-warehouse-kept (the fact built from the staged warehouses LEFT JOIN the aggregated on-hand lines (line 65, 'for each warehouse', read as every warehouse); expect_failed native, deliverables:fct_warehouse_inventory: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-d4751db03fae78db`; archive `deb__dbt-inventory-analysis--next-v2-d4751db03fae78db.tar.gz` (sha256 bea86005ed84). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 b6bfa9242842, verifier `next-v2-verifier-a32771c7829d`): 19 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 c6e3b4eda15f), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-d791a60f332e91d0`; archive `deb__dbt-inventory-analysis--next-v2-d791a60f332e91d0.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: ephemeral staging models are accepted (rows from their compiled SQL) and a levels staging model without inventory_id is compared without the key; citations now point at the lines they quote.

Lines 57-61 ask for staging models that clean and standardize the source data, with the sources defined in sources.yml. No line asks for the staging models to be tables or views, or for the levels model to keep inventory_id. Ephemeral staging models are now accepted, with their rows read from their compiled SQL, and a levels staging model without inventory_id is compared without the key: each of its rows must match a distinct cleaned source row. A staging model that reads its table by name, sources declared outside sources.yml and a column that holds another column's values still fail. Seven citations now point at the lines they quote.

### v2.1-4 (record)

CHANGES.md line 13 (the text of C1) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from b4d41a8a9098 to e7f018668963.

Entry C1's text cited instruction lines by the numbers they had before line 31 (the sentence that the dbt packages are installed and there is no network access) was added, so 13 of its 15 citations pointed one line above the lines they describe, for example line 85 for 'Do NOT set schema in dbt_project.yml', now line 86. They now name the shipped instruction's lines; lines 7, 29 and 30 are above the added line and stay. Only these line numbers change in the text, and nothing else in the change record changes.
