# Changes in next-v2: spider2__quickbooks001

Base: original original-df2fa9497781fa6f (tree df2fa9497781). change.json sha256 c76dcdea54bb. v2.1: task version `next-v2-b8c40f6f5e660046`, archive `spider2__quickbooks001--next-v2-b8c40f6f5e660046.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1, E4 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T2 | solution |
| C5 | D1, V3, E4 | tests/gold.duckdb |
| C7 | V2 | verifier/port.json, verifier/cases/amounts-as-float |
| C8 | V2 | verifier |

## C1 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet (L23) becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line.

## C2 (T1, E4)

Our review's ruling of 2026-12-01 on q1: running_balance is each day's closing balance. The instruction says nothing of the running balances; the project's own doc says "The running balance of the account by each individual day". Upstream computes them with rows unbounded preceding ordered only by date within account, class and source, so same-day lines (38 of 76) take an order no rule fixes: 19 tie-break rules tried, none reproduces the original gold, and two runs differed in 5 rows. A sentence after L5 (new L7) says: "`running_balance` and `running_converted_balance` are the account's balance at the end of each transaction date (per account, class and source), so all lines on the same date share it." L7-L26 move down two lines (this paragraph, with C3's sentence, and a blank line).

## C3 (T1)

Our review's ruling of 2026-12-01 (T1 default, following gold): L5 says "ensuring each transaction has an offsetting debit and credit entry", which an agent could read as asking it to add offsetting lines. Journal entries 112 and 116 are the only entries that reach the ledger, and each has one Debit line and no Credit line in the raw data (evidence/journal-entries.json); gold keeps them unbalanced. The same new paragraph goes on: "Journal entries 112 and 116 have only a debit line in the raw data; they stay unbalanced in the general ledger, as in the raw data, and no offsetting lines are added for them."

## C4 (T2)

Replace the copy-gold solve.sh (d836f544c370, which copies gold's table into the task database) with a real input-based solution. It runs `dbt run` on the task's raw QuickBooks tables with fivetran/dbt_quickbooks 0.14.1 quickbooks__general_ledger.sql (Apache-2.0; the same in 0.14.0) and two edits our review approved on 2026-12-01: union_relations' column_override types amount and converted_amount as DOUBLE (upstream types each column after the first relation it unions, int_quickbooks__purchase_double_entry, whose amounts are INTEGER, so payments 16541, 20997 and 5936 lose their cents: 15702, 403 and 8324 instead of 15702.37, 403.25 and 8324.1), and both running balances use `range between unbounded preceding and current row` over transaction_date, each day's closing balance (C2). With C5's gold: native 1 twice, the output equal to gold exactly, the two runs identical; nop 0.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/config.json` (6bc768549289), `solution/gold.duckdb` (e87f7e2da88c), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/quickbooks001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:quickbooks__general_ledger, workflow:quickbooks__general_ledger).
  - `main.quickbooks__general_ledger`: 76 of 76 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "76 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): quickbooks__general_ledger.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C5 (D1, V3, E4)

Our review's ruling of 2026-12-01 on q1: keep the cents, make running_balance each day's closing balance, regenerate the ledger gold and check it by independent recomputation. evidence/gold-fix/regenerate_gl.py (duckdb 1.2.2) copies the original gold and replaces only main.quickbooks__general_ledger with the table the real solution built (run real-1201-a; real-1201-b identical), rows ordered by unique_id; every other table is as it was. evidence/gold-fix/recompute_gl.py checks it without the solution: the three payments' cents on both their lines, every running balance recomputed in Python as the sum of the account's adjusted amounts dated on or before the line's date (0 mismatches), and the cells that change against the original gold: amount, adjusted_amount and adjusted_converted_amount on 6 lines, running_balance and running_converted_balance on 50 (evidence/gold-fix/recompute.json). Native under the original gold rejected a ledger that keeps the cents (V3) and depended on the same-day order (E4). Gold sha256 e87f7e2da88cfe6cc2bccd513aec1887f40baefa135c66193fc2faa20303bb4d becomes 54e4b92c79248e5f1b79e0adc7615e3de1c5902a60bf6e8b5e794836291b0bc9, given by store ref in overlay-refs.json (LAYOUT 6.2); the bytes are in the inputs store.

### Replaced reference (C5, D1, V3, E4): the original gold

- **What:** `tests/gold.duckdb` (e87f7e2da88c); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/quickbooks001/tests/gold.duckdb). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 0.0; port verdict fail (deliverables:quickbooks__general_ledger).
  - `main.quickbooks__general_ledger`: 50 of 76 gold rows differ (1400 cells; the original has 76 rows).
    - account_class = "Asset", account_current_balance = 93234, account_id = "40", account_name = "dd6e03342a9e50cf278448f99e66d998", account_number = NULL, account_sub_type = "195917574edc9b6bbeb5be9785b6a479", account_transaction_type = "debit", account_type = "Bank", adjusted_amount = 15702, adjusted_converted_amount = 15702, amount = 15702, class_id = NULL, customer_id = "2103", department_id = NULL, financial_statement_helper = "balance_sheet", is_sub_account = false, parent_account_name = "dd6e03342a9e50cf278448f99e66d998", parent_account_number = NULL, running_balance = 101987, running_converted_balance = 101987, source_relation = "", transaction_date = "2019-10-09", transaction_id = "16541", transaction_index = 0, transaction_source = "payment", transaction_type = "debit", unique_id = "038590ef991bf68acc85cc2a50e16b2f", vendor_id = NULL: `(row)` is "present" in the original, "absent" in gold.
    - account_class = NULL, account_current_balance = NULL, account_id = NULL, account_name = NULL, account_number = NULL, account_sub_type = NULL, account_transaction_type = NULL, account_type = NULL, adjusted_amount = -36, adjusted_converted_amount = -36, amount = 36, class_id = NULL, customer_id = NULL, department_id = "2", financial_statement_helper = NULL, is_sub_account = NULL, parent_account_name = NULL, parent_account_number = NULL, running_balance = -468667, running_converted_balance = -468667, source_relation = "", transaction_date = NULL, transaction_id = "372", transaction_index = 0, transaction_source = "purchase", transaction_type = "credit", unique_id = "11283eac46a1514acdb0f3e0b7c0504f", vendor_id = "18": `(row)` is "present" in the original, "absent" in gold.
    - account_class = NULL, account_current_balance = NULL, account_id = NULL, account_name = NULL, account_number = NULL, account_sub_type = NULL, account_transaction_type = NULL, account_type = NULL, adjusted_amount = -33, adjusted_converted_amount = -33, amount = 33, class_id = NULL, customer_id = NULL, department_id = "1", financial_statement_helper = NULL, is_sub_account = NULL, parent_account_name = NULL, parent_account_number = NULL, running_balance = -468587, running_converted_balance = -468587, source_relation = "", transaction_date = NULL, transaction_id = "232", transaction_index = 0, transaction_source = "purchase", transaction_type = "credit", unique_id = "11aeab6795be305f7c5db4f4e4146aa9", vendor_id = "18": `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `tests/gold.duckdb` L1: gold.duckdb (kept in the inputs store) types quickbooks__general_ledger's amount, adjusted_amount and adjusted_converted_amount INTEGER and its running balances HUGEINT. Payments 5936, 16541 and 20997 carry 8324, 15702 and 403 on both their ledger lines (6 lines), where the raw payment_data.total_amount is 8324.1, 15702.37 and 403.25 (evidence/gold-fix/recompute.json). These are upstream dbt_quickbooks 0.14.1's values: its union_relations types each column after the first relation it unions, int_quickbooks__purchase_double_entry, whose amounts are INTEGER (C4).
- **Problem:** `tests/gold.duckdb` L1: Its running_balance and running_converted_balance follow upstream's frame, rows unbounded preceding ordered only by transaction_date within account, class and source, so the lines that share a date take an order no column fixes: two runs of the unchanged upstream model differ in 5 ledger rows (evidence/gold-fix/upstream-runs-a-vs-b.json), and one of them differs from this gold in 6 (upstream-run-a-vs-original-gold.json). With the cents and each day's closing balance (C2), the balances of 50 lines change (recompute.json new_vs_original).
- **Why not used:** contradicts environment/dbt_project/models/quickbooks.yml L293: "        description: The running balance of the account by each individual day."; contradicts environment/dbt_project/models/quickbooks.yml L295: "        description: The running balance of the account by each individual day, --converted with exchange rates applied if available."; evidence beyond the text: It contradicts the source data: payments 5936, 16541 and 20997 have total_amount 8324.1, 15702.37 and 403.25 in the raw payment_data, and gold's ledger lines carry 8324, 15702 and 403 (evidence/gold-fix/recompute.json, cents). Its running balances differ from run to run: two runs of the upstream model differ in 5 rows (evidence/gold-fix/upstream-runs-a-vs-b.json). And they contradict the project's docs, which give the balance "by each individual day" (quickbooks.yml L293, L295). The new gold equals an independent recomputation: every running balance is the sum of the account's adjusted amounts dated on or before the line's date, 0 mismatches in 76 lines (recompute.json closing_balances).; fails native: With the old gold in place, native scores the release's solution 0: "Table 'quickbooks__general_ledger' does not match gold standard" (evidence/original-gold/C5/next-v2.json): native compares amount and running_balance, and the solution keeps the cents and each day's closing balance.; the instruction leaves this open; gold follows our review's q1 ruling of 2026-12-01: keep the cents the source payments carry, and make each running balance the account's balance at the end of the transaction date, which C2's sentence states..

## C7 (V2)

Deep review-rules pass, A (R1 under our review's A5 rule; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955). Q2 of our review's ruling of 2026-12-02, through our review, verbatim: 'approved under A5: abs_tol 0.01 on the 9 columns, with one equivalent per port (the columns as FLOAT). The 2 balance_sheet net_amount columns that native rejects stay as they are.' Our review's ruling on our review's correction to Q2 (2026-12-02, through our review), (A), verbatim in part: 'R1's exception keeps a floor where a rounding moves a cell that native or a category rejects. Here every moved cell stays inside native's band, and native accepts each moved table.' xero_new001: 'balance_sheet_report.net_amount gets abs 0.01 (native's band). A FLOAT-stored balance sheet still fails both native and the port, since its errors exceed 0.01.' quickbooks001: 'running_converted_balance gets abs 0.01, the band native gives its twin running_balance.' 'Each port's equivalent becomes the natural form: the amounts as FLOAT, with the sums computed from them.' 'One entry per port for Q2 and this together.' The columns here (quickbooks__general_ledger: amount, adjusted_amount, adjusted_converted_amount, running_balance, running_converted_balance) are DOUBLE in gold. Native (test_dbt.py L56-58, abs 0.01) accepts the ledger amounts held as FLOAT, single precision (forms9), and the sums computed from them (forms11); the port compared them at rel 1e-9 (from_gold), so it failed that form (forms9 in the task image: evidence/verifier/review-rules-float32-1202.json). The text names no type or precision for them, and running_balance and running_converted_balance are window sums of the adjusted amounts. Held as FLOAT and summed as the reference sums them, they move by at most 0.00039 in 33 of 76 rows (forms11). Native checks running_balance within 0.01 and accepts that table; it doesn't read running_converted_balance, which takes the band of its twin running_balance (our review's (A)). port.json's from_gold overrides now give them abs_tol 0.01, as native. Equivalent amounts-as-float, the natural form. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/quickbooks001-float32-1202/.

## C8 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: quickbooks__general_ledger in every gold column, against gold base tables. Native: test_dbt.py checks quickbooks__general_ledger: 19 of 28 columns. Built with tools/port_verifier.py on next-v2-spider-quickbooks001-843ce1f27b0b (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-a88aa1525fc42d3b); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 2 runs (cases-summary.json, cases-summary-x1.json), 5/5 as expected: real-solution, oracle, amounts-as-float score 1; mut-general-ledger-running-converted-balance, tables-without-models score 0, and native alone accepts 2 of those (mut-general-ledger-running-converted-balance, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 36.21, 18.48 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. The gold is C5's (our review's q1 ruling of 2026-12-01): the ledger regenerated from the real solution, so the real-solution witness equals it by construction; evidence/gold-fix/recompute.json checks its content without the solution. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C6: our review's plan 766b2ffb79f2, pilot pilot-2 (its port-record.json), groups g1 (with the oracle), x1, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__quickbooks001-rerecord-1202/. The slowest case took 45 s in the verifier.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-8806591edc4c6c38`; archive `spider2__quickbooks001--next-v2-8806591edc4c6c38.tar.gz` (sha256 46d821cf28c1). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-quickbooks001-843ce1f27b0b"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-quickbooks001-843ce1f27b0b` (family `spider-quickbooks001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 01460d31310b, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 93a35b3bdadf), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-b8c40f6f5e660046`; archive `spider2__quickbooks001--next-v2-b8c40f6f5e660046.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/expected/quickbooks__general_ledger.source-relation-null.jsonl`, `tests/next-v2/task.json` |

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

`tests/next-v2/task.json`, `tests/next-v2/expected/quickbooks__general_ledger.source-relation-null.jsonl` (new): source_relation may be NULL in every row instead of empty.

The general ledger's source_relation is empty in the reference; an answer that leaves it NULL in every row instead now passes too.
