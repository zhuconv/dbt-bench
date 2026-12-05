# Changes in next-v2: deb__dbt-harbor-product-affinity

Base: original original-35a5981126c053c5 (tree 35a5981126c0). change.json sha256 6d13147773d7. v2.1: task version `next-v2-24853c667d25e149`, archive `deb__dbt-harbor-product-affinity--next-v2-24853c667d25e149.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | T1 | instruction.md |
| C4 | E1 | instruction.md |
| C5 | T1, V2 | instruction.md, verifier/port.json, verifier/cases/counts-hugeint |

## C1 (V2)

Port of the validated audit to the next-v2 added layer, so the reward is native AND audit. The audit: the phase-4 review record 67ec52352725..., conclusion validated, category agree, checker 2ca8fb3b14a9...-phase4-bound; contract phase4_v1/audit-contract-v1.json 32e2b850264c..., overlay audit-overlay-v1.json 0360357bdd7a...; code validation/deb/dbt-harbor-product-affinity/audit_phase2_v1 (check.py 9840771af047..., derive_expected.py 022c52321237... copied unchanged, business_policy.py 8956cabbc56c..., project_workflow.py 8dd5e6d7097b..., workflow.py 4cfcfecb54de..., policy.json 282eae95c305..., schemas.json eb21006cae86...). derive.py runs the audit's four source projections (ORDERS.ORDER_LINES, PRODUCT.PRODUCTS, PRODUCT.PRODUCT_CATEGORIES, ORDERS.ORDERS) on the pinned start database. Each equals, row for row, the capture of both qualifying trials (c2HGMqC and fsY6Xff, agent/audit-rebuild/hook-initial-00/inputs.json). The rules below use the base instruction's line numbers; change C3 adds two sentences.
- Staging (lines 63-67 and 80-91). Our review ruled on 2026-12-01 (option 1, limited to the data-quality handling that line 64 invites). The staging model holds the catalog-backed lines: 3561 of the 3576 lines have a product in PRODUCT.PRODUCTS whose category is in PRODUCT.PRODUCT_CATEGORIES. Duplicates may be collapsed or kept. Whole classes may be dropped:
  - orphan lines with no order header (18);
  - lines with QUANTITY_ORDERED <= 0 (50);
  - lines of orders flagged test (36 lines, 21 orders), internal (80, 44), sample (43, 22) or exclude_from_reporting (43, 22).
  A NULL flag may count as set or not; no catalog-backed line has one.
  - checks.py requires the dropped lines to be exactly the union of the classes they wholly contain. That allows 64 selections and 48 distinct populations (evidence/verifier/port-record.json, evidence.admissible_selections and distinct_populations).
  - Any other drop fails: a status filter, part of a class, a subset of other lines. The negatives cancelled-dropped and half-test-dropped test this.
  - The kept rows must carry the catalog's product_name, category_id and category_name.
  - No defect class was found beyond these six (our review's report to our review of 2026-12-01; evidence/verifier/class_facts.py and class_facts2.py, run read-only in the task image, with their outputs class_facts.out.json and class_facts2.out.json). Order statuses such as CANCELLED or RETURNED are business states, not defects.
- One population through every model. Pairs (lines 93-111), rules (113-143), fact (145-166) and bundles (180-207) are checked exactly against the submission's own staging: DOUBLE metrics within abs 1e-10 or rel 1e-12 (the audit's contract), counts exactly, and N x (N - 1) / 2 distinct-product pairs per order with product_a_id < product_b_id (lines 97-102). The pairs-other-population negative builds pairs on another population than its staging.
- Filtering (lines 168-176):
  - thresholds on support, confidence, lift and orders_with_both, declared in the fct SQL and met by every fact row (line 175). The audit's business_policy.inspect reads them, here also through BETWEEN and constant-defined columns.
  - cross-category rows only (line 171);
  - every lift above 1, and at least 100 rows with lift above 1.5 (line 176).
- Bundles: the top 50 of the submission's own fact in the order of lines 200-205, with bundle_rank 1..50 in row order (lines 191 and 207). The bundles model reads only the fact model (line 200: "directly from fct_product_affinity_matrix").
- Models:
  - the five models under the folders of lines 211-214, in the schemas main_staging, main_intermediate and main_marts (line 223), as tables or views (line 218);
  - downstream models read the upstream ones through ref() (line 217);
  - the generate_schema_name override is in macros/utils/generate_schema_name.sql, with custom schemas used directly (line 256).
  The trusted rebuild runs dbt deps, then line 229's command.
- Deliverables: interface and grain only, since the values are checked in checks.py.
  - Columns per lines 86-166 and 190-198.
  - IDs are text or integer (line 72), names text, metrics DOUBLE, counts integer.
  - Keys: pairs (order_id, product_a_id, product_b_id); rules and fact (product_a_id, product_b_id); bundles bundle_rank.
- Project rules (our review, 2026-11-25: every stated requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile retail_dw_master (line 37) and type duckdb (line 41).
- Equivalents:
  - nothing dropped;
  - internal and sample orders kept;
  - staging without collapsing duplicates;
  - every model a view;
  - target prod with the original macro removed, which leaves custom schemas undecorated there.
- Dropped as moot in next-v2: the audit's capture of the agent's own echo of $DB_TYPE and DBT_PROFILES_DIR (process, not output), and the Snowflake lines (20-30, 43-45).

Cases: 33/33 as expected at --cpus 1 and normal load in the 3 groups of the final re-check (our review's plan, 2026-12-02; pilot out/recheck/deb__dbt-harbor-product-affinity/pilot-2, image next-v2-deb-base-8d2b889261b3 (x86_64 build); highest 1-minute load 51.2 on 64 cores), Harbor's oracle included; each of the 26 negatives failed where its expect_failed names. Native alone scored 1 on 12 of them (bundles-from-rules, bundles-rows-reversed, cancelled-dropped, conviction-zero-at-certainty, fact-outside-folder, fact-reads-staging-by-hand, half-test-dropped, no-support-threshold, profile-renamed, schema-prefixed-original-macro, staging-names-upper, staging-unmapped-kept); the added layer scores each 0. Each negative names the failure it targets: a deliverable, a workflow model, a required model, or a checks.py item such as extra:thresholds or project_rules:profile (expect_failed in its case.json). It counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). This record is that re-check: it ran the verifier as C5 (2026-12-02) left it; C5 says what changed and why.

## C2 (T2)

The shipped solution/solve.sh contradicts line 175: "You must define explicit thresholds for support, confidence, lift, and minimum co-occurrence." Its fct_product_affinity_matrix keeps the rules where lift >= 1.2 and the categories differ (solve.sh lines 377-378), and defines no threshold for support, confidence or co-occurrence. The port fails it on checks.py's thresholds check alone, and native scores it 1 (the original_reference record of this change).
The base oracle's diff (evidence/solution/base-oracle-diff.json) runs the shipped solve.sh in the task image and compares its five tables with the validated audit's own derivation on the same population, every catalog-backed line (derive_expected.py with its thresholds support 0.0001, confidence 0.01, lift 1.2 and co-occurrence 1). Harbor's port has no expected rows. Staging (3561 rows), pairs (2393), rules (3138) and bundles (50) are equal. The fact holds 2774 rows against 2198: 576 rules with confidence below 0.01, which the missing confidence threshold lets through.
As our review ruled (2026-12-01: "The shipped solve.sh declares only lift >= 1.2 against line 175's four thresholds, so harbor gets a T2 with the trial witness"), solution/ is the validated reference submission, unchanged:
- the phase4-blind-v1 authored files: macros/utils/generate_schema_name.sql aba20ca44b20..., models/staging/basket/stg_basket__order_products.sql e85c59cb9bef..., models/intermediate/affinity/int_affinity__product_pairs.sql aa8c0693a7ca..., models/intermediate/affinity/int_affinity__association_rules.sql dd0be1269917..., models/marts/merchandising/fct_product_affinity_matrix.sql 29594e2fc82f..., models/marts/merchandising/rpt_recommended_bundles.sql 7efb968a2349..., profiles.yml 900b79d7c075...;
- the recorded command: dbt run --select over the five models;
- from the qualifying audit-rebuild request fdd20fe0a05a... (provenance in evidence/solution/provenance.json: the request, both trials c2HGMqC and fsY6Xff with native 1 and build_success, and the audit record 67ec52352725...).
It drops the orphan, test, internal, sample and excluded classes and declares all four thresholds (support, confidence, lift and orders_with_both). It was not written by our review: an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It is also the port's witness case, and it runs as the oracle case in evidence/verifier/cases-summary-1.json, where it scores 1. The oracle's run cited here is part of C1's record from the final re-check (2026-12-02). The earlier run's summary (cases-summary.json), which this entry cited until that record removed it, is kept under out/superseded-evidence/deb__dbt-harbor-product-affinity-rerecord-1202/ (our review, 2026-12-02; research/review-rules-deep/rulings-20261202-h.md and -i.md).

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (a4860960567a); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks).
  - Its rows equal gold. It is replaced for a rule the instruction states (quoted below), which the port fails it on: checks.
- **Problem:** `original/solution/solve.sh` L377-378: fct_product_affinity_matrix keeps the association rules where ar.lift >= 1.2 and pa.category_id != pb.category_id. It defines no threshold for support, confidence or minimum co-occurrence. The port has no expected rows for harbor: any admissible population with any declared thresholds that meet lines 175-176 passes. So differs_from_gold is empty, and the port fails it on checks.py's thresholds check alone (missing: support, confidence, orders_with_both). The validated audit's own derivation (derive_expected.py) on the same population, every catalog-backed line, uses the thresholds support 0.0001, confidence 0.01, lift 1.2 and co-occurrence 1 (evidence/original/audit-derivation-diff.json, sha256 13af564774d8). Against it, the staging (3561 rows), pairs (2393), rules (3138) and bundles (50) are equal. The fact holds 2774 rows against 2198: 576 extra rules, all with confidence below 0.01, from products in 103 or more orders (evidence/original/extra-fact-rows.json, sha256 8785e37b425f).
- **Problem:** `original/solution/solve.sh` L377-378: The 576 extra rules (research/harbor-diagnostics/extra_fact_rows.py run in the task image on the start database, output as evidence): of the cross-category rules with lift >= 1.2, those the audit's thresholds drop, each for its confidence (none for support or co-occurrence). The highest confidence among them is 0.0097.
- **Why not used:** contradicts instruction.md L177: "- You must define explicit thresholds for support, confidence, lift, and minimum co-occurrence.".

## C3 (T1)

Two sentences are added and no line changes (evidence/instruction/t1.json). Both were listed in our review's harbor report to our review (reports/2026-11-26-harbor-question.md, "Also in harbor's change set"), and no rule the verifier enforces depends on either.
- "There is no network access, so this research (here and in the Guidelines and Tips below) means applying your own knowledge of market basket analysis." is added as line 182, after line 181 (base line 179), with a blank line after it. Lines 180, 268 and 277 ask the agent to research market basket analysis practices, and next-v2 runs offline (LAYOUT 4.3's sentence: "The dbt packages this project uses are already installed, and there is no network access."). The sentence says what that research can be. The thresholds stay the agent's choice: the verifier checks only that the four are declared and met (line 177) and that the fact meets line 178.
- The second sentence is added as line 236, after line 235 (base line 231), with a blank line after it. Line 231's run step does `cd $DBT_PROJECT_DIR`, which the instruction never defines. The image does not set it either: the image sets DBT_PROJECT_DIR_DUCKDB=/app/dbt_models_duckdb and DBT_PROJECT_DIR_SNOWFLAKE, and its BASH_ENV file (/etc/dbt_bench_env.sh) sources only a Snowflake file. our review's instruction scan flagged it (research/instruction-tools.json: DBT_PROJECT_DIR, "used as `cd $DBT_PROJECT_DIR`; the text never says what sets it", for this task and customer-lifetime-value). Our review asked for the fix as a change-set entry (2026-11-25), as in customer-lifetime-value's C3. The sentence added after the run step says what the variable stands for: the DuckDB project directory that lines 18 and 78 name.

## C4 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 38 of the T1 overlay); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction's own `dbt deps` command (line 232 of the current instruction, 231 before C5's sentence; a command in the run steps, not prose) stays: `dbt deps` exits 0 offline and re-links the installed packages (LAYOUT 4.3), so the step needs no network. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C5 (T1, V2)

B2 and A4 of our review's review-rules pass (our review's checklist research/recheck/review-rules-checklist.md (6eee60018955)), one entry as our review asked (rulings of 2026-12-02 verbatim in research/review-rules-deep/rulings-20261202.md).
- B2 (R3, types; our review's group-3 rule: a port never accepts a type native rejects). Native checks each count's information_schema data_type, uppercased, against an exact list, INTEGER, BIGINT or NUMBER (DuckDB never reports NUMBER): orders_with_both, orders_with_a, orders_with_b and total_orders in int_affinity__association_rules (tests/test_outputs.py L292-295, checked at L298-310), orders_with_both in fct_product_affinity_matrix (L504; L507-519) and bundle_rank and orders_with_both in rpt_recommended_bundles (L616, L623; L626-638). The port's @integer also took TINYINT, SMALLINT, HUGEINT and the unsigned types. A count written without a cast is HUGEINT in DuckDB 1.2.2 when it is a SUM: SUM(1) per pair, SUM(CASE WHEN ... THEN 1 ELSE 0 END) or the SUM of an INTEGER flag (COUNT is BIGINT; a probe in the image, evidence/verifier/types-b2.json). verifier/port.json's seven count columns now take ['INTEGER', 'BIGINT'], the same verdict as native's on every DuckDB integer type (types-b2.json); nothing else in port.json changed. The new negative counts-hugeint casts the rules' orders_with_both to HUGEINT, which the fact and the bundles carry, and names its failure: native and the three deliverables. One self-test run, not a record (sanity_pilot.sh at one CPU on a pilot of this set): counts-hugeint reward 0, native 0, the three deliverables failing on sql_types only (orders_with_both HUGEINT); the oracle 1.
- A4 (R1's exception, our review's group-1 rule). Native accepts support, confidence, lift and conviction within 1e-6 of its formulas (L459-466, L586-593, L683-684); the port's DOUBLE contract (checks.py _hb_compare: abs 1e-10, rel 1e-12) takes only the unrounded value. A 6-place rounding can move other cells: bundle_rank is ranked by lift (lines 195 and 205 of the new instruction) and the fact's lift > 1.0 and > 1.5 filters pick rows by lift (line 178). So the audit's floor stays, and a T1 sentence states it: "Support, confidence, lift and conviction are not rounded." is added as line 145, after line 144 (base line 143) in int_affinity__association_rules' metric requirements; no line changes (evidence/instruction/t1-a4.json). It agrees with the DOUBLE typing (lines 128-131, 164-167 and 200-201): no places are given anywhere. The lines after 144 move down one; t1.json and e1.json carry their new numbers and the new overlay's sha256.
The port is recorded again from the final re-check run on our review's new pilot (record_port.py), not before (our review, 2026-12-02).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-2bc5af10c56df2d3`; archive `deb__dbt-harbor-product-affinity--next-v2-2bc5af10c56df2d3.tar.gz` (sha256 f9a53b43002b). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 a628bc06cfad, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 92386f9cdf1e), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-24853c667d25e149`; archive `deb__dbt-harbor-product-affinity--next-v2-24853c667d25e149.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 2 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/checks.py` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |
| v2.1-6 | V2 | `tests/next-v2/expected/harbor_classes.jsonl` |
| v2.1-7 | V2 | `tests/next-v2/expected/harbor_lines.jsonl` |
| v2.1-8 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: the staging check accepts dropping any of nine more whole classes of orders (cancelled, returned, unpaid, failed or pending fraud check, chargeback, reprocess, hold, analyst review), from an explicit list; partial or unlisted drops still fail.

Line 65 says some orders may have data quality issues that need handling, and the staging check accepted only six classes of lines to leave out. The start data marks more orders a reader may treat as not valid sales: cancelled and returned orders, unpaid orders, orders that failed or await the fraud check, and orders flagged for a chargeback, reprocessing, a hold or an analyst's review. Each of these nine is now on the list as a whole class, so an answer that also drops, say, the cancelled orders passes. Dropping part of a class, or a class not on the list (such as an order type or a fulfillment status), still fails. The downstream checks follow the answer's own staging, and every listed drop, alone or all together, still leaves the 50 bundles and at least 100 directional pairs with lift above 1.5 that lines 178 and 244-245 ask for.

### v2.1-4 (V2)

`tests/next-v2/checks.py`: the stored row order of rpt_recommended_bundles is no longer checked; bundle_rank must still follow the stated ordering (L204-211).

A table's rows have no stored order that an answer can be held to, and the bundles check already requires bundle_rank 1 to 50 to follow the ordering the instruction states (lines 204-211) on the answer's own affinity table. An answer that stores the same bundle rows in another order now passes; one whose ranks break the stated ordering still fails.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: line citations now point at the lines they quote (e.g. L42, L204, L221); no verdict changes.

The checks file's instruction-line citations pointed one to six lines above the lines they quote, since the instruction gained lines above them; they now name the shipped lines, whose text is unchanged.

### v2.1-6 (V2)

`tests/next-v2/expected/harbor_classes.jsonl`: adds the sizes of the order classes added to the staging list.

The class sizes recorded with the expected data now include the nine order classes added to the staging list and their NULL companions, all of them empty in this data.

### v2.1-7 (V2)

`tests/next-v2/expected/harbor_lines.jsonl`: each line also names the order classes added to the staging list.

The staging check reads each catalog-backed order line with the classes it belongs to; the file now also records the nine order classes added to the list, so the check can tell a whole-class drop from a partial one.

### v2.1-8 (record)

CHANGES.md lines 72, 73, 74 (the text of C3) change: its notes on the two added sentences give the shipped line each is added as (182 and 236) and the line it follows, with that line's base number in parentheses; its other instruction citations name the shipped instruction's lines, and its declaration of base numbering is dropped. Line 3's change.json sha256 changes from 0aa7bac4f074 to 6d13147773d7.

Entry C3 declared the base instruction's numbering, and its notes named the base line after which each sentence was added. The first note quotes the added sentence next to a number that now holds other text in the shipped instruction: the sentence on network access is its line 182. The entry now numbers lines as the shipped instruction does, in the form that later entries use, entry C5 of this set among them: each note says which line the sentence is added as and which line it follows, with that line's base number in parentheses, and names the blank line added with it. The second note now names the blank line the sentence follows, as the change set's own record of the added lines does, where it named the last line of the code block above it. The entry's other citations move with the lines added above them, and its declaration of base numbering is dropped. Only these words and line numbers change, and nothing else in the change record changes.
