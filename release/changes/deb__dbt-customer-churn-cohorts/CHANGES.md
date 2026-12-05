# Changes in next-v2: deb__dbt-customer-churn-cohorts

Base: original original-f9a4188c3d3987a5 (tree f9a4188c3d39). change.json sha256 f61902b935e5. v2.1: task version `next-v2-a80c481680579b36`, archive `deb__dbt-customer-churn-cohorts--next-v2-a80c481680579b36.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | T1 | instruction.md |
| C4 | E1 | instruction.md |
| C5 | V2 | verifier/cases/cohort-month-date, verifier/cases/first-amount-unmatched-join |

## C1 (V2)

Port of the validated audit (phase4-customer4-fixed-input-v2, sealed-v2; the phase-4 review record; contract phase4-review-v1/pipeline/reviews/dbt-customer-churn-cohorts/sealed-v2/contract.json 14bda04db4...; code scripts/phase4_deb_recompute_v2.py 507b99693675... (cohorts(), compare_outputs(), nearest()), scripts/phase4_customer4_review_v3.py f27568b4f922... (policy()) and validation/deb/dbt-customer-cohort-retention/phase4_v1/review_support_v3.py 3c3f6635e71d... (raw_rows(), workflow())) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from the audited cohorts(), copied unchanged, over its four raw inputs (every historical customer-key mapping joined to existing dates, SALE_KEY grain, the signed signup lag, reference date 2024-12-31): 774 customers in customer_cohorts and customer_clv, 1632 cohort periods in cohort_retention. The port compares the three marts in main by customer_id and (cohort_month, period_number): not NULL, kinds from the expected values, an integer-valued column in any numeric type (the instruction declares no column types, so values only: our review's type rule, 2026-11-25; the audit's INTEGER rule came from its kinds), extra columns allowed, a table or a view; rounded values the exact rounding off ties and either neighbour at an exact halfway tie, with predicted_clv_12m and customer_tier following the displayed monthly_revenue_rate and churn_probability (ties.json). checks.py: the five required models at their required paths, built successfully. Readings decided by our review (2026-11-25, report 7): signup_to_first_purchase_days is the signed lag, which a T1 sentence now states (change C3), and the oracle's clamp at 0 is a negative case; customer_clv has two accepted readings (expected_alternatives): the 45 undated sales of 43 customers with a cohort left out, as cohorts() does, or counted in total_transactions and total_revenue with the dated sales still setting lifespan and recency; customers whose only sales are undated and sales with no customer stay out in both, and each reading's ties are scoped to its own expected file. The rebuild runs the five models twice (PORTING rule 6: the instruction requires idempotent models). Dropped as moot in next-v2: the backend-echo check (DB_TYPE is pinned to duckdb), the capture hashes and the repeat and process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1). Column labels case-insensitive (3c). No wall-clock columns. The profile path and DBT_PROFILES_DIR literals are dropped too: the rebuild runs the agent's own project profiles.yml, which must work and land the deliverables in /app/database/retail.duckdb. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named retail_dw_master (line 35). Cases: 13/13 as expected at --cpus 1 and normal load (highest 1-minute load 61.42 on 64 cores), Harbor's oracle included; each of the 6 negatives failed where its expect_failed names. Native alone scored 1 on 6 of them (clv-model-off-required-path, downstream-contradicts-tie-choice, lifespan-without-plus-one, profile-name-wrong, retention-rate-truncated, signup-lag-clamped-at-0); the added layer scores each 0. Harbor's oracle now runs the validated reference submission (C2). Equivalent cases besides the witness: decimal-half-up-rounding (the other neighbour at every tie, followed downstream), clv-view-extra-column, profile-target-from-env-var (the documented env_var form; the target keeps the name dev, since the reference project's generate_schema_name sends a target named prod to its own domain schemas), clv-counts-undated-sales (the second customer_clv reading) and counts-double (total_transactions as DOUBLE holding the same integral counts: values only). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C5 (2026-12-02) the verifier has 2 more cases than the recorded run; C5 says which and why.

## C2 (T2)

The shipped solution/solve.sh contradicts the instruction (evidence/solution/base-oracle-diff.json; report 7): (a) customer_cohorts keeps 164 of 774 customers: it takes min(transaction_date) and min(transaction_id) separately and inner-joins on both, so a customer whose smallest transaction id is not on their first day is dropped, while the instruction puts every customer with transactions in a cohort; (c) cohort_retention lists only the periods with activity (1174 rows, 480 of the 1632 expected periods missing) against 'Generate periods from 0 up to the maximum observed period for each cohort', and adds 22 rows with a NULL period_number from the undated sales, against period_number 'integer, starting at 0'. It also clamps signup_to_first_purchase_days at 0, where the instruction's lag is signed (656 of the 774 customers bought before signing up; change C3 states it). Our review's rule 2 (2026-11-25): when the oracle is the one that is wrong, replace solution/ with the validated reference. solution/ is that submission, unchanged: the phase4-blind-v1 authored files and recorded commands from the qualifying audit-rebuild request (provenance in evidence/solution/provenance.json: request d310750ab3fc..., both trials (VPXrrS6, nrtB2HX) with native 1, the audit record). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (40ca167c474c); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:cohort_retention, deliverables:customer_clv, deliverables:customer_cohorts).
  - `main.customer_cohorts`: 731 of 774 gold rows differ (121 cells; the original has 164 rows).
    - customer_id = "07d92e00-1049-4b64-8001-0ed90eeffd80": `signup_to_first_purchase_days` is 0 in the original, -716 in gold.
    - customer_id = "36dfb7e7-42b6-4486-ab6d-85f25f1dcc04": `(row)` is "absent" in the original, "present" in gold.
    - customer_id = "85e8c62d-e9f9-4af0-a36b-421db9f1f068": `(row)` is "absent" in the original, "present" in gold.
  - `main.cohort_retention`: 502 of 1632 gold rows differ (0 cells; the original has 1174 rows).
    - cohort_month = "2020-04", period_number = "51": `(row)` is "absent" in the original, "present" in gold.
    - cohort_month = "2020-12", period_number = "2": `(row)` is "absent" in the original, "present" in gold.
    - cohort_month = "2020-08", period_number = "6": `(row)` is "absent" in the original, "present" in gold.
  - `main.customer_clv`: 3 of 774 gold rows differ (0 cells; the original has 777 rows).
    - customer_id = "413572c5-c4fc-42ed-bef0-5220b618259d": `(row)` is "present" in the original, "absent" in gold.
    - customer_id = "f7e90438-e0a0-4ab5-a2a9-76da0f661d0b": `(row)` is "present" in the original, "absent" in gold.
    - customer_id = NULL: `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L130-145: customer_cohorts takes min(transaction_date) and min(transaction_id) separately (lines 130-131) and inner-joins the transactions on both (lines 142-145). A customer whose smallest transaction id is not on their first day is dropped, so it keeps 164 of 774 customers.
- **Problem:** `original/solution/solve.sh` L240-246: cohort_retention counts activity only in the periods that have some (period_activity), so 480 of the 1632 expected periods are missing.
- **Problem:** `original/solution/solve.sh` L221-224: Its period_number comes from each sale's date, so the undated sales add 22 rows with a NULL period_number.
- **Problem:** `original/solution/solve.sh` L169-171: It clamps signup_to_first_purchase_days at 0 (greatest(0, ...)): 121 of the 164 customers it keeps get 0 where gold has a negative lag (656 of gold's 774 customers bought before signing up). The base text leaves this open (line 93 states no clamp); change C3's T1 sentence now states the signed lag.
- **Problem:** `original/solution/solve.sh` L96-97: int_analytics__fact_sales left-joins DIM_CUSTOMER and DIM_DATE, so it keeps the sales with no customer and the sales whose DATE_KEY has no date, and customer_clv (line 349) counts them. The 45 undated sales of 43 customers enter total_transactions and total_revenue, so 43 rows of the main expected file differ in each (the port accepts that reading through its alternative file customer_clv__undated_sales_counted). Three rows appear that neither reading has (one with a NULL customer_id): both readings leave out the sales with no customer and the customers whose only sales are undated.
- **Why not used:** contradicts instruction.md L101: "- `period_number` - months since cohort month (integer, starting at 0)"; contradicts instruction.md L130: "- A customer's cohort is determined by the **month of their first transaction**."; contradicts instruction.md L138: "- Generate periods from 0 up to the maximum observed period for each cohort."; the instruction leaves this open; gold follows the validated audit's signed lag for signup_to_first_purchase_days (our decision of 2026-12-01); change C3's T1 sentence now states it.

## C3 (T1)

The instruction gives signup_to_first_purchase_days as 'days between signup and first purchase (integer, 0 if same day)' and states no clamp. The validated audit computes the signed lag; the shipped oracle clamped it at 0, which on this data turns 656 of the 774 values into 0 (every customer whose first purchase came before signup). On our review's decision (2026-11-25, report 7 (b)), the signed lag is the reading, and one sentence was added after customer_cohorts' column list so that agents are not left to guess: '`signup_to_first_purchase_days` is the signed number of days from signup to first purchase: negative when the first purchase came before signup, 0 if on the same day.' The clamp stays a negative case (signup-lag-clamped-at-0). Only lines are added (evidence/instruction/t1.json); the column name is in backticks, as the instruction writes column names.

## C4 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 36 of the T1 overlay); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C5 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-customer-churn-cohorts.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: cohort-month-date (cohort_month as the DATE date_trunc('month', first transaction date) instead of the 'YYYY-MM' text, in customer_cohorts and so in cohort_retention and customer_clv, which read it; expect_failed native, deliverables:customer_cohorts, deliverables:cohort_retention, deliverables:customer_clv: self-test reward 0, native 0.0); first-amount-unmatched-join (first_transaction_amount from a LEFT JOIN that pairs the customer's first date with their smallest sale_key taken separately (the shipped oracle's pairing); expect_failed native, deliverables:customer_cohorts: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-0dca60292b410c83`; archive `deb__dbt-customer-churn-cohorts--next-v2-0dca60292b410c83.tar.gz` (sha256 3f734f05acc9). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 212fb259e9be, verifier `next-v2-verifier-a32771c7829d`): 21 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 1f842969d75c), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a80c481680579b36`; archive `deb__dbt-customer-churn-cohorts--next-v2-a80c481680579b36.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 3 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/expected/cohort_retention__empty_counts_null.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/expected/cohort_retention__empty_sums_counts_null.jsonl` |
| v2.1-6 | V2 | `tests/next-v2/expected/cohort_retention__empty_sums_null.jsonl` |
| v2.1-7 | V2 | `tests/next-v2/task.json` |
| v2.1-8 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L37: one sentence asks to leave the installed dbt packages in place, since the task's tests run dbt without installing them.

These tasks' own tests run dbt without installing packages, so an answer that removes the installed packages, for example with dbt clean, fails them. The instruction now says to leave the installed dbt packages in place.

### v2.1-4 (V2)

`tests/next-v2/expected/cohort_retention__empty_counts_null.jsonl` (new): cohort_retention's reference rows with active_customers, retained_customers and retention_rate NULL on the 480 periods without activity.

L104 and L105 define active_customers and retained_customers as counts of the period's customers, and L138 adds 480 periods without any activity. No line says whether a count over no customers is 0, as in the reference, or NULL, which a per-period count joined to the generated periods gives; the original tests do not check these periods. Empty counts take 0 or NULL, one form for all the counts of a table, and the columns computed from them follow: retention_rate, active_customers / cohort_size (L106), is NULL there. This file is the NULL form of the counts, with period_revenue 0.

### v2.1-5 (V2)

`tests/next-v2/expected/cohort_retention__empty_sums_counts_null.jsonl` (new): cohort_retention's reference rows with the counts, retention_rate and period_revenue NULL on the periods without activity.

The NULL forms of the empty sum (period_revenue) and of the empty counts are independent choices, so the table takes all four combinations. This file is both NULL forms together.

### v2.1-6 (V2)

`tests/next-v2/expected/cohort_retention__empty_sums_null.jsonl` (new): cohort_retention's reference rows with period_revenue NULL on the 480 periods without activity.

L138 generates every period from 0 to the cohort's last observed period, so 480 periods have no transactions, and L107 defines period_revenue as the total revenue in the period. No line says whether the total of an empty period is 0, as in the reference, or NULL, which is what SUM gives when the generated periods are joined to the activity, and the original tests only check that the column exists. This file is the NULL form. cumulative_revenue does not change: on those periods it carries the earlier total in either form.

### v2.1-7 (V2)

`tests/next-v2/task.json`: cohort_retention also accepts period_revenue NULL, instead of 0, on the periods without activity; the reference passes as before.

cohort_retention now accepts period_revenue on the periods without activity as 0 (the reference, tried first, passes as before) or as NULL, one form for all of them. An answer that mixes 0 and NULL across those periods, leaves cumulative_revenue NULL there, or gives NULL for a period with activity is still rejected. An agent answer that wrote NULL there now differs only in retained_customers, a stated column, and is still rejected.

### v2.1-8 (V2)

`tests/next-v2/task.json`: cohort_retention also accepts active_customers, retained_customers and retention_rate NULL, instead of 0, on the periods without activity, alone or with period_revenue NULL; the reference passes as before.

cohort_retention now accepts, on the 480 periods without activity, its empty counts as 0 or NULL and its empty sum as 0 or NULL, in any of the four combinations; within each kind the form is one for the whole table, and retention_rate follows active_customers. The reference passes as before. An answer that makes one count NULL and the other 0, mixes the forms across periods, keeps retention_rate 0 beside a NULL count, or leaves retained_customers NULL on active periods where nobody was retained is still rejected.
