# Changes in next-v2: deb__dbt-customer-risk-scoring

Base: next-v1-archive next-v1-d697558a8ed8882b (tree 9b488cc35788). change.json sha256 c2cc875b9910. v2.1: task version `next-v2-f8b5f7ee480f959a`, archive `deb__dbt-customer-risk-scoring--next-v2-f8b5f7ee480f959a.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | E1 | instruction.md |
| C3 | V2 | verifier/cases/counts-null-without-orders |

## C1 (V2)

Port of the validated audit phase4-dbt-customer-risk-scoring-runtime-profile-v2 (the phase-4 review record, contract d6f73e0ef274...; code audit_phase2_v1/expected.py d017266fd080..., audit_v5.py dc01b565f0dd..., workflow_v2.py afae3ba267e2...) to the next-v2 added layer, so the reward is native AND audit. Expected rows (1035 customers) come from the audited expected.py, copied unchanged, over the audit's own two raw SELECTs on the pinned start DB; both projections equal the audited capture byte for byte (sha256 d4ec6b875368..., ed8e9b466351...). The port compares customer_risk_scores by customer_id (all customers once, exact text and exact integral counts and score of any numeric type, extra columns allowed, TABLE or VIEW) and, in checks.py, the audit's trimmed-staging rule on stg_orders_risk and stg_customers_risk and the instruction's no-NULL-in-any-column rule. Native accepts a project without the stg_customers_risk model and a final table with a NULL extra column; both now score 0. db_type_first is dropped: DB_TYPE is pinned to duckdb, so the order of the agent's commands decides nothing. Project rules (our review, 2026-11-25: every constraint the instruction states as a requirement is enforced, citing its line, each with a negative case; checks.py project_rules, imported from our review's package, dbt_bench_verifier/project_rules.py ef233c7978c2): the profile is named dbt_project and its duckdb target's schema is risk_analytics (lines 42, 44); stg_orders_risk and stg_customers_risk each read declared sources only, through source() or ref() (lines 85, 89). Not enforced: line 110's trim(), coalesce() and cast() "which work on both backends" (backend-portability advice, moot with DB_TYPE pinned to duckdb); the audit's no-model-schema rule (profile_runtime_v2), which no instruction line states. No wall-clock columns. Cases: 13/13 as expected at --cpus 1 and normal load (highest 1-minute load 43.71 on 64 cores), Harbor's oracle included; each of the 8 negatives failed where its expect_failed names. Native alone scored 1 on 5 of them (no-customer-staging-model, null-extra-column, orders-staging-hard-coded, profile-name-wrong, profile-schema-main-models-configured); the added layer scores each 0. Harbor's oracle runs the base solve.sh; the witness is the validated reference submission. New since the first record: profile-name-wrong and profile-schema-main-models-configured (0, profile rule), orders-staging-hard-coded (0, declared_reads) and orders-source-renamed (another source name, still through source(); 1). Each negative names the failure it targets (expect_failed in its case.json: a deliverable, a workflow model, or a checks.py item such as project_rules:<rule>; run_cases.py 584fc8e2a487), and counts only when it fails there, at normal load, without a timeout or verifier error (our review, 2026-11-25). Since C3 (2026-12-02) the verifier has 1 more case than the recorded run; C3 says which and why.

## C2 (E1)

LAYOUT 3.2 step 4 / 4.3 generic change (our review, 2026-12-01: add it to each set as our review does): every next-v2 instruction carries the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access.", _tools/deps-sentence.txt). The sentence is added as its own paragraph at the end of the profile setup section (after line 53 of the base instruction); evidence/instruction/e1.json gives the line and the before and after sha256. The instruction never mentioned dbt deps, so no line is replaced. Instruction-only: the verifier does not read instruction.md, and the oracle is unaffected.

## C3 (V2)

Group-4 negatives for the C flags of our review's review-rules pass (notes/deb__dbt-customer-risk-scoring.md; our review, 2026-12-02 08:23Z: add them under group 4, no ruling needed; research/review-rules-deep/rulings-20261202-c.md, message 3). Each is a form native rejects and the port rejects too, which no case exercised: counts-null-without-orders (customers without orders keep the LEFT JOIN's NULL counts (no COALESCE), so their risk_score is NULL too; expect_failed native, deliverables:customer_risk_scores: self-test reward 0, native 0.0). Cases only: the verifier's rules, its other cases and the tree are unchanged; make_cases.py regenerated every existing case byte for byte. One self-test run, not a record (sanity_pilot.sh, one container, on a pilot of this set, image next-v2-deb-base-8d2b889261b3 (x86_64 build)): the oracle 1 (evidence/verifier/c-negatives.json). The cases run as extra groups of the final re-check on the current pilot.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-503dc948ceeb76ec`; archive `deb__dbt-customer-risk-scoring--next-v2-503dc948ceeb76ec.tar.gz` (sha256 8f24cf79ba42). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 91208441fb60, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 3c01cf98b099), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-f8b5f7ee480f959a`; archive `deb__dbt-customer-risk-scoring--next-v2-f8b5f7ee480f959a.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/checks.py` |
| v2.1-4 | V2 | `tests/next-v2/expected/customer_risk_scores__as_of_analysis_date.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/checks.py`: the staging rule's line citation now points at the lines it quotes (L87-91); no verdict changes.

The staging rule cited lines 85-89, two lines above the sentences it quotes, because the instruction gained two lines above them (lines 53-54: a blank line and the sentence that the dbt packages are installed and there is no network access). It now cites lines 87-91. Only the line numbers change: the rule, its check and every verdict stay the same.

### v2.1-4 (V2)

`tests/next-v2/expected/customer_risk_scores__as_of_analysis_date.jsonl` (new): customer_risk_scores' reference rows with the risk counts, score and tier from the orders placed up to the analysis date, 2024-12-01.

L29 sets 2024-12-01 as the analysis date ("as the reference date"), and the orders run until 2026-01-07, but no line says whether the risk counts (L66-L68, L98-L100) stop at that date. The reference counts every order. Counting only the orders placed up to the analysis date is also a reasonable reading of L29, and the original tests accept it: 99 orders fall after the date (43 unpaid, 8 returned, 2 with a chargeback), which lowers 12 customers' counts and scores and moves 5 of them to a lower tier (L78-L81). This file is that reading.

### v2.1-5 (V2)

`tests/next-v2/task.json`: customer_risk_scores also accepts the risk counts, score and tier computed as of the analysis date, 2024-12-01 (orders placed up to that day); the reference passes as before.

customer_risk_scores now accepts the risk counts, score and tier either over every order (the reference, tried first, passes as before) or over the orders placed up to the analysis date of L29. An answer that applies the date to some counts and not to others, or keeps the all-orders tier beside the as-of score, is still rejected.
