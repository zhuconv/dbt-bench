# Changes in next-v2: deb__dbt-retail-task-10-trust-risk

Base: variant phase3-instruction-5dfb8f31addb301f (tree 958e5aa18dc9). change.json sha256 ba4e1dc198c6. v2.1: task version `next-v2-6ca956d59e3d1448`, archive `deb__dbt-retail-task-10-trust-risk--next-v2-6ca956d59e3d1448.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | E1 | instruction.md |
| C3 | T2 | solution/ |
| C4 | T2 | solution/ |
| C5 | T2 | solution/ |
| C6 | T2, E1 | solution/ |
| C7 | T1 | instruction.md |
| C8 | T2 | solution/ |
| C10 | T1 | instruction.md |
| C9 | V2 | verifier |

## C1 (T1)

date_trunc sentence (DATE in DuckDB) vs type table (timestamp); gold reading TIMESTAMP written with the cast.

## C2 (E1)

Canonical deps sentence (LAYOUT 3.2/4.3).

## C3 (T2)

review_month cast to TIMESTAMP in select and group by; check_v4 rpt 0.0 -> 1.0.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/solve.sh` (f3e9aa8d42ba); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-10-trust-risk/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_review_moderation_kpis).
  - `main.rpt_review_moderation_kpis`: 331 of 331 gold rows differ (5958 cells; the original has 331 rows); SQL types the port rejects: `review_month` DATE (the port allows @timestamp).
    - avg_moderation_latency_hours = -2593.5, avg_rating_delta = 1.345, avg_time_to_review_days = NULL, avg_trust_score = 65.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 2, review_month = "2022-03-01", review_source = "WEB", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 10063.0, avg_rating_delta = 2.48, avg_time_to_review_days = NULL, avg_trust_score = 60.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 1, review_month = "2020-12-01", review_source = "EMAIL", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 6436.0, avg_rating_delta = 1.7933333333333332, avg_time_to_review_days = NULL, avg_trust_score = 92.5, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 3, rejection_reason = "NONE", review_count = 6, review_month = "2021-08-01", review_source = "MOBILE", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "LOW", verified_purchase_share = 100.0, verified_review_count = 6: `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L717: review_month = date_trunc('month', review_date), which is a DATE in DuckDB (review_date is a DATE); it is not cast to TIMESTAMP. rpt_review_moderation_kpis has no key, so in result all 331 of its rows differ: review_month is the only difference. Read as that day's midnight TIMESTAMP, the original's 331 rows equal gold (evidence)
- **Why not used:** contradicts instruction.md L352: "| review_month | timestamp |".

## C4 (T2)

unverified_purchase_flag CASE now ends in else false as the instruction requires (phase-3 handoff); values unchanged.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/solve.sh` (f3e9aa8d42ba); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-10-trust-risk/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_review_moderation_kpis).
  - `main.rpt_review_moderation_kpis`: 331 of 331 gold rows differ (5958 cells; the original has 331 rows); SQL types the port rejects: `review_month` DATE (the port allows @timestamp).
    - avg_moderation_latency_hours = -2593.5, avg_rating_delta = 1.345, avg_time_to_review_days = NULL, avg_trust_score = 65.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 2, review_month = "2022-03-01", review_source = "WEB", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 10063.0, avg_rating_delta = 2.48, avg_time_to_review_days = NULL, avg_trust_score = 60.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 1, review_month = "2020-12-01", review_source = "EMAIL", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 6436.0, avg_rating_delta = 1.7933333333333332, avg_time_to_review_days = NULL, avg_trust_score = 92.5, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 3, rejection_reason = "NONE", review_count = 6, review_month = "2021-08-01", review_source = "MOBILE", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "LOW", verified_purchase_share = 100.0, verified_review_count = 6: `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L594-601: unverified_purchase_flag: case when is_verified_purchase = true then false else true: the CASE ends in else true, not the else false every flag must end in (the values agree, as NULL is not true)
- **Why not used:** contradicts instruction.md L155: "Create boolean flags (all flags must be explicit `true/false` with `CASE` and an `else false` to avoid NULLs from three-valued logic):"; contradicts instruction.md L160: "- `unverified_purchase_flag`: true when is_verified_purchase is not true; otherwise false.".

## C5 (T2)

echo $DB_TYPE is the first command.

### Replaced reference (C5, T2): the original solution

- **What:** `solution/solve.sh` (f3e9aa8d42ba); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-10-trust-risk/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_review_moderation_kpis).
  - `main.rpt_review_moderation_kpis`: 331 of 331 gold rows differ (5958 cells; the original has 331 rows); SQL types the port rejects: `review_month` DATE (the port allows @timestamp).
    - avg_moderation_latency_hours = -2593.5, avg_rating_delta = 1.345, avg_time_to_review_days = NULL, avg_trust_score = 65.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 2, review_month = "2022-03-01", review_source = "WEB", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 10063.0, avg_rating_delta = 2.48, avg_time_to_review_days = NULL, avg_trust_score = 60.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 1, review_month = "2020-12-01", review_source = "EMAIL", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 6436.0, avg_rating_delta = 1.7933333333333332, avg_time_to_review_days = NULL, avg_trust_score = 92.5, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 3, rejection_reason = "NONE", review_count = 6, review_month = "2021-08-01", review_source = "MOBILE", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "LOW", verified_purchase_share = 100.0, verified_review_count = 6: `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L11-12: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake environment block (L4-8); the instruction asks for `echo $DB_TYPE` before any code is written
- **Why not used:** contradicts instruction.md L21: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`.".

## C6 (T2, E1)

No dbt deps in the reference: offline dbt deps on a hub entry empties the preinstalled dbt_packages on the image this port was first run on (our review-base:1.0.0-amd64, _runs/trust-orig-oracle-1/meta.json). next-v2's images name the local dbt_utils 1.3.3, where the original's dbt deps installs it offline (orig-1, 2026-12-01), so there this entry changes no output.

### Replaced reference (C6, T2, E1): the original solution

- **What:** `solution/solve.sh` (f3e9aa8d42ba); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-10-trust-risk/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_review_moderation_kpis).
  - `main.rpt_review_moderation_kpis`: 331 of 331 gold rows differ (5958 cells; the original has 331 rows); SQL types the port rejects: `review_month` DATE (the port allows @timestamp).
    - avg_moderation_latency_hours = -2593.5, avg_rating_delta = 1.345, avg_time_to_review_days = NULL, avg_trust_score = 65.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 2, review_month = "2022-03-01", review_source = "WEB", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 10063.0, avg_rating_delta = 2.48, avg_time_to_review_days = NULL, avg_trust_score = 60.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 1, review_month = "2020-12-01", review_source = "EMAIL", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 6436.0, avg_rating_delta = 1.7933333333333332, avg_time_to_review_days = NULL, avg_trust_score = 92.5, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 3, rejection_reason = "NONE", review_count = 6, review_month = "2021-08-01", review_source = "MOBILE", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "LOW", verified_purchase_share = 100.0, verified_review_count = 6: `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L798: runs `dbt deps` although the packages are preinstalled and there is no network. On the image this entry was made on (our review-base:1.0.0-amd64, whose project packages.yml had a hub entry) an offline `dbt deps` emptied the preinstalled dbt_packages; on next-v2's image the packages.yml names the local dbt_utils 1.3.3, and the call installs it offline (the original's run in result; evidence), so it changes nothing there
- **Why not used:** evidence beyond the text: The original runs `dbt deps` (solve.sh L798) although the task ships its packages installed with no network access; the original instruction says nothing about packages. What decides it is its rows: all 331 gold rows differ (5958 cells) and `review_month` is DATE where the port requires a timestamp..

## C7 (T1)

Tie rule (our review's answer (g), 2026-11-25): verified_purchase_share is rounded to 2 places by the prescribed round(100.0 * verified_review_count / nullif(count(*), 0), 2), and the verifier accepts either neighbour at an exact halfway value (port.json round_places 2). One sentence added under the formula: "This rounds to 2 decimal places; when the exact value is exactly halfway, either neighbour is accepted." No gold value changes.

## C8 (T2)

The ported audit checks reviews_cte_mapping and fraud_aliases failed the shipped oracle. The instruction states both: L94 says the Reviews CTE aliases status to review_status, and L121-125 say the fraud CTE maps risk_level to fraud_risk_level and provider to fraud_provider. The reference renamed them only in the final select, so the oracle was wrong, not the audit (our review's oracle rule, 2026-11-25). The two CTEs now alias as stated, and the final select takes the aliased names. The three views are equal row for row and in column names and types before and after (987/987/331 rows). All workflow checks pass after the fix.

### Replaced reference (C8, T2): the original solution

- **What:** `solution/solve.sh` (f3e9aa8d42ba); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-10-trust-risk/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:rpt_review_moderation_kpis).
  - `main.rpt_review_moderation_kpis`: 331 of 331 gold rows differ (5958 cells; the original has 331 rows); SQL types the port rejects: `review_month` DATE (the port allows @timestamp).
    - avg_moderation_latency_hours = -2593.5, avg_rating_delta = 1.345, avg_time_to_review_days = NULL, avg_trust_score = 65.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 2, review_month = "2022-03-01", review_source = "WEB", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 10063.0, avg_rating_delta = 2.48, avg_time_to_review_days = NULL, avg_trust_score = 60.0, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 1, rejection_reason = "NONE", review_count = 1, review_month = "2020-12-01", review_source = "EMAIL", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "MEDIUM", verified_purchase_share = 0.0, verified_review_count = 0: `(row)` is "present" in the original, "absent" in gold.
    - avg_moderation_latency_hours = 6436.0, avg_rating_delta = 1.7933333333333332, avg_time_to_review_days = NULL, avg_trust_score = 92.5, channel_id = NULL, customer_velocity_flag_count = 0, fraud_risk_level = NULL, product_velocity_flag_count = 0, rating_outlier_count = 3, rejection_reason = "NONE", review_count = 6, review_month = "2021-08-01", review_source = "MOBILE", reviews_with_coupons = 0, reviews_with_returns = 0, risk_bucket = "LOW", verified_purchase_share = 100.0, verified_review_count = 6: `(row)` is "present" in the original, "absent" in gold.
- **Problem:** `original/solution/solve.sh` L76-105: the Reviews CTE selects status without aliasing it; the final select aliases it to review_status (L448)
- **Problem:** `original/solution/solve.sh` L259-268: the fraud_scores CTE keeps risk_level and provider; the final select maps them to fraud_risk_level and fraud_provider (L479-480)
- **Why not used:** contradicts instruction.md L94: "- **Reviews CTE**: select only the needed fields from `stg_product__product_reviews` and alias `status` to `review_status`. Also compute `review_ts` and `review_date` inside this CTE."; contradicts instruction.md L120: "- **Fraud scores**: from `stg_orders__order_fraud_scores`, map:"; contradicts instruction.md L122: "  - `risk_level` -> `fraud_risk_level`"; contradicts instruction.md L123: "  - `provider` -> `fraud_provider`".

## C10 (T1)

L193's "(use 'NONE' when null)" follows rejection_reason, and a reader can apply it to every nullable group key. Native (test_outputs.py L614-633, all 331 rpt rows as a multiset; expected tests/expected/rpt_review_moderation_kpis.json) and gold (derive.py) keep channel_id and fraud_risk_level NULL in 329 of 331 rows, with 'NONE' only for rejection_reason (331 of 331), so 'NONE' there fails both. L193 now says so in the same line, before "Produce:": "Only rejection_reason uses 'NONE': channel_id and fraud_risk_level stay NULL when null." review_source and risk_bucket are never NULL. Deep review D-1 (reports/2026-12-02-review-rules-deep.md); approved by our review with the other R4 sentences (decisions.md, 2026-12-02 fifth batch). Negative group-keys-none. No gold value changes.

## C9 (V2)

Verifier port (PORTING.md, template pendo001) from the phase-2 audit check_v4.py and phase 3's project_workflow_v2.py. Expected rows come from the audit's own derivation over the start database; its ten input relations equal the audited capture row for row (audited_raw.json digests). The deliverables cover the three views' interface and values, with policy_v2.json's tolerances and the tie rule on verified_purchase_share. checks.py adds the physical column order and the project and SQL-form rules the instruction states, each citing its line, plus the verifier package's profile rule (L43) and profile_path (L48). Changed from the audit: canonical_empty_groups is not applied, because L382 states NULL. datediff_spelling (L378, portability guideline) and schema.yml version: 2 (unstated) are dropped. int's refs are a subset of the ten staging models (L68 "only"). The oracle fix is C8. 27 cases plus the oracle, all as expected. Every negative names its expected failure (case.json expect_failed). The recorded run was at normal load (run_cases.py rules).
2026-12-02 (deep review-rules pass, reports/2026-12-02-review-rules-deep.md; decisions.md third and fifth batches; our review): (1) the 37 numeric columns with policy_v2.json's abs 1e-8 (16 in int, 17 in fct, the 4 rpt averages) take native's floor, abs 1e-6 (native compares round(float(x), 6), test_outputs.py L380-381); R1's exception checked on gold (evidence/r1-exception-check.json): no derived cell moves, so none keeps 1e-8; equivalent kpi-averages-6-places. (2) Looseness, kept (our review, option (a)): native's dbt test gate (L217-224) is not ported; negative own-test-fails (expect_failed native). (3) New negatives: latency-elapsed-hours, event-7d-count-zero, kpi-averages-rounded, flag-no-else and rejection-reason-null (review C-1 to C-5), group-keys-none (D-1, T1 C10). 35 cases plus the oracle. The evidence above (port-record and cases-summary) is the 2026-11-25 record of the port before these changes; the record of the changed port is the re-check's new pilot and its run (decisions.md, 2026-12-02 process). A our review check pilot and check runs are in out/review-fixes/deb__dbt-retail-task-10-trust-risk/. Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-retail-task-10-trust-risk/pilot-2 (port-record.json 871909826c9e), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, x1, from the lanes that ran them (the oracle in g1; the shared nop group left out): 36 cases, every one as expected at normal load (highest 1-minute load 56.13 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-retail-task-10-trust-risk/build-2 and out/verifier-pilot/deb__dbt-retail-task-10-trust-risk/cases-3/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-15871278190ada56`; archive `deb__dbt-retail-task-10-trust-risk--next-v2-15871278190ada56.tar.gz` (sha256 7ae203599b80). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 d1bbec8b9c36). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 871909826c9e, verifier `next-v2-verifier-a32771c7829d`): 19 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 9563741e6e33), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-6ca956d59e3d1448`; archive `deb__dbt-retail-task-10-trust-risk--next-v2-6ca956d59e3d1448.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 2 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/fct_review_moderation_risk__review_order_id.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/expected/int_reviews__enriched__review_order_id.jsonl` |
| v2.1-6 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: the fraud aliases may be made in any select of int_reviews__enriched, and the ranking's first term may be any expression of order_id.

Line 120 names the model the fraud fields map from, not a CTE, so renaming them in the final select is another reading of it; the five columns' values stay compared. Line 108 puts the exact order_id match (order_id present and equal) first in the ranking but names no form for it, so any expression of order_id is accepted as the first term, not only a CASE; the compared values still catch a wrong ranking. A fraud column left unrenamed and a ranking with only two terms still fail.

### v2.1-4 (V2)

`tests/next-v2/expected/fct_review_moderation_risk__review_order_id.jsonl` (new): fct_review_moderation_risk's reference rows with order_id as the review's own order_id.

L117 builds matched_order_id from the line match and the review's order_id, and the reference outputs it as order_id. But the output table (L250) has no matched_order_id column and lists order_id among the review's own columns, beside customer_id, which stays the review's own; L116 also speaks of the review's order_id. Reading order_id as the review's own column is reasonable, and the original tests cannot tell the two apart. No review in the start data carries an order_id, so that reading is NULL where the reference has the matched order: in the two reviews matched through an order line. fct_review_moderation_risk carries int_reviews__enriched's columns unchanged (L328), so this file is the same reading of its order_id.

### v2.1-5 (V2)

`tests/next-v2/expected/int_reviews__enriched__review_order_id.jsonl` (new): int_reviews__enriched's reference rows with order_id as the review's own order_id (NULL in the two line-matched reviews).

L117 builds matched_order_id from the line match and the review's order_id, and the reference outputs it as order_id. But the output table (L250) has no matched_order_id column and lists order_id among the review's own columns, beside customer_id, which stays the review's own; L116 also speaks of the review's order_id. Reading order_id as the review's own column is reasonable, and the original tests cannot tell the two apart. No review in the start data carries an order_id, so that reading is NULL where the reference has the matched order: in the two reviews matched through an order line. This file is that reading.

### v2.1-6 (V2)

`tests/next-v2/task.json`: int_reviews__enriched and fct_review_moderation_risk also accept order_id as the review's own order_id; the matched order passes as before.

int_reviews__enriched and fct_review_moderation_risk now each accept order_id as the matched order (the reference, tried first, passes as before) or as the review's own order_id. An answer that uses the review's own order_id for one of the two reviews and the matched order for the other, or puts the order line id there, is still rejected.
