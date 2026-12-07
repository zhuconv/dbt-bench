# Changes in next-v2: deb__dbt-abc-classification

Base: original original-bf522d060dd34ddd (tree bf522d060dd3). change.json sha256 8309eba69265. v2.1: task version `next-v2-c43750a9be5e455a`, archive `deb__dbt-abc-classification--next-v2-c43750a9be5e455a.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | T1 | instruction.md |
| C7 | T2, D1 | solution/ |
| C9 | T1 | instruction.md |
| C10 | T1 | instruction.md |
| C11 | T2 | solution/ |
| C8 | V2 | verifier |

## C1 (E1)

LAYOUT 3.2/4.3 generic change: the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). Instruction-only; the oracle is unaffected.

## C2 (T1)

Products missing from stg_product__products are kept with category_id 'UNKNOWN' (7; excluding them changes 844 cells and drops 7 product rows and one category row); product_name = MAX over the qualifying order lines (catalogue names differ in all 355 cells). Gold readings.

## C3 (T1)

The verdict T1 (phase-4 R-concentration gap): product_count_rank, products_for_80_pct, products_for_95_pct are working values that no output table needs as columns (gold; worded so that it adds no prohibition: extra columns, these included, stay allowed, as in the original text and native; our review 2026-11-25); is_pareto_product = product_count_rank <= CEIL(0.2 x products) and cumulative_revenue_pct <= 80 (cut-off readings change 0 cells here).

## C4 (T1)

revenue_velocity overall average = mean of avg_monthly_revenue over products (total revenue / total months_active changes 38 cells). Gold reading.

## C5 (T1)

Round total_revenue and avg_unit_price per product first and compute everything from the rounded totals (full precision changes 1 cell; gold reading). Ties per our review's rule (g), 2026-11-25: "Round to 2 decimal places; when the exact value is exactly halfway, either neighbour is accepted." Gold keeps its values: its 12 cells that differ from exact half-up are all exactly halfway (e.g. 311.215), and so is the class-C median 122.685, so no median rule is needed.

## C6 (T1)

Guideline "Use TO_CHAR for date formatting (works on both)" is false here: DuckDB 1.2.2 has no to_char (Catalog Error, checked in the image). Now: strftime on DuckDB, TO_CHAR on Snowflake.

## C7 (T2, D1)

Verdict T2: new reference written blind from the instruction and inputs, then given gold's readings (C2-C5) and the declared types (decimal(2) -> DECIMAL(38,2) where gold has DOUBLE, integer -> BIGINT where gold has DECIMAL(38,2): 18 columns, values unchanged). Settled by our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"): gold breaks the declared family in all 18 (DOUBLE is not a DECIMAL, DECIMAL(38,2) is not an integer type), so the blind reference replaces the old one (T2, the oracle rule). Each column with its instruction line: evidence/type-ruling.json. echo $DB_TYPE is the first command; no dbt deps (packages are preinstalled local entries).

### Replaced reference (C7, T2, D1): the original solution

- **What:** `solution/solve.sh` (dc47b7d4e0e1); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-abc-classification/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:abc_category_breakdown, deliverables:abc_classification, deliverables:abc_summary).
  - `main.abc_classification`: 0 of 355 gold rows differ (0 cells; the original has 355 rows); SQL types the port rejects: `avg_monthly_revenue` DOUBLE (the port allows @decimal), `avg_order_value` DOUBLE (the port allows @decimal), `avg_unit_price` DOUBLE (the port allows @decimal), `cumulative_revenue_pct` DOUBLE (the port allows @decimal), `revenue_pct` DOUBLE (the port allows @decimal), `total_quantity_sold` DECIMAL(38,2) (the port allows @integer).
  - `main.abc_summary`: 0 of 3 gold rows differ (0 cells; the original has 3 rows); SQL types the port rejects: `avg_orders_per_product` DOUBLE (the port allows @decimal), `avg_revenue_per_product` DOUBLE (the port allows @decimal), `product_pct` DOUBLE (the port allows @decimal), `quantity_pct` DOUBLE (the port allows @decimal), `revenue_pct` DOUBLE (the port allows @decimal), `total_quantity` DECIMAL(38,2) (the port allows @integer).
  - `main.abc_category_breakdown`: 0 of 31 gold rows differ (0 cells; the original has 31 rows); SQL types the port rejects: `a_class_pct` DOUBLE (the port allows @decimal), `a_revenue_pct` DOUBLE (the port allows @decimal), `b_class_pct` DOUBLE (the port allows @decimal), `b_revenue_pct` DOUBLE (the port allows @decimal), `c_class_pct` DOUBLE (the port allows @decimal), `c_revenue_pct` DOUBLE (the port allows @decimal).
- **Problem:** `original/solution/solve.sh` L70-320: the four models leave their computed columns untyped: the declared DECIMAL(p,2) columns come out DOUBLE and the declared integer counts DECIMAL(38,2) (sums of a DECIMAL quantity), 18 columns in all; the values equal gold's
- **Problem:** `original/solution/solve.sh` L11-12: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake environment block (L4-8); the instruction asks for `echo $DB_TYPE` before any code is written
- **Problem:** `original/solution/solve.sh` L323: runs `dbt deps` (the packages are preinstalled local entries and there is no network)
- **Why not used:** contradicts instruction.md L17: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`."; contradicts instruction.md L163: "| total_quantity_sold | integer | Sum of quantity_ordered |"; contradicts instruction.md L165: "| avg_unit_price | decimal(2) | Weighted average unit price |"; contradicts instruction.md L166: "| avg_order_value | decimal(2) | Average revenue per order |"; contradicts instruction.md L167: "| revenue_pct | decimal(2) | Percentage of total revenue |"; contradicts instruction.md L169: "| cumulative_revenue_pct | decimal(2) | Cumulative percentage |"; contradicts instruction.md L174: "| avg_monthly_revenue | decimal(2) | Revenue divided by months active |"; contradicts instruction.md L190: "| product_pct | decimal(2) | Percentage of total products |"; contradicts instruction.md L192: "| revenue_pct | decimal(2) | Percentage of total revenue |"; contradicts instruction.md L193: "| total_quantity | integer | Sum of quantity sold |"; contradicts instruction.md L194: "| quantity_pct | decimal(2) | Percentage of total quantity |"; contradicts instruction.md L195: "| avg_revenue_per_product | decimal(2) | Average revenue per product in class |"; contradicts instruction.md L196: "| avg_orders_per_product | decimal(2) | Average order count per product |"; contradicts instruction.md L218: "| a_class_pct | decimal(2) | Percentage of products in A |"; contradicts instruction.md L219: "| b_class_pct | decimal(2) | Percentage of products in B |"; contradicts instruction.md L220: "| c_class_pct | decimal(2) | Percentage of products in C |"; contradicts instruction.md L224: "| a_revenue_pct | decimal(2) | Percentage of revenue from A |"; contradicts instruction.md L225: "| b_revenue_pct | decimal(2) | Percentage of revenue from B |"; contradicts instruction.md L226: "| c_revenue_pct | decimal(2) | Percentage of revenue from C |"; evidence beyond the text: Our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"): a declared DECIMAL(p,2) needs a DECIMAL of scale 2 and a declared integer an integer type, so DOUBLE and DECIMAL(38,2) counts fail; the values are unchanged (gold's types change, not its values; evidence/type-ruling.json)..

## C9 (T1)

L44, same line (our review, 2026-12-01): "The start database already has a schema ANALYTICS, so a profile schema of lowercase analytics makes every dbt run after the first fail." The instruction's schema names (L43-44, the models' analytics folder) let an agent pick schema analytics for its profile; the agent's first run then builds into ANALYTICS, and every later run fails with dbt's "found an approximate match" (as in paid's C6), which native's own dbt run shows and the verifier's rebuild, with its own profile, does not. No value changes; the port's negative profile-schema-analytics (an equivalent in cases-2, before it was seen).

## C10 (T1)

Empty counts and amounts (L184): in abc_summary and abc_category_breakdown a count over no products is 0, and a revenue or percentage over no products 0.00, never NULL. The text left the empty case open (R4: flags D1 and D2 of our review's deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7), and native fails the NULL form: tests/test_outputs.py L333-335 (test_no_nulls_summary), L662 (int + None) and L669, L678 (float(None)) in the breakdown. Gold has these values: c_class_count 0 and c_class_pct, c_class_revenue, c_revenue_pct 0.00 in the 2 categories with no class-C product, and class C's high_velocity_count 0 (the port's expected rows). Approved in our review's fifth batch of review flags (decisions.md, 2026-12-02). The sentence is appended to L184, so no line moves; it changes no gold value. Negatives empty-class-null and velocity-count-null.

## C11 (T2)

On aarch64 the reference scored 0 in our run of all 97 tasks: its native tests passed, but the added layer failed abc_classification because is_pareto_product came out false in all 355 rows, where the expected rows have 71 true. The cause is DuckDB 1.2.2's aarch64 build. The pareto cut, `product_count_rank <= ceil(0.2 * total_products)` (L193 before this change), compares a BIGINT with ceil() of a 128-bit DECIMAL, DECIMAL(21,0), and that build evaluates such a comparison as false in every row when it is used as a filter or, as here, as one side of AND. On its own as a column it is right, and on x86 the same DuckDB version keeps 71 of the 355 products. The condition is now `product_count_rank * 5 <= total_products + 4`, the same cut in whole numbers (rank <= ceil(n / 5) exactly when 5 * rank <= n + 4); over the same input it keeps 71 of 355 on both architectures. The comment at L119 gives the new form, and a new L120 says why. Nothing else in the tree changes, and the expected rows are unchanged.

### Replaced reference (C11, T2): the original solution

- **What:** `solution/solve.sh` (dc47b7d4e0e1); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-abc-classification/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:abc_category_breakdown, deliverables:abc_classification, deliverables:abc_summary).
  - `main.abc_classification`: 0 of 355 gold rows differ (0 cells; the original has 355 rows); SQL types the port rejects: `avg_monthly_revenue` DOUBLE (the port allows @decimal), `avg_order_value` DOUBLE (the port allows @decimal), `avg_unit_price` DOUBLE (the port allows @decimal), `cumulative_revenue_pct` DOUBLE (the port allows @decimal), `revenue_pct` DOUBLE (the port allows @decimal), `total_quantity_sold` DECIMAL(38,2) (the port allows @integer).
  - `main.abc_summary`: 0 of 3 gold rows differ (0 cells; the original has 3 rows); SQL types the port rejects: `avg_orders_per_product` DOUBLE (the port allows @decimal), `avg_revenue_per_product` DOUBLE (the port allows @decimal), `product_pct` DOUBLE (the port allows @decimal), `quantity_pct` DOUBLE (the port allows @decimal), `revenue_pct` DOUBLE (the port allows @decimal), `total_quantity` DECIMAL(38,2) (the port allows @integer).
  - `main.abc_category_breakdown`: 0 of 31 gold rows differ (0 cells; the original has 31 rows); SQL types the port rejects: `a_class_pct` DOUBLE (the port allows @decimal), `a_revenue_pct` DOUBLE (the port allows @decimal), `b_class_pct` DOUBLE (the port allows @decimal), `b_revenue_pct` DOUBLE (the port allows @decimal), `c_class_pct` DOUBLE (the port allows @decimal), `c_revenue_pct` DOUBLE (the port allows @decimal).
- **Problem:** `original/solution/solve.sh` L186-189: is_pareto_product is CASE WHEN product_count_rank <= ceil(total_product_count * 0.2) and cumulative_revenue_pct <= 80 THEN true ELSE false: a comparison with ceil() of a 128-bit DECIMAL, DECIMAL(21,0), as one side of AND, which DuckDB 1.2.2's aarch64 build evaluates as false in every row. In the probe the same form, rank <= ceil(total * 0.2) over 355 rows, keeps 0 rows on aarch64 and 71 on x86.
- **Why not used:** evidence beyond the text: The original instruction's own line for the column (its L128) reads "- **is_pareto_product**: True if this product is in the top 20% of products by count AND contributes to top 80% of revenue", so the rule is the original's; change C11 appended the formula to that line, which is why the shipped line reads differently..

## C8 (V2)

Verifier port (PORTING.md) from the phase-2 audit validation/deb/dbt-abc-classification/audit_phase2_v1 (audit_v4.py with run_audit_v4.py, expected_v3.py over collect_v1.py's captured staging rows, workflow_v2.py, source_inspection_v1.py), each file's sha256 checked against contract.yaml code_refs (port.json ported_from). Expected rows: derive.py runs the audit's own derivation (expected_v3.py, unchanged) over the start database and checks that it reproduces the audit's recorded run for all 12 of its policies (verifier/audited_expected.json). The audit computed 12 policies and certified none. The change set writes the readings (C2: the MAX line product_name and the 'UNKNOWN' category; C3: the pareto cut-off and the working values; C4: the velocity mean; C5: the rounded per-product totals with the tie rule), and they equal the audit's <mode>_rounded_rounded_total policy on every cell, for half_up, half_even and half_down. Deliverables in main at the stated paths (L79, L82): int_abc_product_revenue a VIEW (L238); abc_classification, abc_summary and abc_category_breakdown TABLEs (L239-241); keyed by product_id, abc_class and category_id (355, 3 and 31 rows); every abc_classification column NOT NULL (L180); extra columns allowed (L133, C3: the three working values may be there). Types per our review's type ruling (decisions.md "Declared types", and our review's abc answer of 2026-11-25): decimal(2) any DECIMAL (DOUBLE fails; the (2) is the 2 places, judged by round_places 2), integer any integer type, string any string type, boolean BOOLEAN; the intermediate declares no types, so values only. The rounded columns use the tie rule (round_places 2, L153): 190 cells are exactly halfway, and no other cell depends on the choice (revenue_velocity keeps its labels for every choice), so no ties. The rebuild runs deps, then the instruction's verification command (L248), with the verifier's generated profile. checks.py holds the project's own profile through the package's profile rule, its name retail_dw_master and its path $DUCKDB_PATH (L39, L44; "path" since 2026-12-01 in place of checks.py's own path check), and the stated row order of each mart (L180, L204, L234: its compiled SELECT, run read-only). Dropped: echo $DB_TYPE first and the backend check (DB_TYPE is pinned), DBT_PROFILES_DIR in the agent's shell (L40), the TO_CHAR / strftime guideline (L257; the YYYY-MM values decide), the audit's source-lineage gap (the instruction does not limit what the models read), and idempotence of two builds (not stated). 68 cases plus the oracle, all as expected: the witness, 13 equivalents and 54 negatives. 28 of the cases are the audit's case submissions re-applied to the new reference (old-*: 26 negatives and 2 equivalents); every negative names its expected failure (case.json expect_failed). The recorded run, cases-6 on build-5 with 5 jobs, was at normal load (run_cases.py rules; max 1-minute load 38.32 on 64 cores). L44 also says, since 2026-12-01 (C9), that the start database already has a schema ANALYTICS, so a profile schema of lowercase analytics makes every dbt run after the first fail; native's own run shows it (negative profile-schema-analytics). The previous record was cases-5 on build-4. Not recorded: cases-2 on build-3 (high load 67.57; two case fixes: keep-nonpositive-lines guards its division with nullif, and profile-schema-analytics is a negative, since the start database's schema ANALYTICS breaks native's second run), cases-3 on build-3 (high load 186.1), and cases-4 on build-3 (stopped: build-3's port.json named project_rules ef233c7978c2 while the build carried 7860fe24acc5; port.json was regenerated, and build-4 carries the module it names). Notes: out/verifier-pilot/deb__dbt-abc-classification/cases-2.NOT-RECORDED.txt, cases-3.NOT-RECORDED.txt and cases-4.STOPPED.txt.
2026-12-02 (our review's deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7; our review's fifth batch of review flags): T1 C10 (L184) states that an empty count is 0 and an empty revenue or percentage 0.00 in abc_summary and abc_category_breakdown. port.json changes only in its instruction sha256 and its changes text: the tests/ that port_verifier.py writes are byte-identical (check pilot out/review-fixes/deb__dbt-abc-classification/pilot-1 differs from the re-check pilot only in instruction.md). Four negatives are added: empty-class-null and velocity-count-null (D1, D2), counts-as-decimal (C1) and sale-month-as-date (C2), 72 cases in all. Under the 12-02 process their record, and the port's, is the re-check's new pilot and run; the summary above records the 68 earlier cases. Orders unchanged: the three row orders rest on the original text (base L173, L197, L227; today's L180, L204, L234). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-abc-classification/pilot-2 (port-record.json 53ba283c53dc), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, g6, g7, from the lanes that ran them (the oracle in g1; the shared nop group left out): 73 cases, every one as expected at normal load (highest 1-minute load 58.76 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-abc-classification/build-5 and out/verifier-pilot/deb__dbt-abc-classification/cases-6/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-b5acf382f09ca832`; archive `deb__dbt-abc-classification--next-v2-b5acf382f09ca832.tar.gz` (sha256 d09408c67b01). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 e00139160831, verifier `next-v2-verifier-a32771c7829d`): 20 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 98fa75d0e76c), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-c43750a9be5e455a`; archive `deb__dbt-abc-classification--next-v2-c43750a9be5e455a.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L41: one sentence asks to leave the installed dbt packages in place, since the task's tests run dbt without installing them.

These tasks' own tests run dbt without installing packages, so an answer that removes the installed packages, for example with dbt clean, fails them. The instruction now says to leave the installed dbt packages in place.
