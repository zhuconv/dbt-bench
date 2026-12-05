# Changes in next-v2: deb__dbt-fraud-detection-model

Base: original original-a1fa65835263f9e3 (tree a1fa65835263). change.json sha256 0498d26c34bd. v2.1: task version `next-v2-6d42b2e682e7fada`, archive `deb__dbt-fraud-detection-model--next-v2-6d42b2e682e7fada.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/lineless-orders-null-items |

## C1 (V2)

Port of the validated audit (phase4_v1, the phase-4 review record, category agree; audit-overlay 1d7b30fd613a..., audit-contract-v1.json c720331063b9...; code validation/deb/dbt-fraud-detection-model/phase4_v1/run_audit_v1.py 16a9bcd1fadd... over audit_phase2_v1/run_audit_v4.py c292daa49589..., with expected_v2.py 1dbff030f708..., audit_v2.py b9847422ac85... and workflow_v3.py 4cf4dc2f1420...) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from expected_v2.build(), copied unchanged, over the audit's raw SELECTs on main.orders, main.order_lines and main.addresses (each projection equal to the audited capture byte for byte): one row per order, all 2037 orders (line 104), ids and states trimmed (the trimming is observable: 131 address_id and 126 state values carry edge spaces), total_items the sum of quantity_ordered (0 without lines), orders_same_day the customer's orders on the order's calendar day, the six flags as lines 68-73 and 87-92 define them, fraud_flags_count and fraud_risk_level (lines 93-94). grand_total: build() expects the half-up cent; the port writes the exact source value with round_places 2 (PORTING rule 3: either cent only at an exact half-cent tie, 62 such orders), and derive refuses when a tie straddles a flag threshold (500 or 1500; none does). The port compares fraud_analytics.fraud_flagged_orders by order_id (NOT NULL; the sixteen listed columns exact, extra columns allowed; any relation type). Types: the instruction declares none, so values only (the type rule, our review, 2026-11-25): text columns strings, the six flags BOOLEAN values (lines 87-92: TRUE if ...), ordered_at a timestamp at any precision, grand_total and the counts any numeric type, the counts integral. checks.py: the four named models (lines 99-100) built successfully, at any path (workflow_v3: 'Fraud specifies names, not exact source directories'); the velocity window and the order of fraud_flagged_orders' compiled SELECT, with the readings our review decided (2026-11-25, report 8): (1) lines 70 and 106, 'use window functions': the audit passed only a COUNT/SUM window aliased orders_same_day and partitioned by customer_id and CAST(ordered_at AS DATE), failed a query without a window and left other windows pending; here some active COUNT, COUNT(*) or SUM window in fraud_flagged_orders' compiled SQL or in a model upstream of it must be partitioned by customer_id and by the order's calendar day (CAST(... AS DATE), ::date or date_trunc('day', ...) of ordered_at, or a column a select list in that lineage defines as one of these), the alias free, unused CTEs left out as the audit's active_nodes() does; anything else fails. (2) Line 107, 'Ensure deterministic ordering by order_id': as the audit, the compiled SELECT is executed and its rows must come back in ascending order_id order. The run shows that this check decides by execution: order-by-removed fails on it, so the static fallback our review allowed (the outermost ORDER BY) was not needed. Dropped as moot in next-v2: the backend-echo check (line 20: DB_TYPE is pinned to duckdb); the capture hashes and the process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1); the DBT_PROFILES_DIR literal (line 43): the rebuild runs the agent's own profiles.yml from the project directory (project mode, line 42). Column labels case-insensitive (3c). No wall-clock columns. No rerun is promised, so the rebuild runs once. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from dbt_bench_verifier.project_rules): the profile is named retail_dw_master, type duckdb (lines 42, 46). Not enforced: the custom-schema hint (line 16): any method is fine, provided the relation lands in fraud_analytics; the Jinja backend guideline (line 111): portability advice. Cases: 19/19 as expected at --cpus 1 and normal load (highest 1-minute load 50.31 on 64 cores), Harbor's oracle included; each of the 12 negatives failed where its expect_failed names. Native alone scored 1 on 8 of them (flags-as-integers, grand-total-unrounded, order-by-desc, order-by-removed, profile-name-wrong, staging-model-renamed, velocity-correlated-subquery, velocity-group-by-join); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as extra:velocity_window or project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 43 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-fraud-detection-model.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: lineless-orders-null-items (total_items without the COALESCE; expect_failed native, deliverables:fraud_flagged_orders: self-test reward 0, native 0.0). The C1 form exists in this data, so the flag's condition holds: 44 orders in main.orders without an order line (a read-only probe of the image's database, research/review-rules-deep/probe/c_probe.py). With TRIM on order_id, as the staging models do (probe/c_probe2.py): 44 orders have no line, 0 only NULL quantities, and 15 more sum to 0, so without the COALESCE total_items is NULL on exactly 44 rows, and with it 0 on 59 (the expected rows). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-11292ef6b86032d1`; archive `deb__dbt-fraud-detection-model--next-v2-11292ef6b86032d1.tar.gz` (sha256 9607ef53db1b). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 f11f494e4e3c, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 9d232f42a76a), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-6d42b2e682e7fada`; archive `deb__dbt-fraud-detection-model--next-v2-6d42b2e682e7fada.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |
| v2.1-5 | T1 | `instruction.md` |
| v2.1-6 | V2 | `tests/next-v2/checks.py` |
| v2.1-7 | V2 | `tests/next-v2/expected/fraud_flagged_orders__stored_states.jsonl` |
| v2.1-8 | V2 | `tests/next-v2/task.json` |
| v2.1-9 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L44: one sentence asks to leave the installed dbt packages in place, since the task's tests run dbt without installing them.

These tasks' own tests run dbt without installing packages, so an answer that removes the installed packages, for example with dbt clean, fails them. The instruction now says to leave the installed dbt packages in place.

### v2.1-4 (T1)

`instruction.md` L93: has_chargeback_history is FALSE when the customer has no order with a chargeback, as the reference and its expected rows already hold; answers leaving it NULL are still rejected, now on a stated rule.

L93 gains ", FALSE otherwise": has_chargeback_history is TRUE if the customer has any order with chargeback_flag = TRUE, FALSE otherwise. The line gave only the TRUE case. The reference and its expected rows hold FALSE, never NULL, on the 1141 orders of customers without a chargeback, including the 37 orders whose chargeback flags are all unknown. Answers that leave the flag NULL are still rejected, now on a stated rule; the native tests read NULL as FALSE, so the text now states what the added check holds. No expected file, check or tolerance changes.

### v2.1-5 (T1)

`instruction.md` L92: is_first_order_high_value is FALSE unless the order is the customer's first and grand_total is above 500, as the reference and its expected rows already hold; answers leaving it NULL are still rejected, now on a stated rule.

L92 gains ", FALSE otherwise": is_first_order_high_value is TRUE if this is the customer's first order and grand_total > 500, FALSE otherwise. The line gave only the TRUE case. The reference and its expected rows hold FALSE, never NULL, on the 1928 other orders, including the 6 orders above 500 whose first-order flag is unknown in the source data. Answers that leave the flag NULL there are still rejected, now on a stated rule; the native tests read NULL as FALSE, so the text now states what the added check holds. No expected file, check or tolerance changes.

### v2.1-6 (V2)

`tests/next-v2/checks.py`: three line citations now point at the lines they quote (profile L42-47, window functions L71/L107, ordering L108); no verdict changes.

Three instruction-line citations pointed one line above the lines they quote, because the instruction gained a line in its profile section (line 44, the sentence that the dbt packages are installed and there is no network access): the profile rule now cites lines 42-47, the comment on the velocity-window check lines 71 and 107, and the comment on the ordering check line 108. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-7 (V2)

`tests/next-v2/expected/fraud_flagged_orders__stored_states.jsonl` (new): fraud_flagged_orders' reference rows with billing_state and shipping_state as the address table stores them.

L86 and L87 take each state from the order's billing and shipping address, and no line asks to clean stored values. 126 stored states carry surrounding whitespace ('MA '), so the state as the address table stores it is a reasonable reading too, and the original tests accept it: they strip both states before comparing them. Matching the address ids trimmed stays required: 131 stored address ids carry whitespace that no order's reference has, so a join on the raw ids loses existing addresses. This file is the stored-states reading. No order's two states differ only by whitespace, so is_address_mismatch and the other flags are the same in both readings.

### v2.1-8 (V2)

`tests/next-v2/task.json`: fraud_flagged_orders also accepts the billing and shipping states as the address table stores them, surrounding whitespace kept.

fraud_flagged_orders now accepts billing_state and shipping_state as the address table stores them, surrounding whitespace kept, as well as trimmed (the reference, tried first, passes as before). Both states come from one reading. A join on the raw address ids, which loses the address of 94 orders, is still rejected, and every other column is judged as before.

### v2.1-9 (V2)

`tests/next-v2/task.json`: the rebuild also selects stg_fd_orders, stg_fd_order_lines and stg_fd_addresses by name, so the staging models are built and checked whether or not the mart reads them.

L99-L100 name the staging models stg_fd_orders, stg_fd_order_lines and stg_fd_addresses; no line says the mart must read them. The rebuild built only what fraud_flagged_orders reads, so staging models with the exact names failed the required-model check when the mart read the sources directly. The rebuild now also selects the three models by name: a staging model with its stated name that builds passes whether or not the mart reads it. A project without a model of that name still fails: dbt warns that the name matches no model and builds the rest, and the check finds no model. Where the mart reads the three models, as in the reference, the rebuild builds the same models as before.
