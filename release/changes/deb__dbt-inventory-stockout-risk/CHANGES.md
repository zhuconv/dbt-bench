# Changes in next-v2: deb__dbt-inventory-stockout-risk

Base: next-v1-archive next-v1-1099cb4f2e1daaa2 (tree c1a5c8126868). change.json sha256 02e33a56a87b. v2.1: task version `next-v2-60b6584cf00e72af`, archive `deb__dbt-inventory-stockout-risk--next-v2-60b6584cf00e72af.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | T1 | instruction.md |
| C4 | E1 | instruction.md |
| C5 | T1, V2 | instruction.md, verifier/port.json, verifier/cases/ratio-and-days-rounded-4 |
| C6 | V2 | verifier/cases/product-name-null |

## C1 (V2)

Port of the validated audit (phase3_v1, checker dbt-inventory-stockout-risk-phase3-v1, category agree; audit-overlay.json bde64dafbe68..., contract.json 34c503253661...; code phase3_v1/check_v1.py 24590dafb577... with policy-v1.json e873da9fcced..., engine phase3-review-v1/shared_projects/deb-batch03-v1/batch03_audit_v6.py 224a014e0120... with derive_stockout_v1.py 8a1160ecd627... and stability_comparison_v1.py 510efcb13a11...; record root-control-v1/ready/deb__dbt-inventory-stockout-risk/record.json 7e745d62154e...) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from derive_stockout_v1.calc(), copied unchanged, with the audit's default policy, over SELECT * of the ten source tables; each equals byte for byte the audited capture of trial aryBfh4 (hook-initial-00, capture.json 6b73a382a189...). The rules:
- stg_orders_clean: the order lines of orders that are not CANCELLED and have an ordered_at, with a positive quantity (lines 93-98).
- int_sales_velocity: one row per variant with clean orders (line 116). The 7, 30 and 90 calendar days end at MAX(order_date), 2024-12-31 (lines 117-121). Averages are over n days, NULL without sales; then the ratio and the trend thresholds (lines 122-127), and sample standard deviations and continuous percentiles over the days with sales (lines 129-133).
- int_lead_time_calculations: one row per inventory position (line 156). The lead time is the reorder rule's first, then the mean lead time of RECEIVED or COMPLETED purchase orders ordered in the 180 days ending at the latest purchase-order date (2025-12-31), using the receipt else the expected date, then 14; it is clamped to 1..365. Also the purchase-order sample SD, min and max, safety stock from the rule else 7, and the multiplier 1.5 (lines 157-167).
- fct_stockout_risk: one row per position with the inventory rows summed (line 186; 404 positions have several). Names come from the dimensions with the COALESCE defaults (line 261); then the safety, reorder and days metrics, and the risk classes and actions in the listed precedence (lines 187-214).

That gives 3248, 1053, 2102 and 2102 rows; the risk classes are NO_RISK 1982, LOW 110, CRITICAL 9 and MEDIUM 1.
- PO window: every purchase order is from 2025 and the orders end in 2024, so line 117's reference date for the sales windows (MAX(order_date)) would leave line 159's 180-day purchase-order window empty if read across to it. The audit anchors it at the latest purchase-order date, and the shipped oracle does too (its int_lead_time_calculations matches the expected rows in every cell).
- Types (our review's type rule, 2026-11-25): every column's declared type by family (lines 101-107, 136-147, 169-177, 216-244). The audit's tolerances are unchanged: abs and rel 1e-12 on its 19 named derived columns, exact elsewhere.
- checks.py: the four models at their stated paths, built (lines 88, 111, 151, 181). The mart's 28 listed columns appear in order, other columns allowed (line 216, the audit's ordered subsequence). product_name, left out of the row comparison, must be the source name exactly; for the 23 positions whose product the sources lack a name for, any non-empty string passes (the audit's default policy; line 261 leaves the default open).
- Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile inventory_stockout_risk, type duckdb, schema analytics and the path of $DUCKDB_PATH (lines 36, 41, 81); no schema or +schema key in dbt_project.yml (line 82); no custom schema on the four models (line 82); and int_sales_velocity's lineage calls neither CURRENT_DATE nor today() (line 117, a stated requirement the audit did not check).
- The int_ models are materialized as tables (line 280), and the rebuild runs the four models with their ancestors twice (lines 271, 275: reruns are idempotent).
- One rule cannot show on this data, so it has no negative: line 200's third CRITICAL clause. Every position inside its lead-time window is already CRITICAL by the first two clauses, so a case without it (critical-without-volatility, run once) left every row unchanged.
- Dropped as moot in next-v2: the backend-echo check (line 14); capture hashes; the project root and DBT_PROFILES_DIR literals (line 37: project mode runs the agent's own profiles.yml).
- Dropped as not stated: the audit's declared_sources (some model reads a declared source).

Cases: 37/37 as expected at --cpus 1 and normal load in the 3 groups of the final re-check (our review's plan, 2026-12-02; pilot out/recheck/deb__dbt-inventory-stockout-risk/pilot-2, image next-v2-deb-schema-case-1a9dae9cbfb3 (x86_64 build); highest 1-minute load 59.87 on 64 cores), Harbor's oracle included; each of the 29 negatives failed where its expect_failed names. Native alone scored 1 on 24 of them (available-double, cancelled-orders-kept, columns-reordered, current-date-filter, eight-day-week, inert-schema-key, inventory-not-summed, lead-as-view, lead-default-30, model-config-schema, nonpositive-lines-kept, order-ts-timestamptz, percentile-disc, po-lead-before-rule, po-window-365, population-stddev, product-default-empty, product-name-upper, profile-renamed, quantity-double, reorder-days-always, safety-default-5, stg-incremental-appends, velocity-decimal); the added layer scores each 0. Harbor's oracle runs solution/, the validated reference submission (T2: the shipped solve.sh fails the port, see the solution reason); the witness is the same submission. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as extra:column_order or project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). This record is that re-check: it ran the verifier as C5, C6 (2026-12-02) left it; each says what changed and why.

## C2 (T2)

The shipped solution/solve.sh contradicts the instruction in two ways. The base oracle's diff (evidence/solution/base-oracle-diff.json, the shipped solve.sh run in the task image) shows its int_sales_velocity and fct_stockout_risk differing from the expected rows, while its stg_orders_clean and int_lead_time_calculations match.
(1) Windows: its averages take order_date >= reference date - INTERVAL 'n days' over n days (avg_daily_sales_7d sums 8 calendar days and divides by 7). Lines 119-121 say the last 7, 30 and 90 days relative to the reference date, the n days ending at MAX(order_date), as the audit derived them; the port's eight-day-week negative tests this. Its 30-day statistics and its 90-day population take the same n+1 days.
(2) Inventory: where INVENTORY.INVENTORY_LEVELS holds several rows for a (variant, warehouse) position (404 positions), it keeps one arbitrary row (ROW_NUMBER() OVER (PARTITION BY VARIANT_ID, WAREHOUSE_ID ORDER BY VARIANT_ID, WAREHOUSE_ID) = 1). Line 51 gives inventory levels by variant and location, and line 186 one row per position, so the audit sums the rows: quantity_on_hand differs in 364 positions (e.g. 437.00 against 807.00), quantity_available in 363 and quantity_incoming in 137.
Its int_sales_velocity also lists only the 166 variants with sales in its 91-day window, against the 1053 variants with orders; the instruction's one row per variant_id (line 116) has no recency condition, and (1) and (2) decide the oracle on their own.
As PORTING's weekly-sales-growth example and our review's oracle rule (the oracle is wrong, so solution/ becomes the validated reference) direct, solution/ is the validated reference submission, unchanged. It holds the phase3-blind-v1 authored files (dbt_project.yml 2033a329a7c2..., macros/list_relations_without_caching.sql f3bfed5c1466..., models/intermediate/int_lead_time_calculations.sql 3fb57959f997..., models/intermediate/int_sales_velocity.sql 20361d44c636..., models/marts/operations/fct_stockout_risk.sql 0835165afbe5..., models/staging/_sources.yml e3d20492a9de..., models/staging/stg_orders_clean.sql 5d7be88f09dd..., profiles.yml 3a86159781b1...) and the recorded commands (dbt run, twice) from the qualifying audit-rebuild request 22b55c7bfd89... (provenance in evidence/solution/provenance.json: the request, both trials (aryBfh4, tffworL) with native 1, the audit record 7e745d62154e...). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It is also the port's witness. It runs as the oracle case in evidence/verifier/cases-summary-1.json and scores 1. The oracle's run cited here is part of C1's record from the final re-check (2026-12-02). The earlier run's summary (cases-summary.json), which this entry cited until that record removed it, is kept under out/superseded-evidence/deb__dbt-inventory-stockout-risk-rerecord-1202/, with the earlier provenance.json, whose x86_replay named it (our review, 2026-12-02; research/review-rules-deep/rulings-20261202-h.md and -i.md).

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (316c037bf4fe); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:fct_stockout_risk, deliverables:int_sales_velocity).
  - `analytics.int_sales_velocity`: 947 of 1053 gold rows differ (139 cells; the original has 166 rows).
    - variant_id = "0337a941-30d1-4781-811b-0993a0d272b3": `sales_velocity_ratio` is 0.0 in the original, NULL in gold.
    - variant_id = "0337a941-30d1-4781-811b-0993a0d272b3": `trend_direction` is "DECELERATING" in the original, NULL in gold.
    - variant_id = "152a97f6-70a8-42f9-b552-a96b2a9facc0": `avg_daily_sales_30d` is 0.03333333333333333 in the original, NULL in gold.
  - `analytics.fct_stockout_risk`: 449 of 2102 gold rows differ (1133 cells; the original has 2102 rows).
    - sku = "SKU00000037", warehouse_name = "Forchheim Distribution Center": `sales_velocity_ratio` is 0.0 in the original, NULL in gold.
    - sku = "SKU00000037", warehouse_name = "Forchheim Distribution Center": `trend_direction` is "DECELERATING" in the original, NULL in gold.
    - sku = "SKU00000120", warehouse_name = "Forchheim Distribution Center": `quantity_on_hand` is "437.00" in the original, "807.00" in gold.
- **Problem:** `original/solution/solve.sh` L197-202: int_sales_velocity: each n-day average sums the days with order_date >= MAX(order_date) - INTERVAL 'n days' and divides by n. That window holds n + 1 calendar days, so avg_daily_sales_7d sums 8 days and divides by 7. The 30-day statistics (line 240) and the 90-day population (lines 189 and 255) take the same n + 1 days.
- **Problem:** `original/solution/solve.sh` L189: int_sales_velocity reads only the orders inside that window, so it lists 166 variants against the 1053 with orders.
- **Problem:** `original/solution/solve.sh` L631: fct_stockout_risk: where INVENTORY.INVENTORY_LEVELS holds several rows for one (variant, warehouse) position (404 positions), it keeps one by ROW_NUMBER() OVER (PARTITION BY VARIANT_ID, WAREHOUSE_ID ORDER BY VARIANT_ID, WAREHOUSE_ID) = 1. That order leaves the row undefined, and it is not their sum. quantity_on_hand differs at 364 of the 2102 positions, quantity_available at 363 and quantity_incoming at 137.
- **Why not used:** contradicts instruction.md L116: "- One row per `variant_id` (not per warehouse)"; contradicts instruction.md L117: "- Use `MAX(order_date)` from the orders data as the reference date for all time-based calculations (do NOT use `CURRENT_DATE`)"; contradicts instruction.md L118: "- Calculate average daily sales for multiple periods (relative to the reference date):"; contradicts instruction.md L119: "  - `avg_daily_sales_7d`: Average over last 7 days"; contradicts instruction.md L120: "  - `avg_daily_sales_30d`: Average over last 30 days"; contradicts instruction.md L121: "  - `avg_daily_sales_90d`: Average over last 90 days"; the instruction leaves this open; gold follows the validated audit's reading, the sum of a position's INVENTORY_LEVELS rows (our decision of 2026-12-01).

## C3 (T1)

Line 10 names `/app/dbt_transforms` as the reference transforms, a directory the task image does not have (our review, 2026-12-01): /app holds only database, dbt_models_duckdb and dbt_models_snowflake in next-v2-deb-schema-case-1a9dae9cbfb3 (x86_64 build), the image the port records on since C1's re-record from the final re-check (2026-12-02; evidence/verifier/app_dirs-1a9dae9cbfb3.json, one container with --network none); the same holds in next-v2-deb-schema-case-e18e3b4db1f5 (x86_64 build), the earlier record's image (evidence/verifier/app_dirs.json). Both tags are x86 builds of the image task.toml names, images/next-v1-deb-schema-case-2f71523cecf2.sif (our review, 2026-12-02; research/review-rules-deep/rulings-20261202-j.md). The reference dbt projects are /app/dbt_models_duckdb and /app/dbt_models_snowflake, which line 14 already names. The line is replaced one for one with the wording our review sent on 2026-12-01, byte-equal to line 10 of our review's order-fulfillment-metrics (C2) and our review's customer-order-analytics (C1) overlays, as our review confirmed for our review on 2026-12-01 (line sha256 3a200174f025..., no trailing space): "- Reference transforms: `/app/dbt_models_duckdb` and `/app/dbt_models_snowflake` (read-only, for reference)". No other line changes (evidence/instruction/t1.json lists the old and new line), and no rule the verifier enforces depends on it.

## C4 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 37 of the T1 overlay); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C5 (T1, V2)

A5 of our review's review-rules pass (our review's checklist research/recheck/review-rules-checklist.md (6eee60018955)), as our review settled it and our review approved (2026-12-02; verbatim in research/review-rules-deep/rulings-20261202-b.md, messages 1-3). Native checks four derived DOUBLE columns of fct_stockout_risk against their formulas over the row's own columns, within 0.0001 (tests/test_outputs.py L338-353 sales_velocity_ratio, L391-401 safety_stock_quantity, L405-417 reorder_point, L428-440 days_until_stockout), and compares no cell with a source value; the port (the audit's DOUBLE contract) took only the unrounded values (abs and rel 1e-12). Gold check, our review's method: each column rounded to 4 places, the coarsest form native accepts, and the cells that follow recomputed by the instruction's rules, which reproduce gold on all 2102 rows (research/review-rules-deep/a5-isolate.json, a5-gold-check.json, a5-int-check.json; evidence/verifier/a5.json).
- sales_velocity_ratio and days_until_stockout: no other cell changes (trend_direction, stockout_risk and recommended_action: 0 and 0 changes; int_sales_velocity's trend_direction on its 1053 rows: 0). R1's exception doesn't apply: both now take native's abs 0.0001 (port.json abs_tol 0.0001, rel_tol still 1e-12) in fct_stockout_risk and, for the same ratio where line 122 defines it, in int_sales_velocity. The new equivalent ratio-and-days-rounded-4 rounds both to 4 places where they are computed, with trend_direction and stockout_risk computed from the rounded values.
- reorder_point and safety_stock_quantity: other compared cells change: reorder_point by line 190's formula in 84 rows, and days_until_reorder_point (line 194's formula; line 193 before) in 8 rows, by up to 0.001. So the audit's floor stays and a T1 sentence states it: "- `reorder_point` and `safety_stock_quantity` are not rounded." is added as line 191, after line 190 (base line 189) in the mart's safety stock and reorder point list; no line changes (evidence/instruction/t1-a5.json). It agrees with the DOUBLE typing (the mart's column list, lines 217-244 of the new instruction) and the formulas (lines 189-190). The lines after 190 move down one; t1.json and e1.json carry the new overlay's sha256.
One self-test run, not a record (sanity_pilot.sh at one CPU on a pilot of this set): ratio-and-days-rounded-4 reward 1 (native 1.0); the oracle 1. The port is recorded again from the final re-check run on our review's new pilot (record_port.py), not before.

## C6 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-inventory-stockout-risk.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: product-name-null (product_name left NULL for the positions whose product has no name in the inputs (the COALESCE that line 261 of the current instruction asks for left out; line 259 in the shipped one, which product-default-empty cites); expect_failed native, checks:extra:product_name: self-test reward 0, native 0.0). After the self-test and before this entry, product-name-null's note (case.json and submission.sh's header comment) was corrected: it cited line 260 for the COALESCE, the instruction before C5's T1 line; it is line 261 now (259 in the shipped instruction). The case's edits and expected failures are the ones the self-test ran. Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-schema-case-1a9dae9cbfb3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-3edca28443702490`; archive `deb__dbt-inventory-stockout-risk--next-v2-3edca28443702490.tar.gz` (sha256 e2468a5dfa00). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-schema-case-1a9dae9cbfb3"`, the environment's id (was `next-v1-deb-schema-case-2f71523cecf2.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-schema-case-1a9dae9cbfb3` (family `deb-schema-case`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 9bb7e396b7a8, verifier `next-v2-verifier-a32771c7829d`): 21 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 9d5bb009552b), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-60b6584cf00e72af`; archive `deb__dbt-inventory-stockout-risk--next-v2-60b6584cf00e72af.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 2 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |
| v2.1-6 | V2 | `tests/next-v2/expected/fct_stockout_risk__zero_7d_ratio.jsonl` |
| v2.1-7 | V2 | `tests/next-v2/expected/int_sales_velocity__zero_7d_ratio.jsonl` |
| v2.1-8 | V2 | `tests/next-v2/task.json` |
| v2.1-9 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L159: one sentence ends the 180-day purchase-order window on the latest `ordered_at` date in `PURCHASE_ORDERS` (2025-12-31), as the expected rows already do, not on `MAX(order_date)` or `CURRENT_DATE`; answers ending it there are still rejected, now on a stated rule.

L159 gains one sentence: "The 180 days end on the latest `ordered_at` date in `PURCHASE_ORDERS`, not on `MAX(order_date)` or `CURRENT_DATE`." L159's purchase-order window had no end date. Every purchase order is from 2025 while the sales end on 2024-12-31, so the end decides the lead times: the expected rows end the window on 2025-12-31, the latest purchase-order date (2025-07-05 to 2025-12-31; 51 positions get purchase-order lead times). Ending it on L117's reference date or on the current date leaves it empty (51 rows of int_lead_time_calculations and of fct_stockout_risk differ), and taking every order after the reference date changes 40 rows; answers that ended it in each of these places are still rejected, now on a stated rule. Taking the latest date among RECEIVED or COMPLETED orders only, or counting one more day back, gives the same rows and still passes. No expected file, check or tolerance changes.

### v2.1-4 (T1)

`instruction.md` L116: int_sales_velocity holds exactly the variants in stg_orders_clean, whatever the date of their orders, as the reference and its expected rows already do; answers with another row set are still rejected, now on a stated rule.

L116 gains one sentence: "The model holds exactly the `variant_id` values in `stg_orders_clean`, whatever the date of their orders, including variants with no sales in the last 90 days." No line said which variants int_sales_velocity holds. The reference and its expected rows hold the 1053 variants in stg_orders_clean, whatever the date of their orders; keeping only the 165 with a sale in the last 90 days, or every one of the 1266 catalog variants, gives another row set. Stating the reference's rows replaces alternative files that would multiply with the existing readings. Answers with another row set are still rejected, now on a stated rule. No expected file, check or tolerance changes.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: seven line citations now point at the lines they quote (L41, L81-82, L88, L111, L117, L151, L181, L216, L261); no verdict changes.

Seven instruction-line citations pointed one or two lines above the lines they quote, because the instruction gained lines above them (line 38, that the dbt packages are installed and there is no network access, and line 191, that reorder_point and safety_stock_quantity are not rounded): the model locations are lines 88, 111, 151 and 181, the profile lines 36, 41 and 81, the schema rule line 82, the reference-date rule line 117, the output column order line 216 and the no-NULL names rule line 261. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-6 (V2)

`tests/next-v2/expected/fct_stockout_risk__zero_7d_ratio.jsonl` (new): fct_stockout_risk's reference rows with ratio 0.0 and trend DECELERATING for the 84 positions whose variant sold in the last 30 days but not in the last 7.

fct_stockout_risk carries each variant's ratio and trend from int_sales_velocity (line 187), so it has the same second reading for the 84 positions whose variant sold in the last 30 days but not in the last 7: ratio 0.0 and trend DECELERATING instead of NULL and NULL. Their stockout risk and recommended action are the same under both readings.

### v2.1-7 (V2)

`tests/next-v2/expected/int_sales_velocity__zero_7d_ratio.jsonl` (new): int_sales_velocity's reference rows with ratio 0.0 and trend DECELERATING for the 53 variants that sold in the last 30 days but not in the last 7.

Line 122 defines sales_velocity_ratio as avg_daily_sales_7d / NULLIF(avg_daily_sales_30d, 0), and line 253 makes a sales metric NULL when there are no sales in its period. For the 53 variants with a sale in the last 30 days but none in the last 7, the reference applies the formula to the NULL 7-day average, so its ratio and trend are NULL. The ratio of the 0 units sold in those 7 days (0 / avg_daily_sales_30d = 0) is another reading that no line excludes: lines 127 and 263 give a NULL or 0 avg_daily_sales_30d as the case for a NULL trend and a NULL ratio, and no line covers a 30-day average with no sale in the last 7 days. Line 126 makes a ratio below 0.8 DECELERATING. This file is that reading.

### v2.1-8 (V2)

`tests/next-v2/task.json`: int_sales_velocity and fct_stockout_risk also accept ratio 0.0 and trend DECELERATING for a variant that sold in the last 30 days but not in the last 7; the reference's NULL ratio and trend pass as before.

int_sales_velocity and fct_stockout_risk now accept two readings of the ratio and trend of a variant that sold in the last 30 days but not in the last 7: NULL and NULL, as in the reference, which is tried first and passes as before, or 0.0 and DECELERATING, the ratio of the 0 units sold in the 7-day period. Ratio and trend go together in each file, so an answer that mixes them (0.0 with a NULL trend, or a NULL ratio with DECELERATING) is still rejected, as is one that gets the averages, the windows or the set of variants wrong. The other deliverables are judged as before.

### v2.1-9 (record)

CHANGES.md lines 17, 18, 19, 20, 23, 24, 25, 26, 27, 28, 37, 38, 39 (the text of C1 and C2) change: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from 9b8729a658f8 to 02e33a56a87b.

Entries C1 and C2 cited instruction lines by the numbers they had before two lines were added: line 38 (the sentence that the dbt packages are installed and there is no network access) and line 191 (entry C5's sentence that reorder_point and safety_stock_quantity are not rounded). So 23 of C1's 25 citations and all 4 of C2's pointed one or two lines above the lines they describe, for example line 116 for the MAX(order_date) reference date, now line 117, and line 185 for one row per position, now line 186. They now name the shipped instruction's lines; C1's range for the mart's metrics and risk classes, lines 187-214, takes in C5's sentence, and lines 14 and 37 stay. Only these line numbers change in the text, and nothing else in the change record changes.
