# Changes in next-v2: spider2__google_play002

Base: original original-b304afec8d252d21 (tree b304afec8d25). change.json sha256 7d8131e53259. v2.1: task version `next-v2-59881d82b673be3c`, archive `spider2__google_play002--next-v2-59881d82b673be3c.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | env/project-overlay |
| C2 | E1 | instruction.md |
| C3 | T1 | env/project-overlay |
| C4 | T2 | solution |
| C6 | V2 | verifier/port.json, verifier/cases/conversion-rate-unrounded |
| C7 | T1 | overlay/instruction.md, verifier/cases/overview-counts-null |
| C8 | V2 | verifier/port.json, verifier/cases/average-rating-as-decimal |
| C9 | V2 | verifier/port.json, verifier/cases/rolling-rating-as-float |
| C10 | T1 | overlay/instruction.md, verifier/cases/overview-rates-zero |
| C11 | V2 | verifier |
| C12 | E1 | env/env.json |

## C1 (E1)

As shipped, dbt cannot parse the project: 'Syntax error near line 381' in models/google_play.yml. Once that is fixed, it fails near line 35 in models/intermediate/intermediate.yml. In both files the last model entry's `refs:` block is indented 2 spaces, which makes it a key inside the `models:` list. The other `refs:` blocks in the same files sit at model level (4 spaces, items at 6). The fix shifts the two blocks (9 and 3 lines) right by 2 spaces and changes no other byte; the files keep their missing final newline. The two entries document the deliverables, google_play__overview_report and int_google_play__store_performance, so their documentation stays as written and now parses. After the fix all 34 provided models build, and the 36 relations already in the initial DB are unchanged.

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (T1)

Our review's note: D1, gold lacks the OS column. The phase-1 record says gold "retains the absent documented android_os_version". But the documented column, not gold, is the error. models/google_play.yml (C1's copy of upstream 0.4.0's own file) lists android_os_version under google_play__overview_report. The same entry's test fixes the report's grain at one row per source_relation, package_name and date_day, and its description is "Daily overview report ... by app". The upstream overview SQL (0.4.0 through 0.5.0) reads the app-level overview tables and never emits an OS version; the entry was copied from google_play__os_version_report, which keeps its own. Gold equals the upstream output exactly. A gold column would need values the grain cannot define. The fix removes the two lines of that entry from overview_report's columns, the same kind of docs fix accepted for greenhouse001; gold stays unchanged. Afterwards the docs match every output column of both deliverables, and the outputs are unchanged.

## C4 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Google Play tables with fivetran/dbt_google_play 0.4.0 google_play__overview_report.sql and int_google_play__store_performance.sql (Apache-2.0), byte-identical to upstream, on top of C1. The release choice uses the inputs only. The task project declares version '0.4.0' and pins google_play_source >=0.4.0,<0.5.0, which pairs only with 0.4.0. 0.4.0 matches 8 task files; the other 2 differ only by Spider's YAML edits. Both deliverables are identical in 0.4.0 and 0.5.0. There is no public-SQL lead for this task. With C1 it scores native 1 twice with identical outputs and equals gold exactly (40 and 10 rows; all columns and types). nop scores 0.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/config.json` (a4d9a135068f), `solution/gold.duckdb` (2848b9bcc29c), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/google_play002/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:google_play__overview_report, deliverables:int_google_play__store_performance, workflow:google_play__overview_report, workflow:int_google_play__store_performance).
  - `main.google_play__overview_report`: 40 of 40 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "40 rows" in gold.
  - `main.int_google_play__store_performance`: 10 of 10 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "10 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): google_play__overview_report.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C6 (V2)

Deep review-rules pass (our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's decisions of 2026-12-02, through our review): the port must not fail an answer that native accepts and the text allows. Native is tests/test_dbt.py; it passes numbers within abs 0.01 (L40, L56-58) and compares anything else by equality (L59). A2: store_listing_conversion_rate is compared within native's abs 0.01 in google_play__overview_report and in int_google_play__store_performance, the same value (the overview passes it through). The from_gold overrides set abs_tol 0.01; rel_tol stays 1e-9, as in native's math.isclose. Gold rounds the rate to 4 places, and the text states no rounding (intermediate.yml L28: 'acquisitions divided by visitors'). So an unrounded rate passed native and failed the port at rel 1e-9; native accepts it on gold (evidence/verifier/review-rules-1202.json). The int model isn't native-checked, but an unrounded answer is unrounded there too, so both columns relax. No other model reads either column. A new equivalent case, conversion-rate-unrounded, shows the unrounded rate. The two recorded negatives change rolling_store_conversion_rate by at least 1 and store_listing_acquisitions, so they still fail. The recorded cases are unchanged. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run (record_port.py --pilot, --cases-summary). The record then in place (C5) described the recorded run on the earlier verifier files (backups in out/superseded-evidence/google_play002-review-1202/); C11 re-records the port from the final re-check (2026-12-02).

## C7 (T1)

Deep review-rules pass, D (R4; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's ruling of 2026-12-02 through our review: 'R4 (D): approved ... one negative per model. Check every column a sentence names against the start state', corrected after the natural negatives (xero_new001 and apple_store001 dropped: their natural negatives pass native)). Native (tests/test_dbt.py, condition_cols in tests/config.json) fails NULL where gold has 0 from the reference's coalesce, and no text line stated that form. The natural negative of each model, the reference without its coalesce, fails native (overview-counts-null: native 0.0); evidence/verifier/review-rules-r4-1202.json has gold's form, the runs and the start-state docs of every column the sentences name. R4 makes an empty count 0 unless the text marks NULL, so T1 sentences state native's form, as paragraphs before '## Environment' (L7): 'In `google_play__overview_report`, the cumulative counts (`total_*` and `net_device_installs`) are 0, not NULL, before the app's first row in their source, and the other counts are 0, not NULL, for a day with no rows for the app in their source (installs, crashes or store performance).' They add nothing native doesn't require. The port already rejects NULL there; the new negatives show it. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/google_play002-r4-1202/.

## C8 (V2)

Deep review-rules pass, A (R1; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's approval of 2026-12-02 under our review's A5 rule for pass-through columns, decisions.md batch 3: 'google_play001 A5 two pass-through columns to abs 0.01'). google_play__overview_report.average_rating is FLOAT in gold, a pass-through of the source's single-precision value. The port compared it at rel 1e-9 with gold's float32 value, so the same values held as DECIMAL(10,2) or as a DOUBLE rounded to 2 places failed the port; native (test_dbt.py L56-58, abs 0.01) accepts both (forms8 in the task image: evidence/verifier/review-rules-a-1202.json). The text names no type or precision for the column, and no other cell derives from it (rolling_total_average_rating comes from the source totals, not from average_rating; no other cell reads it), so R1 applies with no exception: port.json's from_gold override gives it abs_tol 0.01, as native. New equivalent case average-rating-as-decimal: average_rating as DECIMAL(10,2), rounded to 2 places in the final select (the real solution passes the source's FLOAT through, as gold does). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/google_play002-a-1202/.

## C9 (V2)

Deep review-rules pass, A (R1 under our review's A5 rule; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955). Q2 of our review's ruling of 2026-12-02, through our review, verbatim: 'approved under A5: abs_tol 0.01 on the 9 columns, with one equivalent per port (the columns as FLOAT). The 2 balance_sheet net_amount columns that native rejects stay as they are.' The columns here (google_play__overview_report: rolling_total_average_rating) are DOUBLE in gold, and native (test_dbt.py L56-58, abs 0.01) accepts them held as FLOAT, single precision; the port compared them at rel 1e-9 (from_gold), so it failed that form (forms9 in the task image: evidence/verifier/review-rules-float32-1202.json). The text names no type or precision for them, and no other cell is computed from rolling_total_average_rating (it is carried forward from the ratings source's total_average_rating), so R1's exception does not apply. port.json's from_gold overrides now give them abs_tol 0.01, as native. New equivalent case rolling-rating-as-float. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/google_play002-float32-1202/.

## C10 (T1)

Deep review-rules pass, D (our review's checklist research/recheck/review-rules-checklist.md 6eee60018955). Q1 of our review's ruling of 2026-12-02, through our review, verbatim: '(a). "The task text is what counts, not code comments, and native fails 0 in all 11 columns." A NULL clause per model: google_play001 country_report and device_report; google_play002 overview_report, with its rolling rate in the same clause; jira001 for the close-time metrics. Each gets a 0 negative, measured on native first.' For the columns native does not read: Option (1), our review's reason, verbatim: 'Where native never reads a column, the T1 is the only statement of what the port checks (ruling 5). Without it, the port fails an answer the text allows, and I don't want that as a known strictness when a sentence fixes it.' our review's test for it: if the agent's SQL makes the NULL, a sentence marks NULL, with a negative giving 0; a pass-through from a start-state model gets none. our review's approval of the wording and of the columns found in the derive.py deliverables (2026-12-02), verbatim in part: 'Check every column a sentence names against the start-state yml of its model: those are the visibility rule's names, and the store_listing_visitors / total_store_visitors conditions count too.' and 'google_play001's average_rating and jira001's 12 other averages and medians: covered by the Q1 sentences as drafted. The start-state pass-throughs get no sentence, agreed. intercom001 and shopify002: approved under (1), each with its negative.' rolling_store_conversion_rate is checked by the port from gold (from_gold); native does not read it. Gold is NULL exactly where the sentence says (out/review-class/gold_conditions.py), and every column it names is in the start-state yml of its model (yml_check.py; both in evidence/verifier/review-rules-class-1202.json, with native's verdicts on gold's 0 forms, forms10). T1, after the model's R4 sentence, in the same paragraph: L7: 'Its rates and ratings are NULL, not 0, where there is nothing to divide or average: `store_listing_conversion_rate` where `store_listing_visitors` is 0, `rolling_store_conversion_rate` where `total_store_visitors` is 0, `average_rating` on a day with no rating, and `rolling_total_average_rating` before the app's first row in the ratings source.' The port already checks the NULL form, so only the text changes; the new negative shows it (overview-rates-zero: native 0.0, the port fails deliverables:google_play__overview_report). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/google_play002-class-1202/.

## C11 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: google_play__overview_report, int_google_play__store_performance in every gold column, against gold base tables. Native: test_dbt.py checks google_play__overview_report: 22 of 25 columns (not source_relation, rolling_store_conversion_rate, net_device_installs); int_google_play__store_performance: not checked. Built with tools/port_verifier.py on next-v2-spider-google_play002-eff4285b7602 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-a82e784bf01b637f); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 4 runs (cases-summary.json, cases-summary-x1.json, cases-summary-x2.json, cases-summary-x3.json), 10/10 as expected: conversion-rate-unrounded, real-solution, oracle, average-rating-as-decimal, rolling-rating-as-float score 1; mut-overview-report-rolling-store-conversion-rate, mut-store-performance-store-listing-acquisitions, tables-without-models, overview-counts-null, overview-rates-zero score 0, and native alone accepts 2 of those (mut-overview-report-rolling-store-conversion-rate, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 47.95, 54.84, 42.18, 56.13 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C5: our review's plan 766b2ffb79f2, pilot pilot-3 (its port-record.json), groups g1 (with the oracle), x1, x2, x3, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__google_play002-rerecord-1202/. The slowest case took 18 s in the verifier.

## C12 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from 50c976da4a0a to 747e14e8f9d7. Earlier citations now carry the new sha256: env/env.json in C1 and C3. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-7cf0a584b52d70b8`; archive `spider2__google_play002--next-v2-7cf0a584b52d70b8.tar.gz` (sha256 5664a6989dc7). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-google_play002-eff4285b7602"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-google_play002-eff4285b7602` (family `spider-google_play002`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-4` (port record sha256 61845fa8fe8e, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 fbba6dfbbd9e), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-59881d82b673be3c`; archive `spider2__google_play002--next-v2-59881d82b673be3c.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/task.json`: rolling_store_conversion_rate is compared within 0.01.

No line says how to round rolling_store_conversion_rate, so it is now compared within 0.01, as the task's other rates are; the unrounded ratio passes as well as the reference's 4-place value.
