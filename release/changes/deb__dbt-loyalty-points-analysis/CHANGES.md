# Changes in next-v2: deb__dbt-loyalty-points-analysis

Base: next-v1-archive next-v1-422876bd04fcd31c (tree 58976665b622). change.json sha256 8f2ff390d756. v2.1: task version `next-v2-262931016f6c88b5`, archive `deb__dbt-loyalty-points-analysis--next-v2-262931016f6c88b5.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T1 | instruction.md |
| C3 | E1 | instruction.md |
| C4 | V2 | verifier/checks.py, verifier/cases/rate-one-place |

## C1 (V2)

Port of the validated audit (phase4-review-v1 customer revisions-v1 dbt-loyalty-points-analysis audit-overlay-v2, ef75aeb9869c...; the phase-4 review record aa586c8e2cce...; code validation/deb/dbt-loyalty-points-analysis/phase4_v2/run_revision_v2.py 873a485982e4... with phase4_v2/audit_v1.py 3c013e381f4f... and common.py 08b9671086b1...) to the next-v2 added layer, so the reward is native AND audit. Expected rows come from audit_phase2_v1/derive_expected.py d002efbcebcd..., copied unchanged and loaded as extra_audits_v4.py derive_for() 74fa2bca1988... loads it, over the audit's raw captures (SELECT * of main.LOYALTY_POINTS_TRANSACTIONS, main.LOYALTY_PROGRAMS and main.CUSTOMERS; each projection equal to the audited capture byte for byte). The port compares the three staging relations (every listed column equal to the trimmed raw value, extra columns allowed; the two timestamps a TIMESTAMP at any precision or a TIMESTAMP WITH TIME ZONE, since the instruction declares no types: values only, our review's type rule, 2026-11-25; equivalent timestamps-ns) and loyalty_analytics.program_loyalty_summary by program_id (every listed column NOT NULL, a BASE TABLE built as a table or incremental, line 93; the counts and points exact; avg_points_per_member an integer SQL type holding the nearest integer of the exact average balance per member, either neighbour at an exact .5). checks.py: the five models built successfully, each at any depth under its named folder (lines 72, 83, 91); int_loyalty_metrics' four metrics matched to distinct columns by their exact values per program, the names free (lines 85-89); redemption_rate any numeric type, the exact rate, its float, or its nearest at 2 to 18 places (the audit's permitted_rate()); no NULL in any column of program_loyalty_summary (line 106). Readings decided by our review (2026-11-25), where the audit went beyond the instruction: folders, not exact paths; the six stg_lp_programs columns line 53 lists required and others allowed (the audit also required CREATED_AT); int_loyalty_metrics by value, names free; avg_points_per_member the nearest integer, which a T1 sentence now states (change C2). Dropped as moot in next-v2: the backend-echo check (DB_TYPE is pinned to duckdb), the capture hashes and the repeat and process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the models itself, threads 1). Column labels case-insensitive (3c). No wall-clock columns. No rerun is promised, so the rebuild runs once. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile's duckdb target schema is loyalty_analytics (lines 31, 70); no custom schema applies to any of the five models (line 70, no_custom_schema on the trusted rebuild's manifest; the reference project's dbt_project.yml keeps +schema keys under a key that matches no project, so the text rule no_model_schema would fail the base oracle for config it never wrote; PORTING rule 7); each staging model reads declared sources only, through source() or ref() (lines 79, 80). Not enforced: the profile name retail_dw_master (line 45, under the Snowflake heading only); trimming (line 81) is kept as a value rule, but no raw string value in those columns has edge spaces, so on this data it is not observable. Cases: 21/21 as expected at --cpus 1 and normal load in the 3 groups of the final re-check (our review's plan, 2026-12-02; pilot out/recheck/deb__dbt-loyalty-points-analysis/pilot-2, image next-v2-deb-base-8d2b889261b3 (x86_64 build); highest 1-minute load 51.2 on 64 cores), Harbor's oracle included; each of the 12 negatives failed where its expect_failed names. Native alone scored 1 on 10 of them (avg-double, avg-floor, customers-staging-hard-coded, int-model-in-marts-folder, int-without-expired, profile-schema-main-macro-maps, programs-without-is-active, schema-also-in-dbt-project, summary-as-view, summary-null-extra-column); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). This record is that re-check: it ran the verifier as C4 (2026-12-02) left it; C4 says what changed and why.

## C2 (T1)

The instruction gives avg_points_per_member as "average balance per member (integer)" (line 102) without saying how the average becomes an integer, and the port enforces the validated audit's reading: the nearest integer, either neighbour at an exact .5 (audit_v1 nearest(average, 0); round_places 0 with an integer SQL type). The base oracle and the validated reference both round. So that agents are not left to guess, our review (2026-11-25) had one sentence added after the column list: "`avg_points_per_member` is the average rounded to the nearest integer; at an exact .5 either neighbour is accepted." It states the audit's rule and its tie rule; truncation (floor) stays a negative case (avg-floor). Only lines are added (evidence/instruction/t1.json); the column name is in backticks, as the instruction writes column names.

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 37 of the T1 overlay); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C4 (V2)

A6 of our review's review-rules pass (our review's checklist research/recheck/review-rules-checklist.md (6eee60018955)), within our review's group-1 rule (2026-12-02; verbatim in research/review-rules-deep/rulings-20261202-b.md, message 4). Native accepts redemption_rate within 0.1 of round(100 * redeemed / earned, 2) over the row's own columns (tests/test_outputs.py L295-306). The port (checks.py extra:redemption_rate, the audit's permitted_rate()) took the exact value, its float, or its nearest at 2 to 18 places. The text gives no places for the rate (line 102: "percentage of earned points that were redeemed"), and no cell derives from it. Data check (evidence/verifier/a6.json): on every row 1 place passes native (24.6 against 24.60 and 30.5 against 30.52, diffs 0.00 and 0.02), and the whole number fails native (25, diff 0.40 and 31, diff 0.48, > 0.1 from round(x, 2)), so 1 place is native's floor here. checks.py (made by make_checks.py, unchanged, from tools/deb-port/extras/deb__dbt-loyalty-points-analysis.py, whose old version regenerates the old checks.py byte for byte) now takes the nearest at 1 to 18 places, and its comment says only whole numbers are not inferred. The case rate-one-place (ROUND(rate, 1)), a port-only negative until now, becomes an equivalent (its case.json kind and note, and submission.sh's note line). One self-test run, not a record (sanity_pilot.sh at one CPU on a pilot of this set): rate-one-place reward 1 (native 1.0); the oracle 1. The port is recorded again from the final re-check run on our review's new pilot (record_port.py), not before.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-221414536e1c21aa`; archive `deb__dbt-loyalty-points-analysis--next-v2-221414536e1c21aa.tar.gz` (sha256 5139fcf6b703). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 eb0da16b09cc, verifier `next-v2-verifier-a32771c7829d`): 22 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 b626a99bf4ce), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-262931016f6c88b5`; archive `deb__dbt-loyalty-points-analysis--next-v2-262931016f6c88b5.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 5 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/program_loyalty_summary__lower_name.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/expected/program_loyalty_summary__upper_name.jsonl` |
| v2.1-6 | V2 | `tests/next-v2/expected/stg_lp_customers.jsonl` |
| v2.1-7 | V2 | `tests/next-v2/expected/stg_lp_programs.jsonl` |
| v2.1-8 | V2 | `tests/next-v2/expected/stg_lp_transactions.jsonl` |
| v2.1-9 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: seven line citations now point at the lines they quote (L71, L73, L80-81, L84, L86-90, L92, L109); no verdict changes.

Seven instruction-line citations pointed one to three lines above the lines they quote, because the instruction gained lines above them (line 38, that the dbt packages are installed and there is no network access, and lines 104-105, how avg_points_per_member is rounded): the model folders are lines 73, 84 and 92, the profile schema line 71, the staging sources lines 80-81, the intermediate model lines 86-90 and the no-NULL rule line 109. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-4 (V2)

`tests/next-v2/expected/program_loyalty_summary__lower_name.jsonl` (new): program_loyalty_summary's reference rows with program_name lower-cased.

Line 96 takes program_name from the programs table, and line 82 asks the staging models for cleaned string fields without saying whether cleaning keeps the source's case. An answer whose staging lower-cases its string fields carries the two names into the summary lower-cased, and failed program_loyalty_summary only on the case of those names. This file is that reading: the names lower-cased, every number as in the reference.

### v2.1-5 (V2)

`tests/next-v2/expected/program_loyalty_summary__upper_name.jsonl` (new): program_loyalty_summary's reference rows with program_name upper-cased.

The same reading as the lower-cased file, for a staging model that upper-cases its string fields (line 82 leaves the case of cleaned string fields open): the two program names upper-cased, every number as in the reference.

### v2.1-6 (V2)

`tests/next-v2/expected/stg_lp_customers.jsonl`: first_name, last_name, email and status removed from the reference rows; the customer ids stay.

first_name, last_name, email and status are no longer compared in stg_lp_customers (see the task.json entry): line 82 leaves the case of cleaned string fields open, and no later model reads these columns. The reference keeps the 1035 customer ids as before.

### v2.1-7 (V2)

`tests/next-v2/expected/stg_lp_programs.jsonl`: program_name and program_type removed from the reference rows; every other cell unchanged.

program_name and program_type are no longer compared in stg_lp_programs (see the task.json entry): line 82 leaves the case of cleaned string fields open. program_name is judged where line 96 uses it, in program_loyalty_summary; nothing downstream reads program_type. The reference keeps program_id, the two point values and is_active as before.

### v2.1-8 (V2)

`tests/next-v2/expected/stg_lp_transactions.jsonl`: description removed from the reference rows; every other cell unchanged.

description is no longer compared in stg_lp_transactions (see the task.json entry): line 82 asks the staging models for cleaned and trimmed string fields without saying whether cleaning keeps the source's case, and no later model reads this column. The reference keeps its other nine columns as before.

### v2.1-9 (V2)

`tests/next-v2/task.json`: the staging models no longer compare the string columns whose case no line fixes and no later model reads (transaction description, program name and type, customer names, email and status); program_loyalty_summary accepts program_name as stored, lower-cased or upper-cased.

Line 82 asks each staging model for cleaned and trimmed string fields. Trimming changes no value in the start data, and no line says whether cleaning keeps the source's case; only line 62 names values, the transaction types. The staging columns whose values no line names and no later model reads (stg_lp_transactions.description, stg_lp_programs.program_type, and stg_lp_customers' first_name, last_name, email and status) are no longer compared; an answer may still have them, as extra columns. stg_lp_programs.program_name is no longer compared in staging either, and is judged where line 96 uses it: program_loyalty_summary now accepts the names as stored, lower-cased or upper-cased, the stored form tried first, so the reference passes as before. transaction_type, the ids, the point values and is_active are compared as before, so an answer that changes the case of the transaction types is still rejected.
