# Changes in next-v2: spider2__airbnb002

Base: original original-7ce9d6fd6b9ef758 (tree 7ce9d6fd6b9e). change.json sha256 b38ebda82325. v2.1: task version `next-v2-7d6a2287ed382fdf`, archive `spider2__airbnb002--next-v2-7d6a2287ed382fdf.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T2 | solution |
| C4 | V2 | verifier |

## C1 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. The project's only package, dbt_utils 0.9.2, is already in its dbt_packages/.

## C2 (T1)

The docs give WOW as the change "compared to the previous 7 days". The provided mom_agg_reviews.sql compares each 30-day total with LAG(REVIEW_TOTALS, 29), a row offset, and aggregation dates exist only for days with reviews (negative: 3385 rows over a 3912-day span). Three readings, all building: the mom pattern with LAG 6 (solution and gold, native 1); LAG 7, "the previous 7 days" (case t1-wow-offset-7: 9531 of 10851 WOW values change, native 0); and exactly 6 calendar days back (case t1-wow-6-calendar-days: 750 change, native 0). C2 writes gold's reading after the task question: "Build `wow_agg_reviews` like `mom_agg_reviews`, with a 7-day window in place of the 30-day one: each total covers the aggregation date and the 6 days before it. WOW compares each total with the one 6 rows earlier for the same sentiment, in aggregation-date order (`LAG(REVIEW_TOTALS, 6)`, as MOM uses `LAG(REVIEW_TOTALS, 29)`); dates without reviews have no row, so this is not always 6 calendar days back. `AGGREGATION_DATE` is a TIMESTAMP, as in `mom_agg_reviews`." The last clause was added on 2026-12-02 by our review's ruling in the deep review-rules pass (through our review). Gold's AGGREGATION_DATE is a TIMESTAMP, with all 10851 values at midnight. mom_agg_reviews.sql L35 takes it from dim_dates.DATE_ACTUAL, a TIMESTAMP, and L51 hashes its text into DATE_SENTIMENT_ID (dbt_utils.surrogate_key(['AGGREGATION_DATE','REVIEW_SENTIMENT'])). Native also accepts a DATE column, since it compares a DATE equal to the midnight TIMESTAMP, but a DATE changes the key's text, which the port compares exactly. agg.yml L102-103 ('The aggregation date ...') was the only text against gold. So the port keeps gold's type, by R1's exception, and the text now states it (evidence/review-rules-1202.json, which also records why A1, WOW within 0.01, was withdrawn).

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution. The copy-gold script copies only the two checked tables (src_hosts, wow_agg_reviews) out of gold and builds nothing, so src_reviews and the models under it never exist; that is the record's cross-context fail ("required src_reviews absent in actual copy-only submission"), filed as E2. Input or deliverable (our review, report 2): src_hosts and src_reviews are deliverables, not stripped raw inputs. models/source/source.yml documents both as models with their columns; models/sources.yml maps the raw inputs hosts, listings and reviews to RAW_HOSTS, RAW_LISTINGS and RAW_REVIEWS, the only relations in the initial DB; the provided src_listings.sql is the third model of that set; native checks src_hosts. So no ref() becomes source() and the env is unchanged. The solution writes src_hosts and src_reviews from source.yml in the pattern of src_listings.sql (renames only), and wow_agg_reviews as the provided mom_agg_reviews.sql with the 30-day window made 7 days (29 -> 6) and ref('dim_dates') in place of the hard-coded airbnb.main.dim_dates. First pass (sol-a, before gold or tests were opened): all 12 models build and the 6 tests on the three models pass. Checked afterwards: native 1 twice with identical outputs, and src_hosts (14111 rows), src_reviews (410284), fct_reviews (409697) and wow_agg_reviews (10851) equal gold exactly in every column and type. nop scores 0.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (d2cf95b799ed), `solution/gold.duckdb` (34cbaed57594), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/airbnb002/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:src_hosts, deliverables:src_reviews, deliverables:wow_agg_reviews, rebuild, workflow:src_hosts, workflow:src_reviews, workflow:wow_agg_reviews).
  - `main.src_hosts`: 14111 of 14111 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "14111 rows" in gold.
  - `main.wow_agg_reviews`: 10851 of 10851 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "10851 rows" in gold.
  - `main.src_reviews`: 410284 of 410284 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "410284 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): src_hosts, wow_agg_reviews.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C4 (V2)

next-v2 verifier port (our review verifier/PORTING.md 2699fc559d01; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: src_hosts, wow_agg_reviews, src_reviews in every gold column, against gold base tables. Native: test_dbt.py checks src_hosts: 3 of 5 columns (not CREATED_AT, UPDATED_AT); wow_agg_reviews: 4 of 5 columns (not DATE_SENTIMENT_ID); src_reviews: not checked. Built with tools/port_verifier.py on next-v2-spider-airbnb002-4083ec6f3425 (x86_64 build) and our review's official assembled tree (index-env.json 6809e12038d5, env-5d1cf618b17167d8); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 6/6 as expected: real-solution, oracle score 1; mut-src-hosts-created-at, mut-src-reviews-reviewer-name, mut-wow-agg-reviews-date-sentiment-id, tables-without-models score 0, and native alone accepts 4 of those (mut-src-hosts-created-at, mut-src-reviews-reviewer-name, mut-wow-agg-reviews-date-sentiment-id, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 42.81 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The slowest case took 112 s in the verifier.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-5fa6bd58b35781d2`; archive `spider2__airbnb002--next-v2-5fa6bd58b35781d2.tar.gz` (sha256 26441e426fd6). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-airbnb002-8d86d4e71ebe"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-airbnb002-8d86d4e71ebe` (family `spider-airbnb002`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 162c23cb3959, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 b3dfe6eed580), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-7d6a2287ed382fdf`; archive `spider2__airbnb002--next-v2-7d6a2287ed382fdf.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

`tests/next-v2/task.json`: src_reviews.review_date may be a DATE, compared as midnight.

src_reviews.review_date may now be a DATE as well as a TIMESTAMP; a DATE is compared as midnight of its day, which is what the reference holds.
