# Changes in next-v2: spider2__tickit002

Base: original original-1623983e9e048f80 (tree 1623983e9e04). change.json sha256 d45412e4caf4. v2.1: task version `next-v2-8e49e97b5a6c91a0`, archive `spider2__tickit002--next-v2-8e49e97b5a6c91a0.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | env/project-overlay |
| C2 | E1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | env/project-overlay |
| C5 | T2 | solution |
| C6 | V2 | verifier |
| C7 | E1 | env/env.json |

## C1 (E1)

As shipped, dbt cannot parse the project: 'Syntax error near line 65' in models/marts/sales/_sales__models.yml. models/marts/marketing/_marketing__models.yml has the same defect at line 55. In each file the second model entry (fct_sales, dim_non_buyers) is indented 4 spaces instead of 2, so YAML reads it inside the first entry's mapping. The fix dedents each of those entries by 2 spaces (2 lines each) and changes no other byte. fct_sales and dim_non_buyers have SQL. The deliverables are fct_listings and dim_events, the first entries, which are documented and have no SQL. After the fix all 17 provided models build, and the 7 relations already in the initial DB are unchanged.

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (T1)

The phase-2 record leaves "full population inclusion" unresolved, and it decides the reward. Of 8798 raw events, 139 have no venue in the venue table. Of 192497 raw listings, 12106 come from sellers who never made a sale, and 3158 belong to events without a venue. Gold and the real solution use inner joins and the project's seller model int_sellers_extracted_from_users, as fct_sales does: 8659 events and 177417 listings. Keeping everything instead (left joins, seller details from all users; case t1-keep-all-events-and-listings) gives 8798 and 192497 rows and native 0. Per the T1 rule, gold's reading is written under the task question, so gold stays unchanged: "Keep only events whose venue is in the venue table, and only listings whose event is kept and whose seller has made at least one sale (the sellers in `int_sellers_extracted_from_users`)."

## C4 (T1)

Our review's note: D1, 300 NULL seats in gold. The NULLs come from the inputs, not from a gold error. 15 of the 202 raw venues have no venueseats value (130 others have 0), and they host exactly the 300 events. The real solution, built without opening gold, has the same 300 NULLs, and gold equals it exactly. The error is in the provided spec: models/marts/marketing/_marketing__models.yml declares not_null on dim_events.venue_seats, which every faithful build fails (sol-a: `dbt test` fails only that test, 300 rows). Filling the gaps (with 0, say) would claim a capacity the data does not give, and 0 already means something else for 130 venues. The fix removes that one not_null test and keeps the description; gold stays unchanged. Afterwards all 25 tests on the two marts pass, and the outputs are unchanged.

## C5 (T2)

Replace the copy-gold solve.sh with a real input-based solution. This project is not a dbt package release, and no public-SQL lead exists for it. So dim_events.sql and fct_listings.sql are written here, from the instruction, the two models' YAML docs (column list and order) and the project's own staging models. They follow the provided fct_sales.sql: the same CTE layout, inner joins, and the int_sellers_extracted_from_users seller model. First pass (sol-a), before gold or tests were opened: both build. Native then scores 1 twice with identical outputs, and both equal gold exactly (8659 and 177417 rows; all columns and types). nop scores 0.

### Replaced reference (C5, T2): the original solution

- **What:** `solution/config.json` (e277b40978f8), `solution/gold.duckdb` (f6b5c22b57bc), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/tickit002/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:dim_events, deliverables:fct_listings, workflow:dim_events, workflow:fct_listings).
  - `main.dim_events`: 8659 of 8659 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "8659 rows" in gold.
  - `main.fct_listings`: 177417 of 177417 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "177417 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): dim_events, fct_listings.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C6 (V2)

next-v2 verifier port (our review verifier/PORTING.md a3ad67d04c39; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: dim_events, fct_listings in every gold column, against gold base tables. Native: test_dbt.py checks dim_events: 8 of 13 columns (not event_id, start_time, venue_seats, qtr, holiday); fct_listings: 11 of 14 columns (not list_id, list_time, start_time). Built with tools/port_verifier.py on next-v2-spider-tickit002-69aefdfede30 (x86_64 build) and our review's official assembled tree (index-env.json 6809e12038d5, env-2d66b248931a4a8e); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 5/5 as expected: real-solution, oracle score 1; mut-dim-events-event-id, mut-fct-listings-list-id, tables-without-models score 0, and native alone accepts 3 of those (mut-dim-events-event-id, mut-fct-listings-list-id, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 45.78 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The slowest case took 59 s in the verifier.

## C7 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from 89b3e186af7d to 8c820e67d539. Earlier citations now carry the new sha256: env/env.json in C1 and C4. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-da9b4793d5af1a1c`; archive `spider2__tickit002--next-v2-da9b4793d5af1a1c.tar.gz` (sha256 24390085469a). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-tickit002-d26cf28004e3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-tickit002-d26cf28004e3` (family `spider-tickit002`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 5fce631030b7, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 8c2f7ce6902e), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-8e49e97b5a6c91a0`; archive `spider2__tickit002--next-v2-8e49e97b5a6c91a0.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/task.json` |
| v2.1-4 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/task.json`: list_time and start_time are not compared.

list_time and start_time may be text, as the source holds them, or timestamps, and no line settles it, so they are no longer compared.

### v2.1-4 (T1)

`instruction.md` L7: one sentence states that `dim_events`.`holiday` is a BOOLEAN, as the reference already holds it; answers with 0/1 flags there are still rejected, now on a stated rule.

The instruction now states that dim_events.holiday is a BOOLEAN (true or false), as the reference holds it and the verifier already required; answers with 0/1 flags there are still rejected, now on a stated rule.
