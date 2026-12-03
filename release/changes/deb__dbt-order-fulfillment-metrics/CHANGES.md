# Changes in next-v2: deb__dbt-order-fulfillment-metrics

Base: original original-137a393d2caaf627 (tree 137a393d2caa). change.json sha256 8e578000fbcb.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T2 | solution/ |
| C4 | E1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | V2 | verifier |

## C1 (T1)

efficiency_score round-first vs unrounded readings differ on 2 of 4 order types (STANDARD 0.7619/0.7620, REPLACEMENT 0.7875/0.7876). Reference and native test formula both use round-first; that rule is written into the instruction.

## C2 (T1)

Instruction names /app/dbt_transforms as the read-only reference transforms; it does not exist in the image (also found by our review instruction scan). Replaced by /app/dbt_models_duckdb and /app/dbt_models_snowflake, which exist and are named elsewhere in the same instruction.

## C3 (T2)

The instruction requires running `echo $DB_TYPE` before writing any code; the reference echoed only after its Snowflake env block and after defaulting DB_TYPE. `echo $DB_TYPE` is now its first command (as in payment-fraud, where the verdict named this). Outputs unchanged.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/solve.sh` (f7ba47ae2240); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-order-fulfillment-metrics/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict pass.
  - Its rows equal gold. It is replaced for a rule the instruction states (quoted below), which the port fails it on.
- **Problem:** `original/solution/solve.sh` L11-12: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake environment block (L4-8); the instruction asks for `echo $DB_TYPE` before any code is written. Nothing scores this order: native does not check it, and the port cannot (DB_TYPE is pinned to duckdb)
- **Why not used:** contradicts instruction.md L16: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Reference dbt projects exist at `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` for inspection only. Write your dbt project at `/app/dbt_project` — outputs in the reference directories are not graded.".

## C4 (E1)

LAYOUT v1.1 3.2 step 4 / 4.3 generic change: every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). This instruction never mentioned dbt deps, so the sentence is added after the profile setup lines. Instruction-only; the oracle is unaffected.

## C5 (T1)

Tie rule (our review's answer (g), 2026-11-25). REPLACEMENT's avg_processing_days is exactly 89/40 = 2.225, halfway between 2.22 and 2.23, and efficiency_score is computed from the reported (rounded) value (L91, C1): 0.7877 at 2.22, 0.7875 at 2.23. The verifier accepts either neighbour (port.json round_places), and efficiency_score follows the choice (ties.json). One sentence added under the rounding rules: "When the exact value is exactly halfway, either neighbour is accepted." The reference reports 2.23 and 0.7875, which still pass; no gold value changes.

## C6 (V2)

Verifier port (PORTING.md, template pendo001) from the phase-2 audit (revision_v2: policy.json, derive_expected.py, project_workflow.py, workflow.py; engine fulfillment_metrics_audit_v5.py). Expected rows come from the audit's own derivation over the start database, whose ORDERS.ORDERS equals the audited capture row for row (audited_raw.json). fct_fulfillment_by_order_type is compared on all 21 columns: counts and ranks exact in any numeric type, the rounded columns with the tie rule, and efficiency_score following the one tie (C5). The three intermediate models are not deliverables, since the instruction names none of their columns; checks.py checks that they are tables or views in fulfillment_analytics, and their row counts. checks.py holds the project and SQL-form rules the instruction states, each citing its line: folders, the staging layer and its normalization, the lineage through the intermediates, RANK() and PERCENT_RANK(), no NULLs, profile path. The verifier package's project rules check the profile name and the unchanged reference projects. The rebuild uses the project's own profile and runs twice (L144, PORTING rule 6). 29 cases plus the oracle, all as expected. Every negative names its expected failure (case.json expect_failed). The recorded run was at normal load (run_cases.py rules).

## Stage full (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-72618aa3e851e2c8`; archive `deb__dbt-order-fulfillment-metrics--next-v2-72618aa3e851e2c8.tar.gz` (sha256 a966d64c7b4a). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 25bac6cf549e, verifier `next-v2-verifier-a32771c7829d`): 21 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 0d45cf1abd88), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.
