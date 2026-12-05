# Changes in next-v2: deb__dbt-customer-ltv-fix

Base: variant phase4-instruction-5ef90937891f9bd3 (tree ca5f149bd5f5). change.json sha256 b5f8a8fbc5d0. v2.1: task version `next-v2-1796293471e1974b`, archive `deb__dbt-customer-ltv-fix--next-v2-1796293471e1974b.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | E1 | instruction.md |
| C4 | V2 | verifier/cases/no-orders-null-metrics |

## C1 (V2)

Port of the validated audit (phase4-review-v1/customer contract-v1, category patched_pass; the phase-4 review record; code validation/deb/dbt-customer-ltv-fix/phase4_v1/audit_v1.py 54d5f7c15005... (derive(), cents(), tier(), evaluate()), run by the customer family's run_components_v6.py with review_support_v4.py workflow()) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from the audited derive(), copied unchanged, over its raw SELECTs on main.customers and main.orders (start relations): exactly CANCELLED and RETURNED orders excluded and every other status counted; every customer, with 0 orders and 'No Value' when none is valid; the average over the valid orders' non-NULL grand_total; the dates NULL without valid orders. The port compares main.customer_ltv by customer_id: every column but the two dates NOT NULL, the declared types by family and scale, not width (our review's type rule, 2026-11-25; lines 35-41: customer_id and value_segment any string type, total_orders any integer type, lifetime_value and avg_order_value a DECIMAL of any precision and scale, since a bare DECIMAL written as the SQL type name names the DECIMAL family and DOUBLE fails, the dates DATE; the audit allowed any numeric type for the three measures), a BASE TABLE built as a table or incremental, extra columns allowed; total_orders exact, money to the cent with either cent only at an exact half-cent tie (round_places 2, PORTING rule 3; at none of the 4 lifetime_value ties do the neighbours straddle a value_segment boundary). checks.py requires the model built successfully. Dropped as moot in next-v2: the backend-echo check (DB_TYPE is pinned to duckdb), the capture hashes and the repeat and process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1). Column labels case-insensitive (3c). No wall-clock columns. No rerun is promised, so the rebuild runs once. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named retail_dw_master (line 19); the reference project's original staging files are unchanged (line 58, 'Do NOT modify upstream staging models', which the audit left unchecked: a changed, deleted or renamed file fails, a new file passes). Cases: 16/16 as expected at --cpus 1 and normal load (highest 1-minute load 63.15 on 64 cores), Harbor's oracle included; each of the 10 negatives failed where its expect_failed names. Native alone scored 1 on 7 of them (aov-double, avg-order-value-unrounded, ltv-as-view, profile-name-wrong, staging-file-renamed, staging-model-edited, total-orders-double); the added layer scores each 0. Harbor's oracle now runs the validated reference submission (C2). Equivalent cases besides the witness: bigint-orders-extra-column (a BIGINT count, an extra column), ltv-decimal-38-4 (a DECIMAL of another precision and scale holding the cents), profile-target-from-env-var (the documented env_var form; the target keeps the name dev, since the reference project's generate_schema_name sends a target named prod to its own domain schemas) and status-filter-rewritten (another valid status filter, staging untouched). New with the type rule: aov-double (the base oracle's DOUBLE avg_order_value; 0) and total-orders-double (0). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C4 (2026-12-02) the verifier has 1 more case than the recorded run; C4 says which and why.

## C2 (T2)

The shipped solution/solve.sh writes avg_order_value as a DOUBLE: its line 145 takes round(avg(grand_total), 2), and DuckDB's AVG of a DECIMAL is a DOUBLE. The instruction declares avg_order_value DECIMAL (line 37), and under our review's type rule (2026-11-25, PORTING's type table) a bare DECIMAL written as the SQL type name means the DECIMAL family at any precision and scale, so a DOUBLE fails. Harbor's oracle therefore scores 0 under the ported verifier, though every value is right: the base oracle's diff (evidence/solution/base-oracle-diff.json) shows the 1035 rows and all keys matching, with no column mismatch, and the type of avg_order_value as the only failure. As PORTING's weekly-sales-growth example and our review's oracle rule (the oracle is wrong, so solution/ becomes the validated reference) direct, solution/ is the validated reference submission, unchanged: the phase4-blind-v1 authored files and recorded command from the qualifying audit-rebuild request (provenance in evidence/solution/provenance.json: the request, both trials with native 1, the audit record). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (7368955c3084); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:customer_ltv).
  - `main.customer_ltv`: 0 of 1035 gold rows differ (0 cells; the original has 1035 rows); SQL types the port rejects: `avg_order_value` DOUBLE (the port allows @decimal).
- **Problem:** `original/solution/solve.sh` L145: It writes avg_order_value as round(avg(grand_total), 2), and DuckDB's AVG of a DECIMAL is a DOUBLE, so the column is DOUBLE. Every value is right: the diff matches all rows and keys, with no column mismatch, and avg_order_value's type is its only failure.
- **Why not used:** contradicts instruction.md L38: "| `avg_order_value` | DECIMAL | Average order value |".

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 20 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C4 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-customer-ltv-fix.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: no-orders-null-metrics (customers without valid orders keep the LEFT JOIN's NULLs in total_orders, lifetime_value and avg_order_value (no COALESCE; lines 56-57 state 0); expect_failed native, deliverables:customer_ltv: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-bec81faaaef2092f`; archive `deb__dbt-customer-ltv-fix--next-v2-bec81faaaef2092f.tar.gz` (sha256 0b9a093ac96e). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 a1bdf75aae8e, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 8f8877aa1677), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-1796293471e1974b`; archive `deb__dbt-customer-ltv-fix--next-v2-1796293471e1974b.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/customer_ltv__aov_from_rounded_total.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |
| v2.1-6 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/customer_ltv__aov_from_rounded_total.jsonl` (new): customer_ltv's reference rows with avg_order_value computed from the 2-place lifetime_value.

L38 asks for the average order value and L54 rounds decimal values to 2 places; the text says nothing about the order of rounding. The reference rounds the exact mean once. Dividing the 2-place lifetime_value by total_orders and rounding again is a reasonable reading, and the original tests accept it. With half-up rounding it differs from the reference by a cent for 19 of the 355 customers with orders. This file is that reading. For 41 customers its mean is an exact half cent, where the 2-place rule accepts either cent, so the half-up, half-even and DOUBLE roundings of the reading all pass, and so does the reference's value there.

### v2.1-4 (V2)

`tests/next-v2/task.json`: customer_ltv also accepts avg_order_value computed from the rounded lifetime_value, round(lifetime_value / total_orders, 2); the reference passes as before.

customer_ltv now accepts avg_order_value as the exact mean rounded once (the reference, tried first, passes as before) or as the 2-place lifetime_value divided by total_orders and rounded again. Every other column is judged as before. An answer a cent off both readings, or truncated, is still rejected, and so are the negative cases whose avg_order_value is DOUBLE or unrounded: they fail the column's type first.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: files_unchanged covers only the two staging models upstream of customer_ltv; its citation now points at line 58.

Line 58 says not to modify the upstream staging models. The rule required all 1554 original files under models/staging to keep their path and bytes, so renaming a sources file that customer_ltv does not use failed. It now covers the staging models upstream of customer_ltv: stg_customer__customers and stg_orders__orders, which read sources only. Editing, deleting or renaming either of them still fails; other staging files may change. The rule's citation now points at line 58, the line it quotes.

### v2.1-6 (record)

CHANGES.md line 14 (the text of C1) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from fcaf181623bd to b5f8a8fbc5d0.

Entry C1's text cited instruction lines by the numbers they had before line 21 (the sentence that the dbt packages are installed and there is no network access) was added, so two of its three citations pointed one line above the lines they describe: the declared types are lines 35-41 and 'Do NOT modify upstream staging models' is line 58. Line 19 (the profile) is above the added line and stays. Only these line numbers change in the text, and nothing else in the change record changes.
