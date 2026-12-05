# Changes in next-v2: deb__dbt-product-sales-velocity

Base: original original-caa623e16fb81a89 (tree caa623e16fb8). change.json sha256 160a04899eae. v2.1: task version `next-v2-fbb92d9bfabeda8d`, archive `deb__dbt-product-sales-velocity--next-v2-fbb92d9bfabeda8d.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | T1 | instruction.md |
| C7 | T1 | instruction.md |
| C8 | T2, D1 | solution/ |
| C9 | T2 | solution/ |
| C10 | V2 | verifier |

## C1 (E1)

LAYOUT v1 section 4.3 generic change: dbt deps instruction replaced by the canonical no-network sentence.

## C2 (T1)

avg_unit_price had no zero-denominator rule; written as 0 (the reference value). Not reached on current inputs.

## C3 (T1)

monthly_cv population vs sample standard deviation differ on 80 cells (2 volatility_band cells); population (reference reading) written.

## C4 (T1)

category_velocity_percentile direction: column spec DESC vs general note higher=faster differ on 241 cells; DESC (reference reading, column-specific text) written; general note scoped to velocity_percentile.

## C5 (T1)

Rounded vs unrounded basis for calculations on other output columns differs (velocity_percentile 57, category percentile 17, category rank 17, category avg 9, velocity_cv 81 cells); rounded (reference and audit reading) written.

## C6 (T1)

seasonality_index exact vs rounded monthly mean differ on 1 cell; rounded mean (reference reading) written.

## C7 (T1)

Rounding ties (our decision log, 2026-11-25, "Rounding ties, all DEB tasks"; the L60 list): L344 is now "Round to 2 decimal places; when the exact value is exactly halfway, either neighbour is accepted. For example, 547.06 / 4 = 136.765, so 136.76 and 136.77 both pass", replacing half away from zero and its DuckDB cast hint. No value changes (T1 default): the reference's values pass as either neighbour. Exactly halfway on the start data (the verifier port's derive.py, 2026-11-25): 28 cells: 25 avg_unit_price (10 of them where half-up and half-even differ, the 10 tie_cells of evidence/t1-readings.json), 1 sales_frequency (3.125, where they differ), and the avg_daily_units of 32475fd6... (0.375) in the metrics view and in the mart (2 cells). The mart's is the only one other cells use: with 0.37 its vs_category_velocity is -0.80 instead of -0.79 (Below either way), and no percentile, rank or tier changes. Superseded reading: 10 exact half-cent ties in avg_unit_price (the count where half-up and half-even differ); exact half-away-from-zero rounding written (9 of 10 reference cells, audit ROUND_HALF_UP).

## C8 (T2, D1)

Reference velocity_percentile ordered DESC, contradicting explicit 100 = fastest for all 274 products (224 tier cells); fixed to ASC. dbt deps removed. (2026-11-25: the avg_unit_price DECIMAL(38,10) cast, which moved 1 tie cell, is dropped under our review's tie rule; the reference's DOUBLE rounding passes there as either neighbour.) Ruled 2026-12-01 (our decision): C8 stays. Evidence beyond the text: the old gold puts the 51 products with the highest avg_daily_units (3.0) at velocity_percentile 1-17, 'Minimal' or 'Low', and the 6 slowest (0.01) at 98-100, 'Elite'.

### Replaced reference (C8, T2, D1): the original solution

- **What:** `solution/solve.sh` (2c15acfce444); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-product-sales-velocity/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:product_sales_velocity).
  - `main_velocity_analytics.product_sales_velocity`: 274 of 274 gold rows differ (965 cells; the original has 274 rows).
    - product_id = "00d7efda-31bc-4c22-a791-45f22570bf76": `velocity_percentile` is 1 in the original, 75 in gold.
    - product_id = "00d7efda-31bc-4c22-a791-45f22570bf76": `velocity_tier` is "Minimal" in the original, "High" in gold.
    - product_id = "00d7efda-31bc-4c22-a791-45f22570bf76": `performance_score` is 49 in the original, 66 in gold.
- **Problem:** `original/solution/solve.sh` L511: velocity_percentile = ntile(100) over (order by avg_daily_units desc, ...): 1 is the fastest product and 100 the slowest, the reverse of the declared 100 = fastest; velocity_tier, performance_score and performance_grade follow it
- **Problem:** `original/solution/solve.sh` L138: runs `dbt deps` (the packages are preinstalled and there is no network)
- **Why not used:** contradicts instruction.md L186: "| 24 | velocity_percentile | INTEGER | Percentile 1-100 by avg_daily_units (100 = fastest), use NTILE(100) |"; evidence beyond the text: The old gold contradicts its own data, not only the text: the 51 products with the highest avg_daily_units (3.0) get velocity_percentile 1-17 and velocity_tier 'Minimal' (42) or 'Low' (9), while the 6 slowest (0.01 a day) get 98-100 and 'Elite' (the original's rows in result's run: problem[0]'s evidence). Our decision of 2026-12-01: C8 (100 = fastest) stays..

## C9 (T2)

The instruction requires running `echo $DB_TYPE` before writing any code; the reference printed `Database type: $DB_TYPE` only after its Snowflake setup blocks and after defaulting DB_TYPE. `echo $DB_TYPE` is now its first command (as in payment-fraud, where the 2026-11-24 verdict named this). Outputs unchanged: every relation in the final captures equals the audited pre-echo captures.

### Replaced reference (C9, T2): the original solution

- **What:** `solution/solve.sh` (2c15acfce444); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-product-sales-velocity/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:product_sales_velocity).
  - `main_velocity_analytics.product_sales_velocity`: 274 of 274 gold rows differ (965 cells; the original has 274 rows).
    - product_id = "00d7efda-31bc-4c22-a791-45f22570bf76": `velocity_percentile` is 1 in the original, 75 in gold.
    - product_id = "00d7efda-31bc-4c22-a791-45f22570bf76": `velocity_tier` is "Minimal" in the original, "High" in gold.
    - product_id = "00d7efda-31bc-4c22-a791-45f22570bf76": `performance_score` is 49 in the original, 66 in gold.
- **Problem:** `original/solution/solve.sh` L75-76: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake setup blocks (L4-72); the instruction asks for `echo $DB_TYPE` before any code is written
- **Why not used:** contradicts instruction.md L7: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`.".

## C10 (V2)

Verifier port (PORTING.md) from the phase-2 audit validation/deb/dbt-product-sales-velocity/audit_phase2_v1 (policy.json, check.py, workflow.py, project_workflow.py, derive_expected.py, observed_schema.json; kind 'velocity'; engine shared_projects/product-affinity-velocity-v1: limited_pair_audit_v4.py, raw_replay_v1.py), each file's sha256 checked against contract.yaml code_refs (port.json ported_from). Expected rows: derive.py runs the audit's own derivation over the start database and checks that it reproduces the audit's recorded run row for row (verifier/audited.json), then derives the rows again from the instruction. The audit left fields unresolved (unknown); each now has the change set's reading, so every submission is decided: category_velocity_percentile by avg_daily_units descending (C4, L362), monthly_cv, volatility_band and demand_pattern with the population standard deviation (C3, L197), the calculations on other output columns from the rounded values (C5), seasonality_index over the rounded monthly mean (C6, L286; 1 cell differs from the audit's exact-mean value), and the tie rule (C7). velocity_percentile is the gold change C8: 100 = fastest, as the instruction states (966 cells against old gold); we decided on 2026-12-01 that it stays. The port follows the text. Deliverables at the five stated paths: the four views in main with their stated columns (extra columns allowed) and the mart product_sales_velocity, a TABLE in main_velocity_analytics with exactly its 48 columns in order (L340); keys not NULL; the enumerated labels exact. Types per our review's type ruling (decisions.md "Declared types", L75-210): the declared family and scale, not the width. Rounding (L342-344): round_places 2 on every DECIMAL(p,2) column (the tie rule). 28 cells are exactly halfway: 25 avg_unit_price, 1 sales_frequency, and avg_daily_units 0.375 of one product in the metrics view and the mart. Only the mart's is used by other cells: its vs_category_velocity and its category's average follow its choice (ties.json, 16 follow cells); no percentile, rank or tier changes. The rebuild runs deps, then the models twice (L355, PORTING rule 6), with the project's own profile, and reads the values after the second run. checks.py holds the profile name (L36, the package's profile rule) and path (L40), and the sources: the models' lineage reads ORDERS, ORDER_LINES and PRODUCTS through source('enterprise_db', ...) (L51, L56; source_tables), and no model reads a start relation without declaring it (source_reads_declared). Dropped: echo $DB_TYPE first (DB_TYPE is pinned), DBT_PROFILES_DIR in the agent's shell (the rebuild uses the project's own profiles.yml), dbt deps before dbt run (C1), unknown outcomes. 46 cases plus the oracle, all as expected: the witness, 7 equivalents and 38 negatives, 16 of them the audit's case proofs (old-*); every negative names its expected failure (case.json expect_failed). Not observable on the start data, so no negative (port.json lists them): among others the RETURNED order exclusion (L90), since every line of the 39 RETURNED orders of 2024 is fully returned and the line rule (L91) leaves it out anyway; the negative include-returned scored 1 in cases-1 on build-1, which was stopped and is not recorded (out/verifier-pilot/deb__dbt-product-sales-velocity/cases-1.STOPPED.txt), and it is dropped. The recorded run, cases-2 on build-2 with 2 jobs, was at normal load (run_cases.py rules; max 1-minute load 44.16 on 64 cores). 2026-12-02 review (reports/2026-12-02-review-rules-deep.md (3e55df17eed7), flags C-1 to C-4: forms native rejects and the port rejects too, with no negative): 4 new negatives, one per form: consistency-tier-no-else, revenue-rank-null, rolling-avg-short-history, vs-category-unrounded-avg. Each names deliverables:product_sales_velocity and native. A check run on the re-check's current pilot (not a record) had each as expected, native 0 and reward 0: out/review-fixes/deb__dbt-product-sales-velocity/c-negatives-1/summary.json (sha256 ed8e2849f59e; max 1-minute load 31.24 on 64 cores). They run as extra groups in the re-check on the current pilot, and that run is their record (our review, 12-02). The port itself is unchanged: its column_order rests on the original text (L340 'Columns must appear in the exact order specified (48 columns total in mart)'; native L384-390) (order check, 12-02). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-product-sales-velocity/pilot (port-record.json e9179ef48053), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, g6, from the lanes that ran them (the oracle in g1; the shared nop group left out): 51 cases, every one as expected at normal load (highest 1-minute load 52.61 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-product-sales-velocity/build-2 and out/verifier-pilot/deb__dbt-product-sales-velocity/cases-2/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-88b52f8255774d31`; archive `deb__dbt-product-sales-velocity--next-v2-88b52f8255774d31.tar.gz` (sha256 59a0442c55ad). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 e9179ef48053, verifier `next-v2-verifier-a32771c7829d`): 22 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 04e160b5929d), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-fbb92d9bfabeda8d`; archive `deb__dbt-product-sales-velocity--next-v2-fbb92d9bfabeda8d.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.
