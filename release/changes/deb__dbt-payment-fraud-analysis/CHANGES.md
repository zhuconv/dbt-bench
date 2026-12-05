# Changes in next-v2: deb__dbt-payment-fraud-analysis

Base: variant phase4-instruction-d72295b539bf664b (tree cd6250798542). change.json sha256 1f6f6bc0aae1. v2.1: task version `next-v2-a022bea5d32c03ab`, archive `deb__dbt-payment-fraud-analysis--next-v2-a022bea5d32c03ab.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T2 | solution/ |
| C4 | T2 | solution/ |
| C6 | E1 | instruction.md |
| C8 | T1 | instruction.md |
| C9 | T1 | instruction.md |
| C10 | T1 | instruction.md |
| C7 | V2 | verifier |

## C1 (T1)

pending_count PENDING-only vs PENDING+AUTHORIZED differ for all 8 methods; reference reading (AUTHORIZED counts as pending) written; failed_count = FAILED stated.

## C2 (T1)

Fraction precision unstated (up to 184 cells with >4 dp): 4 dp written (reference precision). Ties by our review's rule (our decision log, 2026-11-25, "Rounding ties, all DEB tasks"; the L60 list): "when the exact value is exactly halfway, either neighbour is accepted", replacing the earlier half away from zero and its DuckDB cast hint. No value changes (T1 default): the reference's DOUBLE rounding passes at the amount_per_day ties as either neighbour: 9 cells are exactly halfway (5 of them where half-up and half-even differ; the verifier port's derive.py evidence, exact fractions over the audited inputs). Superseded reading: Fraction precision unstated (up to 184 cells with >4 dp, 5 half-cent-style ties); 4 dp half away from zero written (reference precision).

## C3 (T2)

Reference did not run echo $DB_TYPE before writing code; now its first command.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/solve.sh` (e28f14e35f5d); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-payment-fraud-analysis/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:customer_payment_velocity, deliverables:fraud_risk_summary, deliverables:payment_anomalies, deliverables:payment_method_summary, rebuild, workflow:customer_payment_velocity, workflow:fraud_risk_summary, workflow:payment_anomalies, workflow:payment_method_summary).
  - `fraud_analytics.payment_method_summary`: 8 of 8 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "8 rows" in gold.
  - `fraud_analytics.customer_payment_velocity`: 408 of 408 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "408 rows" in gold.
  - `fraud_analytics.fraud_risk_summary`: 4 of 4 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "4 rows" in gold.
  - `fraud_analytics.payment_anomalies`: 1673 of 1673 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "1673 rows" in gold.
- **Problem:** `original/solution/solve.sh` L98-99: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake setup blocks (L4-93); the instruction asks for `echo $DB_TYPE` before any code is written
- **Why not used:** contradicts instruction.md L14: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Reference dbt projects exist at `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` for inspection only. Write your dbt project at `/app/dbt_project` — outputs in the reference directories are not graded.".

## C4 (T2)

Reference wrote ~/.dbt/profiles.yml with a fixed path; instruction requires project-local profiles.yml, DBT_PROFILES_DIR and the $DUCKDB_PATH path.

### Replaced reference (C4, T2): the original solution

- **What:** `solution/solve.sh` (e28f14e35f5d); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-payment-fraud-analysis/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:customer_payment_velocity, deliverables:fraud_risk_summary, deliverables:payment_anomalies, deliverables:payment_method_summary, rebuild, workflow:customer_payment_velocity, workflow:fraud_risk_summary, workflow:payment_anomalies, workflow:payment_method_summary).
  - `fraud_analytics.payment_method_summary`: 8 of 8 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "8 rows" in gold.
  - `fraud_analytics.customer_payment_velocity`: 408 of 408 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "408 rows" in gold.
  - `fraud_analytics.fraud_risk_summary`: 4 of 4 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "4 rows" in gold.
  - `fraud_analytics.payment_anomalies`: 1673 of 1673 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "1673 rows" in gold.
- **Problem:** `original/solution/solve.sh` L106-143: writes the profile to ~/.dbt/profiles.yml (mkdir -p ~/.dbt, L107), not to the project directory, with the DuckDB path fixed as /app/database/retail.duckdb (L139) instead of $DUCKDB_PATH, and sets no DBT_PROFILES_DIR. So the port's rebuild, with the project's own profile (L36-41), finds no profile and builds nothing. Built with its own ~/.dbt profile instead (its run _runs/pfa-orig-oracle-1, on our review-base:1.0.0-amd64 with the network on), its rows equal gold in all four deliverables (evidence)
- **Why not used:** contradicts instruction.md L36: "- Create a `profiles.yml` in the dbt project directory with profile name `dbt_project`"; contradicts instruction.md L37: "- Set `DBT_PROFILES_DIR` environment variable to the directory containing `profiles.yml`"; contradicts instruction.md L41: "Configure with `type: duckdb` and the database path from `$DUCKDB_PATH`.".

## C6 (E1)

LAYOUT v1.1 3.2 step 4 / 4.3 generic change: every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). This instruction never mentioned dbt deps, so the sentence is added after the profile setup lines. Instruction-only; the oracle is unaffected.

## C8 (T1)

is_high_velocity's type (2026-12-02; the deep review-rules pass; our review's ruling on DATE and BOOLEAN gold columns whose doc names no type (decisions.md 2026-12-02, third batch (3) and fourth batch)): L51 now ends "; `is_high_velocity` is a BOOLEAN." The text named no type (L51, L58). Gold's type is BOOLEAN (solve.sh: CASE ... THEN true ELSE false; the expected rows hold 408 booleans), which the port requires; native casts the flag to INTEGER (test_outputs.py L536, L550, L559; its own SQL builds 1/0, L245), so a 1/0 flag passed native and failed the port while the text allowed it. The sentence states gold's type; no package change. Appended to L51, so no line number moves. Negatives velocity-flag-integer (native 1, port 0: the text now excludes it) and velocity-flag-text (both fail).

## C9 (T1)

The payment dates' type (2026-12-02; our review's ruling on DATE and BOOLEAN gold columns whose doc names no type (decisions.md 2026-12-02, third batch (3) and fourth batch)): L61 now ends "`first_payment_date` and `last_payment_date` are DATEs: the date of `processed_at`." The text named no type, and L61 makes the TIMESTAMP processed_at the payment date. Gold's type is DATE (solve.sh: min/max(cast(processed_at as date)); 408 DATE values), which the port requires; native does not check these columns. Accepting a TIMESTAMP with a time would need a package change (our review). Appended to L61. Negative payment-dates-timestamp (native 1, port 0).

## C10 (T1)

Empty counts (2026-12-02; the deep review-rules pass, flag D1; our review's R4 sentence, decisions.md 2026-12-02 fifth batch): L68 now ends "`failed_count` and `failed_payment_count` are 0, not NULL, when there are none." Native compares both for equality with its expected values, which are 0 there (test_outputs.py L447, L495), so NULL fails native; gold has failed_count 0 for 4 of 8 methods and failed_payment_count 0 for 1 of 4 risk levels. Gold's reading (T1 default); no gold value changes. Appended to L68: the column lines L56 and L64 must name only the suite's columns (_tools/pfa_port_json.py). Negatives failed-count-null and failed-payment-count-null.

## C7 (V2)

Verifier port (PORTING.md) from the phase-2 audit: the payment-stockout-v1 suite (validation/phase2-review-v1/deb_commerce/payment-stockout-v1), run for this task by validation/deb/dbt-payment-fraud-analysis/audit_phase2_v1 (audit.py, check.py), each file's sha256 checked against contract.yaml code_refs. Expected rows: derive.py runs the audit's own derivation and checks that it reproduces the audit's recorded run from the start database (verifier/audited.json). Deliverables: the four relations in fraud_analytics with the audit's keys and columns, extra columns allowed; every cell compared, the counts and amounts exactly. No column types are declared (L56-66), so values only, the counts integral in any numeric type (the type ruling). Of the audit's open readings the port keeps the ones the instruction states: pending_count counts AUTHORIZED as pending (C1, L56), and pct_of_total_orders is over the scored orders (L68). The fractions (L70) use the tie rule (round_places 4; 9 amount_per_day cells are exactly halfway, and is_high_velocity is the same from every lawful rounding, so no ties). anomaly_flags (L66) is checked in checks.py: each payment's flags, in any order, each once, spaces around the commas allowed. checks.py also holds the profile name (package rule) and path (profile_path) and reads_inputs (L49). Dropped: echo $DB_TYPE first (DB_TYPE is pinned), DBT_PROFILES_DIR in the agent's shell, unknown outcomes. 70 cases plus the oracle, all as expected: the witness, 12 equivalents and 57 negatives, 43 of them from the audit's 44 rule proofs (late-echo is not ported); every negative names its expected failure (case.json expect_failed). The recorded run was at normal load (run_cases.py rules; max 1-minute load 49.9 on 64 cores).
2026-12-02 (the deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7; our review's rulings in decisions.md 2026-12-02, third to fifth batches; evidence/review-2026-12-02.json): no rule changes. The instruction now states is_high_velocity's type (C8), the payment dates' type (C9) and the empty counts (C10). New negatives: velocity-flag-text, velocity-flag-integer, payment-dates-timestamp, failed-count-null, failed-payment-count-null, failure-rate-2-places (flag C1), and own-schema-test-fails, named native. That last one is the looseness our review kept (option (a), third batch (1)): native runs dbt build and requires exit 0 (test_outputs.py L307-310), while the port's rebuild runs deps and run, so a submission whose own schema test fails scores 0 only through native. This port's record is the re-check's new pilot and run; the pilot and summary above are its 2026-12-01 record, before these changes. Check run, not a record: out/review-fixes/deb__dbt-payment-fraud-analysis/run-1. Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-payment-fraud-analysis/pilot-2 (port-record.json 0435e0998561), and the cases summaries are the summary.json of the groups g1, g2, g3, from the lanes that ran them (the oracle in g1; the shared nop group left out): 78 cases, every one as expected at normal load (highest 1-minute load 59.87 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-payment-fraud-analysis/build-2 and out/verifier-pilot/deb__dbt-payment-fraud-analysis/cases-1/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-ae1117a012253283`; archive `deb__dbt-payment-fraud-analysis--next-v2-ae1117a012253283.tar.gz` (sha256 23854de4ce02). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 0435e0998561, verifier `next-v2-verifier-a32771c7829d`): 21 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 99b957449354), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a022bea5d32c03ab`; archive `deb__dbt-payment-fraud-analysis--next-v2-a022bea5d32c03ab.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
