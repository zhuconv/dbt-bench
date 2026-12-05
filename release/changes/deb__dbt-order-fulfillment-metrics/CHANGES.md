# Changes in next-v2: deb__dbt-order-fulfillment-metrics

Base: original original-137a393d2caaf627 (tree 137a393d2caa). change.json sha256 8e578000fbcb. v2.1: task version `next-v2-8ebae9e3549342a8`, archive `deb__dbt-order-fulfillment-metrics--next-v2-8ebae9e3549342a8.tar.gz`; the last section, v2.1, lists what changed since v2.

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

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-72618aa3e851e2c8`; archive `deb__dbt-order-fulfillment-metrics--next-v2-72618aa3e851e2c8.tar.gz` (sha256 a966d64c7b4a). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 25bac6cf549e, verifier `next-v2-verifier-a32771c7829d`): 21 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 0d45cf1abd88), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-8ebae9e3549342a8`; archive `deb__dbt-order-fulfillment-metrics--next-v2-8ebae9e3549342a8.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/fct_fulfillment_by_order_type.subtotal.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: ephemeral intermediate models are accepted; their row counts come from their compiled SQL.

Lines 63-84 name the three intermediate models and what each holds; only the final model's materialization is stated (line 105, a table). Ephemeral intermediate models, compiled into the final model, are now accepted, and their grain is counted from their compiled SQL. An intermediate model that keeps cancelled orders still fails the grain check, ephemeral or not.

### v2.1-4 (V2)

`tests/next-v2/expected/fct_fulfillment_by_order_type.subtotal.jsonl` (new): fct_fulfillment_by_order_type with revenue read from SUBTOTAL instead of GRAND_TOTAL; total_revenue, avg_order_value and revenue_share_pct change, revenue_rank and the other columns are as in the reference.

L74 asks for total and average revenue by order type without naming the amount, and ORDERS.ORDERS holds several (SUBTOTAL, DISCOUNT_TOTAL, SHIPPING_TOTAL, TAX_TOTAL, GRAND_TOTAL). The reference sums GRAND_TOTAL; summing SUBTOTAL is a reasonable reading too. This file is the reference derivation with SUBTOTAL as revenue, so every column computed from revenue follows that one reading: total_revenue and avg_order_value (L74), revenue_rank (L82, the same order under both amounts) and revenue_share_pct (L84). A model built on SUBTOTAL now passes; one that mixes the two amounts across these columns, or uses NET_REVENUE, is still rejected.

### v2.1-5 (V2)

`tests/next-v2/task.json`: fct_fulfillment_by_order_type also accepts revenue read from SUBTOTAL; the GRAND_TOTAL reference passes as before, and mixed or NET_REVENUE revenue is still rejected.

fct_fulfillment_by_order_type now accepts revenue read from SUBTOTAL as well as from GRAND_TOTAL; the GRAND_TOTAL reference is tried first and passes as before. No project check depends on which amount is revenue (a SUBTOTAL model passes them all), and the tie on REPLACEMENT's avg_processing_days (2.22 or 2.23, with efficiency_score following) applies to both files. Every negative case of the task sums GRAND_TOTAL, so none can match the new file: those that fail this table still fail it.
