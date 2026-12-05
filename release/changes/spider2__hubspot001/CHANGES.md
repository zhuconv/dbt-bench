# Changes in next-v2: spider2__hubspot001

Base: original original-9fcacd6f17e31c85 (tree 9fcacd6f17e3). change.json sha256 6fc3d30ae862. v2.1: task version `next-v2-769fe09680d950ef`, archive `spider2__hubspot001--next-v2-769fe09680d950ef.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T2 | solution |
| C4 | V2 | verifier |

## C1 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C2 (T1)

Our review's note: the real solution's 4 activity counts are 0 vs raw 6/4/3/3, and gold may also be wrong. The note matches the phase-2 record: campaign 2 has 6 OPEN events from 4 sends and 3 DELIVERED events from 3 sends in the raw email events, so the docs give total_opens 6, total_unique_opens 4, total_deliveries 3, total_unique_deliveries 3, while the real solution and gold give 0. The 0s come from the inputs, not from a gold bug. None of the 100 rows of the SENT subtype table (email_event_sent_data) matches a parent event, so the provided model hubspot__email_sends has no campaign or recipient on any row. Campaign 2's 4 SENT events are not in it, and every metric built from sends is 0. Gold equals the upstream output exactly and follows the project's own pattern: the provided int_hubspot__email_metrics__by_contact_list builds contact-list metrics from the same sends. Counting from all raw events instead (case t1-campaign-metrics-from-events) changes only those four values of campaign 2; contacts and contact lists are the same either way. Both readings score native 1, because no metric column is checked. So this is T1, not a determinate gold error. Per the T1 rule, gold's reading is written under the task question, so gold stays unchanged: "Build the contact and campaign email metrics from the sends in `hubspot__email_sends`, the way `int_hubspot__email_metrics__by_contact_list` builds them for contact lists; an email event whose send is not in `hubspot__email_sends` is not counted." Reported to our review with the alternative (keep the docs' reading and change those 4 gold values).

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw HubSpot tables with fivetran/dbt_hubspot 0.18.0 hubspot__contacts.sql, hubspot__email_campaigns.sql and hubspot__contact_lists.sql (Apache-2.0), byte-identical to upstream. The release choice uses the inputs only. The task project declares version '0.18.0' and pins hubspot_source >=0.15.0,<0.16.0, which only 0.18.0 pairs with. 0.18.0 matches 49 of the task's model, macro and project files, the most of any release; the other 3 differ only in the task's DuckDB adaptations. The three deliverables are identical in 0.18.0 through 0.19.1 and are the public-SQL leads supplied on 2026-11-07 (same sha256). It scores native 1 twice with identical outputs and equals gold exactly (19, 100 and 60 rows; all columns and types). nop scores 0. Under C2 its campaign-2 counts of 0 are correct.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (284a4536ec34), `solution/gold.duckdb` (fc963f7756f1), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/hubspot001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:hubspot__contact_lists, deliverables:hubspot__contacts, deliverables:hubspot__email_campaigns, workflow:hubspot__contact_lists, workflow:hubspot__contacts, workflow:hubspot__email_campaigns).
  - `main.hubspot__contacts`: 19 of 19 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "19 rows" in gold.
  - `main.hubspot__email_campaigns`: 100 of 100 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "100 rows" in gold.
  - `main.hubspot__contact_lists`: 60 of 60 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "60 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 2 table(s): hubspot__contacts, hubspot__email_campaigns.
- **Problem:** `original/solution/config.json` L5-8: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C4 (V2)

next-v2 verifier port (our review verifier/PORTING.md c32e066b30d6; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: hubspot__contacts, hubspot__email_campaigns, hubspot__contact_lists in every gold column, against gold base tables. Native: test_dbt.py checks hubspot__contacts: 4 of 38 columns; hubspot__email_campaigns: 5 of 31 columns; hubspot__contact_lists: not checked. Built with tools/port_verifier.py on next-v2-spider-hubspot001-d5f08db42b25 (x86_64 build) and our review's official assembled tree (index-env.json 6809e12038d5, env-352c42a8f040c3b3); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). 6/6 as expected: real-solution, oracle score 1; mut-contact-lists-contact-list-id, mut-contacts-job-title, mut-email-campaigns-num-included, tables-without-models score 0, and native alone accepts 4 of those (mut-contact-lists-contact-list-id, mut-contacts-job-title, mut-email-campaigns-num-included, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 44.07 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The slowest case took 17 s in the verifier.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-72a6e41411662621`; archive `spider2__hubspot001--next-v2-72a6e41411662621.tar.gz` (sha256 afc67b0c3467). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-hubspot001-a0811b2896e1"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-hubspot001-a0811b2896e1` (family `spider-hubspot001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 f69435563578, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 b455b5eb3c74), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-769fe09680d950ef`; archive `spider2__hubspot001--next-v2-769fe09680d950ef.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 9 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |
| v2.1-5 | V2 | `tests/next-v2/expected/hubspot__contact_lists.empty-counts-null.jsonl`, `tests/next-v2/expected/hubspot__contact_lists.empty-null.jsonl`, `tests/next-v2/expected/hubspot__contact_lists.empty-sums-null.jsonl`, `tests/next-v2/expected/hubspot__contacts.empty-counts-null.jsonl`, `tests/next-v2/expected/hubspot__contacts.empty-null.jsonl`, `tests/next-v2/expected/hubspot__contacts.empty-sums-null.jsonl`, `tests/next-v2/expected/hubspot__email_campaigns.empty-counts-null.jsonl`, `tests/next-v2/expected/hubspot__email_campaigns.empty-null.jsonl`, `tests/next-v2/expected/hubspot__email_campaigns.empty-sums-null.jsonl`, `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-2 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-3 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-4 (T1)

`instruction.md` L7: one sentence states that `hubspot__contacts`.`created_date` is a TIMESTAMP with its time of day, not a DATE, and `is_deletable` and `is_dynamic` in `hubspot__contact_lists` are BOOLEAN, as the reference already holds it; answers with a DATE or 0/1 flags there are still rejected, now on a stated rule.

The instruction now states that hubspot__contacts.created_date is a TIMESTAMP with its time of day, not a DATE, and that is_deletable and is_dynamic in hubspot__contact_lists are BOOLEAN columns, as the reference holds it and the verifier already required; answers with a DATE or 0/1 flags there are still rejected, now on a stated rule.

### v2.1-5 (V2)

`tests/next-v2/task.json` and three new files per table in `tests/next-v2/expected/`: in `hubspot__contacts`, `hubspot__email_campaigns` and `hubspot__contact_lists`, the empty email metrics and engagement counts may be NULL instead of 0, the sums together and the counts together.

No line states the empty form of the contact, campaign and contact-list email metrics or of the contact engagement counts, and native does not read them. No contact, campaign or list in the data has a counted send or engagement, so these may now be NULL instead of 0, one form per kind within a table: the sums (total_*) together, and the counts (total_unique_* and count_engagement_*) together.
