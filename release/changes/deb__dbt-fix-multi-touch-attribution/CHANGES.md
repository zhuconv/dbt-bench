# Changes in next-v2: deb__dbt-fix-multi-touch-attribution

Base: next-v1-archive next-v1-1ded6e655b7068c3 (tree 573019019980). change.json sha256 3edb8d9902d5. v2.1: task version `next-v2-37beda7fedd46e58`, archive `deb__dbt-fix-multi-touch-attribution--next-v2-37beda7fedd46e58.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T2 | solution |
| C3 | E1 | instruction.md |
| C4 | V2 | verifier/port.json, verifier/cases/counts-hugeint |
| C5 | V2 | verifier/cases/utm-campaign-not-defaulted, verifier/cases/date-as-timestamp |

## C1 (V2)

Port of the validated audit (phase4-review-v1/customer contract-v1; the phase-4 review record; code validation/deb/dbt-fix-multi-touch-attribution/audit_phase2_v1/derive_expected.py 3ef0d66b32b1... through the cohort-retention phase4_v1/extra_audits_v3.py 7a0dd10839e4... derive_for() and evaluate_extra(), run by the customer family's run_components_v6.py with review_support_v4.py workflow()) to the next-v2 added layer, so the reward is native AND audit. Expected rows (11450: 2290 groups times the five attribution models) come from the audited derive(), copied unchanged, over its raw inputs main.stg_ga__sessions, main.stg_ga__events and main.int_sessions_events_joined (start relations); each projection equals the audited capture byte for byte (9f0ed8c6b8bf..., f94f1f4f6bd8..., d57408cf82ef...). The port compares analytics.rpt_multi_touch_attribution_fixed by (attribution_date, channel, medium, campaign, attribution_model) with the declared types by family and scale, not width (our review's type rule, 2026-11-25; lines 57-67: DATE, any string type for the STRING labels, any integer type for the three INTEGER counts, a DECIMAL of scale 2 at any precision for the NUMERIC(12,2) revenue, and a DECIMAL of any precision and scale for the NUMERIC rate: a bare NUMERIC written as the SQL type name names the DECIMAL family, so a DOUBLE rate fails, where the audit allowed any numeric rate), a TABLE, extra columns allowed; conversion_rate is the nearest 4-decimal value, either neighbour at an exact tie (round_places 4, PORTING rule 3; the data has none). checks.py requires the model at models/marts/marketing/rpt_multi_touch_attribution_fixed.sql, built successfully. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named retail_dw_master and its duckdb target's schema is analytics (lines 12, 38); adapter.get_relation and adapter.get_columns_in_relation appear in the deliverable's own Jinja code, its models or the project macros they call (line 75: they detect int_sessions_events_joined and t2_event_value, a function that is not moot); the compiled SQL of the deliverable's own lineage, package code excluded, has no CURRENT_DATE and no INTERVAL, with now(), today(), current_timestamp and get_current_timestamp() counted as CURRENT_DATE (line 80, under "Time window (deterministic)"). The validated reference and the oracle pass the clock rule on their compiled SQL, parsed by DuckDB without the word-search fallback. Not enforced: line 129 (DATEDIFF, "works on both backends"), portability advice and moot; the order of the agent's commands (DB_TYPE is pinned to duckdb); the audit's source fixtures and template replay, bound to the witness's own raw code. Multi-session paths, fractional credit, purchases and assists do not occur in the start data, so their rules are untested here, as the audit recorded. Native accepts a project with another profile name or schema config, the window from CURRENT_DATE or an INTERVAL, the adapter calls replaced by dbt macros and a view; each now scores 0. Two cases flip with the type rule: rate-double (a DOUBLE rate; formerly the equivalent rate-double-extra-column) now scores 0, and revenue-decimal-18-2 (formerly a negative, since the audit required NUMERIC(12,2) exactly) now scores 1; counts-bigint-extra-column (BIGINT sessions and the extra column the flipped case carried) scores 1, revenue-numeric-12-4 (a NUMERIC(12,4) revenue holding the same cents) 0. No wall-clock columns. Cases: 24/24 as expected at --cpus 1 and normal load in the 3 groups of the final re-check (our review's plan, 2026-12-02; pilot out/recheck/deb__dbt-fix-multi-touch-attribution/pilot-2, image next-v2-deb-base-8d2b889261b3 (x86_64 build); highest 1-minute load 51.25 on 64 cores), Harbor's oracle included; each of the 17 negatives failed where its expect_failed names. Native alone scored 1 on 8 of them (adapter-calls-replaced-by-dbt-macros, profile-name-wrong, profile-schema-main-models-configured, rate-double, report-as-view, revenue-numeric-12-4, window-uses-current-date, window-uses-interval); the added layer scores each 0. Harbor's oracle now runs the validated reference submission (C2). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). This record is that re-check: it ran the verifier as C4, C5 (2026-12-02) left it; each says what changed and why.

## C2 (T2)

The shipped solution/solve.sh contradicts the instruction: it writes dbt_project.yml with profile: 'dbt_project' (solve.sh line 81), and the instruction names the profile retail_dw_master (line 38), which the port enforces as a project rule (the instruction states it as a requirement; our review, 2026-11-25). So under the ported verifier Harbor's oracle would score 0 on that rule alone: its deliverable matches the port's expected rows in every cell (all 11450 rows, no type failures; evidence/solution/base-oracle-diff.json). Our review's rule 2 (2026-11-25): when the oracle is the one that is wrong, replace solution/ with the validated reference. solution/ is that submission, unchanged: the phase4-blind-v1 authored files and recorded commands from the qualifying audit-rebuild request (provenance in evidence/solution/provenance.json: request 443ac3f5299d..., both trials with native 1, the audit record). It was not written by our review, and an existing trial that solved the task from its inputs is better evidence than a new solution that would not be blind. The new oracle runs as the oracle case in evidence/verifier/cases-summary-1.json and scores 1, passing every project rule. The oracle's run cited here is part of C1's record from the final re-check (2026-12-02). The earlier run's summary (cases-summary.json), which this entry cited until that record removed it, is kept under out/superseded-evidence/deb__dbt-fix-multi-touch-attribution-rerecord-1202/ (our review, 2026-12-02; research/review-rules-deep/rulings-20261202-h.md and -i.md).

### Replaced reference (C2, T2): the original solution

- **What:** `solution/solve.sh` (36d928fff1d9); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks).
  - Its rows equal gold. It is replaced for a rule the instruction states (quoted below), which the port fails it on: checks.
- **Problem:** `original/solution/solve.sh` L81: It writes dbt_project.yml with profile: 'dbt_project'. Every value is right: its deliverable matches gold in every cell (all 11450 rows, no type failure), and the profile name is its only failure.
- **Why not used:** contradicts instruction.md L38: "- Create a `profiles.yml` in the dbt project directory with profile name `retail_dw_master`".

## C3 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 39 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C4 (V2)

B1 of our review's review-rules pass (our review's checklist research/recheck/review-rules-checklist.md (6eee60018955)), under our review's group-3 rule of 2026-12-02: a port never accepts a type native rejects (rulings verbatim in research/review-rules-deep/rulings-20261202.md). Native reads the report's DuckDB types from pragma_table_info, lowercased (tests/test_outputs.py L293-295), and accepts sessions, conversions and assist_sessions only when the type name contains 'integer' or 'bigint' (L310-312): INTEGER, BIGINT, UINTEGER and UBIGINT. The port's @integer also took TINYINT, SMALLINT, HUGEINT, UTINYINT, USMALLINT and UHUGEINT. A count written without a cast is HUGEINT in DuckDB 1.2.2 when it is a SUM: SUM(CASE WHEN ... THEN 1 ELSE 0 END), SUM(1) or the SUM of an INTEGER flag (COUNT is BIGINT; a probe in the image, evidence/verifier/types-b1.json). verifier/port.json's three count columns now take ['INTEGER', 'BIGINT', 'UINTEGER', 'UBIGINT'], the same verdict as native's on every DuckDB integer type (types-b1.json); nothing else in port.json changed. The instruction declares the three INTEGER (lines 63, 64 and 67). The new negative counts-hugeint casts conversions to HUGEINT and names its failure: native and the deliverable rpt_multi_touch_attribution_fixed. One self-test run, not a record (sanity_pilot.sh at one CPU on a pilot of this set): counts-hugeint reward 0, native 0, the deliverable failing on sql_types (conversions HUGEINT; rows are not compared after an interface failure); the oracle 1. The port is recorded again from the final re-check run on our review's new pilot (record_port.py), not before (our review, 2026-12-02).

## C5 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-fix-multi-touch-attribution.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: utm-campaign-not-defaulted (campaign left NULL for the sessions without a utm_campaign (the COALESCE to 'none' left out; 3663 such sessions); expect_failed native, deliverables:rpt_multi_touch_attribution_fixed: self-test reward 0, native 0.0); date-as-timestamp (attribution_date output as a midnight TIMESTAMP instead of a DATE; expect_failed native, deliverables:rpt_multi_touch_attribution_fixed: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-557508b80d1e4a34`; archive `deb__dbt-fix-multi-touch-attribution--next-v2-557508b80d1e4a34.tar.gz` (sha256 ca83c31e4af5). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 491a34ee5a2a, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 10980989de56), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-37beda7fedd46e58`; archive `deb__dbt-fix-multi-touch-attribution--next-v2-37beda7fedd46e58.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |
| v2.1-5 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: the profile rule checks the profile name only (the output schema is checked where the relations are read); two citations now point at the lines they quote.

Line 38 names the profile retail_dw_master. Line 12 puts the project's output in schema analytics, and the deliverable comparison reads the relations there. The profile rule also required the profile's own schema to be analytics, so a project whose profile writes to main and whose models are configured into analytics failed although its relations are where line 12 puts them. The rule now checks the profile name only; a wrong profile name still fails. Two other rules' citations now point at the lines they quote (75 and 80).

### v2.1-4 (V2)

`tests/next-v2/task.json`: rpt_multi_touch_attribution_fixed may also be materialized as a view.

L51 asks for a model that materializes the report and L117 that dbt run creates it; no line asks for a table. A view is a dbt materialization too, and dbt's default, so a view with the right rows now passes. Its rows, columns and types are judged as before, and a view with a wrong value still fails.

### v2.1-5 (record)

CHANGES.md line 15 (the text of C1) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from 8b62ade173d6 to 3edb8d9902d5.

Entry C1's text cited instruction lines by the numbers they had before line 40 (the sentence that the dbt packages are installed and there is no network access) was added, so four of its five citations pointed one line above the lines they describe, for example line 74 for the adapter calls that detect int_sessions_events_joined and t2_event_value, now line 75. They now name the shipped instruction's lines; lines 12 and 38 (the profile) are above the added line and stay. Only these line numbers change in the text, and nothing else in the change record changes.
