# Changes in next-v2: spider2__social_media001

Base: original original-068859e79322d414 (tree 068859e79322). change.json sha256 9bbb9eafa1ad. v2.1: task version `next-v2-e195b40800f9cd61`, archive `spider2__social_media001--next-v2-e195b40800f9cd61.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | env/project-overlay |
| C2 | E1 | instruction.md |
| C3 | D1 | tests/gold.duckdb |
| C4 | T2 | solution |
| C6 | T1 | overlay/instruction.md, verifier/cases/instagram-counts-null, verifier/cases/rollup-unreported-zero, verifier/cases/linkedin-counts-null |
| C7 | V2 | verifier |
| C8 | E1 | env/env.json |

## C1 (E1)

As shipped, `dbt run` fails in the provided model social_media_reporting__facebook_posts_reporting with 'Binder Error: GROUP BY clause cannot contain aggregates!'. The model selects 7 plain columns and 3 sums but calls dbt_utils.group_by(8), so the 8th group-by position is coalesce(sum(clicks),0). The initial DB holds this model's output with 11 columns: source_relation sits between page_name and platform. The shipped SQL lost that line. Restoring it makes group_by(8) cover the 8 plain columns. The rebuilt relation equals the initial DB's table exactly (2 rows, same columns and types), and all 62 relations already in the initial DB are unchanged. The deliverables are the instagram, linkedin, twitter and rollup reports (documented, no SQL).

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (D1)

Gold's social_media_reporting__rollup_report._dbt_source_relation cannot be produced in the task environment. dbt_utils.union_relations writes each row's relation as "<catalog>"."<schema>"."<table>", and DuckDB names the catalog after the database file. Gold was built in social_media_reporting.duckdb: its rows say "social_media_reporting", and its staging views reference that catalog by name. The task ships social_media.duckdb, so every build in the task, including the real solution, writes "social_media". This is the only difference between the real solution and gold in all 4 deliverables. Native does not check this column, so it is invisible today, but a by-name comparison would reject every correct solution. The fix rewrites only that catalog prefix in the 180 values (4 distinct relations) with evidence/gold-fix/fix_source_relation_catalog.py (duckdb 1.2.2). The other 13 columns are equal as multisets, every other relation is unchanged, and the real solution equals the new gold exactly. Native scores solution 1 and nop 0 against it. Gold sha256 11ed4211649319ea1a2abff818fb02064c3bd7c41ed32b0f74666b74da723c23 becomes 948e46d4c758b48cf974379d3bc40ac207e7bf09f16fe429935d852928ff7c59 (given by store ref in overlay-refs.json, LAYOUT 6.2; the bytes are in the inputs store).

### Replaced reference (C3, D1): the original gold

- **What:** `tests/gold.duckdb` (11ed42116493); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/social_media001/tests/gold.duckdb). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:social_media_reporting__rollup_report).
  - `main.social_media_reporting__rollup_report`: 180 of 180 gold rows differ (2520 cells; the original has 180 rows).
    - _dbt_source_relation = ""social_media_reporting"."main"."social_media_reporting__twitter_posts_reporting"", clicks = 0, comments = 0, created_timestamp = "2019-07-02T08:48:03", impressions = 0, likes = 0, page_id = "18ce54lbsn8", page_name = "Fivetran", platform = "twitter", post_id = "1145977", post_message = NULL, post_url = "https://twitter.com/p/status/1145977", shares = 0, source_relation = "": `(row)` is "present" in the original, "absent" in gold.
    - _dbt_source_relation = ""social_media_reporting"."main"."social_media_reporting__twitter_posts_reporting"", clicks = 0, comments = 0, created_timestamp = "2019-03-29T16:07:34", impressions = 0, likes = 0, page_id = "18ce54lbsn8", page_name = "Fivetran", platform = "twitter", post_id = "1111661", post_message = NULL, post_url = "https://twitter.com/p/status/1111661", shares = 0, source_relation = "": `(row)` is "present" in the original, "absent" in gold.
    - _dbt_source_relation = ""social_media_reporting"."main"."social_media_reporting__twitter_posts_reporting"", clicks = 0, comments = 0, created_timestamp = "2017-12-14T16:07:25", impressions = 0, likes = 0, page_id = "18ce54lbsn8", page_name = "Fivetran", platform = "twitter", post_id = "9413388", post_message = NULL, post_url = "https://twitter.com/p/status/9413388", shares = 0, source_relation = "": `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `tests/gold.duckdb` L1: gold.duckdb (kept in the inputs store) holds "social_media_reporting"."main".<table> in all 180 rows of social_media_reporting__rollup_report._dbt_source_relation: the catalog is the file gold was built in. The other 13 columns equal the new gold's as multisets, and the other three deliverables are equal (evidence/gold-fix/orig-vs-fixed.json). The port compares this table without a key, so each of the 180 rows has no matching row and all 14 of its cells count (2520).
- **Problem:** `original/environment/dbt_project/dbt_packages/dbt_utils/macros/sql/union.sql` L103: union_relations writes each row's source relation as a string, "<catalog>"."<schema>"."<table>", and DuckDB names the catalog after the database file, so every build from the task's social_media.duckdb writes "social_media".
- **Why not used:** evidence beyond the text: No build from the shipped social_media.duckdb can write "social_media_reporting": the value names a database file the task does not ship. The real solution differs from the original gold only in this column, in all 180 rows (evidence/sol-a-vs-gold.json), and equals the new gold exactly (evidence/gold-fix/sol-a-vs-fixed-gold.json). Native skips the column (tests/config.json condition_cols for the rollup omit column 0), so with the old gold in place it scores the release's solution 1.; the instruction leaves this open; gold follows the value every build in the task writes, "social_media"."main".<table>, which the real solution writes; only that catalog prefix is rewritten (evidence/gold-fix/fix_source_relation_catalog.py)..

## C4 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Facebook Pages, Instagram Business, LinkedIn Pages and Twitter Organic tables with fivetran/dbt_social_media_reporting 0.5.0 social_media_reporting__instagram_posts_reporting, __linkedin_posts_reporting, __twitter_posts_reporting and __rollup_report (Apache-2.0), byte-identical to upstream, on top of C1 (whose Facebook model then equals upstream 0.5.0 exactly). The release choice uses the inputs only. The task project declares version '0.5.0', and the 4 deliverables are identical in 0.3.0 through 0.6.0. There is no public-SQL lead for this task. It scores native 1 twice with identical outputs. Against the original gold, the 3 platform models are exactly equal and the rollup differs only in _dbt_source_relation (C3). Against C3's gold, all 4 are exactly equal. nop scores 0.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/config.json` (2cf2c96fbcf3), `solution/gold.duckdb` (11ed42116493), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/social_media001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:social_media_reporting__instagram_posts_reporting, deliverables:social_media_reporting__linkedin_posts_reporting, deliverables:social_media_reporting__rollup_report, deliverables:social_media_reporting__twitter_posts_reporting, workflow:social_media_reporting__instagram_posts_reporting, workflow:social_media_reporting__linkedin_posts_reporting, workflow:social_media_reporting__rollup_report, workflow:social_media_reporting__twitter_posts_reporting).
  - `main.social_media_reporting__instagram_posts_reporting`: 3 of 3 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "3 rows" in gold.
  - `main.social_media_reporting__twitter_posts_reporting`: 100 of 100 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "100 rows" in gold.
  - `main.social_media_reporting__rollup_report`: 180 of 180 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "180 rows" in gold.
  - `main.social_media_reporting__linkedin_posts_reporting`: 75 of 75 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "75 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 3 table(s): social_media_reporting__instagram_posts_reporting, social_media_reporting__twitter_posts_reporting, social_media_reporting__rollup_report.
- **Problem:** `original/solution/config.json` L5-9: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L22: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L28: "- Run `dbt run` to execute all models".

## C6 (T1)

Deep review-rules pass, D (R4; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's ruling of 2026-12-02 through our review: 'R4 (D): approved ... one negative per model. Check every column a sentence names against the start state', corrected after the natural negatives (xero_new001 and apple_store001 dropped: their natural negatives pass native)). Native (tests/test_dbt.py, condition_cols in tests/config.json) fails NULL where gold has 0 from the reference's coalesce, and 0 where the rollup has NULL for a metric the platform's posts model doesn't have; no text line stated either form. The natural negatives fail native: instagram-counts-null (the Instagram sums without their coalesce, native 0.0), linkedin-counts-null (the LinkedIn sums without their coalesce, so NULL in the rollup, native 0.0) and rollup-unreported-zero (the rollup's metrics coalesced to 0, native 0.0); evidence/verifier/review-rules-r4-1202.json has gold's form, the runs and the start-state docs of every column the sentences name. R4 makes an empty count 0 unless the text marks NULL, so T1 sentences state native's form, as paragraphs before '## Environment' (L7, L9): 'In `social_media_reporting__instagram_posts_reporting`, `comments`, `likes` and `impressions` are 0, not NULL, for a post with none recorded.' 'In `social_media_reporting__rollup_report`, a metric is 0, not NULL, for a post with none recorded, and NULL, not 0, on every row of a platform whose posts model in `models/intermediate/intermediate.yml` has no such column.' They add nothing native does not require. The port already rejects both forms; the new negatives show it. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/social_media001-r4-1202/.

## C7 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: social_media_reporting__instagram_posts_reporting, social_media_reporting__twitter_posts_reporting, social_media_reporting__rollup_report, social_media_reporting__linkedin_posts_reporting in every gold column, against gold base tables. Native: test_dbt.py checks social_media_reporting__instagram_posts_reporting: 9 of 11 columns (not post_message, source_relation); social_media_reporting__twitter_posts_reporting: 5 of 13 columns; social_media_reporting__rollup_report: 11 of 14 columns (not _dbt_source_relation, page_name, source_relation); social_media_reporting__linkedin_posts_reporting: not checked. Built with tools/port_verifier.py on next-v2-spider-social_media001-6da692ebb114 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-ab22db3825d1a654); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 2 runs (cases-summary.json, cases-summary-x1.json), 10/10 as expected: real-solution, oracle score 1; mut-instagram-posts-reporting-post-message, mut-linkedin-posts-reporting-page-id, mut-rollup-report-dbt-source-relation, mut-twitter-posts-reporting-clicks, tables-without-models, instagram-counts-null, linkedin-counts-null, rollup-unreported-zero score 0, and native alone accepts 2 of those (mut-rollup-report-dbt-source-relation, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 40.71, 24.4 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C5: our review's plan 766b2ffb79f2, pilot pilot-2 (its port-record.json), groups g1 (with the oracle), x1, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__social_media001-rerecord-1202/. The slowest case took 21 s in the verifier.

## C8 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from 90e4e24b4eca to 17b517b96861. Earlier citations now carry the new sha256: env/env.json in C1. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-ec66976be5ed0459`; archive `spider2__social_media001--next-v2-ec66976be5ed0459.tar.gz` (sha256 e1910ef909ba). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-social_media001-6da692ebb114"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-social_media001-6da692ebb114` (family `spider-social_media001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 938a517660b2, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 a843023dc5b7), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-e195b40800f9cd61`; archive `spider2__social_media001--next-v2-e195b40800f9cd61.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 2 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |
| v2.1-5 | V2 | `tests/next-v2/expected/social_media_reporting__linkedin_posts_reporting.empty-null.jsonl`, `tests/next-v2/expected/social_media_reporting__twitter_posts_reporting.empty-null.jsonl`, `tests/next-v2/task.json` |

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

`tests/next-v2/task.json`: the rollup's _dbt_source_relation and the LinkedIn posts report's created_timestamp are not compared.

The rollup report's _dbt_source_relation is a union helper column the instruction does not ask for, and the LinkedIn posts report's created_timestamp may be text or a timestamp; neither is compared now. The rollup's created_timestamp still checks the same instants.

### v2.1-5 (V2)

`tests/next-v2/task.json` and one new file each in `tests/next-v2/expected/`: in the Twitter and LinkedIn posts reports, the metrics of a post whose source records nothing may be NULL instead of 0; the rollup keeps 0.

No line states the empty form of the Twitter and LinkedIn posts reports' metrics (the instruction states 0 for the Instagram report and the rollup only), and native does not read them. For a post whose source records nothing, the metrics may now be NULL instead of 0, all of a table's metrics in one form; the rollup still has 0 for such a post.
