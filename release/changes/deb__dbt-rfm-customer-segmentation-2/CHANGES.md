# Changes in next-v2: deb__dbt-rfm-customer-segmentation-2

Base: original original-91fc63082eb40671 (tree 91fc63082eb4). change.json sha256 7c26adc9e82a. v2.1: task version `next-v2-eb4b4a9492e9ca47`, archive `deb__dbt-rfm-customer-segmentation-2--next-v2-eb4b4a9492e9ca47.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | T1 | instruction.md |
| C4 | E1 | instruction.md |

## C1 (V2)

Port of the validated audit (phase4-customer4-fixed-input-v2, sealed-v2; the phase-4 review record; contract phase4-review-v1/pipeline/reviews/dbt-rfm-customer-segmentation-2/sealed-v2/contract.json cb4a4d9bf3...; code scripts/phase4_deb_recompute_v2.py 507b99693675... (rfm2(), ntile(), percentiles(), nearest(), compare_outputs()), scripts/phase4_customer4_review_v3.py f27568b4f922... (policy()) and validation/deb/dbt-customer-cohort-retention/phase4_v1/review_support_v3.py 3c3f6635e71d... (raw_rows(), workflow())) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from the audited rfm2(), copied unchanged, over its raw input main.stg_orders__orders: 371 customers, 5 segments, 13 cohort periods in the audit's reading. The port compares the four marts in main_rfm_analytics (where the audit captured them and native reads them) by customer_id, rfm_segment and (cohort_month, months_since_first): not NULL, kinds from the expected values, an integer-valued column in any numeric type (the instruction states no column types; the audit's INTEGER rule came from its kinds; our review, 2026-11-25), extra columns allowed, a table or a view; rounded values the exact rounding off ties and either neighbour at an exact tie, the displayed lifetime_value_estimate carried into estimated_value and the segment sums (ties.json: 1 tie, its follow cell and 2 sums). checks.py: the four models at models/marts/rfm/<model>.sql, built successfully. Readings the instruction leaves open, accepted as expected_alternatives (our review, 2026-11-25): PERCENT_RANK ties shared or broken by customer_id (67 recency and 345 frequency rows move), and cohort periods without orders left out or listed through 2024-12 with 0 retained, a 0 rate, revenue 0 and average order value 0 or NULL (78 rows); a NULL revenue there stays a negative, since native's test_cohort_revenue_non_negative calls float() on every cohort_revenue, and change C3 (T1) states that zero-activity revenue is 0. The instruction's ORDER BY sentences stay unchecked, as in the audit (a relation has no guaranteed row order). Dropped as moot in next-v2: the backend-echo check (DB_TYPE is pinned to duckdb), the capture hashes and the repeat and process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1). Column labels case-insensitive (3c). No wall-clock columns. The profile path and DBT_PROFILES_DIR literals are dropped too: the rebuild runs the agent's own project profiles.yml. The instruction promises no rerun, so the rebuild runs once. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named retail_dw_master (line 29); the lineage reads source('orders', 'ORDERS'), with no hard-coded read of its relation (line 51). Cases: 24/24 as expected at --cpus 1 and normal load (highest 1-minute load 27.19 on 64 cores), Harbor's oracle included; each of the 12 negatives failed where its expect_failed names. Native alone scored 1 on 7 of them (cohort-grid-partial, estimated-value-contradicts-tie, orders-hard-coded-in-segments, pct-recency-tie-broken-desc, profile-name-wrong, recency-percentile-unrounded, segment-sum-contradicts-tie); the added layer scores each 0. Harbor's oracle now runs the validated reference submission (C2). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25).

## C2 (T2)

The shipped solution/solve.sh contradicts the instruction (evidence/solution/base-oracle-diff.json; report 6): (1) it filters orders to 2024 before taking each customer's first month, so cohort_month is not the 'First order month' (the 2024-01 cohort has 11 members in the oracle and 2 by first order month; all 13 expected cohort rows differ in cohort_size, revenue and average); (2) it rounds what the instruction leaves unrounded: in rpt_segment_summary total_revenue ('Sum of total_spent': 42743.05 where the sum is 42743.0549), avg_revenue_per_customer, avg_churn_probability and avg_lifetime_value (that table rounds pct_of_total only), and in the cohort table cohort_revenue and avg_order_value. Its other differences are readings the port accepts (our review, 2026-11-25): a DOUBLE priority_score, PERCENT_RANK ties broken by customer_id, and the zero-activity cohort grid. Our review's rule 2 (2026-11-25): when the oracle is the one that is wrong, replace solution/ with the validated reference. solution/ is that submission, unchanged: the phase4-blind-v1 authored files and recorded commands from the qualifying audit-rebuild request (provenance in evidence/solution/provenance.json: request 5dd76b7af633..., both trials (HDtCW5X, XVMrv4i) with native 1, the audit record 33bdb9ee80ff...). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (c93cf9374b9f); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:rfm_cohort_retention, deliverables:rpt_segment_summary).
  - `main_rfm_analytics.rpt_segment_summary`: 5 of 5 gold rows differ (18 cells; the original has 5 rows).
    - rfm_segment = "At Risk": `total_revenue` is 42743.05 in the original, "42743.0549" in gold.
    - rfm_segment = "At Risk": `avg_revenue_per_customer` is 353.25 in the original, "353.2483876033057851239669421" in gold.
    - rfm_segment = "At Risk": `avg_churn_probability` is 88.76 in the original, "88.76033057851239669421487603" in gold.
  - `main_rfm_analytics.rfm_cohort_retention`: 78 of 13 gold rows differ (52 cells; the original has 78 rows).
    - cohort_month = "2024-01", months_since_first = 0: `cohort_size` is 11 in the original, 2 in gold.
    - cohort_month = "2024-01", months_since_first = 0: `retained_customers` is 11 in the original, 2 in gold.
    - cohort_month = "2024-01", months_since_first = 0: `cohort_revenue` is 4849.49 in the original, "623.8013" in gold.
- **Problem:** `original/solution/solve.sh` L450-457: rfm_cohort_retention filters orders to 2024 (line 450: ORDERED_AT >= '2024-01-01') before taking each customer's first month (line 457: min(order_month) as cohort_month). The 2024-01 cohort has 11 members there and 2 by first order month, and all 13 expected cohort rows differ in cohort_size, revenue and average.
- **Problem:** `original/solution/solve.sh` L307-311: It rounds what the instruction leaves unrounded: rpt_segment_summary rounds total_revenue, avg_revenue_per_customer, avg_churn_probability and avg_lifetime_value to 2 decimals (lines 307-309 and 311). Its total_revenue is 42743.05 where the sum is 42743.0549.
- **Problem:** `original/solution/solve.sh` L516-517: The cohort table rounds cohort_revenue and avg_order_value. It also builds the zero-activity cohort grid, 78 rows. The port accepts the grid as a reading (expected_alternatives), but those files differ from this table in all 78 rows, because every cohort's size differs (line 450). So differs_from_gold compares it with the main expected file, where the 65 grid rows are extra. Its other differences are readings the port accepts (our review, 2026-11-25): a DOUBLE priority_score, and PERCENT_RANK ties broken by customer_id, which leaves rfm_segments equal to the accepted tie-broken file. Neither rfm_segments nor rpt_customer_recommendations is listed.
- **Why not used:** contradicts instruction.md L121: "| pct_of_total | Percentage of total customers (2 decimals) |"; contradicts instruction.md L122: "| total_revenue | Sum of total_spent |"; contradicts instruction.md L192: "| cohort_month | First order month (YYYY-MM format) |"; contradicts instruction.md L197: "| cohort_revenue | Total revenue from retained customers in this period |"; contradicts instruction.md L198: "| avg_order_value | Average order value for this cohort-period |".

## C3 (T1)

The instruction leaves open whether cohort periods without orders are listed (its periods are '0, 1, 2, ... months after cohort month' before 2025-01-01, and retained customers are 'Customers who ordered in this period'), and the port accepts both readings (our review, 2026-11-25). For listed periods without activity it does not say what cohort_revenue holds. Native's test_cohort_revenue_non_negative calls float() on every cohort_revenue, so a NULL there fails natively, and native's code is not overlaid (PORTING rule 5). So that agents are not failed for a choice the instruction never states, one line was added to the cohort table's constraints (our review, 2026-11-25): '- If you include cohort periods with no activity, their cohort_revenue is 0, not NULL.' A NULL revenue in listed periods stays a negative case (cohort-grid-revenue-null-aov-0, cohort-grid-revenue-null-aov-null); avg_order_value may be 0 or NULL there. Only lines are added (evidence/instruction/t1.json).

## C4 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 30 of the T1 overlay); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-0cbaf4f4ec834e0e`; archive `deb__dbt-rfm-customer-segmentation-2--next-v2-0cbaf4f4ec834e0e.tar.gz` (sha256 3d53ee68ea61). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 c6ed196dc3b2, verifier `next-v2-verifier-a32771c7829d`): 26 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 7915029e34ce), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-eb4b4a9492e9ca47`; archive `deb__dbt-rfm-customer-segmentation-2--next-v2-eb4b4a9492e9ca47.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/checks.py` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L54: one sentence names the order amount as the orders' GRAND_TOTAL as stored, summed with no currency conversion (not SUBTOTAL or NET_REVENUE), as the reference and its expected rows already do; answers using another amount or a conversion are still rejected, now on a stated rule.

L54 gains one sentence: "Order amounts (total_spent, the quarterly spend and cohort_revenue) are the orders' GRAND_TOTAL as stored, summed with no currency conversion (not SUBTOTAL or NET_REVENUE)." No line said which amount the sums use: ORDERS holds GRAND_TOTAL, SUBTOTAL and NET_REVENUE; SUBTOTAL differs from GRAND_TOTAL on all 1711 valid orders and NET_REVENUE on 1674, and 898 valid orders are in one of six currencies other than USD. The reference and its expected rows already sum GRAND_TOTAL as stored: rebuilt from the start data, the reference matches all four expected files, while SUBTOTAL changes 371 customers in rfm_segments, all 13 cohort-period rows, all 5 segments of the summary and 302 of the 371 recommendations, and NET_REVENUE or a conversion by EXCHANGE_RATE changes all four tables too. Such answers are still rejected, now on a stated rule. No expected file, check or tolerance changes.

### v2.1-4 (V2)

`tests/next-v2/checks.py`: the sources rule cites L52, the sentence it quotes, instead of the blank L51; no verdict changes.

The sources rule cited instruction line 51, a blank line; the sentence it quotes, which asks for the orders source to reference the orders table, is line 52. Only the line number changes: the rule, its checks and every verdict stay the same.
