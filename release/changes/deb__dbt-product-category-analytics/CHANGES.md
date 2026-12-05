# Changes in next-v2: deb__dbt-product-category-analytics

Base: next-v1-archive next-v1-a9639c513a4c305c (tree 9c64573fa810). change.json sha256 11da5866088e. v2.1: task version `next-v2-dc3d4b7987e76c12`, archive `deb__dbt-product-category-analytics--next-v2-dc3d4b7987e76c12.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/cost-not-coalesced |

## C1 (V2)

Port of the validated audit (phase4_v1, audit-overlay-v1.json 89e8ba5f8bc7..., checker phase4-dbt-product-category-analytics-runtime-profile-v1, category agree; contract e70507b373f8...; code validation/deb/dbt-product-category-analytics/phase4_v1/check_v1.py 3f399b0842fc... over audit_phase2_v1/check_v4.py e07d79d8ce85..., with derive_expected.py 0bdc297bbac8..., workflow.py's workflow_check() and phase4_v1/project_workflow_v1.py) to the next-v2 added layer, so the reward is native AND audit. The audited instruction is ff0ffcd26959...; the tree's 215d828f756e... differs only on line 7, the 2026-11-16 path fix (the DuckDB project at /app/dbt_project), which changes no rule. Expected rows come from the audited derive(), copied unchanged, over SELECT * of main.orders, ORDERS.ORDER_LINES, PRODUCT.PRODUCTS and PRODUCT.PRODUCT_CATEGORIES (each projection equal to the audited capture, initial-inputs-v1.json 5a073de15910..., byte for byte; the capture stored datetimes in isoformat, so derive encodes them that way for the byte check): the lines of COMPLETED, DELIVERED and SHIPPED orders (line 71), a NULL cost as 0 (line 69), one row per category with sales (all 30). The port compares sales_analytics.fct_category_performance by category_id (extra columns allowed; a BASE TABLE built as a table or incremental model, line 106). Money: derive() expects half-up cents; the port writes the exact sums and average with round_places 2 (PORTING rule 3: either cent only at an exact half-cent tie; none here); profit_margin exact (every margin is 1 on this data). Types: the instruction declares none, so values only (the type rule, our review, 2026-11-25). checks.py: int_product_sales under models/intermediate/ and fct_category_performance under models/marts/, at any depth (lines 87, 95 name the folders, our review's folder reading; the audit required the two file paths exactly), built; the four staging roles found by their declared sources, names free (the audit took them from each submission's declared roles), each under models/staging/ at any depth, upstream of int_product_sales, in sales_analytics under its own name, a table, view or incremental model (lines 77-85; workflow_check, project_workflow_v1); the products staging relation exposes no string with edge whitespace (line 81; this data has no padded product string, so its negative pads a name); int_product_sales equals derive()'s intermediate rows by value on product_id, category_id, revenue and cost, the column names free (lines 89-93); no NULL in any column of the fact table, extra columns included (line 124). Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile dbt_project, type duckdb, schema sales_analytics (lines 41-43). Not enforced: line 130 (functions that work on both backends): portability advice. Dropped as moot in next-v2: the backend-echo check (line 7: DB_TYPE is pinned to duckdb); capture hashes and the process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the project itself, threads 1); the profile path and DBT_PROFILES_DIR literals (the rebuild runs the agent's own profiles.yml, project mode). Column labels case-insensitive (3c). No wall-clock columns. Cases: 18/18 as expected at --cpus 1 and normal load (highest 1-minute load 55.89 on 64 cores), Harbor's oracle included; each of the 12 negatives failed where its expect_failed names. Native alone scored 1 on 10 of them (fct-as-view, fct-extra-column-null, int-bypasses-products-staging, int-off-folder, orders-staging-hard-coded, product-name-padded, profile-name-wrong, profile-schema-main-macro-maps, staging-custom-schema, staging-outside-folder); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. Two cases were corrected after the first run and the port re-run: the incremental equivalent is now keyed by category_id, because without a key native's second dbt run (its idempotency test) appended the rows again; and int-cost-from-unit-price now changes both cost columns, because every order line has quantity 1, so the untouched unit_cost column held the line cost values, which the names-free intermediate check accepts. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as extra:staging:<role> or project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as its own paragraph at the end of the profile setup section (after line 52 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

A port-only negative for line 69's COALESCE (our review, 2026-12-02 11:51Z; research/review-rules-deep/rulings-20261202-f.md): cost-not-coalesced, the line cost from cost_price without coalesce(cost_price, 0) in int_product_sales, so unit_cost and line_cost are NULL on all 2732 lines (every product's cost_price is NULL); expect_failed checks:extra:int_product_sales: self-test reward 0, native 1.0. The mart coalesces the summed cost again (the witness's fct_category_performance line 34, for categories without sales), so total_cost stays 0.00 and native, which reads only the mart (tests/test_outputs.py L251-258), passes; the port's extra:int_product_sales finds no column holding the expected line costs. It began as the group-4 negative for C1 of our review's review-rules pass (notes/deb__dbt-product-category-analytics.md: NULL total_cost, gross_profit and profit_margin, which native rejects), and that premise is withdrawn: the NULL never reaches native's columns. Its first self-test ran it with C1's expectations (native, deliverables:fct_category_performance) and came out not as expected (reward 0, native 1.0, failing checks only); the note and expect_failed were corrected, and it ran again. Like fct-extra-column-null, int-bypasses-products-staging and int-off-folder, it fails the port only and adds no new strictness: line 69 states coalesce(cost_price, 0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The case runs in the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-885f53b4466b3e31`; archive `deb__dbt-product-category-analytics--next-v2-885f53b4466b3e31.tar.gz` (sha256 a4b6ec6e27d3). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 944d7659bbe1, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 faeaa7fe97da), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-dc3d4b7987e76c12`; archive `deb__dbt-product-category-analytics--next-v2-dc3d4b7987e76c12.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/int_product_sales_unmatched_lines.jsonl` |
| v2.1-5 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: int_product_sales may also hold the 12 order lines whose product is missing, as a LEFT JOIN keeps them (NULL category); citations now point at the lines they quote.

Line 90 joins the order lines with products and categories but does not say whether a line whose product is missing stays. The start data has 12 lines of valid orders whose product is not in PRODUCTS; the reference drops them, and the check required exactly the reference rows, so a LEFT JOIN that keeps them with NULL product and category columns failed although the category mart is the same. Those rows are now accepted as extra rows; the reference rows are compared as before, and extra rows for other lines (an invalid order, say) or with a made-up category still fail. Six citations now point at the lines they quote.

### v2.1-4 (V2)

`tests/next-v2/expected/int_product_sales_unmatched_lines.jsonl`: new, the 12 order lines of valid orders whose product is missing.

The order lines of valid orders whose product is missing from PRODUCTS, which the int_product_sales check now accepts as the extra rows a LEFT JOIN keeps.

### v2.1-5 (record)

CHANGES.md line 13 (the text of C1) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from 12aa27d70475 to 11da5866088e.

Entry C1's text cited instruction lines by the numbers they had before lines 52-53 (a blank line and the sentence that the dbt packages are installed and there is no network access) were added, so nine of its twelve citations pointed two lines above the lines they describe, for example line 128 for the functions that work on both backends, now line 130. They now name the shipped instruction's lines; line 7 and lines 41-43 are above the added lines and stay. Only these line numbers change in the text, and nothing else in the change record changes.
