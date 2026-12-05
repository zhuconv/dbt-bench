# Changes in next-v2: deb__dbt-fix-email-attribution

Base: next-v1-archive next-v1-f9ab74980d47b105 (tree 9b8a0adeb37a). change.json sha256 152989cbf956. v2.1: task version `next-v2-9e1879d5130dd3e0`, archive `deb__dbt-fix-email-attribution--next-v2-9e1879d5130dd3e0.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/date-as-timestamp |

## C1 (V2)

Port of the validated audit (phase4-review-v1/customer contract-v1; the phase-4 review record; code validation/deb/dbt-fix-email-attribution/audit_phase2_v1/expected_v1.py 17688081c182... and audit_v1.py e37a870c4ec8..., run by the customer family's run_components_v6.py with review_support_v4.py workflow()) to the next-v2 added layer, so the reward is native AND audit. Expected rows (2426 groups) come from the audited derive('email'), copied unchanged, over its raw inputs main.stg_ga__sessions, main.stg_ga__events and main.int_sessions_events_joined (start relations, views); each projection equals the audited capture byte for byte. The port compares analytics.rpt_email_attribution_fixed by (attribution_date, channel, medium, campaign) with exactly the 8 columns, NOT NULL, the declared types by family and scale, not width (our review's type rule, 2026-11-25; lines 17-24: DATE, any string type, any integer type for the two BIGINT counts, and a DECIMAL of scale 2 and one of scale 4 at any precision for DECIMAL(12,2) and DECIMAL(10,4); line 162, 'Use exact precision for DECIMAL types', is under Tips, so the width is not enforced; the audit required the exact types) and a TABLE; checks.py requires the model at models/marts/marketing/rpt_email_attribution_fixed.sql (the contract's BR-core-project-layout), built successfully. Rounding follows the DEB rule (PORTING rule 3): derive also runs the audited derive with its ROUND_HALF_UP step replaced by the identity and checks that rounding the exact values gives the audit's values; the data has no exact ties, so the accepted values are the audit's. Native accepts a report without the end date's 72 groups, a DOUBLE rate, a ninth column and a view; each now scores 0. db_type_first and the upstream-preparation rule are dropped: DB_TYPE is pinned to duckdb, and the three reference relations are start relations that the inputs component fingerprints. The start data selects the events fallback, which has no purchases (the audit's recorded source-choice gap). Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named dbt_project and its duckdb target's schema is analytics (lines 121, 122); the deliverable's lineage reads main.stg_ga__sessions (line 64); adapter.get_relation and adapter.get_columns_in_relation appear in the deliverable's own Jinja code, its models or the project macros they call (lines 128, 129: their function, detecting a missing table or column, is not moot); the original staging files of /app/dbt_models_duckdb are unchanged, a changed, deleted or renamed file failing and new files allowed (line 153, 'Do NOT modify upstream staging models'). Not enforced: lines 71-72, 98-99 and 165 (SQL-form hints the values decide), lines 126 and 133-136 (CTEs, DISTINCT, LEFT JOIN, HAVING: style hints), line 158 (run the reference project first: a trajectory tip); the audit's source fixtures, source-parser binding and template replay, bound to the witness's own raw code, are dropped. No wall-clock columns. Cases: 19/19 as expected at --cpus 1 and normal load (highest 1-minute load 36.39 on 64 cores), Harbor's oracle included; each of the 13 negatives failed where its expect_failed names. Native alone scored 1 on 10 of them (adapter-calls-replaced-by-dbt-macros, extra-column, profile-name-wrong, profile-schema-main-models-configured, rate-double, report-as-view, revenue-scale-4, staging-model-edited, stg_ga__sessions-inlined-not-read, window-excludes-end-date); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. New since the first record: profile-name-wrong and profile-schema-main-models-configured (0, profile rule), profile-target-from-env-var (1), stg_ga__sessions-inlined-not-read (0, reads rule), adapter-calls-replaced-by-dbt-macros (load_relation and get_columns_in_relation instead of the adapter calls; 0) and adapter-calls-in-project-macro (the calls moved into project macros; 1), staging-model-edited (one original staging file appended to; 0, files_unchanged); with the type rule, widths-differ (INTEGER counts, a DECIMAL(18,2) revenue and a DECIMAL(18,4) rate; 1), revenue-scale-4 (a DECIMAL(12,4) revenue holding the same cents; 0) and sessions-double (0). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 51 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-fix-email-attribution.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: date-as-timestamp (attribution_date output as a midnight TIMESTAMP instead of a DATE; expect_failed native, deliverables:rpt_email_attribution_fixed: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-4e8248fbbf89efb6`; archive `deb__dbt-fix-email-attribution--next-v2-4e8248fbbf89efb6.tar.gz` (sha256 0aa5fd2b9def). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time); `allow_internet = true` removed under `[environment]`: the task uses DuckDB only and needs no network; deploy sets network_mode (tools/deploy_task.py, LAYOUT 3.3), which an allow_internet flag would only contradict.
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 0ff9a240ecae, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 bff2223de18e), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-9e1879d5130dd3e0`; archive `deb__dbt-fix-email-attribution--next-v2-9e1879d5130dd3e0.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | record | `CHANGES.md` (this file) |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: four line citations now point at the lines they quote (profile L121-122, reads L64, adapter calls L128-129, staging files L153); no verdict changes.

Four instruction-line citations pointed one line above the lines they quote, because the instruction gained a line above them (line 52, the sentence that the dbt packages are installed and there is no network access): the profile rule now cites lines 121-122, the reads rule line 64, the adapter-calls rule lines 128-129 and the unchanged-files rule line 153. Only line numbers change: the rules, their checks and every verdict stay the same.

### v2.1-4 (record)

CHANGES.md line 13 (the text of C1) changes: the instruction line citations name the shipped instruction's lines. Line 3's change.json sha256 changes from 1cc554a7d750 to 152989cbf956.

Entry C1's text cited instruction lines by the numbers they had before line 52 (the sentence that the dbt packages are installed and there is no network access) was added, so eight of its nine citations pointed one line above the lines they describe, for example line 152 for 'Do NOT modify upstream staging models', now line 153. They now name the shipped instruction's lines; lines 17-24 (the declared types) are above the added line and stay. Only these line numbers change in the text, and nothing else in the change record changes.
