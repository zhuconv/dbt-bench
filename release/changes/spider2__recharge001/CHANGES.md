# Changes in next-v2: spider2__recharge001

Base: variant phase3-instruction-0c3e4af5d89c7193 (tree 3bbd9d3d7775). change.json sha256 4d296be35f7a. v2.1: task version `next-v2-a47fdf3968c17c74`, archive `spider2__recharge001--next-v2-a47fdf3968c17c74.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | env/project-overlay |
| C2 | E1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T2 | solution |
| C6 | V2 | verifier/port.json, verifier/cases/amount-as-decimal |
| C7 | V2 | verifier |
| C8 | E1 | env/env.json |

## C1 (E1)

Stripped-seed class (our review, report 2: E1, ref() becomes source() for raw inputs, never for deliverables). As shipped, dbt cannot parse the project: "Model 'model.recharge_source.stg_recharge__order_tmp' depends on a node named 'order_data' which was not found". The project's dbt_project.yml sets the package var order to "{{ ref('order_data') }}", the seed of the upstream integration tests; the CSV was never shipped. order_data is a raw input: main.order_data is a raw Recharge table in the initial DB, and the only deliverable is recharge__charge_line_item_history. The fix swaps the two lines exactly as the file's own comments describe: the ref override is commented out, so the package default "{{ source('recharge','order') }}" applies, and recharge_order_identifier: "order_data" is uncommented. After the fix all 33 provided models build, and the 51 relations already in the initial DB are rebuilt exactly equal.

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes. Applied to the phase-3 instruction (the base).

## C3 (T1)

Our review's note: the instruction does not say how a NULL refund is output. Both charges have NULL total_refunds. The upstream model and gold add a refund line only when total_refunds > 0, so there are no refund lines and 8 rows. A refund line per charge with a NULL amount gives 10 rows and native 0. The phase-3 contract review also left refund-row inclusion unspecified. Per the T1 rule, gold's reading is written after the phase-3 discount sentence, so gold stays unchanged: "Add a refund line only for a charge whose total refunds are greater than zero; a charge with no refunds (zero or NULL) gets no refund line."

## C4 (T2)

Replace the copy-gold solve.sh with a real input-based solution. It runs `dbt run` on the task's raw Recharge tables with fivetran/dbt_recharge 0.3.0 recharge__charge_line_item_history.sql (Apache-2.0), byte-identical to upstream. The release choice uses the inputs only. The task project declares version '0.3.0'. Its files match 0.3.0 and 0.3.1 equally, but only 0.3.0's deliverable values percentage discounts the way the phase-3 instruction asks (discount_value / 100 * total_line_items_price, rounded to 2 decimals); 0.3.1 takes total_discounts from charges. The file is also the public-SQL lead supplied on 2026-11-07 (same sha256). With C1 it scores native 1 twice with identical outputs and equals gold exactly (8 rows, all columns and types). nop scores 0. Clock (our review clock scan, needs_look): int_recharge__calendar_spine reads current_date only in the {% else %} branch of {% if execute %} (parse and compile without a run); at run time its range comes from the charge source, and no model refs it, so it is outside recharge__charge_line_item_history's lineage. The deliverable and the spine are identical under pinned 2024-09-08, pinned 2031-03-01 and the real clock (evidence/clock/three-clocks.json): no clock pin is needed.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/config.json` (d63267f3075d), `solution/gold.duckdb` (54a92aef29ab), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/recharge001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:recharge__charge_line_item_history, workflow:recharge__charge_line_item_history).
  - `main.recharge__charge_line_item_history`: 8 of 8 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "8 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 1 table(s): recharge__charge_line_item_history.
- **Problem:** `original/solution/config.json` L5-7: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L20: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L26: "- Run `dbt run` to execute all models".

## C6 (V2)

Deep review-rules pass, A (R1; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955; our review's approval of 2026-12-02 under our review's A5 rule for pass-through columns, decisions.md batch 3: 'google_play001 A5 two pass-through columns to abs 0.01'). recharge__charge_line_item_history.amount is FLOAT in gold, a pass-through of the source's single-precision value. The port compared it at rel 1e-9 with gold's float32 value, so the same values held as DECIMAL(10,2) or as a DOUBLE rounded to 2 places failed the port; native (test_dbt.py L56-58, abs 0.01) accepts both (forms8 in the task image: evidence/verifier/review-rules-a-1202.json). The text names no type or precision for the column, and no other cell derives from it (the only native-checked table; no column of it is computed from amount), so R1 applies with no exception: port.json's from_gold override gives it abs_tol 0.01, as native. New equivalent case amount-as-decimal: amount as DECIMAL(10,2), rounded to 2 places in the final select (the real solution keeps the source's FLOAT, as gold does). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/recharge001-a-1202/.

## C7 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: recharge__charge_line_item_history in every gold column, against gold base tables. Native: test_dbt.py checks recharge__charge_line_item_history: 7 of 9 columns (not charge_row_num, source_index). Built with tools/port_verifier.py on next-v2-spider-recharge001-ff34d31f1e07 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-fa156e315231a750); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 2 runs (cases-summary.json, cases-summary-x1.json), 5/5 as expected: real-solution, oracle, amount-as-decimal score 1; mut-charge-line-item-history-charge-row-num, tables-without-models score 0, and native alone accepts 2 of those (mut-charge-line-item-history-charge-row-num, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 33.04, 42.17 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C5: our review's plan 766b2ffb79f2, pilot pilot-2 (its port-record.json), groups g1 (with the oracle), x1, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__recharge001-rerecord-1202/. The slowest case took 11 s in the verifier.

## C8 (E1)

Release wording: env/env.json's "schema" string becomes "next-v2-env/1", so the environment manifest no longer carries an internal name. Nothing else in env.json changes: the same items and the same files with the same sha256. Assembly, the clock scan and the image build read only the items and their files, never that string, so the assembled environment differs only in this file. env/env.json goes from f209b0dd0592 to 002b8fb6f141. Earlier citations now carry the new sha256: env/env.json in C1. No check reads it, so the verdicts stand.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-be74deaf38fb1187`; archive `spider2__recharge001--next-v2-be74deaf38fb1187.tar.gz` (sha256 f69228e1a23b). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-recharge001-ff34d31f1e07"`, the environment's id (was `task.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-recharge001-ff34d31f1e07` (family `spider-recharge001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 2dfc958d4217, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 6505ac6d319f), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a47fdf3968c17c74`; archive `spider2__recharge001--next-v2-a47fdf3968c17c74.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py`, `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/task.json`, `tests/next-v2/checks.py`: charge_row_num is checked as a numbering of each charge's line items (1 to n, each once), not against the reference's order.

charge_row_num numbers a charge's line items, and no line fixes their order, so it is no longer compared with the reference's numbering; within each charge its values must be 1 to n, each once.
