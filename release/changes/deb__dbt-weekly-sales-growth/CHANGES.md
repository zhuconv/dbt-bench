# Changes in next-v2: deb__dbt-weekly-sales-growth

Base: original original-f63f4148effb7896 (tree f63f4148effb). change.json sha256 ea9797043e37. v2.1: task version `next-v2-a19e64dcd21bbaae`, archive `deb__dbt-weekly-sales-growth--next-v2-a19e64dcd21bbaae.tar.gz`; the last section, v2.1, lists what changed since v2. v2.2: task version `next-v2-92481a4c480d3800`, archive `deb__dbt-weekly-sales-growth--next-v2-92481a4c480d3800.tar.gz`; the last section, v2.2, lists what changed since v2.1.

| change | categories | paths |
|---|---|---|
| C1 | T2 | solution |
| C2 | V2 | verifier |
| C3 | V2 | verifier/cases/week-start-timestamp, verifier/cases/best-week-boolean |
| C4 | T1 | instruction.md |

## C1 (T2)

The shipped oracle fails the instruction's declared types. avg_order_value is DECIMAL(12,2) (instruction lines 75 and 89), but solve.sh divides numeric(18,2) values and writes a DOUBLE. Under our review's DEB type rule (2026-11-25: the declared family and scale, not the width), DOUBLE fails and its numeric(18,2) money passes. Native does not check types and scores it 1, and the ported audit scores it 0 on SQL types alone (oracle-before-summary.json). The instruction does not support a DOUBLE, so the oracle is wrong. Under our review's oracle rule for validated tasks, solution/ becomes the validated reference: the audit's own reference witness, since the task's validation is an independent recompute (overlay-v1.json reference_kind) with no trial. Our review confirmed this for weekly on 2026-11-25.

### Replaced reference (C1, T2): the original solution

- **What:** `solution/solve.sh` (63682ea79459); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:int_weekly_sales, deliverables:weekly_sales_growth).
  - `sales_analytics.int_weekly_sales`: 0 of 26 gold rows differ (0 cells; the original has 26 rows); SQL types the port rejects: `avg_order_value` DOUBLE (the port allows @decimal:2).
  - `sales_analytics.weekly_sales_growth`: 0 of 26 gold rows differ (0 cells; the original has 26 rows); SQL types the port rejects: `avg_order_value` DOUBLE (the port allows @decimal:2).
- **Problem:** `original/solution/solve.sh` L212: avg_order_value divides two numeric(18,2) casts; DuckDB's decimal division returns DOUBLE and round(..., 2) keeps it DOUBLE, so the column is DOUBLE where the instruction declares DECIMAL(12,2)
- **Why not used:** contradicts instruction.md L75: "| avg_order_value | DECIMAL(12,2) | total_revenue / order_count, rounded to 2 decimal places |"; contradicts instruction.md L89: "| avg_order_value | DECIMAL(12,2) | Average order value |".

## C2 (V2)

Port of the phase3-review-v1/deb weekly audit to the next-v2 added layer, with the T2 reference solution (C1). Expected values come from derive.py over the pinned start DB (main.orders), with the audited arithmetic, instead of the audit's captured inputs. db_type_first is dropped: DB_TYPE is pinned to duckdb at assembly (our review's DEB rule). Rounding: our review's rule (2026-11-25) replaces nearest_expected's proof. total_revenue, avg_order_value, revenue_growth_pct and rolling_4wk_avg_revenue hold exact values with round_places 2, so either neighbour passes at an exact half cent. A tied total_revenue is a tie in ties.json, whose follow cells (found by deriving both ways) take the submission's own choice, as nearest_expected.conditioned did. The data has 1 such tie, plus 4 avg and 4 rolling half cents that nothing else uses. Instruction lines enforced: 28 and 43 (profile dbt_project, schema sales_analytics, type duckdb: the profile rule), 45 ('Set the schema only in profiles.yml. Do not add +schema': no_custom_schema), 60/65/79 (model files), 80 and 115 (the mart a table), 116 (column order), 117-122 (types), 127 (ordering), 128 (idempotency), 106-110 and 132 (window functions with explicit ORDER BY: checks.py). Not enforced: line 29, DBT_PROFILES_DIR, an agent-shell setting that the verifier's project profile mode makes moot; line 6, echo $DB_TYPE (db_type_first); line 131, CAST() instead of ::, which is style advice with no effect on the result on a pinned DuckDB backend. Window lineage: the audit's limited resolver (window_lineage_v1.output_windows) gave 'unknown' for SQL it could not follow. Here, a recognised lineage must take each column from its required window functions. Otherwise the final model must contain window calls of each needed kind, so legal SQL outside the resolver is not rejected. Types follow our review's DEB type rule (2026-11-25): the declared family and scale, not the width. DECIMAL(12,2) and DECIMAL(8,2) become any DECIMAL of scale 2, INTEGER any integer type, DATE, TIMESTAMP at any precision, and VARCHAR any string type. The audit required the exact declared types. Staged grand_total must be a DECIMAL at any precision and scale, where the audit allowed any type: line 55 declares the source column a bare DECIMAL, and line 63 includes it in staging unchanged. Under our review's addition to the type rule (2026-11-25), a bare DECIMAL is the DECIMAL family at any precision and scale, so DOUBLE fails. The source is DECIMAL(18,4), and a pass-through keeps it. The 2026-12-02 review-rules fixes are entry C3 (new cases).

## C3 (V2)

C2 of our review's review-rules pass (reports/2026-12-02-review-rules-deep.md 561182f34405, by the checklist research/recheck/review-rules-checklist.md 6eee60018955); our review's 2026-12-02 group-4 ruling (add the negatives, with named failures). Native rejects two forms the port also rejects, and no case showed either: week_start as TIMESTAMP (instruction.md L118 types it DATE; native test_week_start_is_date, tests/test_outputs.py L329-338; the port's @date) and is_best_week as BOOLEAN (L122 gives 'Y' or 'N'; native L491-495; the port's @text and expected 'Y'/'N'). The new negatives week-start-timestamp (CAST(week_start AS TIMESTAMP) in the final select) and best-week-boolean ((is_best_week = 'Y') AS is_best_week) start from the reference solution; each names native and deliverables:weekly_sales_growth. weekly's other cases stay in research/validation; these two are the set's first verifier/cases. Cases only: no tree, port or package change, so they run in the final re-check on the current pilot as extra groups (our review).

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'There is no network access.' The project uses no dbt packages, so it gets the variant LAYOUT 4.3 now names for that case; the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 856339fc3f22 to 7272d09d4818; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-346ae5450f0a95ee`; archive `deb__dbt-weekly-sales-growth--next-v2-346ae5450f0a95ee.tar.gz` (sha256 7b2bd2301470). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 56c579e2e27c, verifier `next-v2-verifier-a32771c7829d`): 20 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 8f6b9b3caba2), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a19e64dcd21bbaae`; archive `deb__dbt-weekly-sales-growth--next-v2-a19e64dcd21bbaae.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

## v2.2

Task version `next-v2-92481a4c480d3800`; archive `deb__dbt-weekly-sales-growth--next-v2-92481a4c480d3800.tar.gz`. This tree is v2.1's with the changes below: `task.toml`, `environment/` and every path they do not name are v2.1's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.2-1 | T1 | `instruction.md` |

### v2.2-1 (T1)

instruction.md L63: `grand_total` keeps the source value, not rounded.

The instruction says at shipped L119, under `## Output Requirements`, that monetary values are rounded to 2 decimal places, and `stg_orders__weekly.grand_total` is compared exactly against expected rows that carry four decimal places, so an answer that applies the stated rule to that column fails that deliverable and, the verifier being conjunctive, the whole task. The sentence is added where the column is defined. It changes no expected value: every file under tests/next-v2/expected/ is byte-identical to v2.1's. This is the fix queued in docs/EXPECTED-ANSWERS.md section 7.2.
