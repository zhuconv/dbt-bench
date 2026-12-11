# Changes in next-v2: deb__dbt-product-performance-metrics

Base: original original-7467825f4d1bf9d2 (tree 7467825f4d1b). change.json sha256 9a7798347d2d. v2.1: task version `next-v2-bff39113c1cdf60b`, archive `deb__dbt-product-performance-metrics--next-v2-bff39113c1cdf60b.tar.gz`; the last section, v2.1, lists what changed since v2. v2.2: task version `next-v2-9f8c1a62b8233cca`, archive `deb__dbt-product-performance-metrics--next-v2-9f8c1a62b8233cca.tar.gz`; the last section, v2.2, lists what changed since v2.1.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | T1 | instruction.md |
| C7 | T2 | solution/ |
| C8 | E1 | instruction.md |
| C10 | T1 | instruction.md |
| C9 | V2 | verifier |

## C1 (T1)

NTILE(5) direction: ascending vs descending differ in 150 velocity_class / 150 health / 62 tier cells; reference reading (ASC, 5 = Fast Mover) written.

## C2 (T1)

Zero-gross discount_intensity (5 products, 4 dependent columns): 0 vs NULL; reference reading (0) written.

## C3 (T1)

Rounding ties (our decision log, 2026-11-25, "Rounding ties, all DEB tasks"; the L60 list): L222 is now "Round to 2 decimal places; when the exact value is exactly halfway, either neighbour is accepted. For example, a net revenue of 716.37 over 2 orders is 358.185, so 358.18 and 358.19 both pass", replacing half away from zero and its DuckDB hint. No value changes (T1 default): at the exact half-cent ties (avg_revenue_per_order 41, avg_unit_price 37) either neighbour passes. Superseded reading: Exact half-cent ties (avg_revenue_per_order 41, avg_unit_price 37) under half-up vs half-even/DOUBLE; exact half-away-from-zero rule and DuckDB hint written.

## C4 (T1)

RANK vs DENSE_RANK differ in 3 revenue_rank and 264 order_frequency_rank cells; reference reading (DENSE_RANK) written.

## C5 (T1)

Revenue points "percentile position" vague (CUME_DIST differs in 19 health scores); PERCENT_RANK formula, return-points formula and rounded-component sum written as in the reference. Stands (our review, 2026-12-01; T1 default): C5 states the original's own formula and rounding order (the original solve.sh L252, L309, L322, L337) and changes no gold value. Native accepts CUME_DIST too: its spot scores allow ±2 (tests/test_outputs.py L523), and the recorded negative revenue-points-cume-dist ran native 1.0; the port's rejection of it rests on the text, which states PERCENT_RANK (L183) (corrected 2026-12-02: this said native rejects CUME_DIST (aed47cba: 60 vs 59), a spot score under CUME_DIST read without native's ±2 band (evidence/t1-readings.json); reports/2026-12-02-review-rules-deep.md 3e55df17eed7, Records 2; our decision log 2026-12-02, fifth batch).

## C6 (T1)

Overall average unit price: per-product mean vs line-item mean differ in 105 price_position cells; per-product mean (reference) written.

## C7 (T2)

Original reference SQL types differ from the declared DECIMAL/INTEGER types (audit sql_types fail); models replaced by the reviewed scoped typed repair; echo $DB_TYPE first; dbt deps removed. (2026-11-25: the 3 exact-rounding casts for avg_revenue_per_order, avg_unit_price and avg_order_quantity, which only moved 8 tie cells, are dropped under our review's tie rule.)

### Replaced reference (C7, T2): the original solution

- **What:** `solution/solve.sh` (4e5f04c652d6); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-product-performance-metrics/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:int_product_sales_summary, deliverables:product_performance).
  - `main_product_analytics.int_product_sales_summary`: 0 of 274 gold rows differ (0 cells; the original has 274 rows); SQL types the port rejects: `avg_order_quantity` DOUBLE (the port allows @decimal:2), `avg_unit_price` DOUBLE (the port allows @decimal:2).
  - `main_product_analytics.product_performance`: 0 of 274 gold rows differ (0 cells; the original has 274 rows); SQL types the port rejects: `avg_revenue_per_order` DOUBLE (the port allows @decimal:2), `cumulative_revenue_pct` DOUBLE (the port allows @decimal:2), `discount_intensity` DOUBLE (the port allows @decimal:2), `return_rate` DOUBLE (the port allows @decimal:2), `revenue_contribution_pct` DOUBLE (the port allows @decimal:2).
- **Problem:** `original/solution/solve.sh` L168-370: the intermediate and the mart leave their computed columns untyped: the declared DECIMAL(p,2) and INTEGER columns come out DOUBLE, BIGINT or DECIMAL of another scale (the audit's sql_types fail)
- **Problem:** `original/solution/solve.sh` L55-56: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake setup blocks (L4-50); the instruction asks for `echo $DB_TYPE` before any code is written
- **Problem:** `original/solution/solve.sh` L373: runs `dbt deps` (the packages are preinstalled local entries and there is no network)
- **Why not used:** contradicts instruction.md L14: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`."; contradicts instruction.md L119: "| avg_unit_price | DECIMAL(10,2) | Average unit price across all line items |"; contradicts instruction.md L120: "| avg_order_quantity | DECIMAL(8,2) | Average quantity per order (total_units_sold / total_orders) |"; contradicts instruction.md L134: "| return_rate | DECIMAL(5,2) | Percentage of units returned (NULL if no units sold) |"; contradicts instruction.md L135: "| avg_revenue_per_order | DECIMAL(10,2) | net_revenue / total_orders |"; contradicts instruction.md L137: "| revenue_contribution_pct | DECIMAL(5,2) | Percentage of total net revenue this product represents |"; contradicts instruction.md L138: "| cumulative_revenue_pct | DECIMAL(5,2) | Running cumulative percentage of revenue when ordered by net_revenue descending |".

## C8 (E1)

LAYOUT v1.1 3.2 step 4 / 4.3 generic change: every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). This instruction never mentioned dbt deps, so the sentence is added after the profile setup lines. Instruction-only; the oracle is unaffected.

## C10 (T1)

L236 (base L234) rewritten in place (our review, 2026-12-01): "For ABC classification, a product's class is determined by its own cumulative_revenue_pct, which includes the product itself: at most 70 is 'A', at most 90 is 'B', above 90 is 'C'." The base line ("whether the cumulative percentage crosses the 70% or 90% threshold") left the class of a product whose share crosses a threshold open (two products: 5cf5d524 69.77 -> 70.11, 93506140 89.97 -> 90.15). The ranges of L150-152, the original reference (L282-283: cumulative_revenue_pct <= 70 'A', <= 90 'B') and the audit put each by its own value, as gold does; no value changes. The port's negative abc-crossing-product-lower keeps the crossing product in the class below.

## C9 (V2)

Verifier port (PORTING.md) from the phase-2 audit validation/deb/dbt-product-performance-metrics/audit_phase2_v1 (policy.json, check.py, workflow.py, project_workflow.py, derive_expected.py; with scripts/audit_tables.py and src/dbt_bench/comparison.py), each file's sha256 checked against contract.yaml code_refs (port.json ported_from). Expected rows: derive.py runs the audit's own derivation over the start database and checks that it reproduces the audit's recorded run row for row, then derives the rows again from the instruction. The audit's open mart readings (its remaining_contract, unknown) now have the change set's, so every submission is decided: velocity_class by ascending NTILE (C1, L155; the descending reading differs in 150 cells), discount_intensity 0 when gross_revenue is 0 (C2, L142), DENSE_RANK (C4), the per-product mean unit price (C6), and C5's revenue-points formula and rounding order. C5 stands (our review, 2026-12-01; T1 default: it states the original's own formula and rounding order and changes no gold value; native accepts CUME_DIST too, within its ±2 on spot scores, tests/test_outputs.py L523, so the port's rejection of it, revenue-points-cume-dist, rests on the text's PERCENT_RANK, L183) (corrected 2026-12-02: this said native rejects CUME_DIST; the recorded revenue-points-cume-dist ran native 1.0; reports/2026-12-02-review-rules-deep.md 3e55df17eed7, Records 2; our decision log 2026-12-02, fifth batch); on the start data the component-rounded and sum-rounded scores agree in every cell. The product whose cumulative share crosses 70% or 90% (two products) takes the class of its own cumulative_revenue_pct, which includes the product itself, as L236 now states (C10, our review's ruling of 2026-12-01) and the reference and the audit read it; no value changes, and the negative abc-crossing-product-lower tests the other reading. Deliverables in main_product_analytics at the stated paths: the staging and intermediate models a table or a view with their stated columns (extra columns allowed), and the mart product_performance a table; keys not NULL; the enumerated labels exact. product_name (L112, L128) is any most common name, as the audit's legal_name_policy, judged by checks.py from expected/product_name_choices.jsonl (109 products have several, 424 names); so the mart deliverable leaves product_name out, and checks.py checks the mart's exact 20 columns in order (L123, L218) and its row order by net_revenue descending (L232). Types per our review's type ruling (decisions.md "Declared types", L88-146): the declared family and scale, not the width. Rounding (L220-222): round_places 2 on every DECIMAL(p,2) column (the tie rule, C3). 37 avg_unit_price cells in the intermediate and 41 avg_revenue_per_order cells in the mart are exactly halfway, and no other cell uses them: price_position reads every avg_unit_price through the overall mean, whose range over all tie choices decides no product's position. So no ties. The rebuild runs deps, then the models twice (L233, PORTING rule 6), with the project's own profile, and reads the values after the second run. checks.py also holds the profile name (L36) and path (L41), and the sources: the lineage reads ORDERS and ORDER_LINES through source('enterprise_db', ...) (L49, L51, L60; source_tables), and no model reads a start relation without declaring it (source_reads_declared). Dropped: echo $DB_TYPE first (DB_TYPE is pinned), DBT_PROFILES_DIR in the agent's shell (the rebuild uses the project's own profiles.yml), the intermediate and mart lineage (the instruction asks for no ref() between the models), and unknown outcomes. 46 cases plus the oracle, all as expected: the witness, 11 equivalents and 34 negatives, 12 of them the audit's case proofs (old-*); every negative names its expected failure (case.json expect_failed). The recorded run, cases-4 on build-2 with 5 jobs, was at normal load (run_cases.py rules; max 1-minute load 32.28 on 64 cores). cases-2 and cases-3 on build-2 are not recorded: both were stopped for our review's IO throttle of 2026-12-01, cases-3 with no case finished to move to our review's RAM launcher (out/verifier-pilot/deb__dbt-product-performance-metrics/cases-2.NOT-RECORDED.txt, cases-3.NOT-RECORDED.txt). 2026-12-02 (the deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7): 1 new negative, health-score-double, for C flags (forms native and the port both reject that no case exercised); the port itself is unchanged. They run as extra groups in the re-check on its current pilot, and that run is their record (our decision log, 2026-12-02 fifth batch). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-product-performance-metrics/pilot (port-record.json d48ecb441740), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, from the lanes that ran them (the oracle in g1; the shared nop group left out): 48 cases, every one as expected at normal load (highest 1-minute load 59.87 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-product-performance-metrics/build-2 and out/verifier-pilot/deb__dbt-product-performance-metrics/cases-4/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-d0306afe0101461f`; archive `deb__dbt-product-performance-metrics--next-v2-d0306afe0101461f.tar.gz` (sha256 996275244f91). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 d48ecb441740, verifier `next-v2-verifier-a32771c7829d`): 20 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 18027cbdc816), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-bff39113c1cdf60b`; archive `deb__dbt-product-performance-metrics--next-v2-bff39113c1cdf60b.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/product_performance__cumulative_from_rounded_shares.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/product_performance__cumulative_from_rounded_shares.jsonl` (new): product_performance's reference rows with cumulative_revenue_pct as the running sum of the 2-place revenue_contribution_pct.

L137 defines revenue_contribution_pct and L138 cumulative_revenue_pct, the "Running cumulative percentage of revenue when ordered by net_revenue descending", and L221 rounds percentages to 2 places. No line says whether the running total adds the unrounded revenue, as the reference does, or the 2-place revenue_contribution_pct defined just before it, and the original tests do not check the column. This file is the second reading. No share is exactly halfway at 2 places, so the reading has one value per row, and abc_class (L236: from the product's own cumulative_revenue_pct) is the same under both readings.

### v2.1-4 (V2)

`tests/next-v2/task.json`: product_performance also accepts cumulative_revenue_pct as the running sum of the 2-place revenue_contribution_pct; the reference reading passes as before.

product_performance now accepts cumulative_revenue_pct either as the running share of net revenue rounded once (the reference, tried first, passes as before) or as the running sum of the 2-place revenue_contribution_pct. Every other column, abc_class included, is judged as before. An answer that mixes the two readings across rows, sums truncated shares or is a cent off is still rejected, and so is the negative case that keeps the products crossing 70% and 90% in the class below.

## v2.2

Task version `next-v2-9f8c1a62b8233cca`; archive `deb__dbt-product-performance-metrics--next-v2-9f8c1a62b8233cca.tar.gz`. This tree is v2.1's with the changes below: `task.toml`, `environment/` and every path they do not name are v2.1's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.2-1 | T1 | `instruction.md` |

### v2.2-1 (T1)

instruction.md L99: `line_total` keeps the source value, not rounded.

The instruction says at shipped L220, under `## Output Requirements`, that monetary values are rounded to 2 decimal places, and `stg_order_lines__products.line_total` is compared exactly against expected rows that carry four decimal places, so an answer that applies the stated rule to that column fails that deliverable and, the verifier being conjunctive, the whole task. The sentence is added where the column is defined. It changes no expected value: every file under tests/next-v2/expected/ is byte-identical to v2.1's. This is the fix queued in docs/EXPECTED-ANSWERS.md section 7.2.
