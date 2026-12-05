# Changes in next-v2: deb__dbt-customer-cltv-forecasting

Base: next-v1-archive next-v1-6a7350aea7344098 (tree ff1d57153922). change.json sha256 6ead7e0fa728. v2.1: task version `next-v2-a7f94738c83a9db3`, archive `deb__dbt-customer-cltv-forecasting--next-v2-a7f94738c83a9db3.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | E1 | instruction.md |
| C4 | V2 | verifier/cases/avg-order-value-one-place, verifier/cases/null-customer-kept |

## C1 (V2)

Port of the validated audit (phase4-review-v1/customer contract-v1, category patched_pass; the phase-4 review record; code validation/deb/dbt-customer-cltv-forecasting/phase4_v1/audit_v1.py 6f205aa46602..., run by the customer family's run_components_v6.py with review_support_v4.py workflow()) to the next-v2 added layer, so the reward is native AND audit. Expected rows (157 customers) come from the audited derive(), copied unchanged, over its raw input main.int_sales__orders_enriched (a start relation); the projection equals the audited capture byte for byte (8a74457382ed...). The audit's money values are the nearest cent, both cents at an exact half-cent tie; the port writes the exact value for round_places 2 (PORTING rule 3), which accepts exactly those values (17 avg_order_value ties, 1 each in forecast_3m and forecast_6m). The port compares analytics.rpt_customer_cltv_forecast by customer_id with all 9 columns NOT NULL, the declared types by family and scale, not width (our review's type rule, 2026-11-25; lines 23-31: any string type, DATE, any integer type for the two INTEGER counts, and a DECIMAL of scale 2 at any precision for the five DECIMAL(18,2) money columns; the audit required the exact types) and a TABLE, extra columns allowed; checks.py requires the model built successfully. Native accepts a DOUBLE avg_order_value, a view and a 6-month window that includes the as-of month; each now scores 0. db_type_first and the literal profile check (database path, DBT_PROFILES_DIR) are dropped (DB_TYPE is pinned to duckdb; the rebuild runs the agent's own profiles.yml); the reconciliation total follows from exact per-row revenue. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the deliverable's lineage reads main.int_sales__orders_enriched (lines 3, 7). Not enforced: DATEDIFF (line 98) and CAST() instead of :: (line 97), which the instruction gives as backend-portability advice ("compatible with both"); DB_TYPE is pinned to duckdb, so they are moot like db_type_first (our review, 2026-11-25). The audit scored DATEDIFF (seal_candidate_v1 required_sql_form); that rule is dropped, and equivalent DuckDB date arithmetic passes. No wall-clock columns. Cases: 11/11 as expected at --cpus 1 and normal load (highest 1-minute load 49.74 on 64 cores), Harbor's oracle included; each of the 6 negatives failed where its expect_failed names. Native alone scored 1 on 6 of them (aov-scale-4, avg-order-value-double, forecast-as-view, int_sales__orders_enriched-inlined-not-read, order-count-double, window-includes-as-of-month); the added layer scores each 0. Harbor's oracle now runs the validated reference submission (C2). New since the first record: int_sales__orders_enriched-inlined-not-read (the same values from the view's two staging relations; 0, reads rule), date-arithmetic-without-datediff (DuckDB date subtraction in place of DATEDIFF; 1), and, with the type rule, widths-differ (a DECIMAL(38,2) revenue and a BIGINT count; 1), aov-scale-4 (a DECIMAL(18,4) avg_order_value holding the same cents; 0) and order-count-double (0). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C4 (2026-12-02) the verifier has 2 more cases than the recorded run; C4 says which and why.

## C2 (T2)

The shipped solution/solve.sh contradicts the instruction, so Harbor's oracle scored 0 under the ported verifier (native 1). Its line 211 rounds the average to cents before it is multiplied: ROUND(SUM(monthly_revenue) / COUNT(DISTINCT month_start), 2) AS avg_monthly_revenue. The instruction's formula has no intermediate rounding: forecast_Nm_revenue = current_lifetime_revenue + N * avg_monthly_revenue with avg_monthly_revenue = SUM(monthly_revenue) / COUNT(DISTINCT months), and only the output fields are DECIMAL(18,2). So 3 of 157 customers' forecasts move by 1 to 6 cents, beyond the half-cent tolerance (evidence/solution/base-oracle-diff.json). Our review confirmed (2026-11-25): replace the oracle with the validated reference. solution/ is that submission, unchanged: the phase4-blind-v1 authored files and recorded command from the qualifying audit-rebuild request (provenance in evidence/solution/provenance.json: request, both trials with native 1, the audit record). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (ae4bf3b4b8cf); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:rpt_customer_cltv_forecast).
  - `analytics.rpt_customer_cltv_forecast`: 3 of 157 gold rows differ (9 cells; the original has 157 rows).
    - customer_id = "05e238d5-82ac-4683-baa3-b649026efd25": `forecast_3m_revenue` is "19698.15" in the original, "19698.16" in gold.
    - customer_id = "05e238d5-82ac-4683-baa3-b649026efd25": `forecast_6m_revenue` is "20053.17" in the original, "20053.19" in gold.
    - customer_id = "05e238d5-82ac-4683-baa3-b649026efd25": `forecast_12m_revenue` is "20763.21" in the original, "20763.25" in gold.
- **Problem:** `original/solution/solve.sh` L210-212: It rounds the monthly average to cents before multiplying it: ROUND(SUM(monthly_revenue) / COUNT(DISTINCT month_start), 2) as avg_monthly_revenue. The forecasts then add N times the rounded average, so 3 of 157 customers' forecasts move by 1 to 6 cents, beyond the half-cent tolerance.
- **Why not used:** contradicts instruction.md L39: "  - `avg_monthly_revenue = SUM(monthly_revenue) / COUNT(DISTINCT months)` where months are in the 6-month window"; contradicts instruction.md L42: "  - `forecast_3m_revenue = current_lifetime_revenue + 3 * avg_monthly_revenue`"; contradicts instruction.md L43: "  - `forecast_6m_revenue = current_lifetime_revenue + 6 * avg_monthly_revenue`"; contradicts instruction.md L44: "  - `forecast_12m_revenue = current_lifetime_revenue + 12 * avg_monthly_revenue`".

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 79 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C4 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-customer-cltv-forecasting.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: avg-order-value-one-place (avg_order_value rounded to 1 place (still typed DECIMAL(18,2)); expect_failed native, deliverables:rpt_customer_cltv_forecast: self-test reward 0, native 0.0); null-customer-kept (the customer filter dropped from valid_orders; expect_failed native, deliverables:rpt_customer_cltv_forecast: self-test reward 0, native 0.0). The C1 form exists in this data, so the flag's condition holds: 40 valid orders (not cancelled, dated, on or before the latest order date) with a NULL customer_id (a read-only probe of the image's database, research/review-rules-deep/probe/c_probe.py). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-b8e471dc356a8e49`; archive `deb__dbt-customer-cltv-forecasting--next-v2-b8e471dc356a8e49.tar.gz` (sha256 608970790e0d). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time); `allow_internet = true` removed under `[environment]`: the task uses DuckDB only and needs no network; deploy sets network_mode (tools/deploy_task.py, LAYOUT 3.3), which an allow_internet flag would only contradict.
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 83c56116aefc, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 ac55f0dd09b0), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a7f94738c83a9db3`; archive `deb__dbt-customer-cltv-forecasting--next-v2-a7f94738c83a9db3.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/rpt_customer_cltv_forecast__empty_counts_null.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/rpt_customer_cltv_forecast__empty_counts_null.jsonl` (new): rpt_customer_cltv_forecast's reference rows with current_order_count NULL for the 4 customers whose rows carry no order_id.

current_order_count counts distinct order_id over the customer's kept rows (line 26); for 4 customers whose kept rows all lack an order_id it counts nothing. No line states whether that count is 0, as in the reference, or NULL, and the original tests accept either. This file is the NULL form; avg_order_value (line 27) does not change, since GREATEST(NULL, 1) is 1 in DuckDB.

### v2.1-4 (V2)

`tests/next-v2/task.json`: rpt_customer_cltv_forecast also accepts current_order_count NULL for customers whose rows carry no order_id (the column is no longer required non-NULL; a NULL elsewhere still fails); the reference passes as before.

rpt_customer_cltv_forecast now also accepts current_order_count NULL, instead of 0, for the 4 customers whose kept rows have no order_id. No line requires that count to be non-NULL, so the column leaves the table's not-NULL list; a NULL on any other row still fails the comparison, and the reference passes as before.
