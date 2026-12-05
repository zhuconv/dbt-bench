# Changes in next-v2: spider2__shopify_holistic_reporting001

Base: original original-5c204734385db319 (tree 5c204734385d). change.json sha256 224ebf112342. v2.1: task version `next-v2-ce0e2278544d0e4b`, archive `spider2__shopify_holistic_reporting001--next-v2-ce0e2278544d0e4b.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | env/project-overlay |
| C2 | E1 | instruction.md |
| C3 | T2 | solution |
| C5 | E1 | env/project-overlay |
| C6 | D1 | tests/gold.duckdb |
| C8 | T1 | instruction.md |
| C9 | V2 | verifier/cases/date-day-as-timestamp |
| C10 | T1 | overlay/instruction.md, verifier/cases/klaviyo-metrics-zero, verifier/cases/shopify-side-zero |
| C11 | V2 | verifier |
| C12 | E1 | env/env.json |

## C1 (E1)

The checks use the package set of today's validated image (spider-v4-six-build2 missing-packages.tar, sha256 15b04c280648bbd17c172424cedac029093a66fc49f68c22064cd49f2e67020f). With it, `dbt run` fails in 2 of 104 models, both shopify_source 0.12.1 staging models, and 5 downstream models are skipped. stg_shopify__metafield fails with 'Cannot mix values of type VARCHAR and INTEGER in COALESCE': it runs coalesce(type, value_type), and raw metafield.value_type is INTEGER and entirely NULL here. stg_shopify__transaction fails with 'syntax error at or near "as"': the source column `authorization` is a reserved word in DuckDB, and the package quotes it only on postgres and redshift. The deliverables are shopify_holistic_reporting__customer_enhanced and shopify_holistic_reporting__daily_customer_metrics (documented, no SQL). The fix uses project files only and leaves the package store untouched. dbt_project.yml disables the two package models. models/shopify_source_duckdb/ holds copies with the same names, schema (stg_shopify) and materializations, each changed only where needed: value_type is cast to string inside the coalesce; `authorization` is quoted through fivetran_utils' quote flag, the package's own mechanism; and two changes the root project requires: the package's column macros are called with their namespace, and the pass-through var defaults to []. After the fix all 104 models build, and the 39 relations already in the initial DB are rebuilt exactly equal. The two staging relations are not in the initial DB; their values are checked against gold after the real solution.

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Shopify and Klaviyo tables with fivetran/dbt_shopify_holistic_reporting 0.6.0 shopify_holistic_reporting__customer_enhanced.sql and shopify_holistic_reporting__daily_customer_metrics.sql (Apache-2.0), byte-identical to upstream, on top of C1 and the v4 package set. The release choice uses the inputs only. The task project declares version '0.6.0', and its packages.yml equals 0.6.0's exactly (shopify >=0.11.0,<0.14.0; klaviyo >=0.7.0,<0.8.0). All task model and doc files match 0.6.0 except orders_attribution, which Spider made a table. Both deliverables are identical in 0.4.0 through 0.7.0. There is no public-SQL lead for this task. With C1 it scores native 1 twice with identical outputs, and daily_customer_metrics equals gold exactly (1 row; all 47 columns and types). nop scores 0. Gold has no customer_enhanced; see categories_claimed.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (487b8888233a), `solution/gold.duckdb` (82a626285117), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/shopify_holistic_reporting001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:shopify_holistic_reporting__daily_customer_metrics, workflow:shopify_holistic_reporting__daily_customer_metrics).
  - `main.shopify_holistic_reporting__daily_customer_metrics`: 1 of 1 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "1 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): shopify_holistic_reporting__daily_customer_metrics.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L22: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L28: "- Run `dbt run` to execute all models".

## C5 (E1)

Our review's order of 2026-12-01 (the order-source variant of 2026-11-25). dbt_project.yml set shopify_source's var shopify_order_identifier to 'order_table' ("reserved keyword in snowflake": upstream's Snowflake workaround, with a seed aliased order_table). The task database holds the 3 Shopify orders as main."order" and has no order_table, so fivetran_utils.union_data found no relation and built an empty ORDER staging model (its warning: evidence/order-source/current-build-warning.txt), and every order was dropped; the instruction (L5) asks to "Combine daily customer order data from Shopify and user engagement metrics from Klaviyo". The overlay's dbt_project.yml changes that one line (L24) to 'order'; nothing else changes (env/env.json). With it the real solution (C3) builds all 106 models without the warning, in two runs with identical outputs (variant-order-sol-a and -b; our review's test image), and shopify_holistic_reporting__daily_customer_metrics has 3 rows, 2 with Shopify values. It goes with C6's gold: on the old project the real solution scores native 0 against C6's gold, and on this project native 0 against the old gold (evidence/order-source-fix/runs-summary.json). The change re-keys the image family. On the image rebuilt for C5 (our review round 6a, next-v2-spider-shopify_holistic_reporting001-82229a756105 (x86_64 build)), the same: the real solution builds all 106 models without the warning, in two runs (real-newimage-1201-a and -b, evidence/newimage-runs-summary.json).

## C6 (D1)

Our review's order of 2026-12-01: gold from the real solution, 3 rows. Gold's shopify_holistic_reporting__daily_customer_metrics was built on the project before C5, which dropped every Shopify order, so it had 1 row (the Klaviyo row) with all 16 shopify_* columns NULL. evidence/order-source-fix/build_gold.py (in the test image, duckdb 1.2.2, so gold's storage version is kept) copies the original gold and replaces only that table's rows with the real solution's build on C5's project (run variant-order-sol-a; -b identical): 1 row becomes 3, with gold's column names, order and types; two all-zero build columns are cast to gold's types (shopify_total_tax HUGEINT to DOUBLE, shopify_total_shipping_cost DOUBLE to HUGEINT), and the script refuses a cast that changes a value (build_gold.out.json). The Klaviyo row and the other 43 relations are unchanged (evidence/order-source-fix/new-gold-vs-current.json); shopify_holistic_reporting__orders_attribution keeps its 0 rows, which no check reads. Independent recomputation: evidence/order-source-fix/recompute.sql reads the start database's raw Shopify and Klaviyo tables, without the dbt packages or the task's models, and gives the 2 Shopify rows exactly as built in all 16 shopify_* columns (recompute-vs-build.json): 2020-09-09, 2 orders, total 9.18; 2020-09-11, 1 order, total 2.8 with 2.8 discounts; no attribution, since Klaviyo's only 2 events are 'Received Email'. Native (our review's test image, runs-summary.json): the real solution on C5's project 1 with this gold, nop 0, the real solution on the old project 0, and on C5's project with the old gold 0. On the image rebuilt for C5 (our review round 6a, next-v2-spider-shopify_holistic_reporting001-82229a756105 (x86_64 build)), with this gold: the real solution scores native 1 twice, its outputs identical and equal to this gold exactly, column types included, and nop scores 0 (evidence/newimage-runs-summary.json, newimage-repeat-a-vs-b.json, newimage-sol-a-vs-gold.json). Gold sha256 82a62628511745c399371bf5603b0bd361452986a6aa08ef80917c7df278a0ec becomes d39b94fed88624a58d9e6213cf56a88a41f8c7e9a78c12506c3a82c5781c40d8, given by store ref in overlay-refs.json (LAYOUT 6.2); the bytes are in the inputs store.

### Replaced reference (C6, D1): the original gold

- **What:** `tests/gold.duckdb` (82a626285117); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/shopify_holistic_reporting001/tests/gold.duckdb). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 0.0; port verdict fail (deliverables:shopify_holistic_reporting__daily_customer_metrics).
  - `main.shopify_holistic_reporting__daily_customer_metrics`: 2 of 3 gold rows differ (0 cells; the original has 1 rows).
    - (table): `(rows)` is "Row count 1 != 3" in the original, "3 rows" in gold.
- **Problem:** `tests/gold.duckdb` L1: gold.duckdb (kept in the inputs store) has 1 row in shopify_holistic_reporting__daily_customer_metrics, the Klaviyo row, with all 16 shopify_* columns NULL: none of the task database's 3 Shopify orders reaches it (evidence/order-source/summary.json).
- **Problem:** `original/environment/dbt_project/dbt_project.yml` L18: The project as shipped sets shopify_source's shopify_order_identifier to 'order_table' ("reserved keyword in snowflake"), with upstream's seed config aliasing the order seed as order_table (L130): upstream's Snowflake workaround. The task database holds the orders as main."order" and has no order_table, so fivetran_utils.union_data finds no relation and builds an empty ORDER staging model (its warning: evidence/order-source/current-build-warning.txt), and every order is dropped.
- **Why not used:** contradicts instruction.md L5: "Combine daily customer order data from Shopify and user engagement metrics from Klaviyo, ensuring that records are merged based on email, date, and attribution-related details (such as campaign, flow, and variation IDs) to create a unified view of customer activity across both platforms, including last touch information and source-specific data."; evidence beyond the text: It contradicts the source data: the task database holds 3 Shopify orders in main."order", and gold has none of them, because the project's order identifier names a table the database does not have (evidence/order-source/summary.json). The new rows equal an independent recomputation from the raw Shopify and Klaviyo tables, without the dbt packages or the task's models (evidence/order-source-fix/recompute-vs-build.json): 2 Shopify rows, and the Klaviyo row unchanged.; fails native: With the old gold in place, native scores the release's solution 0: "Table 'shopify_holistic_reporting__daily_customer_metrics' does not match gold standard" (evidence/original-gold/C6/next-v2.json): on C5's project the solution builds the 2 Shopify rows the old gold lacks..

## C8 (T1)

Our review's DATE/BOOLEAN class ruling of 2026-12-02 (through our review), in the deep review-rules pass: where a native-checked column's doc names no type and native accepts another type than the port, a T1 sentence states gold's type, with no package change. date_day of shopify_holistic_reporting__daily_customer_metrics is DATE in gold. Native passes a midnight TIMESTAMP (it reads both as the same pandas Timestamp); the port's from_gold column is @date. The doc says 'Day on which the customer performed these activities.', which the ruling counts as silent: 'date' is the SQL type's own name and 'day' isn't. This entry adds after the task description: "In `shopify_holistic_reporting__daily_customer_metrics`, `date_day` is a DATE." The port doesn't change (evidence/review-rules-1202.json).

## C9 (V2)

A new negative case for C8's sentence, date-day-as-timestamp: date_day as a midnight TIMESTAMP, the same days. Native accepts it; the port fails it (deliverables:shopify_holistic_reporting__daily_customer_metrics, named in its case.json). The port's other files don't change. The recorded cases are unchanged. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run.

## C10 (T1)

Deep review-rules pass, D (R4; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's ruling of 2026-12-02 through our review: 'R4 (D): approved ... one negative per model. Check every column a sentence names against the start state', corrected after the natural negatives (xero_new001 and apple_store001 dropped: their natural negatives pass native)). Native (tests/test_dbt.py, condition_cols in tests/config.json) fails 0 where gold has NULL in the Klaviyo sums on a row with Shopify orders but no Klaviyo events (the full outer join's empty side), and no text line stated that form. The natural negatives fail native (klaviyo-metrics-zero: native 0.0); evidence/verifier/review-rules-r4-1202.json has gold's form, the runs and the start-state docs of every column the sentences name. R4 makes an empty count 0 unless the text marks NULL, so T1 sentences state native's form, as paragraphs before '## Environment' (L9): 'In `shopify_holistic_reporting__daily_customer_metrics`, the Klaviyo sums and counts are NULL, not 0, on a row with Shopify orders but no Klaviyo events, and the Shopify sums and counts are NULL, not 0, on a row with Klaviyo events but no Shopify orders.' Our review's ruling of 2026-12-02 through our review, option (1): the sentence marks both sides NULL, which is R4's 'unless the text marks NULL', so the port's from_gold check of the Shopify side no longer contradicts R4. Our review's reason, verbatim: 'Where native never reads a column, the T1 is the only statement of what the port checks (ruling 5). Without it, the port fails an answer the text allows, and I don't want that as a known strictness when a sentence fixes it.' The refund and order-adjustment sums are left out (our review, 2026-12-02): they come NULL from sum() in int__daily_shopify_customer_orders, which is in the start project, and the final model passes them through. The Klaviyo columns have no doc in the start state, so the sentence names none of them. The port already rejects the other form there; the new negatives show it (shopify-side-zero: native 1.0, the port fails deliverables:shopify_holistic_reporting__daily_customer_metrics). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/shopify_holistic_reporting001-r4-1202/.

## C11 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: shopify_holistic_reporting__daily_customer_metrics in every gold column, against gold base tables. Native: test_dbt.py checks shopify_holistic_reporting__daily_customer_metrics: 9 of 47 columns. Built with tools/port_verifier.py on next-v2-spider-shopify_holistic_reporting001-83633fb61fa7 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-b54a3145b5399ae3); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 3 runs (cases-summary.json, cases-summary-x1.json, cases-summary-x2.json), 7/7 as expected: real-solution, oracle score 1; date-day-as-timestamp, mut-daily-customer-metrics-shopify-total-orders, tables-without-models, klaviyo-metrics-zero, shopify-side-zero score 0, and native alone accepts 4 of those (date-day-as-timestamp, mut-daily-customer-metrics-shopify-total-orders, tables-without-models, shopify-side-zero); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 40.57, 28.61, 19.56 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. C7 recorded this port on the image rebuilt for C5 (our review round 6a), with C6's gold: daily_customer_metrics holds the 3 Shopify orders, so the comparison of every gold column also checks the 16 shopify_* columns, of which native checks none (it accepts case mut-daily-customer-metrics-shopify-total-orders). This record is on the plan's round-6r image, which our review compared with 6a on 2026-12-02: /workspace and the dbt packages are byte-identical; only the licenses, three fields of environment.json and the image's copy of build_family.py differ. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C7: our review's plan 766b2ffb79f2, pilot pilot-3 (its port-record.json), groups g1 (with the oracle), x1, x2, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__shopify_holistic_reporting001-rerecord-1202/. The slowest case took 21 s in the verifier.

## C12 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from 30881e13c9b5 to 2de0a42393b1. Earlier citations now carry the new sha256: env/env.json in C1 and C5. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-5cd7249e41db9cee`; archive `spider2__shopify_holistic_reporting001--next-v2-5cd7249e41db9cee.tar.gz` (sha256 e2f02ed14f36). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-shopify_holistic_reporting001-83633fb61fa7"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-shopify_holistic_reporting001-83633fb61fa7` (family `spider-shopify_holistic_reporting001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-4` (port record sha256 b2d510bb0993, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 8028afe54c95), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-ce0e2278544d0e4b`; archive `spider2__shopify_holistic_reporting001--next-v2-ce0e2278544d0e4b.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-2 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-3 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-4 (V2)

`tests/next-v2/task.json`: shopify_source_relation and klaviyo_source_relation are not compared.

On rows without Shopify or Klaviyo data the two source_relation columns may be NULL or empty, and no line settles it, so they are no longer compared.
