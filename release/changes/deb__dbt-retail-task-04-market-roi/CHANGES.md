# Changes in next-v2: deb__dbt-retail-task-04-market-roi

Base: original original-b32a7437f32955b0 (tree b32a7437f329). change.json sha256 a32d58855bc3. v2.1: task version `next-v2-e9d73c932efce07d`, archive `deb__dbt-retail-task-04-market-roi--next-v2-e9d73c932efce07d.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/new-customers-zero |

## C1 (V2)

Port of the validated audit (phase3_v1, overlay-v2.json fd796dd987b8..., phase3-roi-fixed-input-v1, category agree; contract 496275e2c1e1...; code validation/deb/dbt-retail-task-04-market-roi/phase3_v1/check_v5.py 08f44a9aaf73..., with derive_expected.py 20095c8291da... (recompute(); policy.json's derive_provenance), project_workflow_v4.py 03939fff0029... and workflow.py's workflow_check()) to the next-v2 added layer, so the reward is native AND audit. Audited instruction 3b5571b3ce2c..., the tree's. Expected rows come from the audited recompute(), copied unchanged, over the listed columns of the five main.stg_* relations line 49 names (each projection equal to the audited capture byte for byte): one row per month, channel, new-customer segment and tier (790); a month and channel without new customers kept once with NULL segment and tier (271 rows, line 81); the 90-day window through day 89 (line 90: 3 customers join on day 89, 5 more would on day 90); payback over the spend times the new-customer share (line 108). The port compares main.rpt_channel_roi_payback_monthly unkeyed (max_unkeyed_rows 1: the business key holds NULLs), NOT NULL on the six columns the YAML tests, extra columns allowed, a table or view; month_start a DATE or a midnight TIMESTAMP (the audit's day()); money abs = rel 1e-6 and ratios abs 1e-6, rel 1e-4 (policy.json's numeric_policy). Types: the instruction declares none, so values only (the type rule, our review, 2026-11-25): counts integral in any numeric type. checks.py: the model at models/marts/marketing/rpt_channel_roi_payback_monthly.sql (line 8), built; the YAML file's version, tests and unique key (lines 117-124); no documentation (lines 4, 117: the audit looked for a docs block or doc() call in the model's SQL, where neither compiles; here no docs block of the project's own package may come from a file that is not one of the image's original docs files, read from the rebuild's manifest); NULLIF on every division (lines 68, 109, 133; a denominator that is a column counts when a select list defines it as a NULLIF, which the audit left unknown); the five inputs only (line 49, 'Use only': another relation fails, which the audit left unknown). The rebuild runs dbt run and dbt test on the model (lines 126-128), so a failing test fails the rebuild. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; dbt_bench_verifier.project_rules): profile retail_dw_master, type duckdb (lines 37, 41). Dropped as backend-portability advice: DATEADD instead of an INTERVAL (line 132; the audit's dateadd_business_form and no_business_interval, as the cltv DATEDIFF rule was dropped). Dropped as moot in next-v2: the backend-echo check (line 15: DB_TYPE is pinned to duckdb); capture hashes and the process-bound manifest checks (the verifier resets the database to its start relations and rebuilds the model itself, threads 1); the profile path and DBT_PROFILES_DIR literals (line 38: the rebuild runs the agent's own profiles.yml from the project directory, project mode). Column labels case-insensitive (3c). No wall-clock columns. Cases: 17/17 as expected at --cpus 1 and normal load (highest 1-minute load 48.38 on 64 cores), Harbor's oracle included; each of the 11 negatives failed where its expect_failed names. Native alone scored 1 on 7 of them (division-without-nullif, docs-block-added, failing-test, model-off-path, profile-name-wrong, yaml-description, yaml-not-null-missing); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. The first run was corrected and the port re-run: the checks now read the YAML file from the submitted project, not the verifier's work dir, and the model's compiled SQL from the rebuild's manifest with each node's code from the newest command that compiled it (project.rebuild_manifest: the rebuild ends with dbt test, whose manifest leaves the model uncompiled); and the failing-test negative's own dbt test may fail without stopping its script, so the failure it shows is the rebuild's. Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as extra:nullif, extra:inputs or project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as the last item of the profile setup list (after line 38 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-retail-task-04-market-roi.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: new-customers-zero (new_customers coalesced to 0 after the LEFT JOIN of the segment mix, on the base rows of a month and channel without new customers, where line 111 states NULL; expect_failed native, deliverables:rpt_channel_roi_payback_monthly: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-af2d4e201041b8a5`; archive `deb__dbt-retail-task-04-market-roi--next-v2-af2d4e201041b8a5.tar.gz` (sha256 a4c85d9a2511). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 7de609061115, verifier `next-v2-verifier-a32771c7829d`): 18 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 f5de897a60f0), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-e9d73c932efce07d`; archive `deb__dbt-retail-task-04-market-roi--next-v2-e9d73c932efce07d.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: six line citations now point at the lines they quote (profile L37-42, YAML tests L118-125, dbt test L127-129, documentation L118, nullif L69/L110/L134, inputs L50); no verdict changes.

Six instruction-line citations pointed one line above the lines they quote, because the instruction gained a line in its profile section (line 39, the sentence that the dbt packages are installed and there is no network access): the profile rule now cites lines 37-42, and the comments on the YAML tests, the dbt test run, the no-documentation rule, NULLIF divisions and the five staging inputs cite lines 118-125, 127-129, 118, 69, 110 and 134, and 50. Only line numbers change: the rules, their checks and every verdict stay the same.
