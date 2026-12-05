# Changes in next-v2: spider2__quickbooks002

Base: original original-db1b00552b854fb1 (tree db1b00552b85). change.json sha256 2049201fa965. v2.1: task version `next-v2-0c61c92d3d5ae8cc`, archive `spider2__quickbooks002--next-v2-0c61c92d3d5ae8cc.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T2 | solution |
| C5 | T1 | overlay/instruction.md, verifier/cases/bill-estimate-zero |
| C6 | V2 | verifier |

## C1 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C2 (T1)

The instruction asks for 'overdue days' but does not say from which day overdue is counted. All 5 rows (4 bills, 1 invoice) have a remaining balance, a due date in 2020-2021 and no payment, so the readings differ on every row. Counting from payments, the reading models/quickbooks.yml gives for days_overdue ('The recent payment minus the due date'), gives is_overdue false and days_overdue 0; the upstream model and gold do this. Counting from today gives is_overdue true and 2121-2169 days on the real clock. Per the T1 rule, the gold's reading is written into the instruction, so gold stays unchanged: overdue comes from the most recent payment; no payment means not overdue, with days_overdue 0.

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw QuickBooks tables with fivetran/dbt_quickbooks 0.14.1 quickbooks__ap_ar_enhanced.sql (Apache-2.0), byte-identical to upstream; it is the same in 0.14.0. The task project is cut from 0.14.1: 24 of its 29 model, macro and project files are byte-identical, and the 5 that differ are Spider edits, including DuckDB string casts in 3 transaction_lines models. The file is also the public-SQL lead supplied on 2026-11-07 (same sha256). It scores native 1 twice with identical outputs and equals gold exactly in all 27 columns of the 5 rows. nop scores 0. The model reads no clock.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (fcb85ee56bc3), `solution/gold.duckdb` (9781284f248b), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/quickbooks002/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:quickbooks__ap_ar_enhanced, workflow:quickbooks__ap_ar_enhanced).
  - `main.quickbooks__ap_ar_enhanced`: 5 of 5 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "5 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): quickbooks__ap_ar_enhanced.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C5 (T1)

Deep review-rules pass, D (our review's checklist research/recheck/review-rules-checklist.md 6eee60018955). Option (1), our review's reason, verbatim: 'Where native never reads a column, the T1 is the only statement of what the port checks (ruling 5). Without it, the port fails an answer the text allows, and I don't want that as a known strictness when a sentence fixes it.' our review's test for it: if the agent's SQL makes the NULL, a sentence marks NULL, with a negative giving 0; a pass-through from a start-state model gets none. our review's approval of the wording and of the columns found in the derive.py deliverables (2026-12-02), verbatim in part: 'Check every column a sentence names against the start-state yml of its model: those are the visibility rule's names, and the store_listing_visitors / total_store_visitors conditions count too.' and 'google_play001's average_rating and jira001's 12 other averages and medians: covered by the Q1 sentences as drafted. The start-state pass-throughs get no sentence, agreed. intercom001 and shopify002: approved under (1), each with its negative.' The agent's own union writes the bill arm (cast(null as numeric) in the real solution), and gold is NULL on the 4 bill rows. The start project's int_quickbooks__invoice_join gives an invoice without an estimate 0 (L103-104), so 0 for a bill is a reasonable answer that the port failed. The yml calls both 'of the bill or invoice (if applicable)'. Gold is NULL exactly where the sentence says (out/review-class/gold_conditions.py), and every column it names is in the start-state yml of its model (yml_check.py; both in evidence/verifier/review-rules-class-1202.json, with native's verdicts on gold's 0 forms, forms10). T1, as a paragraph before '## Environment': L7: 'In `quickbooks__ap_ar_enhanced`, `estimate_total_amount` and `estimate_total_converted_amount` are NULL, not 0, for a bill.' The port already checks the NULL form, so only the text changes; the new negative shows it (bill-estimate-zero: native 1.0, the port fails deliverables:quickbooks__ap_ar_enhanced). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/quickbooks002-class-1202/.

## C6 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: quickbooks__ap_ar_enhanced in every gold column, against gold base tables. Native: test_dbt.py checks quickbooks__ap_ar_enhanced: 10 of 27 columns. Built with tools/port_verifier.py on next-v2-spider-quickbooks002-a8bbf2149e63 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-6f611bbc3d636c58); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 2 runs (cases-summary.json, cases-summary-x1.json), 5/5 as expected: real-solution, oracle score 1; mut-ap-ar-enhanced-is-overdue, tables-without-models, bill-estimate-zero score 0, and native alone accepts 3 of those (mut-ap-ar-enhanced-is-overdue, tables-without-models, bill-estimate-zero); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 46.19, 29.76 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C4: our review's plan 766b2ffb79f2, pilot pilot-2 (its port-record.json), groups g1 (with the oracle), x1, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__quickbooks002-rerecord-1202/. The slowest case took 51 s in the verifier.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-e0ec04242124f21d`; archive `spider2__quickbooks002--next-v2-e0ec04242124f21d.tar.gz` (sha256 f80bfe54bdb5). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-quickbooks002-a8bbf2149e63"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-quickbooks002-a8bbf2149e63` (family `spider-quickbooks002`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 1bedabe90a32, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 ed8dd8602f58), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-0c61c92d3d5ae8cc`; archive `spider2__quickbooks002--next-v2-0c61c92d3d5ae8cc.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

`tests/next-v2/task.json`: source_relation and customer_vendor_address_line are not compared.

source_relation and customer_vendor_address_line are empty text in the reference where an answer may as well leave them NULL, and no line settles it, so they are no longer compared.
