# Changes in next-v2: deb__dbt-fix-repeat-purchase-cohort-revenue

Base: variant phase4-instruction-f401f0d6f8a5c222 (tree 155b09fe7bd6). change.json sha256 7da5986251a8. v2.1: task version `next-v2-7188097184733fdd`, archive `deb__dbt-fix-repeat-purchase-cohort-revenue--next-v2-7188097184733fdd.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | E1 | instruction.md |
| C4 | V2 | verifier/cases/undated-orders-kept |
| C5 | T2 | solution/solve.sh |

## C1 (V2)

Port of the validated audit (repeat-purchase-deps-20261109-v1 qualified-v4, audit-overlay 22c3b80a4b7c...; record repeat-purchase-deps-20261109-v1/qualified-v4/ready/deb__dbt-fix-repeat-purchase-cohort-revenue/record.json; contract phase4-review-v1/customer/dbt-fix-repeat-purchase-cohort-revenue/contract-v1.json 82488df86c8c...; code validation/deb/dbt-fix-repeat-purchase-cohort-revenue/phase4_v1/expected_v1.py c2461fa43973... (derive()) and audit_phase2_v1/audit_v1.py 5f83970b1c6d... (evaluate()), run by the customer family's run_components_deps_v1.py a67cb1a0e5d2... with review_support_v5.py 99a626f659ab...) to the next-v2 added layer, so the reward is native AND audit. Expected rows (210 cohort-month buckets) come from the audited derive(), copied unchanged, over its raw SELECT on main.int_sales__orders_enriched (a start relation; the projection equals the audited capture byte for byte): rows with a NULL ordered_at dropped before the per-order MIN(customer_id), MIN(ordered_at) and SUM(grand_total); orders with a NULL customer_id counted in orders and revenue but not in cohort_size or active_customers. The port compares analytics.rpt_repeat_purchase_cohort_revenue_fixed by (cohort_month, months_since_cohort): the declared types by family and scale, not width (our review's type rule, 2026-11-25; lines 56-62: DATE; any integer type for the four INTEGER counts; a DECIMAL of scale 2 at any precision for the DECIMAL(18,2) revenue and cumulative_revenue; the audit required the exact types), a BASE TABLE built as a table or incremental (line 9), extra columns allowed, every value exact. checks.py requires the model at models/marts/customer/rpt_repeat_purchase_cohort_revenue_fixed.sql (line 23), built successfully. Line 87 asks for idempotent reruns, so the rebuild runs twice (PORTING rule 6). Profile: the instruction gives the profile's content (lines 39-48: dbt_project, target dev, type duckdb, path /app/database/retail.duckdb, schema analytics) but not where profiles.yml goes, and the base oracle writes it to ~/.dbt; so the verifier writes that profile itself (PORTING's generated profile) instead of reading one from the project directory, and a dbt_project.yml that names another profile fails the rebuild (profile-name-wrong). Dropped as moot in next-v2: the backend-echo check (DB_TYPE is pinned to duckdb), the capture hashes and the repeat and process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1). Column labels case-insensitive (3c). No wall-clock columns. The upstream-build order (lines 17-19) is moot too: main.int_sales__orders_enriched is a start relation, which the inputs component fingerprints. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the lineage reads main.int_sales__orders_enriched (line 65); the model's own Jinja calls adapter.get_relation (line 90); the reference project's original staging files are unchanged (line 93; 1554 files). Type cases: widths-differ (a BIGINT count and a DECIMAL(38,2) revenue; 1), revenue-scale-4 (a DECIMAL(18,4) revenue holding the same cents; 0), revenue-double and orders-double (0). Cases: 13/13 as expected at --cpus 1 and normal load (highest 1-minute load 44.73 on 64 cores), Harbor's oracle included; each of the 9 negatives failed where its expect_failed names. Native alone scored 1 on 6 of them (get-relation-replaced-by-literal, profile-name-wrong, report-as-view, revenue-double, revenue-scale-4, staging-model-edited); the added layer scores each 0. Harbor's oracle runs solution/, the validated reference submission (T2: the shipped solve.sh fails the port, see the solution reason); the witness is the same submission. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C4 (2026-12-02) the verifier has 1 more case than the recorded run; C4 says which and why.

## C2 (T2)

The shipped solution/solve.sh fails the ported verifier on two counts, each against the instruction. (1) Reruns (line 89: 'Idempotent and deterministic: reruns should not change totals'; the rebuild runs the mart twice, PORTING rule 6): retail.duckdb already holds the schema spelled ANALYTICS, the shipped project builds the mart there under the lowercase profile schema analytics, and the second dbt run stops with dbt's 'found an approximate match' compilation error (searched "retail"."analytics"."rpt_repeat_purchase_cohort_revenue_fixed", found "retail"."ANALYTICS"...), so its rebuild fails and Harbor's oracle scores 0 (evidence/solution/base-oracle-run.json: the verifier's verdict from our review's first port run, rebuild runs deps 0, run 0, run 1, with the case record and a reproduction in the task image). (2) Deduplication (line 67: the source 'may contain multiple rows per order_id. Deduplicate to one row per order before computing cohorts', with MIN(customer_id), MIN(ordered_at) and SUM() of the money): it never deduplicates, keying the raw rows by COALESCE(customer_id, 'UNK_' || order_id), so an order whose rows carry different customer IDs, a NULL among them, is split between customers and its cohort and bucket move. Its single build differs from the expected rows in orders (1 of the 210 buckets), revenue (3) and cumulative_revenue (7): one 118.30 order counts in cohort 2024-02 month 0 instead of cohort 2021-06 month 32, and cohort 2020-11 month 0 holds 623.60 instead of 779.07 (the base oracle's diff, evidence/solution/base-oracle-diff.json). As PORTING's weekly-sales-growth example and our review's oracle rule (the oracle is wrong, so solution/ becomes the validated reference) direct, solution/ is the validated reference submission, unchanged: the phase4-deps-v2 authored files (dbt_project.yml 7523d6f14d22..., which sets +schema: ANALYTICS with macros/generate_schema_name.sql c2b0890c1e4f... so reruns find the catalog's own spelling; models/marts/customer/rpt_repeat_purchase_cohort_revenue_fixed.sql 5d4952a1cedf...; profiles.yml a30d1c8f09e3...) and recorded commands (dbt deps and dbt run --select int_sales__orders_enriched in /app/dbt_models_duckdb, then dbt run twice in /app/dbt_project) from the qualifying audit-rebuild request 3d66cbbc1be9... (provenance in evidence/solution/provenance.json: the request, both trials (FVp6Xev, buFUpXf) with native 1, the audit record 68bfb18675be...). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (4d53445b124e); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_repeat_purchase_cohort_revenue_fixed, rebuild, workflow:rpt_repeat_purchase_cohort_revenue_fixed).
  - `analytics.rpt_repeat_purchase_cohort_revenue_fixed`: 7 of 210 gold rows differ (11 cells; the original has 210 rows).
    - cohort_month = "2020-11-01", months_since_cohort = 0: `revenue` is "623.60" in the original, "779.07" in gold.
    - cohort_month = "2020-11-01", months_since_cohort = 0: `cumulative_revenue` is "623.60" in the original, "779.07" in gold.
    - cohort_month = "2024-02-01", months_since_cohort = 0: `orders` is 2 in the original, 1 in gold.
- **Problem:** `original/solution/solve.sh` L186: Reruns: its profile builds the mart under the lowercase schema analytics, while retail.duckdb already holds the schema spelled ANALYTICS. A second dbt run stops with dbt's 'found an approximate match' compilation error (searched "retail"."analytics"."rpt_repeat_purchase_cohort_revenue_fixed", found "retail"."ANALYTICS"...), so the port's rebuild fails.
- **Problem:** `original/solution/solve.sh` L207-215: Deduplication: its orders CTE never deduplicates the source rows. It keys them by COALESCE(CAST(customer_id AS VARCHAR), 'UNK_' || CAST(order_id AS VARCHAR)) (line 210), so an order whose rows carry different customer IDs, or a NULL among them, is split between customers, and its cohort and bucket move. One 118.30 order counts in cohort 2024-02 month 0 instead of cohort 2021-06 month 32, and cohort 2020-11 month 0 holds 623.60 instead of 779.07.
- **Why not used:** contradicts instruction.md L67: "- Source relation: `main.int_sales__orders_enriched` (build it from `/app/dbt_models_duckdb` for DuckDB; pre-built in Snowflake clone). **Note**: This table may contain multiple rows per `order_id`. Deduplicate to one row per order before computing cohorts. When deduplicating, use `MIN()` aggregation: `MIN(customer_id)` to resolve conflicting customer IDs, `MIN(ordered_at)` for timestamps, and `SUM()` for monetary values (to preserve total revenue). This ensures total revenue reconciles with the source."; contradicts instruction.md L89: "- Idempotent and deterministic: reruns should not change totals.".

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as its own paragraph at the end of the profile setup section (after line 52 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction's own `dbt deps` command (line 19 of the new instruction, a command in the run steps, not prose) stays: `dbt deps` exits 0 offline and re-links the installed packages (LAYOUT 4.3), so the step needs no network. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C4 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-fix-repeat-purchase-cohort-revenue.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: undated-orders-kept (orders with a NULL ordered_at kept (the filter left out), so they fall in no month; expect_failed native, deliverables:rpt_repeat_purchase_cohort_revenue_fixed: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## C5 (T2)

Release scrub (our review's rule of 2026-12-02: no shipped file names an account or a home, scratch or work path, and a store item is named in neutral words with its sha256). The comment on solution/solve.sh L2 named the validated reference's audit-rebuild request by its storage path, which held an account name. It now names the request in neutral words with its sha256, 3d66cbbc1be928a7d58611d9c6ad40f3809de327503cee2ab3b078f130e0fbb1, which evidence/solution/provenance.json records (request.sha256). Only L2 changes, and it is a comment before and after, so the script runs the same commands: every other line is byte-identical, and bash -n accepts both versions (evidence/solution/solve-sh-l2-1202.json). solve.sh moves from b5c98d840d80 to 48ebd0fd18a3; C2's files entry for it and the solution block's note follow. The solution is still the validated reference submission, unchanged (C2).

### Replaced reference (C5, T2): the original solution

- **What:** `solution/solve.sh` (4d53445b124e); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_repeat_purchase_cohort_revenue_fixed, rebuild, workflow:rpt_repeat_purchase_cohort_revenue_fixed).
  - `analytics.rpt_repeat_purchase_cohort_revenue_fixed`: 7 of 210 gold rows differ (11 cells; the original has 210 rows).
    - cohort_month = "2020-11-01", months_since_cohort = 0: `revenue` is "623.60" in the original, "779.07" in gold.
    - cohort_month = "2020-11-01", months_since_cohort = 0: `cumulative_revenue` is "623.60" in the original, "779.07" in gold.
    - cohort_month = "2024-02-01", months_since_cohort = 0: `orders` is 2 in the original, 1 in gold.
- **Problem:** `original/solution/solve.sh` L186: Reruns: its profile builds the mart under the lowercase schema analytics, while retail.duckdb already holds the schema spelled ANALYTICS. A second dbt run stops with dbt's 'found an approximate match' compilation error (searched "retail"."analytics"."rpt_repeat_purchase_cohort_revenue_fixed", found "retail"."ANALYTICS"...), so the port's rebuild fails.
- **Problem:** `original/solution/solve.sh` L207-215: Deduplication: its orders CTE never deduplicates the source rows. It keys them by COALESCE(CAST(customer_id AS VARCHAR), 'UNK_' || CAST(order_id AS VARCHAR)) (line 210), so an order whose rows carry different customer IDs, or a NULL among them, is split between customers, and its cohort and bucket move. One 118.30 order counts in cohort 2024-02 month 0 instead of cohort 2021-06 month 32, and cohort 2020-11 month 0 holds 623.60 instead of 779.07.
- **Why not used:** contradicts instruction.md L67: "- Source relation: `main.int_sales__orders_enriched` (build it from `/app/dbt_models_duckdb` for DuckDB; pre-built in Snowflake clone). **Note**: This table may contain multiple rows per `order_id`. Deduplicate to one row per order before computing cohorts. When deduplicating, use `MIN()` aggregation: `MIN(customer_id)` to resolve conflicting customer IDs, `MIN(ordered_at)` for timestamps, and `SUM()` for monetary values (to preserve total revenue). This ensures total revenue reconciles with the source."; contradicts instruction.md L89: "- Idempotent and deterministic: reruns should not change totals.".

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-6e8a73575f983bb6`; archive `deb__dbt-fix-repeat-purchase-cohort-revenue--next-v2-6e8a73575f983bb6.tar.gz` (sha256 c0a591dc92b0). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 bd1f06d8e2b2, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 c5f2a068e745), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-7188097184733fdd`; archive `deb__dbt-fix-repeat-purchase-cohort-revenue--next-v2-7188097184733fdd.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/rpt_repeat_purchase_cohort_revenue_fixed__empty_counts_null.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/task.json` |
| v2.1-6 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: three line citations now point at the lines they quote (reads L67, adapter calls L92, staging models L95); no verdict changes.

Three instruction-line citations pointed two lines above the lines they quote, because the instruction gained two lines above them (lines 53-54: the sentence that the dbt packages are installed and there is no network access, and a blank line): the reads rule now cites line 67, the adapter-calls rule line 92 and the unchanged-files rule line 95. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-4 (V2)

`tests/next-v2/expected/rpt_repeat_purchase_cohort_revenue_fixed__empty_counts_null.jsonl` (new): the reference rows with cohort_size and active_customers NULL on the 4 cohorts without a customer and orders NULL on the 7 buckets without an order_id.

cohort_size and active_customers count distinct customer_id (lines 78 and 75) and orders counts distinct order_id (line 76). Records without a customer_id form 4 cohorts of their own (line 69), whose one bucket has no customer to count, and 7 buckets hold only records without an order_id (line 101). No line states whether those counts are 0, as in the reference, or NULL, and the original tests accept either. This file is the NULL form of all three counts; revenue and cumulative_revenue do not change.

### v2.1-5 (V2)

`tests/next-v2/task.json`: rpt_repeat_purchase_cohort_revenue_fixed also accepts NULL, instead of 0, for cohort_size, active_customers and orders where they count nothing (one form for the three); the reference passes as before.

The three counts of rpt_repeat_purchase_cohort_revenue_fixed now also take NULL, instead of 0, where they count nothing: cohort_size and active_customers on the 4 cohorts made only of records without a customer_id, orders on the 7 buckets whose records all lack an order_id. One form for the three; a mix is still rejected, and the reference passes as before.

### v2.1-6 (record)

CHANGES.md line 19 (the text of C2) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from 4cca4c400cfd to 7da5986251a8.

Entry C2's text cited instruction lines by the numbers they had before lines 53-54 (the sentence that the dbt packages are installed and there is no network access, and a blank line) were added, so both of its citations pointed two lines above the lines they quote: 'Idempotent and deterministic: reruns should not change totals' is line 89 and the note to deduplicate to one row per order is line 67. Only these line numbers change in the text, and nothing else in the change record changes.
