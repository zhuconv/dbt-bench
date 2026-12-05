# Changes in next-v2: deb__dbt-three-way-matching

Base: variant phase4-instruction-3b870cad913036eb (tree 59097e7cae80). change.json sha256 28b3604a9f7c. v2.1: task version `next-v2-644e827134dac0a6`, archive `deb__dbt-three-way-matching--next-v2-644e827134dac0a6.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | E1 | instruction.md |
| C4 | T1, V2 | instruction.md, verifier/port.json, verifier/checks.py, verifier/cases/rejection-rate-one-place, verifier/cases/rejection-rate-whole, verifier/cases/variance-pct-whole, verifier/cases/price-whole-dollars, verifier/cases/price-truncated-to-cents |

## C1 (V2)

Port of the validated audit (phase4_v1, the phase-4 review record, category patched_pass; audit-overlay-v3.json 04b6bb58ba95..., audit-contract-v3.json 04c08693ba27...; checker phase4-dbt-three-way-matching-complete-v1: audit_v2.py e0a8cbf75f69... over audit_v1.py 0caa1d084a5d..., with expected_v3.py 2eb4bb294f83... over expected_v2.py e2cdd10a115e... and expected_max_v1.py aef69f026c89..., and audit_phase2_v1/workflow_v1.py 1936967fb59d... and source_inspection_v1.py 2a1dc49994e1...) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from expected_v3.derive(), copied unchanged, over the audit's seven SELECTs on the staging models (main.stg_procurement__purchase_orders, __purchase_order_lines, __purchase_order_receipts, __purchase_order_receipt_lines, __supplier_invoices, __supplier_invoice_lines, __suppliers; each projection equal to the audited capture byte for byte): one row per PO line with at least one invoice line (lines 3, 233; 393), among them the invoiced PO line whose PO header is missing (po_id ORPHAN-PO-768bfcce), with NULL header fields and the NULL-rating rules (lines 169, 208, 236), as expected_v2 keeps it and line 233 excludes only PO lines without an invoice; receipts and invoices summed per PO line and the weighted average price (lines 234-235); distinct receipt and invoice counts (248-249); without receipts 0 received, accepted and rejected and a NULL quantity_variance_pct, the PO quantity only the risk and block baseline (232, 312); the quantity and price precedences and tolerances (124-142, 275-276); BLOCKED before PENDING_RECEIPT (152-159); the risk tiers, any rejection rate above 0 scoring (161-171, 287-304; 4 lines have a rate below 1%); the exception codes in the listed order, pipe-delimited, NONE when there are none (179-208); the action order (220-228); the day counts, NULL for NULL dates (238-242). The port compares main.three_way_match by po_line_id (33 of the 37 columns; extra columns allowed; a table or view). The invoice date of a PO line with several invoices is not stated, so each of the 144 such lines may take its earliest or its latest date (expected_v3, audit_v2): ties.py ties with days_to_invoice as the tie cell, the other cells the date changes following it, so a third date fails the ties component and a row mixing two dates fails the comparison. The instruction states no decimals: the audit compared the 2-place rejection_rate and percentages, the 4-place weighted price and the price variance computed from it at 1e-8, the reference's own representation. Here rejection_rate and quantity_variance_pct hold exact values with round_places 0-38 (PORTING rule 3), and checks.py's extra checks invoice_unit_price (the exact weighted average or its rounding to the column's own places), price_variance and price_variance_pct (the formula's value from the exact average or from the submission's own invoice_unit_price, lines 104-105; the percentage also from its own price_variance), all three DECIMALs. On this data no status, risk score, exception or action changes for any representation of the percentages at 2 or more places and of the price at 1 or more place (derive's evidence), so the decisions are the audit's. match_id: a unique, non-empty string (audit_v1; line 83), any generation. Types (our review's type rule, 2026-11-25): VARCHAR any string type, INTEGER any integer type, the bare DECIMAL columns the DECIMAL family at any precision and scale, so DOUBLE fails. checks.py also: the model under models/marts/ at any depth (lines 75, 79 name the folder; the audit required models/marts/three_way_match.sql), built; its active compiled SQL reads exactly the seven staging models, each through a ref (line 33; source_inspection_v1); no other new model (line 79, a single model; a new YAML file is allowed); dbt_project.yml's models mapping unchanged apart from keys named three_way_match, and no new YAML file setting another model's materialization (line 309; the audit kept every preexisting configuration byte), the new model's own materialization free (the reference builds a table, the project default is a view). Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile retail_dw_master, type duckdb, the path of $DUCKDB_PATH (lines 59, 63); the image's original files under models/ and macros/ unchanged (lines 75, 308, 309). Not enforced: lines 253-257 (run dbt run and dbt test: testing guidance, as the audit marked it). Dropped as moot in next-v2: the backend-echo check (line 37: DB_TYPE is pinned to duckdb); capture hashes and the repeat-build checks (the verifier resets the database to its start relations and rebuilds the model itself, threads 1); DBT_PROFILES_DIR (line 60: the rebuild runs the agent's own profiles.yml from the project directory, project mode). Column labels case-insensitive (3c). No wall-clock columns. Cases: 40/40 as expected at --cpus 1 and normal load in the 6 groups of the final re-check (our review's plan, 2026-12-02; pilot out/recheck/deb__dbt-three-way-matching/pilot-2, image next-v2-deb-base-8d2b889261b3 (x86_64 build); highest 1-minute load 41.42 on 64 cores), Harbor's oracle included; each of the 29 negatives failed where its expect_failed names. Native alone scored 1 on 19 of them (accepted-as-received, dates-incoherent, exceptions-alphabetical, existing-model-materialization-edited, fractional-rejection-zero-points, hardcoded-staging-relation, helper-model, invoice-date-second-date, mart-outside-marts, no-receipt-accepted-po-quantity, null-rating-zero-points, orphan-line-dropped, profile-name-wrong, project-materialization-changed, raw-suppliers-source, rejection-rate-double, staging-model-edited, uninvoiced-lines-included, yaml-config-for-existing-model); the added layer scores each 0. Harbor's oracle runs solution/, the validated reference submission (T2: the shipped solve.sh fails the port, see the solution reason); the witness is the same submission. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, the ties component, or a checks.py item such as extra:price or project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). This record is that re-check: it ran the verifier as C4 (2026-12-02) left it; C4 says what changed and why. Before this record, verifier/__pycache__ (7 .pyc files compiled on 2026-11-25; the earlier record listed 7 of them) left the change set: the build tools ignore it (install_verifier.py, port_verifier.py), and record_port.py lists every file under verifier/. The files are kept under out/superseded-evidence/deb__dbt-three-way-matching/verifier/__pycache__/ so that the earlier record stays reproducible (our review, 2026-12-02; research/review-rules-deep/rulings-20261202-e.md).

## C2 (T2)

The shipped solution/solve.sh fails the ported verifier on three counts, each against the instruction (the base oracle's diff, evidence/solution/base-oracle-diff.json, from the shipped solve.sh run in the task image). (1) It inner-joins the PO lines to their PO headers, so the invoiced PO line whose header is missing (po_line_id 97331b83-85cc-4e1c-8be4-db42465a5eb0, po_id ORPHAN-PO-768bfcce) is dropped: 392 rows instead of 393. Line 233 excludes only PO lines without an invoice, and the qualifying audit keeps this line (expected_v2.py; expected_v4.py's inner join was not part of the qualifying audit). (2) It writes rejection_rate and quantity_variance_pct as DOUBLE (round() of a DOUBLE quotient), invoice_unit_price, price_variance and price_variance_pct as DOUBLE, and risk_score as INTEGER, while lines 89-113 declare them DECIMAL; under our review's type rule (2026-11-25, PORTING's type table) a bare DECIMAL written as the SQL type name means the DECIMAL family at any precision and scale, so DOUBLE and integer types fail (the audit's interface check failed them too). (3) It gives a PO line without receipts no quantity risk points (its NULL quantity_variance_pct scores 0), so 162 of the 392 rows it writes have a risk score 25 points too low, and 161 of them the wrong risk category; line 232 says that without receipts the PO quantity is the baseline for comparison, which leaves the status NO_RECEIPT (line 126) and so applies to the risk and block comparisons, as the audit derived them. Every other compared column matches on all 392 rows. Harbor's oracle therefore scores 0 under the port. As PORTING's weekly-sales-growth example and our review's oracle rule (the oracle is wrong, so solution/ becomes the validated reference) direct, solution/ is the validated reference submission, unchanged: the phase4-blind-v1 authored files (models/marts/three_way_match.sql 80353ac6b145..., profiles.yml d1f612ab8428...) and recorded command (dbt run --select +three_way_match) from the qualifying audit-rebuild request d82ce5f77fd0... (provenance in evidence/solution/provenance.json: the request, both trials with native 1, the audit record). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary-1.json and scores 1. The oracle's run cited here is part of C1's record from the final re-check (2026-12-02). The earlier run's summary (cases-summary.json), which this entry cited until that record removed it, is kept under out/superseded-evidence/deb__dbt-three-way-matching-rerecord-1202/ (our review, 2026-12-02; research/review-rules-deep/rulings-20261202-h.md and -i.md).

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (d1287dd86fdf); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:three_way_match).
  - `main.three_way_match`: 163 of 393 gold rows differ (323 cells; the original has 392 rows); SQL types the port rejects: `quantity_variance_pct` DOUBLE (the port allows @decimal), `rejection_rate` DOUBLE (the port allows @decimal), `risk_score` INTEGER (the port allows @decimal).
    - po_line_id = "0051f65e-eda5-4b5a-9114-ccfe329c38e4": `risk_score` is 40 in the original, 65 in gold.
    - po_line_id = "0051f65e-eda5-4b5a-9114-ccfe329c38e4": `risk_category` is "MEDIUM" in the original, "HIGH" in gold.
    - po_line_id = "97331b83-85cc-4e1c-8be4-db42465a5eb0": `(row)` is "absent" in the original, "present" in gold.
- **Problem:** `original/solution/solve.sh` L151: It inner-joins the PO lines to their PO headers, so the invoiced PO line whose header is missing (po_line_id 97331b83-85cc-4e1c-8be4-db42465a5eb0, po_id ORPHAN-PO-768bfcce) is dropped: 392 rows instead of 393.
- **Problem:** `original/solution/solve.sh` L236-257: rejection_rate, quantity_variance_pct and price_variance_pct are round() of a DOUBLE quotient, and invoice_unit_price and price_variance are DOUBLE too, so all are DOUBLE. risk_score is an integer sum (line 382).
- **Problem:** `original/solution/solve.sh` L334: A PO line without receipts has a NULL quantity_variance_pct, which scores 0 risk points (abs(coalesce(quantity_variance_pct, 0)) <= 2 then 0). So 162 of its 392 rows have a risk score 25 points too low, and 161 of them the wrong risk category.
- **Why not used:** contradicts instruction.md L99: "| `rejection_rate` | DECIMAL | Percentage of received quantity that was rejected |"; contradicts instruction.md L101: "| `invoice_unit_price` | DECIMAL | Unit price on invoice |"; contradicts instruction.md L104: "| `quantity_variance_pct` | DECIMAL | Percentage variance: (invoice_qty - accepted_qty) / accepted_qty * 100 |"; contradicts instruction.md L105: "| `price_variance` | DECIMAL | Difference: invoice_unit_price - po_unit_price |"; contradicts instruction.md L106: "| `price_variance_pct` | DECIMAL | Percentage variance: (inv_price - po_price) / po_price * 100 |"; contradicts instruction.md L114: "| `risk_score` | DECIMAL | Composite risk score (0-100) for prioritization |"; contradicts instruction.md L233: "- If no receipts exist for a PO line, use po_quantity as the baseline for comparison"; contradicts instruction.md L234: "- If no invoice exists for a PO line, exclude from results (we only want matched records)".

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 60 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C4 (T1, V2)

A7-A10 of our review's review-rules pass (our review's checklist research/recheck/review-rules-checklist.md (6eee60018955)), as our review ruled under our review's A5 rule (A7, A9, A10) and our review approved A8 (2026-12-02; verbatim in research/review-rules-deep/rulings-20261202-c.md, messages 1 and 2, and rulings-20261202-d.md, message 1). The port accepted any number of places, 0 included, in five columns native bands around the row's own formulas (tests/test_outputs.py): rejection_rate and quantity_variance_pct (port.json round_places [0..38]) and price_variance_pct within 0.1 (L1196-1216, L289-308, L336-355); invoice_unit_price within 0.01 of the source's weighted average on lines with more than one invoice line (L1531-1563) and price_variance within 0.01 of the row's own price difference (L313-331) (checks.py extra:price). So whole numbers native rejects passed the port (R2), e.g. rejection_rate 3 for 3.296703, 11 lines; the variance percentages on 168 and 315 lines; the price on 140 of 144 multi-invoice lines (research/review-rules-deep/tw-r1-check.json, the port's own replica.py with its places split per column).
- A7 rejection_rate: native's abs 0.1 (port.json abs_tol 0.1 in place of round_places): the text states no places (lines 99, 246), so native's band, not a floor; at 1 place no other cell moves.
- A8 quantity_variance_pct and price_variance_pct: R1's exception. At 1 place, which native accepts, other compared cells move (1 row by the quantity percentage: quantity_match_status, exception_reasons, exception_count, risk_score, risk_category; 1 row by the price percentage: risk_score); at 2 places none. So the audit's 2 places stay (round_places [2..38]; extra:price at least 2 places), and a T1 sentence states it: "`quantity_variance_pct` and `price_variance_pct` are not rounded to fewer than 2 decimal places." is added as line 251, after line 250 (base line 249), the end of section 9; no line changes. It agrees with the bare DECIMAL typing and the formulas of both columns (lines 104, 106) and with the equivalent percentages-six-places. Lines after 250 move down one; e1.json carries the new overlay's sha256 (evidence/instruction/t1-a8.json).
- A9 invoice_unit_price and price_variance: native's 0.01 bands in extra:price (the price within 0.01 of the exact weighted average; price_variance within 0.01 of the row's own price difference): the text states no places (lines 101, 105); at 2 places, with the variance and its percentage from the rounded price, nothing moves (price-rounded-to-cents, an equivalent already).
- A10 price_variance_pct: besides the 2-place floor, native's 0.1 band around the value from the row's own invoice_unit_price (L336-355), whichever base the percentage was rounded from (the exact average, the row's price or its price_variance; the exact rounding needs the base the submission used). The other two bases may lie up to 0.01 / po_unit_price x 100 from native's: with the price truncated to cents in the output and the percentage from the 4-place price, 1 line (69ab6970-49f6-444f-825c-7f9e74f4e6fb, PO price 5.80) is 0.131 off, which native rejected and the port accepted; ROUNDed prices stay within 0.049 of native's value (research/review-rules-deep/a10/: A10.md, a unit test of extra:price before and after on the pilot's 393 lines, and a survey of the forms).
checks.py is made by make_checks.py (unchanged) from tools/deb-port/extras/deb__dbt-three-way-matching.py, whose old version regenerates the old checks.py byte for byte. New cases: rejection-rate-one-place (equivalent, ROUND(rate, 1) in the output) 1 (native 1.0); rejection-rate-whole 0 (native 0.0); variance-pct-whole (both percentages whole) 0 (native 0.0); price-whole-dollars (the price whole) 0 (native 0.0); price-truncated-to-cents (the price truncated to cents) 0 (native 0.0). One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set and the official tree, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): percentages-six-places 1 (native 1.0), price-late-rounding 1 (native 1.0), price-rounded-to-cents 1 (native 1.0), weighted-price-simple-average 0 (native 0.0), price-pct-over-invoice-price 0 (native 0.0), rejection-rate-double 0 (native 1.0), fractional-rejection-zero-points 0 (native 1.0), witness 1 (native 1.0); the oracle 1 (evidence/verifier/a7-a10.json). The port is recorded again from the final re-check run on our review's new pilot (record_port.py), not before.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-d53a0f36a1667e2d`; archive `deb__dbt-three-way-matching--next-v2-d53a0f36a1667e2d.tar.gz` (sha256 325ebcf695c1). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 5cc109ea5cae, verifier `next-v2-verifier-a32771c7829d`): 21 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 a668408939c1), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-644e827134dac0a6`; archive `deb__dbt-three-way-matching--next-v2-644e827134dac0a6.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 5 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/checks.py` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |
| v2.1-6 | V2 | `tests/next-v2/checks.py` |
| v2.1-7 | V2 | `tests/next-v2/checks.py` |
| v2.1-8 | V2 | `tests/next-v2/checks.py` |
| v2.1-9 | V2 | `tests/next-v2/expected/original_models.jsonl` |
| v2.1-10 | V2 | `tests/next-v2/expected/original_models_config.jsonl` (removed) |
| v2.1-11 | V2 | `tests/next-v2/expected/original_project_files.jsonl` |
| v2.1-12 | V2 | `tests/next-v2/expected/three_way_match__empty_counts_null.jsonl` |
| v2.1-13 | V2 | `tests/next-v2/expected/three_way_match__headerless_line_dropped.jsonl` |
| v2.1-14 | V2 | `tests/next-v2/expected/three_way_match__headerless_line_dropped__empty_counts_null.jsonl` |
| v2.1-15 | V2 | `tests/next-v2/task.json` |
| v2.1-16 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L61: one sentence asks to leave the installed dbt packages in place, since the task's tests run dbt without installing them.

These tasks' own tests run dbt without installing packages, so an answer that removes the installed packages, for example with dbt clean, fails them. The instruction now says to leave the installed dbt packages in place.

### v2.1-4 (V2)

`tests/next-v2/checks.py`: seven line citations now point at the lines they quote (L64, L76, L80, L84, L101, L105-106, L236, L310-311); no verdict changes.

Seven instruction-line citations pointed one to three lines above the lines they quote, since the instruction gained lines above them: the single-model line is 80, the DuckDB profile line 64, the staging and materialization lines 76, 310 and 311, the match_id column line 84, and the price lines 101, 105-106 and 236. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: the price check accepts no row for the one invoiced PO line whose purchase order has no header; when the row is present, its prices are still checked.

One invoiced PO line belongs to a purchase order with no header in the staged purchase orders. No instruction line says whether such a line is matched: line 234 leaves out only lines without an invoice, and an answer that inner-joins the PO header drops it. Such an answer now passes the price check, which before failed it only for that missing row; when the line is present, its prices are checked as every other line's.

### v2.1-6 (V2)

`tests/next-v2/checks.py`: the staging-reads check reads a VALUES list (a lookup of literal rows) as reading no relation, instead of failing on it.

The staging-reads check walks the model's compiled SQL for the relations it reads, and it stopped with an error at a VALUES list: a model that used a lookup of literal rows failed the check although it read exactly the seven staging models, and native accepted it. A VALUES list now counts as reading no relation; a subquery inside one is still followed, so a read placed there still counts.

### v2.1-7 (V2)

`tests/next-v2/checks.py`: model materialization is checked as dbt resolves it for each original model (L311), and only the staging layer and the macros it calls must stay unchanged (L76, L310); other edits that keep every materialization pass.

Line 311 forbids changing model materialization, and lines 76 and 310 forbid modifying the staging layer. Before, any edit to the project's models configuration and to any original model or macro file failed, even when no model's materialization changed. Now each original model's materialization, as dbt resolves it, must be the same after the rebuild, wherever an answer would set it, and only the staging models and the macros they call must keep their bytes. Other edits that keep every materialization pass; changing an existing model's materialization still fails.

### v2.1-8 (V2)

`tests/next-v2/checks.py`: enabling one of the image's disabled models also fails the materialization rule (L311).

Line 311 forbids changing model materialization. Enabling one of the image's disabled models changes whether it materializes at all, as disabling an enabled model does, which already fails. Before v2.1 such an answer failed too: each of these models is disabled in its own file, and every original model file had to keep its bytes.

### v2.1-9 (V2)

`tests/next-v2/expected/original_models.jsonl`: new, each original model's resolved materialization.

The materialization each original model has before any change, for the materialization rule (line 311).

### v2.1-10 (V2)

`tests/next-v2/expected/original_models_config.jsonl`: removed; the models mapping is no longer compared byte for byte, only each original model's resolved materialization.

The materialization rule compares each original model's resolved materialization (expected/original_models.jsonl), so the project's models mapping is no longer compared byte for byte and this file is unused.

### v2.1-11 (V2)

`tests/next-v2/expected/original_project_files.jsonl`: lists the staging layer's files and the macros it calls only.

The files that must keep their bytes are now the staging layer's (lines 76, 310): its models and the macros they call.

### v2.1-12 (V2)

`tests/next-v2/expected/three_way_match__empty_counts_null.jsonl`: new, receipt_count NULL on the PO lines without receipts.

The reading with the receipt count NULL on the PO lines without receipts.

### v2.1-13 (V2)

`tests/next-v2/expected/three_way_match__headerless_line_dropped.jsonl`: new, the reference rows without the invoiced PO line whose purchase order has no header (392 rows).

The 392-row reading: the reference rows without the one invoiced PO line whose purchase order has no header, every other row unchanged.

### v2.1-14 (V2)

`tests/next-v2/expected/three_way_match__headerless_line_dropped__empty_counts_null.jsonl`: new, the 392-row reading with receipt_count NULL on the PO lines without receipts.

The two readings crossed: without the invoiced PO line whose purchase order has no header, and with the receipt count NULL on the PO lines without receipts.

### v2.1-15 (V2)

`tests/next-v2/task.json`: three_way_match also accepts the 392-row reading without the invoiced PO line whose purchase order has no header.

The reference keeps the invoiced PO line whose purchase order has no header; an answer that inner-joins the PO header leaves that one line out, and no instruction line rules on it. The deliverable now also accepts the reference without that line; every other row is still compared as before.

### v2.1-16 (V2)

`tests/next-v2/task.json`: three_way_match also accepts a NULL receipt_count on the PO lines without receipts (0 or NULL on all of them, not both).

receipt_count counts a PO line's receipts (line 249). Line 314 states 0 for the receipt, accepted and rejected quantities of a line without receipts, not for this count, and a count taken from a left-joined per-line aggregate leaves NULL there. The deliverable now also accepts NULL receipt counts on exactly those lines, in both row readings; one answer may not mix NULL and 0.
