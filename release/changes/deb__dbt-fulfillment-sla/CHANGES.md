# Changes in next-v2: deb__dbt-fulfillment-sla

Base: variant phase4-instruction-57bb781b92b013da (tree ff7a37aa7527). change.json sha256 732aabc4cb4e. v2.1: task version `next-v2-a843326582fbf3fd`, archive `deb__dbt-fulfillment-sla--next-v2-a843326582fbf3fd.tar.gz`; the last section, v2.1, lists what changed since v2. v2.2: task version `next-v2-a3509fe5bc4c72c3`, archive `deb__dbt-fulfillment-sla--next-v2-a3509fe5bc4c72c3.tar.gz`; the last section, v2.2, lists what changed since v2.1.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T2 | solution |
| C4 | T1 | overlay/instruction.md, verifier/cases_spec.py, verifier/cases-spec.json, verifier/cases/empty-counts-null, verifier/cases/carrier-tier-counts-null, verifier/cases/carrier-tier-rate-zero, verifier/cases/warehouse-tier-rate-zero, verifier/cases/month-as-date |
| C5 | V2 | verifier |
| C6 | T1 | instruction.md |

## C1 (T1)

Lines 265 and 334 (recent_trend) say only "Compare last 3 months SLA rate vs prior 3 months". They leave open which months form the windows and how a window's rate is taken, and on the start data the readings give different cells. Over the 22 trend cells (carriers and warehouses, both month bases of our review's q4), calendar windows (the last 3 and prior 3 calendar months) change 11, and the mean of the monthly rates instead of the rate pooled over the window's shipments changes 3 (evidence/verifier/derived-vs-audit.json, trend_windows; the start data has no shipments in 2023-04, and Amazon Logistics's calendar prior window is empty). Gold, the audit's expected_v5.py and the validated reference (C2), takes the entity's last 3 and prior 3 months with shipments, each window's rate pooled over its shipments. As our review answered q4 (2026-11-25: "If some, extend L265 and L334 on the same lines (T1, following gold)"), each line gets that reading: "..., over the carrier's [warehouse's] last 3 and prior 3 months with shipments, each window's SLA rate pooled over its shipments." Nothing else changes, and no line moves (overlay/instruction.md 41fc144f392d, from the base's 57bb781b92b0).

## C2 (T2)

The shipped oracle (solution/solve.sh 9d045ba681aa) joins on untrimmed identifiers. Two warehouses and two ship methods have ids with trailing spaces in the staging views, so their shipments drop out. Under the port it scores 0: native 1, and the added layer fails checks, deliverables (fulfillment_sla 43 rows of 93, carrier_performance 6 of 7; evidence/shipped-oracle.json, on our review's official tree, index-env.json c0c2491bac98). L77 and L397 only make sense with trimmed ids (L397's NULL name exists only on INTERNATIONAL, a padded method), so the shipped oracle is wrong (our review's q3 (a), 2026-11-25). solution/ is now the validated reference submission, the phase-4 blind build: request fa6433a0559797a2065e906b991ba1da7c55a1a7567748918f3cf3d94f01dbc9 (our review's copy of the request its audit rebuilt), trial deb__dbt-fulfillment-sla--phase4__BjmeGte (id 5ef0653d-1396-4198-9fae-1dd4ff8b25d6, result.json 96544f21215a080ef3b0eff2c024a1a80b4b7bfdd99300e5d431d1b89d70d5c4, native reward 1), the phase-4 review record (aed996fb0ff2eeb37ae23dbf5531d9a783dc40c51b2a188666471abdfe5826b3). Its 6 files match the audit overlay's sha256. solve.sh installs them byte for byte and runs the recorded command (dbt run --select +fulfillment_sla +carrier_performance +warehouse_performance +fulfillment_summary, L388). our review replayed this request on the next-v2 image next-v2-deb-base-d585f356802d (x86_64 build): reward 1, outputs equal to the ARM run (evidence/solution/replay.json).

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (9d045ba681aa); upstream https://github.com/Snowflake-Labs/data-eng-bench.git at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-fulfillment-sla/solution). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:carrier_performance, deliverables:fulfillment_sla, deliverables:fulfillment_summary, deliverables:int_shipment_times, deliverables:warehouse_performance).
  - `main.int_shipment_times`: 52 of 96 gold rows differ (0 cells; the original has 44 rows).
    - shipment_id = "002cc697-b482-42b9-a492-244b70e7f10d": `(row)` is "absent" in the original, "present" in gold.
    - shipment_id = "015b1b81-5a78-4b57-b28e-1559043f6f91": `(row)` is "absent" in the original, "present" in gold.
    - shipment_id = "0214b8c0-0220-4689-91fd-1115b0d2d2f3": `(row)` is "absent" in the original, "present" in gold.
  - `main.fulfillment_sla`: 50 of 93 gold rows differ (0 cells; the original has 43 rows).
    - fulfillment_month = "2023-01", shipping_method_id = "1b50f1db-8b2d-4ed2-8230-b217a72cf3f0", warehouse_id = "0822043e-bb97-4569-8fd5-ab9778e46823": `(row)` is "absent" in the original, "present" in gold.
    - fulfillment_month = "2023-02", shipping_method_id = "8c13276e-6086-411a-b2b5-c786dfbe9467", warehouse_id = "5479af4a-bcb7-45bf-ab2b-68e8ba8cab41": `(row)` is "absent" in the original, "present" in gold.
    - fulfillment_month = "2023-02", shipping_method_id = "99b77500-f937-413d-a66e-c1bb9dc41401", warehouse_id = "be15af79-10c5-4840-9984-112c653e92c9": `(row)` is "absent" in the original, "present" in gold.
  - `main.carrier_performance`: 7 of 7 gold rows differ (104 cells; the original has 6 rows).
    - carrier_id = "496e953a-fc64-45fb-a4e0-7af7e34beec2": `first_shipment_date` is "2023-03-22" in the original, "2023-03-25" in gold.
    - carrier_id = "496e953a-fc64-45fb-a4e0-7af7e34beec2": `last_shipment_date` is "2024-09-04" in the original, "2024-09-08" in gold.
    - carrier_id = "9a826a70-9848-4e82-87a8-4498c63b79e8": `total_shipments` is 12 in the original, 28 in gold.
  - `main.warehouse_performance`: 5 of 5 gold rows differ (58 cells; the original has 3 rows).
    - warehouse_id = "5479af4a-bcb7-45bf-ab2b-68e8ba8cab41": `warehouse_type` is "distribution_center" in the original, "DISTRIBUTION_CENTER" in gold.
    - warehouse_id = "5479af4a-bcb7-45bf-ab2b-68e8ba8cab41": `total_shipments` is 8 in the original, 11 in gold.
    - warehouse_id = "5479af4a-bcb7-45bf-ab2b-68e8ba8cab41": `total_order_value` is 2484.37 in the original, "3299.6548" in gold.
  - `main.fulfillment_summary`: 9 of 9 gold rows differ (47 cells; the original has 8 rows).
    - carrier_name = "Amazon Logistics", service_tier = "Express": `total_shipments` is 5 in the original, 12 in gold.
    - carrier_name = "Amazon Logistics", service_tier = "Express": `total_order_value` is 1130.16 in the original, "5176.0615" in gold.
    - carrier_name = "Amazon Logistics", service_tier = "Express": `avg_total_days` is 16.8 in the original, "16.16666666666666666666666666666666666667" in gold.
- **Problem:** `original/solution/solve.sh` L112-140: The shipments, ship_methods and warehouses CTEs keep their ids as stored (L112, L114, L126, L140). Two warehouses and two ship methods have ids with trailing spaces in the staging views.
- **Problem:** `original/solution/solve.sh` L192-193: The inner joins on those untrimmed ids drop the padded warehouses' and ship methods' shipments: int_shipment_times keeps 44 of 96 rows, and every downstream table loses them.
- **Why not used:** the instruction leaves this open; gold follows the validated audit's reading (our decision of 2026-12-01): ids are trimmed before the joins (our review's q3 (a), 2026-11-25). L397's NULL shipping-method name exists only on INTERNATIONAL, a padded ship method, so the rule reaches rows only when the joins trim the ids..

## C4 (T1)

Deep review-rules pass (our review's checklist research/recheck/review-rules-checklist.md 6eee60018955), our review's ruling of 2026-12-02 through our review. R4: native fails NULL for the counts and the percentages or rates over groups with shipments when none qualify (D1 fulfillment_sla: int() at tests/test_outputs.py L444-446, L452-455, L1089-1091, float() at L473, L532-534, L542-544, not-null asserts L883-892; D3 fulfillment_summary: float() at L575-578; D2 carrier_performance: sla_compliance_rate not NULL at L898-903, budget_shipments int() at L962), and no text line said 0; for the 3 carriers without Budget shipments native requires budget_sla_rate NULL (L969-970). The warehouse tier rates (WH002, WH004 have 0 Budget shipments; gold and the port NULL; native accepts NULL or 0, L988-998; L296-302 silent): our review's reason, verbatim: "On the carrier side it states native's requirement. On the warehouse side it settles an open form with the convention the original text already sets for the same rates, and gold follows that convention in all three sections. That is not the consolidate case, where nothing in the original text supported the order." One sentence is appended after L397 (L399, after a blank line, so no cited line moves): 'Counts are 0, not NULL, when no shipment qualifies, and so is a percentage or rate whose group has shipments but none that qualify (for example early_pct, or sla_compliance_rate when no shipment meets the SLA); in carrier_performance and warehouse_performance, as in fulfillment_sla, a value tier's SLA rate is NULL if that tier has 0 shipments.' New negatives: empty-counts-null, carrier-tier-counts-null and carrier-tier-rate-zero (native and the port fail them), warehouse-tier-rate-zero (budget rate 0 with the diff then the premium rate; native accepts it, the port fails deliverables:warehouse_performance), and C1's month-as-date (fulfillment_month as a DATE; native and the port reject it). The port and the other cases are unchanged (cases-spec.json regenerated; their files are identical). No re-record now: our review re-assembles and re-pilots, the final re-check runs every case on the new pilot, and the record is written from that run. Backups in out/superseded-evidence/fulfillment-sla-r-1202/.

## C5 (V2)

next-v2 verifier port (our review verifier/PORTING.md be9ac327b083; DEB audit port (phase4-review-v1): expected rows from derive.py over the pinned start DB, with expected alternatives for the readings of q3 (b) and q4, and the scores, ranks, avg_shipment_value and the distribution string judged in verifier/checks.py; the port's own cases (tools/make_cases.py) plus the oracle). After the trusted rebuild of the agent's own models, the deliverables are compared by column name: int_shipment_times (24 columns) against the rows derived from the start DB by verifier/derive.py; fulfillment_sla (44 columns) against the rows derived from the start DB by verifier/derive.py; carrier_performance (31 columns) against any one of 2 row sets derived from the start DB by verifier/derive.py; warehouse_performance (33 columns) against any one of 4 row sets derived from the start DB by verifier/derive.py; fulfillment_summary (11 columns) against the rows derived from the start DB by verifier/derive.py. Native: tests/test_outputs.py checks properties of the four marts and the intermediate view only: that they exist with the declared columns, value ranges and internal consistency (class and breach counts summing to the shipments, composite and volume-weighted scores from the row's own columns, tier boundaries, consecutive ranks, percentages summing to 100, summary totals matching carrier_performance), the materializations, NOT NULL fields, unique keys and unchanged row counts after a second dbt run; no value is compared with values from the source data. Built with tools/port_verifier.py on next-v2-deb-base-8d2b889261b3 (x86_64 build) and our review's official assembled tree (index-env.json 58370ac7db67, env-e7b644aaf89afaec); the instruction promises no rerun, so the rebuild runs once (PORTING rule 6; searched for idempotent, incremental, rerun/re-run, run again, second run, run twice). Cases run with tools/run_cases.py at 1 CPU with --oracle, whose solve.sh is this set's solution/ (the assembled tree already carried it; evidence/verifier/solution-note.json). In 12 runs (cases-summary.json, cases-summary-g10.json, cases-summary-g11.json, cases-summary-g2.json, cases-summary-g3.json, cases-summary-g4.json, cases-summary-g5.json, cases-summary-g6.json, cases-summary-g7.json, cases-summary-g8.json, cases-summary-g9.json, cases-summary-x1.json), 89/89 as expected: decimal-types, oracle, avg-value-from-exact-total, round-half-even, carrier-scores-unrounded, shipped-month-basis, warehouse-scores-unrounded, warehouse-type-raw, profile-literal-path score 1; early-pct-as-fraction, major-includes-severe, standard-shipping-all, trend-mean-of-monthly-rates, unique-orders-off-by-one, all-early, attribution-none, budget-count-includes-standard, carrier-composite-weights, efficiency-factor-10, express-rate-over-all, max-days-shifted, population-std-dev, warehouse-consistency-factor-10, active-months-count-shipments, avg-value-unrounded, carrier-delay-inverted, compliance-ontime-only, days-late-over-all, profile-path-elsewhere, avg-value-per-month, carrier-delay-pct-over-late, intermediate-as-table, median-as-average, one-monthly-count-off, shipment-dates-from-order-dates, all-budget, average-from-60, both-delay-as-either, carrier-consistency-factor-5, day-metric-unrounded, global-share-over-carrier, profile-renamed, carrier-from-shipment, distribution-two-decimals, late-pct-omitted, month-basis-mixed, primary-share-of-all-shipments, trend-calendar-windows, warehouse-name-altered, duplicated-monthly-row, left-joins, months-descending, non-delivered-orders, peak-from-october, performance-rows-by-id, distribution-label-order, order-value-whole-units, profile-renamed-both, service-tier-inverted, summary-as-view, transit-from-order-date, warehouse-delay-inverted, delay-flag-boolean, median-discrete, peak-month-boolean, volume-weight-log10, warehouse-composite-weights, warehouse-type-mixed, carrier-share-over-all, method-name-null, rank-ascending, reliability-from-early-rate, severity-none, speed-from-transit-days, summary-model-deleted, tier-rate-over-all-shipments, distinct-methods-as-carriers, growth-across-methods, ontime-includes-early, primary-tie-reverse-alphabetical, summary-model-elsewhere, tier-diff-reversed, trend-labels-swapped, within-type-overall, carrier-tier-counts-null, carrier-tier-rate-zero, empty-counts-null, month-as-date, warehouse-tier-rate-zero score 0, and native alone accepts 42 of those (trend-mean-of-monthly-rates, unique-orders-off-by-one, attribution-none, efficiency-factor-10, max-days-shifted, population-std-dev, warehouse-consistency-factor-10, active-months-count-shipments, avg-value-unrounded, carrier-delay-inverted, days-late-over-all, avg-value-per-month, carrier-delay-pct-over-late, median-as-average, shipment-dates-from-order-dates, all-budget, carrier-consistency-factor-5, day-metric-unrounded, month-basis-mixed, primary-share-of-all-shipments, trend-calendar-windows, warehouse-name-altered, months-descending, non-delivered-orders, order-value-whole-units, profile-renamed-both, service-tier-inverted, transit-from-order-date, warehouse-delay-inverted, delay-flag-boolean, median-discrete, peak-month-boolean, reliability-from-early-rate, speed-from-transit-days, summary-model-deleted, distinct-methods-as-carriers, growth-across-methods, primary-tie-reverse-alphabetical, summary-model-elsewhere, tier-diff-reversed, trend-labels-swapped, warehouse-tier-rate-zero); every negative names the failure it expects (expect_failed in its case.json) and failed there, none timed out or ended as verifier_error, at normal load (highest 1-minute load 47.47, 47.47, 35.73, 45.31, 47.08, 47.33, 47.29, 47.29, 47.32, 55.56, 42.31, 35.76 on 64 cores). Budget: native 1200 s + added 900 s, within the task's verifier timeout of 3000 s (task.toml) less 10 s. The earlier record (C3) came from our review's own runs: its cases ran in 4 alphabetical groups of about 17 minutes each on run 3's build (_ports/run_groups.py; each group its own normal-load run_cases run, the oracle in group 1). Three full runs on the same tree before those each came out as expected (83/83 at 16:31Z before profile-renamed-both was added, then 84/84 at 17:49Z and 19:14Z), but none could be recorded: short load spikes from outside our review's containers pushed the 1-minute load to 66.9, 186.1 and 93.4 (out/verifier-validated, -r2 and -r3). Re-recorded on 2026-12-02 from the final re-check's lane runs, replacing C3: our review's plan 766b2ffb79f2, pilot pilot-2 (its port-record.json), groups g1 (with the oracle), g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, x1, run by our review's lanes at --cpus 1 --memory 4g --jobs 1; the nop group is left out (our review's rules of 12:12Z). The earlier record is in out/superseded-evidence/deb__dbt-fulfillment-sla-rerecord-1202/. The slowest case took 108 s in the verifier.

## C6 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'There is no network access.' The project uses no dbt packages, so it gets the variant LAYOUT 4.3 now names for that case; the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 34a1a978e895 to 34fa87a05a5e; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-c070e79e6b6b2b4c`; archive `deb__dbt-fulfillment-sla--next-v2-c070e79e6b6b2b4c.tar.gz` (sha256 1ddf23d07b25). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 495cdea1bfd4, verifier `next-v2-verifier-a32771c7829d`): 27 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 982de8ff2e25), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a843326582fbf3fd`; archive `deb__dbt-fulfillment-sla--next-v2-a843326582fbf3fd.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |
| v2.1-5 | T1 | `instruction.md` |
| v2.1-6 | V2 | `tests/next-v2/expected/int_shipment_times.jsonl` |
| v2.1-7 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L401: one sentence asks to leave the installed dbt packages in place, since the task's tests run dbt without installing them.

These tasks' own tests run dbt without installing packages, so an answer that removes the installed packages, for example with dbt clean, fails them. The instruction now says to leave the installed dbt packages in place.

### v2.1-4 (T1)

`instruction.md` L218 and L289: transit_time_std_dev and processing_time_std_dev are the sample standard deviation, as STDDEV computes it, as the reference and its expected rows already compute them; answers with the population deviation are still rejected, now on a stated rule.

L218 and L289 gain the text "(the sample standard deviation, as STDDEV computes it)": transit_time_std_dev and processing_time_std_dev were defined only as the "Standard deviation" of transit_days and processing_days, and the sample and population deviations differ at 2 places for all 7 carriers (4 to 28 shipments each) and all 5 warehouses. The reference and every expected file already hold the sample deviation of the shipments in int_shipment_times. Answers with the population deviation are still rejected, now on a stated rule; consistency_score keeps its stated rule (L248, L317). No expected file, check or tolerance changes.

### v2.1-5 (T1)

`instruction.md` L263 and L332: first_shipment_date and last_shipment_date are the dates of the earliest and latest shipped_at, as the reference and every expected file already take them; answers taking ordered_at dates are still rejected, now on a stated rule.

L263 and L332 gain one sentence: "first_shipment_date and last_shipment_date are the dates of the earliest and latest shipped_at." The lines said only "Date of first (last) shipment", while the task dates its months by ordered_at. The reference and every expected file of carrier_performance (2) and warehouse_performance (4) take the dates of the earliest and latest shipped_at; the ordered_at dates differ for all 7 carriers and all 5 warehouses. Stating the reference's dates replaces alternative files that would double both tables' files. Answers taking the ordered_at dates are still rejected, now on a stated rule. No expected file, check or tolerance changes.

### v2.1-6 (V2)

`tests/next-v2/expected/int_shipment_times.jsonl`: carrier_id removed from the reference rows; every other cell unchanged.

carrier_id is no longer required in int_shipment_times (see the task.json entry). The reference keeps its other 23 columns, carrier_name included, as before.

### v2.1-7 (V2)

`tests/next-v2/task.json`: int_shipment_times no longer requires a carrier_id column (no line lists its columns, and line 77 tells the shipment's carrier id from the shipping method's); the carrier is still judged by carrier_name and by the marts.

No line lists int_shipment_times' columns (line 87: each delivered shipment's time intervals with all relevant details), and line 77 contrasts two carrier ids, the shipment's own and the shipping method's, which differ for 87 of the 96 shipments. An answer that kept both under names of its own, and took the carrier from the shipping method as line 77 asks, failed int_shipment_times only because no column was named carrier_id. carrier_id is no longer required there; an answer may still have it, as an extra column. The carrier is still judged by carrier_name in int_shipment_times and by the marts that report carriers (carrier_performance, one row per carrier_id, fulfillment_sla and fulfillment_summary): an answer that joins the carriers by the shipment's own carrier_id still fails int_shipment_times, on carrier_name.

## v2.2

Task version `next-v2-a3509fe5bc4c72c3`; archive `deb__dbt-fulfillment-sla--next-v2-a3509fe5bc4c72c3.tar.gz`. This tree is v2.1's with the changes below: `task.toml`, `environment/` and every path they do not name are v2.1's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.2-1 | T1 | `instruction.md` |

### v2.2-1 (T1)

instruction.md L87: `grand_total` keeps the source value, not rounded.

The instruction says at shipped L357, under `### Rounding Rules`, that monetary values are rounded to 2 decimal places, and `int_shipment_times.grand_total` is compared exactly against expected rows that carry four decimal places, so an answer that applies the stated rule to that column fails that deliverable and, the verifier being conjunctive, the whole task. The sentence is added where the column is defined. It changes no expected value: every file under tests/next-v2/expected/ is byte-identical to v2.1's. This is the fix queued in docs/EXPECTED-ANSWERS.md section 7.2.
