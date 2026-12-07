# Changes in next-v2: deb__dbt-customer-cohort-retention

Base: original original-d69938c07fe7a619 (tree d69938c07fe7). change.json sha256 540e94c3bc5e. v2.1: task version `next-v2-b132727575e9bd43`, archive `deb__dbt-customer-cohort-retention--next-v2-b132727575e9bd43.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T2, D1 | solution/ |
| C6 | T1 | instruction.md |
| C8 | T1, T2, D1 | instruction.md, solution/ |
| C7 | V2 | verifier |

## C1 (E1)

LAYOUT 3.2/4.3 generic change: the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). Instruction-only; the oracle is unaffected. Replaces "Run `dbt deps` before `dbt run`."

## C2 (T1)

Valid orders: every status except CANCELLED/RETURNED counts, PROCESSING and CONFIRMED included (47 orders, 30 customers that "successfully completed" could exclude); customers missing from main.customers still count (6 of 224). Gold readings.

## C3 (T1)

cohort_retention / cohort_revenue are sparse: one row per cohort and month offset with at least one valid order (gold 158 rows; dense to 2024-12 would be 300).

## C4 (T1)

Rounding order: monthly totals rounded first, cumulative = running sum of rounded months, per-customer values and avg_revenue_per_customer divide the rounded amounts (full precision differs in 80 cells; gold readings). Ties per our review's rule (g): either neighbour at an exact halfway value; gold's 4 cells that differ from exact half-up are all exactly halfway (e.g. 77.555).

## C5 (T2, D1)

Verdict T2: new reference written blind from the instruction and inputs, with gold's rounding order (C4) and the declared types (INTEGER counts, DECIMAL(5,2) rates, DECIMAL(38,2) for the bare DECIMAL columns, where gold has BIGINT / DOUBLE: 14 columns, values unchanged). Settled by our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"): gold's DOUBLE breaks the declared DECIMAL family in 8 of them (4 DECIMAL(5,2) rates, 4 bare DECIMAL columns), so the blind reference replaces the old one (T2, the oracle rule). Gold's BIGINT passes for the 6 INTEGER counts (any integer type); the reference's INTEGER is kept, not reverted. Each column with its instruction line: evidence/type-ruling.json. echo $DB_TYPE is the first command; no dbt deps (packages are preinstalled local entries).

### Replaced reference (C5, T2, D1): the original solution

- **What:** `solution/solve.sh` (3f9078cfa04f); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-customer-cohort-retention/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:cohort_retention, deliverables:cohort_revenue, deliverables:cohort_summary).
  - `main.cohort_retention`: 0 of 158 gold rows differ (0 cells; the original has 158 rows); SQL types the port rejects: `cumulative_retention_rate` DOUBLE (the port allows @decimal:2), `retention_rate` DOUBLE (the port allows @decimal:2).
  - `main.cohort_revenue`: 0 of 158 gold rows differ (0 cells; the original has 158 rows); SQL types the port rejects: `cumulative_revenue_per_customer` DOUBLE (the port allows @decimal), `revenue_per_customer` DOUBLE (the port allows @decimal).
  - `main.cohort_summary`: 13 of 24 gold rows differ (16 cells; the original has 24 rows); SQL types the port rejects: `avg_orders_per_customer` DOUBLE (the port allows @decimal), `avg_revenue_per_customer` DOUBLE (the port allows @decimal), `retention_month_12` DOUBLE (the port allows @decimal:2), `retention_month_6` DOUBLE (the port allows @decimal:2).
    - cohort_month = "2023-04": `retention_month_6` is NULL in the original, "0" in gold.
    - cohort_month = "2023-06": `retention_month_12` is NULL in the original, "0" in gold.
- **Problem:** `original/solution/solve.sh` L85-534: the models leave their computed columns untyped: the DECIMAL(5,2) rates and the bare DECIMAL money columns come out DOUBLE (8 columns the type ruling fails) and the INTEGER counts BIGINT (which it allows); the values equal gold's
- **Problem:** `original/solution/solve.sh` L11-12: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake environment block (L4-8); the instruction asks for `echo $DB_TYPE` before any code is written
- **Problem:** `original/solution/solve.sh` L70: runs `dbt deps` (the packages are preinstalled local entries and there is no network)
- **Why not used:** contradicts instruction.md L7: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`."; contradicts instruction.md L75: "| `retention_rate` | DECIMAL(5,2) | Percentage of cohort retained this month (0-100 scale) |"; contradicts instruction.md L77: "| `cumulative_retention_rate` | DECIMAL(5,2) | Cumulative retention as a percentage (0-100 scale): `cumulative_retained / cohort_size * 100` |"; contradicts instruction.md L91: "| `revenue_per_customer` | DECIMAL | Average revenue per cohort member this month |"; contradicts instruction.md L93: "| `cumulative_revenue_per_customer` | DECIMAL | Cumulative revenue averaged across cohort |"; contradicts instruction.md L104: "| `avg_revenue_per_customer` | DECIMAL | Lifetime revenue per customer |"; contradicts instruction.md L105: "| `avg_orders_per_customer` | DECIMAL | Average orders per customer |"; evidence beyond the text: Our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"): a declared DECIMAL(p,2) needs a DECIMAL of scale 2 and a declared integer an integer type, so DOUBLE and DECIMAL(38,2) counts fail; the values are unchanged (gold's types change, not its values; evidence/type-ruling.json)..

## C6 (T1)

L113's last sentence extended (our review, 2026-11-25; following gold, the same line, so cites hold): "In `cohort_summary`, total_lifetime_revenue rounds the cohort's exact total, not the sum of the rounded monthly totals, and avg_revenue_per_customer divides the rounded total_lifetime_revenue by cohort_size". C4 makes cumulative_revenue the running sum of the rounded months, so a reader could take the lifetime total as the last cumulative_revenue. That sum is never a lawful lifetime value in 5 cohorts (2023-01 88966.07 vs 88966.06; 2023-02, 2023-03, 2023-05, 2024-05) and is one only for some tie choices in 3 more (2023-06, 2023-09, 2023-12). Gold, the audit and the reference all round the exact total (gold equals the reference in every total_lifetime_revenue cell). No value changes.

## C8 (T1, T2, D1)

Q1, our decision of 2026-12-01 (option A; decisions.md (f)): retention_month_6 / retention_month_12 (L107-108) are 0.00 when the month 6 / 12 months after the cohort month is inside the data (up to December 2024) and no customer of the cohort ordered in it, and NULL only when that month is after December 2024. The sentence is added on both lines ("NULL if insufficient data: the month ... is after December 2024; 0.00 when that month is in the data and no customer of the cohort ordered in it"), and solution/solve.sh's cohort_summary takes variant-m6's case expressions (L270-279; only those lines differ). Gold change (D1) under our decision log L13 (1): 16 cells (retention_month_6 11, retention_month_12 5) go from NULL to 0.00. They are months the data covers in which nobody of the cohort ordered, so the old gold's NULL read as missing data where the data shows 0% retained; the other 18 NULLs (months after the data) stay. The new cells equal the port's derivation from the instruction (derive.py) and the reference's output; native passes; the old gold's reading is the port's negative q1-null-inside-data.

### Replaced reference (C8, T1, T2, D1): the original solution

- **What:** `solution/solve.sh` (3f9078cfa04f); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-customer-cohort-retention/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:cohort_retention, deliverables:cohort_revenue, deliverables:cohort_summary).
  - `main.cohort_retention`: 0 of 158 gold rows differ (0 cells; the original has 158 rows); SQL types the port rejects: `cumulative_retention_rate` DOUBLE (the port allows @decimal:2), `retention_rate` DOUBLE (the port allows @decimal:2).
  - `main.cohort_revenue`: 0 of 158 gold rows differ (0 cells; the original has 158 rows); SQL types the port rejects: `cumulative_revenue_per_customer` DOUBLE (the port allows @decimal), `revenue_per_customer` DOUBLE (the port allows @decimal).
  - `main.cohort_summary`: 13 of 24 gold rows differ (16 cells; the original has 24 rows); SQL types the port rejects: `avg_orders_per_customer` DOUBLE (the port allows @decimal), `avg_revenue_per_customer` DOUBLE (the port allows @decimal), `retention_month_12` DOUBLE (the port allows @decimal:2), `retention_month_6` DOUBLE (the port allows @decimal:2).
    - cohort_month = "2023-04": `retention_month_6` is NULL in the original, "0" in gold.
    - cohort_month = "2023-06": `retention_month_12` is NULL in the original, "0" in gold.
- **Problem:** `original/solution/solve.sh` L494-510: retention_month_6 / retention_month_12 take retention_rate from the cohort_retention row at month 6 / 12, which exists only when somebody of the cohort ordered in that month
- **Problem:** `original/solution/solve.sh` L522-529: the summary left-joins those rows, so a month inside the data in which nobody ordered gives NULL, the same as a month after the data ends (16 cells: 11 + 5)
- **Why not used:** contradicts instruction.md L107: "| `retention_month_6` | DECIMAL(5,2) | Retention rate at 6 months (NULL if insufficient data: the month 6 months after the cohort month is after December 2024; 0.00 when that month is in the data and no customer of the cohort ordered in it) |"; contradicts instruction.md L108: "| `retention_month_12` | DECIMAL(5,2) | Retention rate at 12 months (NULL if insufficient data: the month 12 months after the cohort month is after December 2024; 0.00 when that month is in the data and no customer of the cohort ordered in it) |"; evidence beyond the text: The 16 cells are months the data covers (up to December 2024) in which nobody of the cohort ordered: the data shows 0% retained, so the old gold's NULL ("insufficient data") reads as missing data where the data is complete. The new cells equal derive.py's rows from the instruction and the reference's output, the other 18 NULLs (months after the data) stay, and nothing else changes (evidence/gold-change-q1.json); our decision log L13 (1).; the instruction leaves this open; gold follows the validated audit's reading (our decision of 2026-12-01, Q1 option A): 0.00 when the month is inside the data and nobody of the cohort ordered, NULL only after December 2024; C8 writes it into L107-108.

## C7 (V2)

Verifier port (PORTING.md) from the phase-2 audit validation/deb/dbt-customer-cohort-retention/audit_phase2_v1 (audit_v1.py with run_audit_v2.py, expected_v1.py over collect_v1.py's captured main.orders, workflow_v2.py, source_inspection_v1.py, policy-v1.json), each file's sha256 checked against contract.yaml code_refs (port.json ported_from). Expected rows: derive.py runs the audit's own derivation (expected_v1.py, copied unchanged) over the start database and checks that it reproduces the audit's recorded run (verifier/audited_expected.json: the captured input's digest, 2037 orders; 158, 158 and 24 rows; the 108 rounding alternatives). It then computes the rows from the change set's instruction with exact arithmetic and compares them with the audit's, cell by cell; they differ only where the change set settled what the audit left open: the monthly totals are rounded first (C4, L113), so cumulative_revenue and the per-customer values come from the rounded months (94 cohort_revenue cells, 17 of them fed by ties), and avg_revenue_per_customer divides the rounded lifetime total (4 cells). Readings: valid orders are 2023-01-01 to 2024-12-31 with status not CANCELLED or RETURNED, PROCESSING and CONFIRMED included (C2, L50-51); every customer of a valid order counts, also the 6 missing from main.customers (C2, L55-57); the rows are sparse, one per cohort and month offset with a valid order (C3, L67, L83); total_lifetime_revenue rounds the cohort's exact total, not the sum of its rounded months (C6, L113, our review's ruling; evidence/lifetime-reading.json). The rounded columns use the tie rule (round_places 2, L114): 5 totals are exactly halfway, and the cells they feed are judged as sums under one choice per tie (31 sums). retention_month_6 / retention_month_12 (L107-108) follow our decision of 2026-12-01 on Q1, option A (C8): 0.00 when the month lies inside the data (through December 2024) and nobody of the cohort ordered in it, NULL only after the data ends; this is the audit's reading, and the only expected cohort_summary. C8 records the 16 cells that change from the old gold (NULL -> 0.00) as a gold change under decisions.md L13 (1), with its original_reference; the old gold's NULL reading is the negative q1-null-inside-data. Types follow our review's type ruling (decisions.md "Declared types"): the counts any integer type, the DECIMAL(5,2) rates a DECIMAL of scale 2, the bare DECIMAL money columns any DECIMAL, cohort_month any string; DOUBLE fails. checks.py holds the profile through the package's profile rule: the name retail_dw_master (L31), the schema main (L61) and the path $DUCKDB_PATH (L35, "path", since 2026-12-01 in place of checks.py's own path check). Dropped: echo $DB_TYPE first (DB_TYPE is pinned), DBT_PROFILES_DIR in the agent's shell (the rebuild uses its own profile), the strftime / TO_CHAR formatting advice for the other backend (L117-119, L123; the YYYY-MM values decide), raw_lineage (the instruction does not limit what the models read), and the audit's pending idempotency and dependency items (not stated). 38 cases plus the oracle, all as expected: the witness, 9 equivalents and 28 negatives (among them q1-null-inside-data), 8 of them from the audit's case proofs; every negative names its expected failure (case.json expect_failed). The negative avg-revenue-from-raw is dropped: on the start data its reading differs only in cohort 2024-04, where 3750.42 / 4 = 937.605 is exactly halfway, so the tie rule accepts both neighbours. The equivalent summary-incremental sets unique_key cohort_month: native's tests rerun the models, and the keyless version appended the 24 rows on every run (cases-1 on build-2, not recorded: out/verifier-pilot/deb__dbt-customer-cohort-retention/cases-1.NOT-RECORDED.txt). The recorded run, cases-3 on build-4 with 3 jobs, was at normal load (run_cases.py rules; max 1-minute load 35.2 on 64 cores). The previous record, cases-2 on build-3, accepted both Q1 readings until the ruling. 2026-12-02 (the deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7): 4 new negatives, cohort-month-date, per-customer-1-place, retention-month-after-data-zero, revenue-per-customer-null, for C flags (forms native and the port both reject that no case exercised); the port itself is unchanged. They run as extra groups in the re-check on its current pilot, and that run is their record (our decision log, 2026-12-02 fifth batch). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-customer-cohort-retention/pilot (port-record.json d4e6954cfbc6), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, from the lanes that ran them (the oracle in g1; the shared nop group left out): 43 cases, every one as expected at normal load (highest 1-minute load 58.76 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-customer-cohort-retention/build-4 and out/verifier-pilot/deb__dbt-customer-cohort-retention/cases-3/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-f1967106b3e1afed`; archive `deb__dbt-customer-cohort-retention--next-v2-f1967106b3e1afed.tar.gz` (sha256 b7e9f6ad08b2). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 d4e6954cfbc6, verifier `next-v2-verifier-a32771c7829d`): 20 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 2038946748da), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-b132727575e9bd43`; archive `deb__dbt-customer-cohort-retention--next-v2-b132727575e9bd43.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L45: one sentence names revenue as the orders' `grand_total` as stored, summed with no currency conversion, as the reference and its expected rows already do; answers summing `net_revenue`, `subtotal` or converted amounts are still rejected, now on a stated rule.

L45 gains one sentence: "Revenue is the orders' `grand_total` as stored, summed with no currency conversion." No line said which amount is revenue, and `main.orders` holds `grand_total`, `net_revenue` and `subtotal`; 360 of the 670 valid orders are in one of six currencies other than USD. The reference and its expected rows already sum `grand_total` as stored: rebuilt from the start data, the reference matches all three expected files, while summing `net_revenue` or `subtotal` changes all 632 money cells of cohort_revenue and all 48 of cohort_summary, and converting with `exchange_rate` changes 564 and 48. Such answers are still rejected, now on a stated rule. No expected file, check or tolerance changes.
