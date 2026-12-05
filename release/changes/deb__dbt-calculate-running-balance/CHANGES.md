# Changes in next-v2: deb__dbt-calculate-running-balance

Base: next-v1-archive next-v1-1a2239a8ea52c2cd (tree aa6a742509f6). change.json sha256 693a0df3c8e4. v2.1: task version `next-v2-521b3db9b0a1a9d5`, archive `deb__dbt-calculate-running-balance--next-v2-521b3db9b0a1a9d5.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T2 | solution |
| C2 | V2 | verifier |
| C3 | T1 | instruction.md |

## C1 (T2)

The shipped oracle is wrong in two stated respects. (1) Instruction line 115: balance_volatility is 'HIGH' if max_balance_reached > 3 * final_balance. solve.sh adds an unstated first branch, 'when final_balance <= 0 then LOW', so all 764 customers whose final balance is at or below zero get LOW where the stated rule gives HIGH, and their overall_risk_score and risk_category change with it. The audit's record found the same 764 (R-risk-volatility, a confirmed verifier gap: native does not check it), and derive.py's expected rows give 764 of 918. (2) Line 135, 'Use integer 1/0 instead of boolean TRUE/FALSE': solve.sh writes is_high_balance and is_first_transaction as BOOLEAN. Native scores the oracle 1, and the ported audit scores it 0: customer_running_balance fails sql_types and value_types (the BOOLEAN flags), and rpt_risk_assessment fails values (oracle-before-summary.json, oracle-before-next-v2.json). The instruction supports neither, so under our review's oracle rule for validated tasks, solution/ becomes the validated reference: trial 6UH6CrL's project, which the phase-3 audit accepted as one of its two reference witnesses.

### Replaced reference (C1, T2): the original solution

- **What:** `solution/solve.sh` (6f03ae09c40a); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:customer_running_balance, deliverables:rpt_risk_assessment).
  - `finance_analytics.customer_running_balance`: 3691 of 3691 gold rows differ (7382 cells; the original has 3691 rows); SQL types the port rejects: `is_first_transaction` BOOLEAN (the port allows @integer), `is_high_balance` BOOLEAN (the port allows @integer).
    - transaction_id = "001a89f9-39b2-4ebc-be6b-e1d289f696b1": `is_high_balance` is true in the original, 1 in gold.
    - transaction_id = "001a89f9-39b2-4ebc-be6b-e1d289f696b1": `is_first_transaction` is false in the original, 0 in gold.
  - `finance_analytics.rpt_risk_assessment`: 764 of 918 gold rows differ (2292 cells; the original has 918 rows).
    - customer_id = "0009c008-4cc8-44ee-86b0-d1a017d2afc4": `balance_volatility` is "LOW" in the original, "HIGH" in gold.
    - customer_id = "0009c008-4cc8-44ee-86b0-d1a017d2afc4": `overall_risk_score` is 4 in the original, 7 in gold.
    - customer_id = "0009c008-4cc8-44ee-86b0-d1a017d2afc4": `risk_category` is "LOW" in the original, "HIGH" in gold.
- **Problem:** `original/solution/solve.sh` L815: rpt_risk_assessment's balance_volatility starts with a branch the instruction does not state, `when final_balance <= 0 then 'LOW'`: the 764 customers whose final balance is at or below zero get LOW where L115's rule gives HIGH (max_balance_reached > 3 * final_balance), and their overall_risk_score and risk_category change with it
- **Problem:** `original/solution/solve.sh` L545-553: the DuckDB branch of customer_running_balance writes is_high_balance (L545) and is_first_transaction (L553) as BOOLEAN comparisons; the Snowflake branch (L363, L371) writes integer 1/0
- **Why not used:** contradicts instruction.md L115: "| `balance_volatility` | 'HIGH' if max_balance_reached > 3 * final_balance, 'MEDIUM' if > 1.5x, 'LOW' otherwise |"; contradicts instruction.md L135: "- Use integer 1/0 instead of boolean TRUE/FALSE for cross-database compatibility".

## C2 (V2)

Port of the phase3-review-v1/deb balance audit to the next-v2 added layer, with the T2 reference solution (C1). The audit's per-requirement cases are non-runnable artifacts in the original validation runs, so under our review's workday002 rule the port's own cases count: verifier/cases, written by tools/make_cases.py from verifier/cases-spec.json (verifier/cases_spec.py), a negative for each of the 40 enforced audit requirements plus line 135's integer flags, and 9 equivalents. R-backend-before-code is not enforced (DB_TYPE pinned). Expected values come from derive.py over the pinned start DB (main.orders, main.CUSTOMER_PAYMENTS), with the audited arithmetic, instead of the audit's captured inputs. Rounding: our review's rule (2026-11-25) replaces the audit's replay of the submission's choices. transaction_amount holds the exact source amount with round_places 2. Each of the 61 half-cent orders is a tie in ties.json: 743 cells that one tie decides are follow cells, and 916 cells that several ties of one customer move are sums cells, found by replaying every combination of each customer's ties. Types follow our review's type rule: the instruction declares no SQL type except integer 1/0 flags (line 135), so the other columns are checked on values only (counts integral in any numeric type, text any type, transaction_date a DATE or a midnight TIMESTAMP). 'All amounts rounded to 2 decimal places' (line 123) is a value rule: round_places 2 on the seven money columns. The audit's gaps become decisions: an unresolved avg_days precision (for example DECIMAL(18,3)) fails, being neither the exact mean nor its nearest cent. db_type_first is dropped: DB_TYPE is pinned to duckdb at assembly (our review's DEB rule). Instruction lines enforced: 35, 39 and 48 (profile retail_dw_master, type duckdb, schema finance_analytics: the profile rule), 49 ('Do not add +schema in dbt_project.yml (only set schema in profiles.yml)': no_custom_schema), 56 and 62 (the source filters), 67-118 (the three models and their columns), 122-125 (signs, cents, determinism, ordering), 129 (the count), 135 (integer flags), 136 (idempotence). Not enforced: line 13, echo $DB_TYPE (db_type_first); line 36, DBT_PROFILES_DIR, an agent-shell setting that the verifier's project profile mode makes moot; line 134, the Snowflake DATEDIFF advice, moot on DuckDB; the audit's source_lineage, which scored only pass or gap, never fail.

## C3 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'There is no network access.' The project uses no dbt packages, so it gets the variant LAYOUT 4.3 now names for that case; the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 83fef1647115 to 50b2e588c354; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-ed6a8f3a0b8e47b2`; archive `deb__dbt-calculate-running-balance--next-v2-ed6a8f3a0b8e47b2.tar.gz` (sha256 5728dd2f2e38). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 bc10ba84d8d6, verifier `next-v2-verifier-a32771c7829d`): 20 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 ffbac3b2cfea), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-521b3db9b0a1a9d5`; archive `deb__dbt-calculate-running-balance--next-v2-521b3db9b0a1a9d5.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 3 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/rpt_customer_account_summary__empty_counts_null.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/expected/rpt_customer_account_summary__empty_sums_counts_null.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/expected/rpt_customer_account_summary__empty_sums_null.jsonl` |
| v2.1-6 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/rpt_customer_account_summary__empty_counts_null.jsonl` (new): rpt_customer_account_summary's reference rows with total_orders NULL for customers without orders and total_payments NULL for customers without payments.

total_orders and total_payments (lines 96-97) count the customer's orders and payments; for the 521 customers without orders and the 86 without payments they count nothing. No line states whether such a count is 0, as in the reference, or NULL, as a count joined from a per-type aggregate gives, and the original tests only check that the columns exist. This file is the NULL form of both counts, with the sums at 0; no other column is computed from the counts.

### v2.1-4 (V2)

`tests/next-v2/expected/rpt_customer_account_summary__empty_sums_counts_null.jsonl` (new): rpt_customer_account_summary's reference rows with the order count and sum NULL for customers without orders and the payment count and sum NULL for customers without payments.

The forms of the empty sums and of the empty counts are independent choices, so the table takes all four combinations. This file is both NULL forms together: total_orders and total_order_amount NULL for the 521 customers without orders, total_payments and total_payment_amount NULL for the 86 without payments.

### v2.1-5 (V2)

`tests/next-v2/expected/rpt_customer_account_summary__empty_sums_null.jsonl` (new): rpt_customer_account_summary's reference rows with total_order_amount NULL for customers without orders and total_payment_amount NULL for customers without payments.

rpt_customer_account_summary's total_order_amount and total_payment_amount (lines 98-99) are sums over no transaction for the 521 customers whose ledger holds only payments and the 86 whose ledger holds only orders. No line states whether such a sum is 0, as in the reference, or NULL, as SUM gives, and the original tests only check that the columns exist. This file is the NULL form of both sums, with the counts at 0; no other column is computed from the sums, and rpt_risk_assessment reads neither.

### v2.1-6 (V2)

`tests/next-v2/task.json`: rpt_customer_account_summary also accepts NULL, instead of 0, for the order and payment counts, the order and payment amount sums, or both, of customers without orders or payments (one form per kind); the reference passes as before.

For customers without orders or without payments, the order and payment counts and the order and payment amount sums aggregate over nothing, and no line fixes 0 or NULL for them. The summary now accepts 0 or NULL for the counts and, independently, for the sums, one form within each kind; a mix of 0 and NULL within a kind is still rejected, and the reference passes as before.
