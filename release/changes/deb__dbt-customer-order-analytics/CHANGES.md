# Changes in next-v2: deb__dbt-customer-order-analytics

Base: original original-91e2802afbd2317a (tree 91e2802afbd2). change.json sha256 24d3be0657af. v2.1: task version `next-v2-2b793b6d7fa34637`, archive `deb__dbt-customer-order-analytics--next-v2-2b793b6d7fa34637.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | V2 | verifier |
| C4 | T1 | instruction.md |

## C1 (T1)

L10 ("Reference transforms: `/app/dbt_transforms` (read-only, for reference)") names a path the image does not have: /app holds database, dbt_models_duckdb and dbt_models_snowflake only (evidence/instruction-t1.json, probe of next-v2-deb-base-d585f356802d (x86_64 build); our review's instruction-tools scan lists the path for this task). The line now reads "Reference transforms: `/app/dbt_models_duckdb` and `/app/dbt_models_snowflake` (read-only, for reference)": both exist and L14 already names them as the reference projects. This is the policy our review's scan set for these entries and our review's wording for the same sentence (deb__dbt-order-fulfillment-metrics C2, T1). No other line changes and no line moves (overlay/instruction.md 95c832cc4a6c, from the base's 2e222e7aba60).

## C2 (T1)

L50 names the customer table as `ORDERS.CUSTOMERS`, which does not exist in the start database. The customer records are CUSTOMER.CUSTOMERS (1035 rows), and main.CUSTOMERS is a start view over it (CREATE VIEW CUSTOMERS AS SELECT * FROM CUSTOMER.CUSTOMERS); no other relation is named CUSTOMERS (evidence/instruction-t1.json). The audit recorded the discrepancy and left it open (phase-2 policy: "Instruction source ORDERS.CUSTOMERS is absent; equality of existing aliases does not authorize substitution"; phase-4 source_alias: "Alias correction is recorded, not silently guessed"), and derived its rows from main.customers, which it proved identical to CUSTOMER.CUSTOMERS. The shipped oracle reads main.customers too. The line now names `CUSTOMER.CUSTOMERS`, the base table; the port accepts staging over it or over the view. No other line changes (overlay/instruction.md 95c832cc4a6c).

## C3 (V2)

next-v2 verifier port (our review verifier/PORTING.md 45b990370881; DEB audit port (phase4-review-v1, customer family): expected rows from derive.py over the pinned start DB; the profile rule, the intermediate model's path and place in the mart's lineage, and staging over declared sources in verifier/checks.py; the port's own cases (tools/make_cases.py) plus the oracle). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: dim_customer_tiers (10 columns) against the rows derived from the start DB by verifier/derive.py. Native: tests/test_outputs.py drops stg_customers, stg_orders, int_customer_order_metrics and dim_customer_tiers in customer_analytics, runs dbt deps and dbt run --select +dim_customer_tiers --full-refresh in /app/dbt_project, and reads customer_analytics.dim_customer_tiers: the ten columns exist, no NULLs, unique customer ids, 355 rows, tiers in the set and by the order-count thresholds, tier counts within fixed ranges, positive money and counts, three customers' order counts and tiers, and the same rows after a second pipeline run. It compares no money value, date, recency, name or email with the source, and checks no type, materialization, profile, path or layer. Built with tools/port_verifier.py on next-v2-deb-base-d585f356802d (x86_64 build) and our review's own assembly of this change set (env-7cfc255575f2b87b) with our review's tools/assemble.py, because our review's index does not have it yet; the rebuild repeats its run (PORTING rule 6). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is the tree's own solution/: this set leaves it as shipped, since the shipped oracle passes the port (evidence/shipped-oracle.json). In 3 runs (cases-summary.json, cases-summary-g2.json, cases-summary-g3.json), 40/40 as expected: count-double, extra-column, intermediate-joined-to-customers, intermediate-own-names, oracle, money-decimal, profile-env-path, schema-in-project-config, sources-on-base-tables, staging-renamed score 1; avg-unrounded, customers-without-orders, dates-as-timestamps, email-null-for-one, email-padded, incremental-append, intermediate-elsewhere, invalid-orders-counted, mart-as-view, mart-elsewhere, mart-skips-intermediate, name-last-first, name-without-space, no-staging-folder, orphan-orders-kept, profile-at-home, profile-path-elsewhere, profile-renamed-both, recency-from-first-order, recency-reference-date, recency-sign-flipped, returned-counted, rows-twice, schema-elsewhere, singles-counted-twice, spend-plus-100, spend-unrounded, staging-bypassed, staging-hard-coded, vip-at-six score 0, and native alone accepts 21 of those (avg-unrounded, dates-as-timestamps, email-padded, incremental-append, intermediate-elsewhere, mart-as-view, mart-elsewhere, mart-skips-intermediate, name-last-first, name-without-space, no-staging-folder, profile-at-home, profile-renamed-both, recency-from-first-order, recency-reference-date, recency-sign-flipped, singles-counted-twice, spend-plus-100, spend-unrounded, staging-bypassed, staging-hard-coded); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 27.35, 29.6, 29.74 on 64 cores). Budget: native 900 s + added 900 s, within the task's verifier timeout of 3000 s (task.toml) less 10 s. checks.py: the profile rule (L36, L40), int_customer_order_metrics at its stated path and in the mart's lineage (L63, L65, L75), and staging models over declared sources for both tables, with no model in the mart's lineage reading either table without its source (L57, L59, L61). derive.py gives the audit's rows: the four projections equal the audit's recorded inputs, the audit's derivation re-run gives its 355 recorded rows, and the port's rows rounded half up equal them (evidence/verifier/derive-vs-audit.json). q10 (whether the intermediate model is compared, the staging model names, the two layer rules beyond the audit, and C2) is built with our review's defaults, pending our review's answer. The slowest case took 91 s in the verifier.

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'There is no network access.' The project uses no dbt packages, so it gets the variant LAYOUT 4.3 now names for that case; the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 95c832cc4a6c to cc6d29e3c156; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-b64c0443af5e4b9c`; archive `deb__dbt-customer-order-analytics--next-v2-b64c0443af5e4b9c.tar.gz` (sha256 8eef5a40224d). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 d1bbec8b9c36). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 c09a5c70c74e, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 991f73779de4), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-2b793b6d7fa34637`; archive `deb__dbt-customer-order-analytics--next-v2-2b793b6d7fa34637.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/dim_customer_tiers__aov_from_rounded_total.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/dim_customer_tiers__aov_from_rounded_total.jsonl` (new): dim_customer_tiers' reference rows with avg_order_value computed from the 2-place total_spend.

L67 asks for the average order value and L70 rounds money to 2 places, without saying whether the average is taken from the exact total or from the 2-place total_spend. round(total_spend / order_count, 2) is a reasonable reading of L67 then L70, and the original tests only check that the value is positive. With half-up rounding it differs from the reference by a cent for 19 of the 355 customers with orders. This file is that reading. 46 of its means are exact half cents, where the 2-place rule accepts either cent, so the half-up, half-even and DOUBLE roundings of the reading all pass, and so does the reference's value there.

### v2.1-4 (V2)

`tests/next-v2/task.json`: dim_customer_tiers also accepts avg_order_value computed from the rounded total_spend, round(total_spend / order_count, 2); the reference passes as before.

dim_customer_tiers now accepts avg_order_value from the exact total (the reference, tried first, passes as before) or from the 2-place total_spend, each rounded to 2 places. Every other column is judged as before. An answer a cent off both readings, or truncated, is still rejected, and so are the negative cases that leave avg_order_value or total_spend unrounded: they fail the 2 places first.
