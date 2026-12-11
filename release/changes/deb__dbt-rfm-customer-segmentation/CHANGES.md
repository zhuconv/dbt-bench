# Changes in next-v2: deb__dbt-rfm-customer-segmentation

Base: original original-f7d8749e88132e2f (tree f7d8749e8813). change.json sha256 ea4aa2c7e929. v2.1: task version `next-v2-c3c5a8f9e2eba9e7`, archive `deb__dbt-rfm-customer-segmentation--next-v2-c3c5a8f9e2eba9e7.tar.gz`; the last section, v2.1, lists what changed since v2. v2.2: task version `next-v2-2421d60f3cf0b165`, archive `deb__dbt-rfm-customer-segmentation--next-v2-2421d60f3cf0b165.tar.gz`; the last section, v2.2, lists what changed since v2.1.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | E1 | instruction.md |

## C1 (V2)

Port of the validated audit (phase4-review-v1 audit-revisions dbt-rfm-customer-segmentation-v2, audit-overlay 22aad1b5473e...; the phase-4 review record 885b94fac91b...; code validation/deb/dbt-loyalty-points-analysis/phase4_v2/run_revision_v2.py 873a485982e4... (revision_workflow(): deterministic_ntile, source_declarations) with validation/deb/dbt-rfm-customer-segmentation/phase4_v2/audit_v1.py 2771f43eb10a... (previous_evaluate(), evaluate(), ntile_groups())) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from audit_phase2_v1/expected_v1.py df137b364020... (derive(), cents(), segment()), copied unchanged, over the audit's raw captures of main.orders and main.customers (each projection equal to the audited capture byte for byte): 213 customers with a qualifying order, 5 of them order customer IDs with no customers row. The port compares the two staging relations (every captured column equal to the trimmed raw value; stg_orders__orders holding every order or only the analysis period's: line 42 states the period for the orders in general and lines 61-63 name the staging models without saying which orders they keep, so both readings pass, the second through an alternative expected file (equivalent staging-analysis-period; the shipped solve.sh keeps the period's 740 of 2037), while the status filter is stated for int_rfm_metrics only (line 74), so a status-filtered staging model fails (negative staging-valid-status-only); ordered_at a TIMESTAMP at any precision or a TIMESTAMP WITH TIME ZONE, since the instruction declares no types: values only, our review's type rule, 2026-11-25; equivalent ordered-at-timestamp-ns) and int_rfm_metrics, rfm_scores and rfm_segments in rfm_analytics by customer_id: recency_days and frequency exact integral values of any numeric type, monetary the nearest cent (either cent at an exact half-cent tie; 4 ties). checks.py, the audit's rules on the submission's own rows: r_score, f_score and m_score integral 1 to 5 with the NTILE(5) bucket populations of their metric's order, direct or reversed, any order within tied values; rfm_score the concatenated scores and rfm_segment the first-match priority; rfm_segments keeps rfm_scores' scores; customer_name the exact trimmed first and last name joined by one space, and for the 5 orphan IDs any non-NULL text, blank included (our review, 2026-11-25: the instruction gives no fallback, only the concatenation, line 92, and no NULLs, line 118); no NULL in any column of rfm_segments (line 118). Readings decided by our review (2026-11-25): the five models at any depth under their named folders (lines 67, 71, 81); rfm_scores' compiled SQL has exactly three NTILE windows, each NTILE(5) with customer_id, or an expression whose only column is customer_id, among its later ORDER BY keys (lines 84, 88; the audit passed customer_id and left other keys a gap; customer_id is the instruction's example and the only unique key at that grain). Line 143 asks for idempotent execution, so the rebuild runs twice (PORTING rule 6). Dropped as moot in next-v2: the backend-echo check (DB_TYPE is pinned to duckdb), the capture hashes and the repeat and process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1). Column labels case-insensitive (3c). No wall-clock columns. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): profiles.yml's profile is named dbt_project with the duckdb target schema rfm_analytics (lines 29, 47, 49); no custom schema applies to any of the five models (line 49, no_custom_schema); each staging model reads declared sources only (lines 61, 69). Cases: 21/21 as expected at --cpus 1 and normal load (highest 1-minute load 45.01 on 64 cores), Harbor's oracle included; each of the 13 negatives failed where its expect_failed names. Native alone scored 1 on 9 of them (int-model-in-marts-folder, monetary-unrounded, ntile-non-unique-second-key, orders-staging-hard-coded, profile-name-wrong, profile-schema-main-macro-maps, schema-in-dbt-project, segments-null-extra-column, staging-valid-status-only); the added layer scores each 0. Harbor's oracle now runs the validated reference submission (C2). Line 74's FAILED exclusion cannot show on this data (main.orders holds no FAILED order: COMPLETED 1082, DELIVERED 284, SHIPPED 213, RETURNED 180, CANCELLED 146, PROCESSING 80, CONFIRMED 52), so the first run's failed-orders-counted negative passed; it was replaced by returned-orders-counted, which keeps the 180 RETURNED orders, and the port re-run. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25).

## C2 (T2)

The shipped solution/solve.sh fails the ported verifier against the instruction: it writes profiles.yml only to ~/.dbt (solve.sh lines 64-90, both backends), while line 29 says to create a profiles.yml in the dbt project directory with profile name dbt_project. The verifier's rebuild runs the submission's own profiles.yml from the project directory (project mode), finds none there and fails, so Harbor's oracle scores 0 under the port. Its built relations, run in the task image with its own ~/.dbt profile (the base oracle's diff, evidence/solution/base-oracle-diff.json), match the expected rows in int_rfm_metrics, rfm_scores, rfm_segments and stg_customer__customers; its stg_orders__orders keeps only the analysis period's 740 of the 2037 orders, which the port accepts (line 42; the alternative expected file stg_orders__orders__analysis_period, so the diff against the main file, which holds every order, shows the other 1297 as missing). The diff judges only the deliverables; the checks.py items are never reached for it, since its rebuild fails first. As PORTING's weekly-sales-growth example and our review's oracle rule (the oracle is wrong, so solution/ becomes the validated reference) direct, solution/ is the validated reference submission, unchanged: the phase4-blind-v1 authored files (dbt_project.yml e6ca29c2376d..., profiles.yml 30346afc871c..., the two staging models, int_rfm_metrics, rfm_scores and rfm_segments with their YAML files) and recorded commands (dbt run, twice) from the qualifying audit-rebuild request a3bdd1dfdda0... (provenance in evidence/solution/provenance.json: the request, both trials (7DFYDsz, 7EtM85R) with native 1, the audit record 885b94fac91b...). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. It runs as the oracle case in evidence/verifier/cases-summary.json and scores 1.

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (9e1e42a8c25e); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, deliverables:int_rfm_metrics, deliverables:rfm_scores, deliverables:rfm_segments, deliverables:stg_customer__customers, deliverables:stg_orders__orders, rebuild, workflow:int_rfm_metrics, workflow:rfm_scores, workflow:rfm_segments, workflow:stg_customer__customers, workflow:stg_orders__orders).
  - `rfm_analytics.stg_orders__orders`: 2037 of 2037 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "2037 rows" in gold.
  - `rfm_analytics.stg_customer__customers`: 1035 of 1035 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "1035 rows" in gold.
  - `rfm_analytics.int_rfm_metrics`: 213 of 213 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "213 rows" in gold.
  - `rfm_analytics.rfm_scores`: 213 of 213 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "213 rows" in gold.
  - `rfm_analytics.rfm_segments`: 213 of 213 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "213 rows" in gold.
- **Problem:** `original/solution/solve.sh` L64-90: It writes profiles.yml only to ~/.dbt (both backends), never to the dbt project directory. The port's rebuild runs the submission's own profiles.yml from the project directory (project mode), finds none and fails, so none of the five relations exists under the port, and differs_from_gold records each as missing. Built with its own ~/.dbt profile outside the port (evidence/original/own-build-diff.json, sha256 6f452cfa4092: the shipped solve.sh in the task image, then each table compared as the port compares it), all five match gold. Its stg_orders__orders keeps the analysis period's 740 of the 2037 orders, the reading the port accepts through its alternative expected file (line 42 of the instruction).
- **Why not used:** contradicts instruction.md L29: "- Create a `profiles.yml` in the dbt project directory with profile name `dbt_project`".

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 30 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-aac3229a30a24f91`; archive `deb__dbt-rfm-customer-segmentation--next-v2-aac3229a30a24f91.tar.gz` (sha256 91c73ff9f5a7). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 cd64971c2d62, verifier `next-v2-verifier-a32771c7829d`): 23 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 5ba57e9acd35), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-c3c5a8f9e2eba9e7`; archive `deb__dbt-rfm-customer-segmentation--next-v2-c3c5a8f9e2eba9e7.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |
| v2.1-6 | V2 | `tests/next-v2/checks.py` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (T1)

`instruction.md` L70: stg_orders__orders keeps orders of every status and the status filter applies later, in int_rfm_metrics, as the reference and both expected files already do; answers filtering in staging are still rejected, now on a stated rule.

L70 gains one sentence: "`stg_orders__orders` keeps orders of every status: the status filter applies later, in `int_rfm_metrics`." No line said whether the staging model filters by status. The reference keeps every status there and filters in int_rfm_metrics (L74-L75), and both accepted expected files, all 2037 orders or the 740 of the analysis period, keep every status. Filtering in staging keeps 1711 orders, which neither file holds; such answers are still rejected, now on a stated rule. Both period readings stay accepted. No expected file, check or tolerance changes.

### v2.1-4 (T1)

`instruction.md` L84: rfm_scores keeps customer_id, recency_days, frequency and monetary from int_rfm_metrics beside the three scores, as the reference and its expected rows already do; answers without the three metrics are still rejected, now on a stated rule.

L84 gains one sentence: "rfm_scores keeps customer_id, recency_days, frequency and monetary from int_rfm_metrics beside the three scores." No line listed rfm_scores' columns: L84-L89 say only how the scores are assigned. The reference and its expected rows keep the three metrics of int_rfm_metrics beside the scores, for all 213 customers. The columns stay required and typed, and the score check still reads each score's metric there. Answers without them are still rejected, now on a stated rule. No expected file, check or tolerance changes.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: ten line citations now point at the lines they quote (L48, L50, L62, L68, L70, L72, L82, L85, L89, L93, L119); no verdict changes.

Ten instruction-line citations pointed one line above the lines they quote, because the instruction gained a line above them (line 31, that the dbt packages are installed and there is no network access): the model folders are lines 68, 72 and 82, the profile lines 29, 48 and 50, the schema rule line 50, the staging sources lines 62 and 70, the NTILE lines 85 and 89, the customer name line 93 and the no-NULL rule line 119. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-6 (V2)

`tests/next-v2/checks.py`: rfm_scores may name its scores otherwise; the rfm_scores and score propagation checks read the score names it has, and rfm_segments' r_score, f_score and m_score are checked as before.

No line lists rfm_scores' columns: lines 84-89 say only how the scores are assigned, with NTILE(5) and a deterministic tie-break, and lines 97-99 name r_score, f_score and m_score as columns of rfm_segments. An answer whose rfm_scores names its scores otherwise (for example recency_score, frequency_score and monetary_score) and selects them as r_score, f_score and m_score in rfm_segments follows every line, yet failed the two checks that read those names in rfm_scores. The checks now read the score names rfm_scores has, so such an answer passes when its scores are right. rfm_segments' three scores are checked as before (each 1-5, with the NTILE(5) bucket populations of its metric), and so are rfm_scores' NTILE windows; an rfm_segments whose scores differ from those rfm_scores assigns under the same names still fails.

## v2.2

Task version `next-v2-2421d60f3cf0b165`; archive `deb__dbt-rfm-customer-segmentation--next-v2-2421d60f3cf0b165.tar.gz`. This tree is v2.1's with the changes below: `task.toml`, `environment/` and every path they do not name are v2.1's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.2-1 | T1 | `instruction.md` |

### v2.2-1 (T1)

instruction.md L70: `grand_total` keeps the source value, not rounded.

The instruction says at shipped L143, under `## Guidelines`, that monetary values are rounded to 2 decimal places, and `stg_orders__orders.grand_total` is compared exactly against expected rows that carry four decimal places, so an answer that applies the stated rule to that column fails that deliverable and, the verifier being conjunctive, the whole task. The sentence is added where the column is defined. It changes no expected value: every file under tests/next-v2/expected/ is byte-identical to v2.1's. This is the fix queued in docs/EXPECTED-ANSWERS.md section 7.2.
