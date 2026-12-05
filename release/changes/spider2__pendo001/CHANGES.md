# Changes in next-v2: spider2__pendo001

Base: original original-5213f86945f67201 (tree 5213f86945f6). change.json sha256 a02a75ce0a36. v2.1: task version `next-v2-0184aebb73c30522`, archive `spider2__pendo001--next-v2-0184aebb73c30522.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E4 | env/clock-pin |
| C2 | E1 | instruction.md |
| C3 | T2 | solution |
| C5 | T1 | instruction.md |
| C6 | V2 | verifier/cases/date-day-as-timestamp |
| C7 | T1 | overlay/instruction.md, verifier/cases/page-metrics-null, verifier/cases/averages-null, verifier/cases/guide-daily-counts-zero, verifier/cases/guide-counts-zero |
| C8 | V2 | verifier |
| C9 | E4 | env/clock-pin/README.md, env/clock-pin/apptainer-clock-pin.def.in, env/env.json |

## C1 (E4)

The deliverables read the wall clock. pendo__guide_daily_metrics joins the calendar spine to each guide for date_day <= current_date. The provided int_pendo__calendar_spine runs to current_date + 1 week, and int_pendo__page_info filters on valid_through within 30 days of now. Gold was built on 2024-09-08: its guide metrics end on that day and its spine on 2024-09-14. On the real clock (2026-11-25) the real solution builds 7110 guide-day rows to 2026-11-25 and scores native 0. Pin dbt's wall clock to 2024-09-08T12:00:00Z through /usr/local/bin/dbt (env/clock-pin, pinned-epoch 1725796800), the same pin and files as xero_new001/002. Pins on 2024-09-07 and 2024-09-09 score 0, so the day is exact. Only dbt processes see the pinned date; the native verifier only reads the database.

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Pendo tables with the three deliverable models of fivetran/dbt_pendo 0.5.0 (Apache-2.0), byte-identical to upstream; the models are identical in 0.6.0. The task project is cut from that release: 29 of its 34 model, macro and project files are byte-identical. The 5 that differ are Spider edits: dbt_project.yml; the calendar spine made non-incremental; the guide-event-type pivot removed from two intermediates; and `ref:` hints in pendo.yml. The deliverables use dbt_utils.star over those intermediates, so they need no change. The same three files are the public-SQL lead supplied on 2026-11-07 (same sha256). On the pinned clock the solution scores native 1 twice with identical outputs. All three deliverables (pendo__guide, pendo__guide_daily_metrics, pendo__page_daily_metrics) equal gold exactly in every column, type and row.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (0332a8d65a13), `solution/gold.duckdb` (2075713987a0), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/pendo001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:pendo__guide, deliverables:pendo__guide_daily_metrics, deliverables:pendo__page_daily_metrics, workflow:pendo__guide, workflow:pendo__guide_daily_metrics, workflow:pendo__page_daily_metrics).
  - `main.pendo__guide`: 3 of 3 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "3 rows" in gold.
  - `main.pendo__guide_daily_metrics`: 4686 of 4686 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "4686 rows" in gold.
  - `main.pendo__page_daily_metrics`: 45 of 45 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "45 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): pendo__guide_daily_metrics, pendo__page_daily_metrics.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L24: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L30: "- Run `dbt run` to execute all models".

## C5 (T1)

Our review's DATE/BOOLEAN class ruling of 2026-12-02 (through our review), in the deep review-rules pass: where a native-checked column's doc names no type and native accepts another type than the port, a T1 sentence states gold's type, with no package change. date_day of pendo__guide_daily_metrics and pendo__page_daily_metrics is DATE in gold. Native passes a midnight TIMESTAMP (it reads both as the same pandas Timestamp); the port's from_gold column is @date. Both docs say 'Day for which these metrics were calculated.', which the ruling counts as silent: 'date' is the SQL type's own name and 'day' isn't. This entry adds after the task description: "In `pendo__guide_daily_metrics` and `pendo__page_daily_metrics`, `date_day` is a DATE." The port doesn't change (evidence/review-rules-1202.json).

## C6 (V2)

A new negative case for C5's sentence, date-day-as-timestamp: date_day of both daily metrics models as a midnight TIMESTAMP, the same days. Native accepts it; the port fails it (deliverables:pendo__guide_daily_metrics, deliverables:pendo__page_daily_metrics, named in its case.json). The port's other files don't change. The recorded cases are unchanged. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run.

## C7 (T1)

Deep review-rules pass, D (R4; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's ruling of 2026-12-02 through our review: 'R4 (D): approved ... one negative per model. Check every column a sentence names against the start state', corrected after the natural negatives (xero_new001 and apple_store001 dropped: their natural negatives pass native)). Native (tests/test_dbt.py, condition_cols in tests/config.json) fails NULL where gold has 0 from the reference's coalesce, and no text line stated that form. The natural negatives fail native (page-metrics-null: native 0.0); evidence/verifier/review-rules-r4-1202.json has gold's form, the runs and the start-state docs of every column the sentences name. R4 makes an empty count 0 unless the text marks NULL, so T1 sentences state native's form, as paragraphs before '## Environment' (L9, L11): 'In `pendo__page_daily_metrics`, on a day with no events for the page, the counts and sums (`sum_pageviews` and the `count_*` columns) are 0, not NULL, and so are the averages and percentages.' 'In `pendo__guide`, `count_visitors`, `count_accounts` and `count_events` are NULL, not 0, for a guide with no events, and in `pendo__guide_daily_metrics` the counts are NULL, not 0, on a day with no events for the guide.' Our review's ruling of 2026-12-02 through our review, option (1), adds the averages and percentages to the page sentence: native doesn't read them and the port compares them from gold. Our review's reason, verbatim: 'Where native never reads a column, the T1 is the only statement of what the port checks (ruling 5). Without it, the port fails an answer the text allows, and I don't want that as a known strictness when a sentence fixes it.' The guide sentence follows the same ruling (our review's approval of 2026-12-02): gold's guide counts are NULL where the guide models' own left joins find no events, while the start project's sibling models (models/pendo__page.sql and pendo__feature.sql L35-38) coalesce theirs to 0; native doesn't read those columns (it reads date_day, guide_id and guide_name of pendo__guide_daily_metrics, and not pendo__guide). The port already rejects the other form there; the new negatives show it (guide-daily-counts-zero: native 1.0, the port fails deliverables:pendo__guide_daily_metrics; averages-null: native 1.0, the port fails deliverables:pendo__page_daily_metrics; guide-counts-zero: native 1.0, the port fails deliverables:pendo__guide). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/pendo001-r4-1202/.

## C8 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: pendo__guide, pendo__guide_daily_metrics, pendo__page_daily_metrics in every gold column, against gold base tables. Native: test_dbt.py compares 3 of 8 columns of pendo__guide_daily_metrics and 7 of 18 of pendo__page_daily_metrics, and not pendo__guide. Built with tools/port_verifier.py on next-v2-spider-pendo001-1434ebb79623 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-b2a4cbd4cd877390); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 4 runs (cases-summary.json, cases-summary-x1.json, cases-summary-x2.json, cases-summary-x3.json), 11/11 as expected: real-solution, oracle score 1; date-day-as-timestamp, guide-events-plus-one, guide-events-total-off, page-share-shifted, tables-without-models, page-metrics-null, averages-null, guide-counts-zero, guide-daily-counts-zero score 0, and native alone accepts 8 of those (date-day-as-timestamp, guide-events-plus-one, guide-events-total-off, page-share-shifted, tables-without-models, averages-null, guide-counts-zero, guide-daily-counts-zero); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 38.34, 28.37, 55.56, 43.03 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The port is our review's pendo001 template (verifier/ports/spider2__pendo001), moved into this set and owned by our review (our review 2026-11-25). Its first 5 cases are the template's, unchanged but for the expect_failed each of its 4 negatives now names (run_cases.py 584fc8e2a487); C6 and C7 added the negatives date-day-as-timestamp, page-metrics-null, averages-null, guide-counts-zero and guide-daily-counts-zero. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C4: our review's plan 766b2ffb79f2, pilot pilot-3 (its port-record.json), groups g1 (with the oracle), x1, x2, x3, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__pendo001-rerecord-1202/. The slowest case took 21 s in the verifier.

## C9 (E4)

Release wording for the clock pin: the aarch64 build of the clock shim is recorded, and the clock-pin notes no longer name build hosts or internal roles. env/clock-pin/README.md (a2db4a78e801 -> 81ea867ea533) is the copy all six clock-pinned tasks now share: line 3 says what the folder is ('An env input of the task's image family') instead of naming its owners, and the build lines record both shims by sha256, x86_64 1c30f416c44c and aarch64 0da2ff4a3b30, each from two byte-equal builds of pinclock.c (d929105419c7) in the pinned gcc image (its arm64 variant for aarch64); no other line changes. env/clock-pin/apptainer-clock-pin.def.in (c7fe65008c39 -> df9929665054) changes only on line 1, which now ends '(ARM64; also works on x86_64).' and no longer names a build host. env/env.json (18132bd6040b -> b5133ffa55ee): "schema" becomes "next-v2-env/1", and its files list gives the two new sha256; the pinned epoch (1725796800), pinclock.c, dbt-wrapper.sh and Dockerfile.clock-pin are unchanged. evidence/shim-aarch64.json is the aarch64 build record: the shim's sha256, the compiler image digest and command, the two builds byte-equal, an AArch64 ELF, and a pin test in which `date` under the shim gave the pinned hour of its test epoch (2026-11-08T12) instead of the real one. Earlier citations now carry the new sha256: env/env.json in C1. No check reads these notes and the shim's code is unchanged, so the verdicts stand. The clock-pin folder is part of the task's image recipe, so the task gets a new env_id; it is re-assembled and piloted.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-f4e3d02b99f8ee99`; archive `spider2__pendo001--next-v2-f4e3d02b99f8ee99.tar.gz` (sha256 02a75c6aaead). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-pendo001-2f77054e09eb"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-pendo001-2f77054e09eb` (family `spider-pendo001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-4` (port record sha256 ff2a7f86faf4, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (2 files). They come from the aarch64 facts (sha256 3443cfc02567), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-0184aebb73c30522`; archive `spider2__pendo001--next-v2-0184aebb73c30522.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

`tests/next-v2/task.json`: pendo__guide's last_updated_at, published_at and latest_guide_index are not compared.

No line settles how pendo__guide writes last_updated_at and published_at (text or a timestamp) or where latest_guide_index counts from, so these three columns are no longer compared.
