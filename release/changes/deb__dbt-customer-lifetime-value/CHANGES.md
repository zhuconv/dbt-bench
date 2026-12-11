# Changes in next-v2: deb__dbt-customer-lifetime-value

Base: original original-58fab4641b1b41c3 (tree 58fab4641b1b). change.json sha256 dcdfaf5c5c3c. v2.1: task version `next-v2-e3d82ccca6bfbf29`, archive `deb__dbt-customer-lifetime-value--next-v2-e3d82ccca6bfbf29.tar.gz`; the last section, v2.1, lists what changed since v2. v2.2: task version `next-v2-ff01590b5700ced8`, archive `deb__dbt-customer-lifetime-value--next-v2-ff01590b5700ced8.tar.gz`; the last section, v2.2, lists what changed since v2.1.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | T1 | instruction.md |
| C4 | E1 | instruction.md |
| C5 | V2 | verifier/cases/first-gap-zero |

## C1 (V2)

Port of the validated audit (phase4_v2 revision: the phase-4 review record 15e3f4504338..., category agree, 14 checks pass, six formal candidate scores of 1; contract customer/revisions-v1/dbt-customer-lifetime-value/contract-v2.json b72a4bc150f4..., overlay audit-overlay-v2.json 671f112f2bbc...; code validation/deb/dbt-customer-lifetime-value/phase4_v2/audit_v2.py 89fa2f64c3be... with policy.json 2cf4a2d99643..., expected_v1.py 076afc738586... and the loyalty-points phase4_v2/common.py 08b9671086b1...) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from expected_v1.derive(), copied unchanged, over the audit's two staging projections (main.stg_orders__orders, main.stg_customer__customers), each equal byte for byte to the audited capture of trial 3APso85 (hook-initial-00, capture.json 038e579534d4...). The rules (line numbers are the base instruction's; change C3 adds three sentences):
- Population (lines 39-44): orders dated 2023-01-01..2024-11-30, status not CANCELLED, RETURNED or FAILED, test_order_flag not true; customers with at least two such orders. That gives 79 customers, 481 orders and 322 customer-months.
- Calculations and rounding (lines 61-212): every formula as stated, rounding to the declared places, with rounded values feeding the later formulas (line 87). The lifecycle stages are first-match in the listed order (line 203).
  - The 40 customers matching no stage are Declining, as change C3's T1 sentence after line 203 now says (the audit's reviewed default, policy.json lifecycle_default; our review, 2026-12-01). The shipped solve.sh gives them Mature, which native accepts too: the default-mature negative fails only the added layer.
  - The consistency component's coefficient of variation divides by the unrounded mean of the gaps (line 179 and change C3's T1 sentence after it; the audit's phase4 correction; our review, 2026-12-01). Dividing by the rounded avg_days_between_orders, as the shipped solve.sh does, changes one engagement_score from 84.1 to 84.2 under each tie rule (evidence/verifier/cv_mean.py, output cv_mean.out.json). The engagement-cv-rounded-mean negative tests it.
- Tie rule: the audit accepts ROUND_HALF_UP, ROUND_HALF_DOWN or ROUND_HALF_EVEN, one rule throughout (policy.json rounding: "Full tables must match one coherent raw-derived conventional policy").
  - Each mart has an expected file per rule whose rows differ (half down changes 44 clv_segments rows and half even 24).
  - checks.py's one_rounding_mode requires one rule across the seven models.
  - DuckDB's DOUBLE ROUND gives the half-up neighbour at all 30 exact avg_order_value ties (evidence/verifier/double_ties.py, output double_ties.out.txt), so the usual DOUBLE arithmetic is not caught out by binary noise here.
- Outputs (lines 214-317): the four marts with every listed column, keyed by customer_id, clv_segment, cohort_quarter and (customer_id, order_month), with other columns allowed.
  - Types (our review's type rule, 2026-11-25): string, integer, boolean, timestamp and date by family. Each decimal(n) column is @decimal with round_places n, so any DECIMAL scale passes and DOUBLE fails (PORTING type table). With each rule's rounded values expected, round_places is exact equality plus at most n decimals.
  - No NULL in clv_segments (line 249): the listed columns in the row comparison, other columns in checks.py (the rfm ruling for "no NULL values").
  - Row order, ties in any order (lines 249, 271, 296, 315: checks.py order_<mart>, the audit's .order checks).
- The three views (lines 50-55, 321-322):
  - int_clv_customer_orders: its five named columns, one row per qualifying order of those customers.
  - int_clv_metrics and clv_predictions: one row per customer.
  - checks.py compares every column a view exposes under a name the instruction defines, under one of the tie rules (audit_v2's projection of the present columns). The audit's helper names, which the instruction never uses, are dropped (order_sequence, customer_order_count, previous_ordered_at, avg_days_between_orders_raw, stddev_days_between_orders).
  - int_clv_metrics must expose a customer metric, and clv_predictions clv_3_year and a health indicator (the audit's .meaning checks).
- Models and build:
  - checks.py: the seven models under the folders lines 50 and 54 name, each built by the trusted rebuild.
  - Materializations (lines 321-326): views and tables, as relation type and model config.
  - The rebuild runs line 332's command in /app/dbt_models_duckdb with +clv_predictions added, so the seventh model is built even when no mart reads it.
- Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile retail_dw_master, type duckdb, and the path of the database file (lines 16, 18). The image's own relative path passes.
- Rules that cannot show on this data, so they have no negative:
  - line 150's cap at 100 (the three components sum to at most 100);
  - line 158's dense rank against plain rank (no total_revenue ties);
  - NTILE's order within tied values (no clv_3_year ties within a segment).
- Dropped as moot in next-v2: capture hashes; the workflow-evidence check (the trusted rebuild); R-project-profile (project mode runs the agent's profiles.yml from the project directory); the Snowflake lines (10, 19, 24) and the DB_TYPE check (line 12).

Cases: 56/56 as expected at --cpus 1 and normal load (highest 1-minute load 53.07 on 64 cores), Harbor's oracle included; each of the 45 negatives failed where its expect_failed names. Native alone scored 1 on 30 of them (at-risk-as-integer, cohort-descending, count-double, default-mature, engagement-cv-rounded-mean, engagement-population-stddev, extra-null-column, first-order-date-as-date, metrics-as-table, metrics-half-avg-unrounded, metrics-in-marts, metrics-only-id, money-double, monthly-avg-over-active-months, monthly-by-month-first, monthly-half-even, next-order-as-timestamp, next-order-floor, npv-multiplier-unrounded, orders-status-lowercased, percentile-global, predictions-days-overdue-off, predictions-no-health, profile-renamed, quartile-global, segments-in-marts-root, segments-unordered, summary-ascending, summary-at-risk-of-all, test-orders-kept); the added layer scores each 0. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as extra:one_rounding_mode or project_rules:profile; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C5 (2026-12-02) the verifier has 1 more case than the recorded run; C5 says which and why.

## C2 (T2)

The shipped solution/solve.sh contradicts the instruction. The base oracle's diff (evidence/solution/base-oracle-diff.json, the shipped solve.sh run in the task image) compares the four marts and int_clv_customer_orders with the expected rows, and int_clv_metrics and clv_predictions on customer_id only (checks.py compares their named columns). All five differ.
(1) Population: int_clv_customer_orders keeps the orders of customers with a single qualifying order (614 rows against 481: 133 extra orders), and so does clv_monthly_trends (455 rows against 322). Line 44 includes only customers with at least 2 qualifying orders; the shipped solve.sh applies that only in its customer-level models (having count(*) >= 2).
(2) avg_order_value: it rounds avg(grand_total), where line 226 gives total_revenue / total_orders and line 87 says rounded values feed later calculations. 19 of 79 values differ (e.g. 415.73 against 415.74), and with them predicted_annual_revenue, clv_3_year and clv_3_year_npv (20 rows each) and the clv_3_year and clv_3_year_npv averages of clv_segment_summary (4 of 4 segments) and clv_cohort_analysis (4 of 6 cohorts).
(3) Types: first_order_date and last_order_date are DATE, where lines 220-221 declare timestamp. Its decimal(n) columns other than the revenue sums are DOUBLE (11 of 12 in clv_segments, 8 of 9 in clv_segment_summary, 9 of 10 in clv_cohort_analysis and 1 of 3 in clv_monthly_trends), which the PORTING type table fails for decimal(n).
Two more differences are not counted against it:
- it defaults the 40 customers matching no lifecycle stage to 'Mature' (else 'Mature'), where the audit accepts only 'Declining' (the text left the default open; by our review's 2026-12-01 ruling, change C3's T1 sentence after line 203 now names 'Declining');
- its coefficient of variation divides by the rounded avg_days_between_orders, where the audit takes the unrounded mean of line 179's formula (one engagement_score, 84.2 against 84.1; the text left the mean open; by our review's 2026-12-01 ruling, change C3's T1 sentence after line 179 now names the unrounded mean).
(1)-(3) decide the oracle on their own. As PORTING's weekly-sales-growth example and our review's oracle rule (the oracle is wrong, so solution/ becomes the validated reference) direct, solution/ is the validated reference submission, unchanged. It holds the phase4-blind-v1 authored files (models/intermediate/int_clv_customer_orders.sql 2908526b46bd..., models/intermediate/int_clv_metrics.sql 07191160385c..., models/marts/customer/clv_cohort_analysis.sql fdd5c3e3c0b2..., models/marts/customer/clv_monthly_trends.sql f991d8c7989f..., models/marts/customer/clv_predictions.sql 748d304081a4..., models/marts/customer/clv_segment_summary.sql 5341788ddbc3..., models/marts/customer/clv_segments.sql 72b07915c30d..., profiles.yml bff30994787e...) and the recorded command (dbt run --select +clv_segments +clv_segment_summary +clv_cohort_analysis +clv_monthly_trends, with its own target and log paths) from the qualifying audit-rebuild request 9f8a47048345... (provenance in evidence/solution/provenance.json: the request, both trials (3APso85 and Ruhzc3D) with native 1, the audit record 15e3f4504338...). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It is also the port's witness. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (9555c357790b); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:clv_cohort_analysis, deliverables:clv_monthly_trends, deliverables:clv_segment_summary, deliverables:clv_segments, deliverables:int_clv_customer_orders).
  - `main.int_clv_customer_orders`: 133 of 481 gold rows differ (0 cells; the original has 614 rows).
    - order_id = "ce3c256c-f21d-4a37-bd6d-f5a9eaf22ebd": `(row)` is "present" in the original, "absent" in gold.
    - order_id = "5880095d-f286-4d14-a37d-6664f6b28362": `(row)` is "present" in the original, "absent" in gold.
    - order_id = "0ea525f6-1678-4bee-b94e-21231f7a7727": `(row)` is "present" in the original, "absent" in gold.
  - `main.clv_segments`: 79 of 79 gold rows differ (278 cells; the original has 79 rows); SQL types the port rejects: `avg_days_between_orders` DOUBLE (the port allows @decimal), `avg_order_value` DOUBLE (the port allows @decimal), `churn_probability_score` DOUBLE (the port allows @decimal), `clv_3_year` DOUBLE (the port allows @decimal), `clv_3_year_npv` DOUBLE (the port allows @decimal), `clv_percentile` DOUBLE (the port allows @decimal), `cumulative_revenue_pct` DOUBLE (the port allows @decimal), `engagement_score` DOUBLE (the port allows @decimal), `first_order_date` DATE (the port allows @timestamp), `last_order_date` DATE (the port allows @timestamp), `orders_per_year` DOUBLE (the port allows @decimal), `predicted_annual_revenue` DOUBLE (the port allows @decimal), `revenue_contribution_pct` DOUBLE (the port allows @decimal).
    - customer_id = "05e238d5-82ac-4683-baa3-b649026efd25": `first_order_date` is "2023-01-06" in the original, "2023-01-06T12:43:29.448193" in gold.
    - customer_id = "05e238d5-82ac-4683-baa3-b649026efd25": `last_order_date` is "2024-11-29" in the original, "2024-11-29T19:33:21.162671" in gold.
    - customer_id = "05e238d5-82ac-4683-baa3-b649026efd25": `engagement_score` is 84.2 in the original, "84.1" in gold.
  - `main.clv_segment_summary`: 4 of 4 gold rows differ (8 cells; the original has 4 rows); SQL types the port rejects: `at_risk_percentage` DOUBLE (the port allows @decimal), `avg_churn_probability` DOUBLE (the port allows @decimal), `avg_clv_3_year` DOUBLE (the port allows @decimal), `avg_clv_3_year_npv` DOUBLE (the port allows @decimal), `avg_engagement_score` DOUBLE (the port allows @decimal), `avg_orders_per_year` DOUBLE (the port allows @decimal), `avg_tenure_days` DOUBLE (the port allows @decimal), `pct_revenue_contribution` DOUBLE (the port allows @decimal).
    - clv_segment = "Bronze": `avg_clv_3_year` is 369.3 in the original, "369.35" in gold.
    - clv_segment = "Bronze": `avg_clv_3_year_npv` is 342.63 in the original, "342.67" in gold.
  - `main.clv_cohort_analysis`: 4 of 6 gold rows differ (8 cells; the original has 6 rows); SQL types the port rejects: `accelerating_pct` DOUBLE (the port allows @decimal), `at_risk_rate` DOUBLE (the port allows @decimal), `avg_churn_probability` DOUBLE (the port allows @decimal), `avg_clv_3_year` DOUBLE (the port allows @decimal), `avg_clv_3_year_npv` DOUBLE (the port allows @decimal), `avg_engagement_score` DOUBLE (the port allows @decimal), `avg_orders` DOUBLE (the port allows @decimal), `decelerating_pct` DOUBLE (the port allows @decimal), `retention_rate` DOUBLE (the port allows @decimal).
    - cohort_quarter = "2023-Q1": `avg_clv_3_year` is 7231.18 in the original, "7231.21" in gold.
    - cohort_quarter = "2023-Q1": `avg_clv_3_year_npv` is 6708.84 in the original, "6708.87" in gold.
  - `main.clv_monthly_trends`: 134 of 322 gold rows differ (1 cells; the original has 455 rows); SQL types the port rejects: `avg_monthly_revenue` DOUBLE (the port allows @decimal).
    - customer_id = "bc248555-7d59-48ef-8f3f-7cb746d9a245", order_month = "2024-05": `avg_monthly_revenue` is 296.52 in the original, "296.53" in gold.
    - customer_id = "00874994-354a-43ee-b03d-bf89bae178f8", order_month = "2024-06": `(row)` is "present" in the original, "absent" in gold.
    - customer_id = "02c4e8ac-3e5c-40bf-8d70-1c7170d80d64", order_month = "2024-09": `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L84-109: int_clv_customer_orders filters orders by status, test flag and period only (lines 85-93). The at-least-two-orders rule is applied only in int_clv_metrics (line 115: having count(*) >= 2), so int_clv_customer_orders keeps the 133 orders of customers with a single qualifying order (614 rows against 481).
- **Problem:** `original/solution/solve.sh` L411: clv_monthly_trends reads int_clv_customer_orders as it is, so it keeps the same 133 orders (455 rows against 322).
- **Problem:** `original/solution/solve.sh` L123: avg_order_value is round(avg(o.grand_total), 2), the rounded mean of the unrounded totals, where gold divides the rounded total_revenue by total_orders. 19 of 79 values differ, and with them predicted_annual_revenue (line 182), clv_3_year and clv_3_year_npv (20 rows each) and the clv_segment_summary and clv_cohort_analysis averages of the last two.
- **Problem:** `original/solution/solve.sh` L120-121: first_order_date and last_order_date are CAST(... AS DATE), where the declared type is timestamp: every one of the 79 rows differs in both.
- **Problem:** `original/solution/solve.sh` L177: The decimal(n) columns come out DOUBLE, from avg() and divisions such as round(365.0 / avg_days_between_orders, 2) here and on line 124 (11 of 12 such columns in clv_segments, 8 of 9 in clv_segment_summary, 9 of 10 in clv_cohort_analysis, 1 of 3 in clv_monthly_trends).
- **Problem:** `original/solution/solve.sh` L259: The 40 customers who match no lifecycle condition get 'Mature' (else 'Mature'), where gold has 'Declining'. The base text leaves this open; change C3's T1 sentence after line 203 now states it.
- **Problem:** `original/solution/solve.sh` L270: The consistency component divides by the rounded avg_days_between_orders, where gold divides by the unrounded mean of the gaps: engagement_score 84.2 against 84.1 for one customer. The base text leaves this open; change C3's T1 sentence after line 179 now states it.
- **Problem:** `original/solution/solve.sh` L474: avg_monthly_revenue = round(cumulative_revenue / (months_since_first_order + 1), 2) divides a DECIMAL by an integer, which DuckDB computes in DOUBLE. For customer bc248555-7d59-48ef-8f3f-7cb746d9a245 in 2024-05 the quotient is exactly 4744.40 / 16 = 296.525; its DOUBLE lies just below that tie and rounds to 296.52, where the main expected file rounds half up to 296.53. The port's half_down and half_even alternative files hold 296.52 there; the diff compares with the main file only (research probe: harbor-diagnostics/class_facts.py, clv_cell).
- **Why not used:** contradicts instruction.md L45: "Only include customers with at least 2 qualifying orders (CLV requires purchase frequency data)."; contradicts instruction.md L88: "**Important**: Use rounded values from previous calculations in subsequent calculations."; contradicts instruction.md L224: "| first_order_date | timestamp | First qualifying order |"; contradicts instruction.md L225: "| last_order_date | timestamp | Most recent qualifying order |"; contradicts instruction.md L230: "| avg_order_value | decimal(2) | total_revenue / total_orders |"; contradicts instruction.md L232: "| orders_per_year | decimal(2) | Annualized frequency |"; the instruction leaves this open; gold follows the validated audit's reading (our decision of 2026-12-01) on the two open points, the lifecycle default and the mean in the coefficient of variation; change C3's T1 sentences now state both.

## C3 (T1)

Three sentences are added and no line changes (evidence/instruction/t1.json). Our review asked for all three in this one entry (2026-12-01).
- "Here avg(days_between_orders) is the unrounded mean of the gaps, not the rounded avg_days_between_orders." is added as line 181, after line 180 (base line 179). Line 180's formula and line 88 ("Use rounded values from previous calculations in subsequent calculations") read two ways. The validated audit divides by the unrounded mean (expected_v1.py: "Phase4 correction: coefficient of variation uses unrounded mean as task explicitly states"), and the validated reference does the same (engagement_score 84.1 for customer 05e238d5-82ac-4683-baa3-b649026efd25). The shipped solve.sh divides by the rounded avg_days_between_orders (84.2). Native checks engagement_score only for range (our review, 2026-12-01). Under our gold rule (our decision log line 13), the text states the derived rows' reading. The engagement-cv-rounded-mean negative tests it.
- 'A customer who matches none of the conditions is "Declining".' is added as line 207, after line 205 (base line 203), with a blank line before it. 40 of the 79 customers match none of the six conditions (lines 198-203), and line 253 says only "No NULL values (use appropriate defaults)". Declining is the audit's reviewed default (policy.json lifecycle_default) and the validated reference's. Native accepts any of the six stages (the default-mature negative fails only the added layer), and the shipped solve.sh used Mature. The default-mature negative tests it.
- The third sentence is added as line 339, after line 337 (base line 333), with a blank line before it. Line 335's Verification command runs `cd $DBT_PROJECT_DIR`, which the instruction never defines. The environment does not set it either: the image sets DBT_PROJECT_DIR_DUCKDB=/app/dbt_models_duckdb and DBT_PROJECT_DIR_SNOWFLAKE, and its BASH_ENV file (/etc/dbt_bench_env.sh) sources only a Snowflake file. our review's instruction scan flagged it (research/instruction-tools.json: undefined_env, "cd $DBT_PROJECT_DIR", for this task and harbor-product-affinity), and our review asked for the fix as a change-set entry (2026-11-25). The sentence added after the Verification block says what the variable stands for, the DuckDB project directory that lines 9 and 24 name; no rule the verifier enforces depends on it.

## C4 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 19 of the T1 overlay); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C5 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-customer-lifetime-value.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: first-gap-zero (days_since_previous_order 0 instead of NULL on each customer's first order (COALESCE over the lag's NULL); expect_failed native, deliverables:int_clv_customer_orders: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-94e0206c4d756bc7`; archive `deb__dbt-customer-lifetime-value--next-v2-94e0206c4d756bc7.tar.gz` (sha256 3b7384309ab1). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 75dcdfa285bd, verifier `next-v2-verifier-a32771c7829d`): 39 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 265fc5dee53c), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-e3d82ccca6bfbf29`; archive `deb__dbt-customer-lifetime-value--next-v2-e3d82ccca6bfbf29.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 11 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/checks.py` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |
| v2.1-6 | V2 | `tests/next-v2/checks.py` |
| v2.1-7 | V2 | `tests/next-v2/checks.py` |
| v2.1-8 | V2 | `tests/next-v2/expected/clv_cohort_analysis.jsonl` |
| v2.1-9 | V2 | `tests/next-v2/expected/clv_cohort_analysis__half_down.jsonl` (removed) |
| v2.1-10 | V2 | `tests/next-v2/expected/clv_cohort_analysis__half_even.jsonl` (removed) |
| v2.1-11 | V2 | `tests/next-v2/expected/clv_modes.jsonl` (removed) |
| v2.1-12 | V2 | `tests/next-v2/expected/clv_monthly_trends.jsonl` |
| v2.1-13 | V2 | `tests/next-v2/expected/clv_monthly_trends__half_down.jsonl` (removed) |
| v2.1-14 | V2 | `tests/next-v2/expected/clv_monthly_trends__half_even.jsonl` (removed) |
| v2.1-15 | V2 | `tests/next-v2/expected/clv_predictions__named.jsonl` |
| v2.1-16 | V2 | `tests/next-v2/expected/clv_predictions__named__engagement_rounded_components.jsonl` |
| v2.1-17 | V2 | `tests/next-v2/expected/clv_predictions__named__half_down.jsonl` (removed) |
| v2.1-18 | V2 | `tests/next-v2/expected/clv_predictions__named__half_even.jsonl` (removed) |
| v2.1-19 | V2 | `tests/next-v2/expected/clv_segment_summary.jsonl` |
| v2.1-20 | V2 | `tests/next-v2/expected/clv_segment_summary__half_down.jsonl` (removed) |
| v2.1-21 | V2 | `tests/next-v2/expected/clv_segment_summary__half_even.jsonl` (removed) |
| v2.1-22 | V2 | `tests/next-v2/expected/clv_segment_summary__pct_sum_of_shares.jsonl` |
| v2.1-23 | V2 | `tests/next-v2/expected/clv_segments.jsonl` |
| v2.1-24 | V2 | `tests/next-v2/expected/clv_segments__engagement_rounded_components.jsonl` |
| v2.1-25 | V2 | `tests/next-v2/expected/clv_segments__half_down.jsonl` (removed) |
| v2.1-26 | V2 | `tests/next-v2/expected/clv_segments__half_even.jsonl` (removed) |
| v2.1-27 | V2 | `tests/next-v2/expected/int_clv_customer_orders__named.jsonl` |
| v2.1-28 | V2 | `tests/next-v2/expected/int_clv_metrics__named.jsonl` |
| v2.1-29 | V2 | `tests/next-v2/expected/int_clv_metrics__named__half_down.jsonl` (removed) |
| v2.1-30 | V2 | `tests/next-v2/expected/int_clv_metrics__named__half_even.jsonl` (removed) |
| v2.1-31 | V2 | `tests/next-v2/expected/ties.json` |
| v2.1-32 | V2 | `tests/next-v2/task.json` |
| v2.1-33 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L20: one sentence asks to leave the installed dbt packages in place, since the task's tests run dbt without installing them.

These tasks' own tests run dbt without installing packages, so an answer that removes the installed packages, for example with dbt clean, fails them. The instruction now says to leave the installed dbt packages in place.

### v2.1-4 (V2)

`tests/next-v2/checks.py`: one_rounding_mode first narrowed to relations computed from each other's rounded values (line 88), then replaced by per-cell ties.

Line 88 asks for later values to be computed from the rounded values of earlier ones, so relations computed from each other's rounded values must round ties the same way, and relations computed apart need not. clv_monthly_trends sums the orders' own amounts and uses no other relation's rounded value: an answer that rounds it half to even while the other relations round half up now passes, as native accepts it. An answer whose metrics view rounds ties one way while the predictions computed from it round them another is still rejected.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: line citations now point at the lines they quote (L51, L53, L55-56, L253, L275, L300, L319); no verdict changes.

The checks file's instruction-line citations pointed one to four lines above the lines they quote, since the instruction gained lines above them; they now name the shipped lines, whose text is unchanged.

### v2.1-6 (V2)

`tests/next-v2/checks.py`: the predictions view counts the health metrics of L90-95 as health indicators; the per-order view's status column is no longer compared; the predictions view also accepts the engagement score from component scores rounded to 1 decimal.

The predictions view is to hold CLV projections and health indicators (line 56), and the instruction's own health metrics (lines 90-95) are days since the last order, the at-risk flag, the CLV percentile and the CLV quartile: a view with the three-year CLV and any of them now passes. The per-order view is described by what it holds (line 52), with no status column, so a status column's form is no longer compared; the order set and the row count still are. The predictions view's engagement score may also be built from component scores rounded to 1 decimal before weighting (lines 86 and 88), as the segment table's may.

### v2.1-7 (V2)

`tests/next-v2/checks.py`: one_rounding_mode is removed; the views' named columns follow the same per-cell tie choices as the marts (either neighbour at an exact tie, the values computed from it following).

The instruction rounds each value (lines 81-86) and computes later values from the rounded ones (line 88), and states no tie rule. So each exact tie may go to either neighbour on its own, cell by cell, and every value computed from the rounded one follows that choice, in every relation that shows it, the three views included. No tie mode is required anywhere, so the one-rule check goes; a view whose values do not follow the marts' choices still fails its named-column check.

### v2.1-8 (V2)

`tests/next-v2/expected/clv_cohort_analysis.jsonl`: holds the exact sums and averages with every tie lower; ties.json adds each tie's change.

Averages are handled as sums: each cohort's average follows the ties chosen in it, and compares by lawful rounding of its exact value.

### v2.1-9 (V2)

`tests/next-v2/expected/clv_cohort_analysis__half_down.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-10 (V2)

`tests/next-v2/expected/clv_cohort_analysis__half_even.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-11 (V2)

`tests/next-v2/expected/clv_modes.jsonl`: removed; no tie mode is required any more.

No tie mode is required anywhere, so no file records one.

### v2.1-12 (V2)

`tests/next-v2/expected/clv_monthly_trends.jsonl`: holds every monthly tie lower and the exact running sums and averages; ties.json gives the rest.

Each month's revenue tie may go either way, and the running sums and averages computed from it follow; an average that is itself a tie passes at either neighbour.

### v2.1-13 (V2)

`tests/next-v2/expected/clv_monthly_trends__half_down.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-14 (V2)

`tests/next-v2/expected/clv_monthly_trends__half_even.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-15 (V2)

`tests/next-v2/expected/clv_predictions__named.jsonl`: holds every tie on its lower side; ties.json gives the other side.

The predictions view's named columns follow the same ties as the marts.

### v2.1-16 (V2)

`tests/next-v2/expected/clv_predictions__named__engagement_rounded_components.jsonl`: new, engagement scores from component scores rounded to 1 decimal.

The engagement reading with each component score rounded to 1 decimal before weighting (lines 86, 88).

### v2.1-17 (V2)

`tests/next-v2/expected/clv_predictions__named__half_down.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-18 (V2)

`tests/next-v2/expected/clv_predictions__named__half_even.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-19 (V2)

`tests/next-v2/expected/clv_segment_summary.jsonl`: holds the exact sums and averages with every tie lower; ties.json adds each tie's change.

Averages are handled as sums: each segment's average follows the ties chosen in it, and compares by lawful rounding of its exact value.

### v2.1-20 (V2)

`tests/next-v2/expected/clv_segment_summary__half_down.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-21 (V2)

`tests/next-v2/expected/clv_segment_summary__half_even.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-22 (V2)

`tests/next-v2/expected/clv_segment_summary__pct_sum_of_shares.jsonl`: new, the segment share of revenue summed from the customers' shares.

The summary's share of revenue as the sum of its customers' rounded shares (lines 157, 273, 88).

### v2.1-23 (V2)

`tests/next-v2/expected/clv_segments.jsonl`: holds every tie on its lower side; ties.json gives the other side.

The reference file holds each tie on one side and ties.json the other, so one file serves every choice of sides.

### v2.1-24 (V2)

`tests/next-v2/expected/clv_segments__engagement_rounded_components.jsonl`: new, engagement scores from component scores rounded to 1 decimal.

The engagement reading with each component score rounded to 1 decimal before weighting (lines 86, 88).

### v2.1-25 (V2)

`tests/next-v2/expected/clv_segments__half_down.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-26 (V2)

`tests/next-v2/expected/clv_segments__half_even.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-27 (V2)

`tests/next-v2/expected/int_clv_customer_orders__named.jsonl`: holds the order ids only.

The per-order view's status column is no longer compared, so its expected file holds the order ids only.

### v2.1-28 (V2)

`tests/next-v2/expected/int_clv_metrics__named.jsonl`: holds every tie on its lower side and the exact half averages.

The metrics view's named columns follow the same ties as the marts, and its two half averages are compared by lawful rounding of the exact means, as the marts' averages are.

### v2.1-29 (V2)

`tests/next-v2/expected/int_clv_metrics__named__half_down.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-30 (V2)

`tests/next-v2/expected/int_clv_metrics__named__half_even.jsonl`: removed; ties are now checked cell by cell.

Exact ties are checked cell by cell through expected/ties.json, so the whole-file tie modes go.

### v2.1-31 (V2)

`tests/next-v2/expected/ties.json`: new: the exact ties, their follow cells and the sums they move.

Each exact tie may take either neighbour on its own, and the cells computed from it follow, across tables, with averages handled as sums; a tie that is a tie only on one side of another counts only there.

### v2.1-32 (V2)

`tests/next-v2/task.json`: the tie-mode files leave the deliverables' alternatives; clv_segments also accepts engagement scores from component scores rounded to 1 decimal, and clv_segment_summary a pct_revenue_contribution summed from the customers' shares.

Exact ties are now checked cell by cell through expected/ties.json, so the whole-file tie modes go. The two readings stay: the segment table also accepts engagement scores built from component scores rounded to 1 decimal (lines 86, 88), and the summary a share of revenue summed from its customers' rounded shares (lines 157, 273).

### v2.1-33 (record)

CHANGES.md lines 91, 92, 93, 94 (the text of C3) change: its notes on the three added sentences give the shipped line each is added as (181, 207 and 339) and the line it follows, with that line's base number in parentheses; its other instruction citations name the shipped instruction's lines, and its declaration of base numbering is dropped. Line 3's change.json sha256 changes from ae099806f97c to dcdfaf5c5c3c.

Entry C3 declared the base instruction's numbering, and its notes named the base line after which each sentence was added. Two of those notes quote the added sentence next to a number that now holds other text in the shipped instruction: the sentence on the unrounded mean is its line 181 and the sentence naming Declining its line 207. The entry now numbers lines as the shipped instruction does, in the form that later entries use: each note says which line the sentence is added as and which line it follows, with that line's base number in parentheses, and says where a blank line is added with it. The entry's other citations move with the lines added above them, and its declaration of base numbering is dropped. Only these words and line numbers change, and nothing else in the change record changes.

## v2.2

Task version `next-v2-ff01590b5700ced8`; archive `deb__dbt-customer-lifetime-value--next-v2-ff01590b5700ced8.tar.gz`. This tree is v2.1's with the changes below: `task.toml`, `environment/` and every path they do not name are v2.1's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.2-1 | T1 | `instruction.md` |

### v2.2-1 (T1)

instruction.md L52: `grand_total` keeps the source value, not rounded.

The instruction says at shipped L82, under `### CLV Calculations`, that monetary values are rounded to 2 decimal places, and `int_clv_customer_orders.grand_total` is compared exactly against expected rows that carry four decimal places, so an answer that applies the stated rule to that column fails that deliverable and, the verifier being conjunctive, the whole task. The sentence is added where the column is defined. It changes no expected value: every file under tests/next-v2/expected/ is byte-identical to v2.1's. This is the fix queued in docs/EXPECTED-ANSWERS.md section 7.2.
