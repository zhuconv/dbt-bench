# Changes in next-v2: spider2__xero_new001

Base: original original-80873b60ca63d3cc (tree 80873b60ca63). change.json sha256 20d412058d19. v2.1: task version `next-v2-2cfa0cff74d44c99`, archive `spider2__xero_new001--next-v2-2cfa0cff74d44c99.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E4 | env/clock-pin, env/env.json |
| C2 | E1 | instruction.md |
| C3 | T2 | solution |
| C5 | V2 | verifier/port.json, verifier/cases/amounts-as-float, verifier/cases/balance-sheet-as-float |
| C6 | V2 | verifier |
| C7 | E4 | env/clock-pin/README.md, env/clock-pin/apptainer-clock-pin.def.in, env/env.json |

## C1 (E4)

The upstream balance-sheet SQL reads current_date: the calendar spine runs to the current month + 1 and the year-end CTE casts <current year>||'-2-29' (organization fiscal year ends 02-29). Gold was built with current_date in September 2024. On the real clock (2026-11-25) the real solution fails ('Conversion Error: date field value out of range: "2026-2-29"'); in 2028 it would build but differ. Pin dbt's wall clock to 2024-09-08T12:00:00Z through /usr/local/bin/dbt (env/clock-pin, pinned-epoch 1725796800). Only dbt processes see the pinned date; the native verifier only reads the database. env/env.json declares the clock_pin item (LAYOUT 6.2 env layout), which the image family's clock_pin step reads. It was added on 2026-11-25: without it the x86 images had no /opt/dbt-bench-clock, and the real solution failed there on the real clock (verifier-port witness case, out/verifier-pilot).

## C2 (E1)

LAYOUT v1 4.3: dbt packages are installed at build time and the container has no network. The `dbt deps` bullet becomes our review's final sentence (2026-11-25): "The dbt packages this project uses are already installed, and there is no network access." `dbt deps` works offline with the store, so there is no "do not run" line. Nothing else in the instruction changes.

## C3 (T2)

Replace the copy-gold solve.sh with a real input-based solution: the fivetran/dbt_xero v0.6.2 models (Apache-2.0, byte-identical to upstream, the 2026-11-07 public-SQL lead) built by `dbt run` from the task's raw Xero tables. Under the pinned clock it passes the unchanged native verifier twice with identical outputs (xero__general_ledger, xero__balance_sheet_report, xero__profit_and_loss_report); vs gold all values agree to 9 significant digits (float tails <= 1.2e-10).

### Replaced reference (C3, T2): the original solution

- **What:** `solution/config.json` (8bce1e9b9c24), `solution/gold.duckdb` (c68ac1c09c52), `solution/solve.sh` (d836f544c370); upstream https://huggingface.co/datasets/harborframework/harbor-datasets at 82d1fb0c144d28b1fd9852006cee0a39e74bd4a8 (datasets/spider2-dbt/xero_new001/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:xero__balance_sheet_report, deliverables:xero__general_ledger, deliverables:xero__profit_and_loss_report, workflow:xero__balance_sheet_report, workflow:xero__general_ledger, workflow:xero__profit_and_loss_report).
  - `main.xero__general_ledger`: 4033 of 4033 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "4033 rows" in gold.
  - `main.xero__balance_sheet_report`: 1170 of 1170 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "1170 rows" in gold.
  - `main.xero__profit_and_loss_report`: 129 of 129 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "129 rows" in gold.
- **Problem:** `original/solution/solve.sh` L37-52: For each table config.json names, it copies the expected output from /solution/gold.duckdb (L24; the same bytes as tests/gold.duckdb), ATTACHed read-only at L34, into the task database: DROP VIEW and DROP TABLE (L40-L41), then CREATE TABLE AS SELECT * FROM gold_db.<table> (L45). It writes no dbt model and reads none of the task's inputs. Here it copies 3 table(s): xero__general_ledger, xero__balance_sheet_report, xero__profit_and_loss_report.
- **Problem:** `original/solution/config.json` L5-9: condition_tabs: the tables the script copies from gold.
- **Why not used:** contradicts instruction.md L18: "Complete or fix the dbt models to produce the correct table outputs. Run `dbt run` to execute the transformations."; contradicts instruction.md L24: "- Run `dbt run` to execute all models".

## C5 (V2)

Deep review-rules pass, A (R1 under our review's A5 rule; our review's checklist research/recheck/review-rules-checklist.md 6eee60018955). Q2 of our review's ruling of 2026-12-02, through our review, verbatim: 'approved under A5: abs_tol 0.01 on the 9 columns, with one equivalent per port (the columns as FLOAT). The 2 balance_sheet net_amount columns that native rejects stay as they are.' Our review's ruling on our review's correction to Q2 (2026-12-02, through our review), (A), verbatim in part: 'R1's exception keeps a floor where a rounding moves a cell that native or a category rejects. Here every moved cell stays inside native's band, and native accepts each moved table.' xero_new001: 'balance_sheet_report.net_amount gets abs 0.01 (native's band). A FLOAT-stored balance sheet still fails both native and the port, since its errors exceed 0.01.' quickbooks001: 'running_converted_balance gets abs 0.01, the band native gives its twin running_balance.' 'Each port's equivalent becomes the natural form: the amounts as FLOAT, with the sums computed from them.' 'One entry per port for Q2 and this together.' The columns here (xero__general_ledger: gross_amount, net_amount, tax_amount; xero__profit_and_loss_report: net_amount; xero__balance_sheet_report: net_amount) are DOUBLE in gold. Native (test_dbt.py L56-58, abs 0.01) accepts the ledger amounts held as FLOAT, single precision (forms9), and the sums computed from them (forms11); the port compared them at rel 1e-9 (from_gold), so it failed that form (forms9 in the task image: evidence/verifier/review-rules-float32-1202.json). The text names no type or precision for them, and the balance sheet and the profit and loss sum the ledger's net_amount. From a FLOAT ledger, the balance sheet moves by at most 0.0025 in 512 of 1170 rows and the profit and loss by at most 0.00083 in 105 of 129 (forms11), and native accepts both moved tables. So the balance sheet's net_amount takes native's band too (our review's (A)). A balance sheet stored as FLOAT has errors up to 0.015, and native and the port both reject it: negative balance-sheet-as-float. port.json's from_gold overrides now give them abs_tol 0.01, as native. Equivalent amounts-as-float, the natural form; new negative balance-sheet-as-float. No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups of the earlier files in out/superseded-evidence/xero_new001-float32-1202/.

## C6 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; pendo001 pattern). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: xero__general_ledger, xero__balance_sheet_report, xero__profit_and_loss_report in every gold column, against gold base tables. Native: test_dbt.py checks xero__general_ledger: 24 of 28 columns (not created_date_utc, reference, source_relation, description); xero__balance_sheet_report: 6 of 8 columns (not date_month, source_relation); xero__profit_and_loss_report: 7 of 9 columns (not date_month, source_relation). Built with tools/port_verifier.py on next-v2-spider-xero_new001-c0c8a75702f1 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-6d972466b77ef747); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 2 runs (cases-summary.json, cases-summary-x1.json), 8/8 as expected: real-solution, oracle, amounts-as-float score 1; mut-balance-sheet-report-source-relation, mut-general-ledger-description, mut-profit-and-loss-report-source-relation, tables-without-models, balance-sheet-as-float score 0, and native alone accepts 4 of those (mut-balance-sheet-report-source-relation, mut-general-ledger-description, mut-profit-and-loss-report-source-relation, tables-without-models); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 38.87, 16.44 on 64 cores). Budget: native 200 s + added 380 s, within the task's verifier timeout of 600 s (task.toml) less 10 s. Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C4: our review's plan 766b2ffb79f2, pilot pilot-2 (its port-record.json), groups g1 (with the oracle), x1, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/spider2__xero_new001-rerecord-1202/. The slowest case took 21 s in the verifier.

## C7 (E4)

Release wording for the clock pin: the aarch64 build of the clock shim is recorded, and the clock-pin notes no longer name build hosts or internal roles. env/clock-pin/README.md (a2db4a78e801 -> 81ea867ea533) is the copy all six clock-pinned tasks now share: line 3 says what the folder is ('An env input of the task's image family') instead of naming its owners, and the build lines record both shims by sha256, x86_64 1c30f416c44c and aarch64 0da2ff4a3b30, each from two byte-equal builds of pinclock.c (d929105419c7) in the pinned gcc image (its arm64 variant for aarch64); no other line changes. env/clock-pin/apptainer-clock-pin.def.in (c7fe65008c39 -> df9929665054) changes only on line 1, which now ends '(ARM64; also works on x86_64).' and no longer names a build host. env/env.json (4cdbdb752758 -> 9cdcc934c188): "schema" becomes "next-v2-env/1", and its files list gives the two new sha256; the pinned epoch (1725796800), pinclock.c, dbt-wrapper.sh and Dockerfile.clock-pin are unchanged. evidence/shim-aarch64.json is the aarch64 build record: the shim's sha256, the compiler image digest and command, the two builds byte-equal, an AArch64 ELF, and a pin test in which `date` under the shim gave the pinned hour of its test epoch (2026-11-08T12) instead of the real one. Earlier citations now carry the new sha256: env/env.json in C1. No check reads these notes and the shim's code is unchanged, so the verdicts stand. The clock-pin folder is part of the task's image recipe, so the task gets a new env_id; it is re-assembled and piloted.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-5de6ef27fe80807a`; archive `spider2__xero_new001--next-v2-5de6ef27fe80807a.tar.gz` (sha256 fbf4a4127fd9). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-spider-xero_new001-a5a851e29953"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-spider-xero_new001-a5a851e29953` (family `spider-xero_new001`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 0c74d1bae1aa, verifier `next-v2-verifier-a32771c7829d`): 15 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (2 files). They come from the aarch64 facts (sha256 1373a78673a1), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-2cfa0cff74d44c99`; archive `spider2__xero_new001--next-v2-2cfa0cff74d44c99.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |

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

`instruction.md` L5: one sentence states that `date_month` in the balance sheet and profit and loss reports is a DATE, the first day of the month, as the reference already holds it; answers with a TIMESTAMP there are still rejected, now on a stated rule.

The instruction now states that date_month in the balance sheet and profit and loss reports is a DATE, the first day of the month, as the reference holds it and the verifier already required; answers with a TIMESTAMP there are still rejected, now on a stated rule.
