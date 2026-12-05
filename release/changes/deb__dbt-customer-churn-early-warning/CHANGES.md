# Changes in next-v2: deb__dbt-customer-churn-early-warning

Base: next-v1-archive next-v1-92ef774c2dfe9b01 (tree 219dbf946252). change.json sha256 2e8610595ee7. v2.1: task version `next-v2-f9ce6e338db9d6c2`, archive `deb__dbt-customer-churn-early-warning--next-v2-f9ce6e338db9d6c2.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/null-customer-kept |

## C1 (V2)

Port of the validated audit phase4-customer4-fixed-input-v2, sealed-v1 (the phase-4 review record; code scripts/phase4_deb_recompute_v2.py 507b99693675... warning() and compare_outputs(), scripts/phase4_customer4_review_v3.py f27568b4f922... policy(), review_support_v3.py 3c3f6635e71d... workflow()) to the next-v2 added layer, so the reward is native AND audit. Expected rows (157 customers) come from the audited warning(), the module copied unchanged, over its raw input main.int_sales__orders_enriched, a start relation; the projection equals the audited capture byte for byte (b9903c7e9c97...). The port compares analytics.rpt_customer_churn_early_warning_fixed by customer_id with the declared types by family and scale, not width (our review's type rule, 2026-11-25; lines 55-63: any string type, DATE dates, any integer type for the three INTEGER counts, and a DECIMAL of scale 2 at any precision for the NUMERIC(18,2) lifetime_revenue, where the audit allowed any numeric type), extra columns allowed, TABLE or VIEW, and checks.py requires the model at models/marts/customer/rpt_customer_churn_early_warning_fixed.sql, built successfully. Native accepts days_since_last_order measured to week_start instead of the as-of date (all 157 rows off by one day); that now scores 0. The rebuild runs twice (PORTING rule 6: the instruction asks for idempotent execution). db_type_first and the upstream-build order are dropped: DB_TYPE is pinned to duckdb, and int_sales__orders_enriched is a start relation whose fingerprint the inputs component checks. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named retail_dw_master and its duckdb target's schema is analytics (lines 91, 92); the deliverable's lineage reads main.int_sales__orders_enriched (line 48). Not enforced: line 73 (DATEDIFF in the definition of days_since_last_order), which the values decide, and line 94 (explicit casts where needed), a style hint. No wall-clock columns. Cases: 15/15 as expected at --cpus 1 and normal load (highest 1-minute load 27.34 on 64 cores), Harbor's oracle included; each of the 9 negatives failed where its expect_failed names. Native alone scored 1 on 7 of them (days-since-from-week-start, int_sales__orders_enriched-inlined-not-read, lifetime-orders-double, lifetime-revenue-double, lifetime-revenue-scale-4, profile-name-wrong, profile-schema-main-models-configured); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. New since the first record: profile-name-wrong and profile-schema-main-models-configured (0, profile rule), profile-target-from-env-var (the documented env_var form; 1), int_sales__orders_enriched-inlined-not-read (the same values from the view's two staging relations; 0, reads rule), orders-relation-hard-coded (the relation named directly instead of through source(); 1, since the instruction asks for the relation, not for source()), and, with the type rule, widths-differ (a NUMERIC(38,2) revenue and a BIGINT count; 1), lifetime-revenue-double, lifetime-revenue-scale-4 (a NUMERIC(18,4) holding the same cents) and lifetime-orders-double (each 0). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 35 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-customer-churn-early-warning.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: null-customer-kept (the customer_id filter dropped from source_orders, the ordered_at filter kept; expect_failed native, deliverables:rpt_customer_churn_early_warning_fixed: self-test reward 0, native 0.0). The C1 form exists in this data, so the flag's condition holds: 40 dated rows with a NULL customer_id in main.int_sales__orders_enriched (a read-only probe of the image's database, research/review-rules-deep/probe/c_probe.py). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-schema-case-1a9dae9cbfb3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-59e3618fb4f8463c`; archive `deb__dbt-customer-churn-early-warning--next-v2-59e3618fb4f8463c.tar.gz` (sha256 d1cd8c43589f). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-schema-case-1a9dae9cbfb3"`, the environment's id (was `next-v1-deb-schema-case-2f71523cecf2.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-schema-case-1a9dae9cbfb3` (family `deb-schema-case`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 fdc092143d7c, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 a5e92cee018b), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-f9ce6e338db9d6c2`; archive `deb__dbt-customer-churn-early-warning--next-v2-f9ce6e338db9d6c2.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/rpt_customer_churn_early_warning_fixed__empty_counts_null.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/task.json` |
| v2.1-6 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: two line citations now point at the lines they quote (profile L91-92, reads L48); no verdict changes.

Two instruction-line citations pointed one line above the lines they quote, because the instruction gained a line above them (line 36, the sentence that the dbt packages are installed and there is no network access): the profile rule now cites lines 91-92 and the reads rule line 48. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-4 (V2)

`tests/next-v2/expected/rpt_customer_churn_early_warning_fixed__empty_counts_null.jsonl` (new): the reference rows with order_count_90d NULL for the 131 customers without an order in the 90-day window and lifetime_orders NULL for the 4 customers whose rows carry no order_id.

order_count_90d (lines 60 and 74) counts distinct order_id in the 90 days before as_of_date, and lifetime_orders (line 75) counts distinct order_id over the customer's in-scope rows. The 131 customers without an order in the window have nothing to count in the first, and the 4 whose in-scope rows all lack an order_id have nothing to count in either. No line states whether such a count is 0, as in the reference, or NULL; line 95 only asks to handle NULL values appropriately, and the original tests accept either (a NULL lifetime_orders is not negative and leaves the reconciliation total of line 87 unchanged). This file is the NULL form of both counts; days_since_last_order, lifetime_revenue and churn_risk_tier do not change.

### v2.1-5 (V2)

`tests/next-v2/task.json`: rpt_customer_churn_early_warning_fixed also accepts order_count_90d and lifetime_orders NULL, instead of 0, where they count nothing (one form for both); the reference passes as before.

rpt_customer_churn_early_warning_fixed now also accepts its two order counts NULL, instead of 0, where they count nothing: order_count_90d for customers without an order in the 90-day window and lifetime_orders for customers whose rows carry no order_id. One form for both counts; a mix of NULL and 0, or a NULL on a customer that has an order to count, is still rejected, and the reference passes as before. Neither count is in the table's not-NULL list.

### v2.1-6 (record)

CHANGES.md line 13 (the text of C1) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from ff4547ab523b to 2e8610595ee7.

Entry C1's text cited instruction lines by the numbers they had before line 36 (the sentence that the dbt packages are installed and there is no network access) was added, so all five of its citations pointed one line above the lines they describe, for example line 47 for the source relation main.int_sales__orders_enriched, now line 48. They now name the shipped instruction's lines. Only these line numbers change in the text, and nothing else in the change record changes.
