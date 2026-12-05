# Changes in next-v2: deb__dbt-order-interval-metrics

Base: variant phase4-instruction-df22fa905f772edf (tree 521e73b29d76). change.json sha256 5b8a6c4d5c4a. v2.1: task version `next-v2-bd833a60e6e177dc`, archive `deb__dbt-order-interval-metrics--next-v2-bd833a60e6e177dc.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | T1 | instruction.md |
| C7 | T1 | instruction.md |
| C8 | T1 | instruction.md |
| C9 | T2, D1 | solution/ |
| C10 | V2 | verifier |

## C1 (E1)

LAYOUT 3.2/4.3 generic change: the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). Instruction-only; the oracle is unaffected. Replaces "Run `dbt deps` before `dbt run` to install dependencies".

## C2 (T1)

DuckDB schema routing: target dev, profile schema main, models schema=order_analytics; the existing macros/utils/generate_schema_name.sql then builds main_order_analytics (a prod target gives order_analytics, ci gives CI_*). Gold uses dev/main.

## C3 (T1)

Snowflake routing told agents to create macros/generate_schema_name.sql, which duplicates the existing macro and makes dbt fail; now: overwrite macros/utils/generate_schema_name.sql. Snowflake only (DB_TYPE pinned to duckdb).

## C4 (T1)

Staging grand_total is the source value, not rounded (rounding per order changes 20 total_revenue values). Gold reading.

## C5 (T1)

total_revenue = rounded sum of unrounded grand_total; avg_order_value = unrounded sum / total_orders (the rounded-total basis changes 7 rows; gold readings). Ties per our review's rule (g): either neighbour at an exact halfway value (one order of 546.6750: gold 546.68 / 546.67, both pass).

## C6 (T1)

Fallbacks (phase-4 fallback_policy gap): engagement_momentum 'Stable' (12 rows), lifecycle_stage 'New' (4 rows; the blind chose 'Growing'). Gold readings.

## C7 (T1)

Revenue component = 40 x PERCENT_RANK() OVER (ORDER BY total_revenue), rounded ("percentile position"; CUME_DIST changes 20 scores). Gold reading.

## C8 (T1)

Half averages: days_since_prev_order averaged over each order_half, the gap between the halves counting in the second half (within-half gaps only changes 5 rows). Gold reading.

## C9 (T2, D1)

Verdict T2: new reference written blind from the instruction and inputs, with gold's lifecycle fallback and avg_order_value rounding and the declared types (DECIMAL(12,2) / DECIMAL(8,2) where gold has DECIMAL(38,2) / DOUBLE: 5 columns, values unchanged). Settled by our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"): gold's DOUBLE breaks the declared DECIMAL family in 4 (avg_order_value, avg_days_between_orders, std_dev_days, monthly_order_rate), so the blind reference replaces the old one (T2, the oracle rule). Gold's DECIMAL(38,2) total_revenue passes DECIMAL(12,2) (scale 2 at any precision); the reference's DECIMAL(12,2) is kept, not reverted. Each column with its instruction line: evidence/type-ruling.json. echo $DB_TYPE is the first command; no dbt deps (packages are preinstalled local entries).

### Replaced reference (C9, T2, D1): the original solution

- **What:** `solution/solve.sh` (fe8cc368dda2); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-order-interval-metrics/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:customer_order_intervals).
  - `main_order_analytics.customer_order_intervals`: 0 of 143 gold rows differ (0 cells; the original has 143 rows); SQL types the port rejects: `avg_days_between_orders` DOUBLE (the port allows @decimal:2), `avg_order_value` DOUBLE (the port allows @decimal:2), `monthly_order_rate` DOUBLE (the port allows @decimal:2), `std_dev_days` DOUBLE (the port allows @decimal:2).
- **Problem:** `original/solution/solve.sh` L185-470: customer_order_intervals computes avg_order_value, avg_days_between_orders, std_dev_days and monthly_order_rate as ROUND()s of DOUBLE expressions with no cast, so they are DOUBLE where the instruction declares DECIMAL(p,2)
- **Why not used:** contradicts instruction.md L95: "| avg_order_value | DECIMAL(12,2) | total_revenue / total_orders |"; contradicts instruction.md L96: "| avg_days_between_orders | DECIMAL(8,2) | Average days between consecutive orders (NULL if only 1 order) |"; contradicts instruction.md L99: "| std_dev_days | DECIMAL(8,2) | Standard deviation of order intervals (NULL if fewer than 3 orders) |"; contradicts instruction.md L109: "| monthly_order_rate | DECIMAL(8,2) | Orders per month of active period (see calculation below) |"; evidence beyond the text: Our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"): a declared DECIMAL(p,2) needs a DECIMAL of scale 2, and DOUBLE fails; the values are unchanged (gold's types change, not its values)..

## C10 (V2)

Verifier port (PORTING.md) from the phase-2 audit audit_phase2_v1 (revision_v3: policy.json, check.py, workflow.py, project_workflow.py; derive_expected.py, observed_schema.json; engine interval_audit_v3.py, kind 'interval'), each file's sha256 checked against contract.yaml code_refs. Expected rows: derive.py runs the audit's own derivation (derive_expected.py, unchanged) over the start database and checks that it reproduces the audit's recorded run (verifier/audited_expected.json, from independent-derived-v1.json 09fe78a6...: the raw input digest over 2037 rows, each relation's row digest, the 16 undefined cells). It then computes the rows itself from the instruction, over the dbt source ORDERS.ORDERS, and they equal the audit's except where the change set decided what the audit left open: avg_order_value from the unrounded sum (L115, C5; 7 cells) and the fallbacks engagement_momentum 'Stable' (L234, C6; 12 cells) and lifecycle_stage 'New' (L244, C6; 4 cells). The reference's output equals these rows on every cell. Deliverables in main_order_analytics at the stated paths (L50, L63, L69, L84): the staging and gap models (views or tables, extra columns allowed) and the mart, a TABLE with exactly the 25 columns in order (L85, L249-250), NOT NULL where the instruction allows no NULL (L269-272). Types per our review's type ruling (our decision log, 2026-11-25, "Declared types"): DECIMAL(12,2) and DECIMAL(8,2) a DECIMAL of scale 2 at any precision (DOUBLE fails, as in gold's old mart), the gap model's bare DECIMAL any DECIMAL, INTEGER any integer type, VARCHAR any string type, DATE. The five rounded columns are judged with round_places 2 (the tie rule): 12 cells are exactly halfway, and no other cell depends on their choice. The rebuild runs deps, then the three models twice (L274, PORTING rule 6), with the project's own profile. checks.py holds the project rules the instruction states, each citing its line: each model's schema='order_analytics' and the profile's target dev and schema main (L50), the profile name (L31) and path (L35), the source ORDERS through source() with no undeclared start relation read (L47, L56), and the mart's compiled SELECT ordered by total_revenue descending (L273). 44 cases plus the oracle, all as expected: the witness, 9 equivalents and 34 negatives; every negative names its expected failure (case.json expect_failed) and the audit's R-* requirement group it covers (the audit's own negatives are replays of old captured outputs and stay its evidence). The recorded run, cases-2 on build-1 with 2 jobs, was at normal load (run_cases.py rules; max 1-minute load 49.38 on 64 cores). cases-1 on the same build (45/45 as expected) ran at high load (67.57) and is not recorded (out/verifier-pilot/deb__dbt-order-interval-metrics/cases-1.NOT-RECORDED.txt). 2026-12-02 review (reports/2026-12-02-review-rules-deep.md (3e55df17eed7), flags C1-C7: forms native rejects and the port rejects too, with no negative): 7 new negatives, one per form: one-order-gaps-zero, std-dev-below-3-orders, purchase-consistency-below-3, value-score-fractional, acceleration-below-4-orders, spending-trend-one-order, lifecycle-fallback-null. Each names deliverables:customer_order_intervals and native. A check run on the re-check's current pilot (not a record) had each as expected, native 0 and reward 0: out/review-fixes/deb__dbt-order-interval-metrics/c-negatives-1/summary.json (sha256 cf484a915cbc; max 1-minute load 34.66 on 64 cores). They run as extra groups in the re-check on the current pilot, and that run is their record (our review, 12-02). The port itself is unchanged: its orders rest on the original text: column_order (L85 'with these columns in exact order'; native L438-452) and the mart's row order (L273, original L271) (order check, 12-02). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-order-interval-metrics/pilot (port-record.json d68bf9cc1b63), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, g6, from the lanes that ran them (the oracle in g1; the shared nop group left out): 52 cases, every one as expected at normal load (highest 1-minute load 42.52 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-order-interval-metrics/build-1 and out/verifier-pilot/deb__dbt-order-interval-metrics/cases-2/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-a0d71d24e38ef294`; archive `deb__dbt-order-interval-metrics--next-v2-a0d71d24e38ef294.tar.gz` (sha256 c027826252dd). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 d1bbec8b9c36). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 d68bf9cc1b63, verifier `next-v2-verifier-a32771c7829d`): 19 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 81b1ac3c6379), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-bd833a60e6e177dc`; archive `deb__dbt-order-interval-metrics--next-v2-bd833a60e6e177dc.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
