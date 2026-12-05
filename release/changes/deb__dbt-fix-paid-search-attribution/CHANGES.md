# Changes in next-v2: deb__dbt-fix-paid-search-attribution

Base: original original-b306c420be46c656 (tree b306c420be46). change.json sha256 882b543a98fd. v2.1: task version `next-v2-07b6be01eae636c1`, archive `deb__dbt-fix-paid-search-attribution--next-v2-07b6be01eae636c1.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | E1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | T1 | instruction.md |
| C7 | T2, D1 | solution/ |
| C9 | T1 | instruction.md |
| C8 | V2 | verifier |

## C1 (T1)

/app/dbt_transforms does not exist (our review scan); the reference project is /app/dbt_models_duckdb (3 places).

## C2 (E1)

LAYOUT 3.2/4.3 generic change: the canonical deps sentence ("The dbt packages this project uses are already installed, and there is no network access."). Instruction-only; the oracle is unaffected.

## C3 (T1)

channel/medium/campaign are the utm fields after the replacements (no grouping), and the table covers every channel (gold 2427 rows; cpc only 427). Gold readings.

## C4 (T1)

is_converted is text with six encodings; 'true', '1', 'Y' are converted, as DuckDB reads is_converted = true (literal 'true' only: 78 instead of 156 conversions, 71 rows). Gold reading.

## C5 (T1)

The printed generate_schema_name macro renders an undefined default_schema (empty schema; the tip command fails with "zero-length delimited identifier"); the line {%- set default_schema = target.schema -%} is added, as in gold's macro.

## C6 (T1)

The start DB already has schema ANALYTICS; with schema='analytics' every rerun fails with 'dbt found an approximate match' (gold's own rerun: post-agent rc 1), against the text's promise that the dbt run succeeds. Sentence: configure schema='ANALYTICS'.

## C7 (T2, D1)

Verdict T2: new reference written blind from the instruction and inputs; schema 'ANALYTICS' (C6) instead of the solver's relation-listing macro copy; gold's NUMERIC(12,2)/NUMERIC(10,4); counts INTEGER as declared where gold has BIGINT (2 columns, values unchanged). No gold type change is left: under our review's type ruling (our decision log, 2026-11-25, "Declared types" and "(e) typed repairs settled by the type ruling"), INTEGER is any integer type, so gold's BIGINT passes too, and NUMERIC (the bare SQL type name) is any DECIMAL, so gold's NUMERIC(12,2) / NUMERIC(10,4) pass; the reference's INTEGER is kept, not reverted (evidence/type-ruling.json). Rerun rc 0. echo $DB_TYPE is the first command; no dbt deps (packages are preinstalled local entries). No clock: the scan's current_date hit is a SQL comment in solve.sh ("the 90-day window is anchored on the data, not on CURRENT_DATE"); the window is MAX(session_start) minus 90 days as the instruction says, so no compared output reads the clock and no pin is needed.

### Replaced reference (C7, T2, D1): the original solution

- **What:** `solution/solve.sh` (871bd9ef9d28); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-fix-paid-search-attribution/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (checks, rebuild, workflow:rpt_paid_search_attribution_fixed).
  - Its rows equal gold. It is replaced for a rule the instruction states (quoted below), which the port fails it on: checks, rebuild, workflow:rpt_paid_search_attribution_fixed.
- **Problem:** `original/solution/solve.sh` L155-161: the model's config() sets schema='analytics' (lowercase): the start database already has the schema ANALYTICS, so the first `dbt run` of the model succeeds and the stated rerun fails with dbt's "found an approximate match" (the port's rebuild: its third command, `dbt run --select rpt_paid_search_attribution_fixed`, exits 1)
- **Problem:** `original/solution/solve.sh` L85-94: generate_schema_name is written with its branches the other way round (`is none` first), not as the printed macro the instruction says to overwrite the file with; the logic is the same, the code is not (the port's schema_macro compares the code, whitespace aside)
- **Why not used:** contradicts instruction.md L49: "By default, dbt concatenates the profile's default schema with any custom schema (e.g., producing `main_analytics` instead of `analytics`). You **must** override the `generate_schema_name` macro so that your model materializes in exactly the `analytics` schema. Create the file `macros/utils/generate_schema_name.sql` (overwriting any existing one) with:"; contradicts instruction.md L64: "The start database already has this schema, spelled `ANALYTICS`. dbt matches relation names case-sensitively, so with `schema='analytics'` only the first `dbt run` of the model succeeds, and every later run fails with "dbt found an approximate match". Configure the model with `schema='ANALYTICS'`; DuckDB resolves `analytics.rpt_paid_search_attribution_fixed` to the same table."; contradicts instruction.md L68: "- Running `dbt run --select rpt_paid_search_attribution_fixed` succeeds and creates `analytics.rpt_paid_search_attribution_fixed`.".

## C9 (T1)

Empty sums (2026-12-02; the deep review-rules pass, flag D1; our review's R4 sentence, decisions.md 2026-12-02 fifth batch): L21 now ends "A group with no converted session has `conversions` 0, not NULL." and L22 "`attributed_revenue` is 0.00, not NULL, when nothing is attributed." The text gave the sums only. Native's expected rows build them as SUM(CASE ... ELSE 0 END) and COALESCE(SUM(...), 0) (test_outputs.py L517-518), so the NULL an empty SUM gives fails native (revenue-null: native 0); gold has attributed_revenue 0 in all 2427 rows and conversions 0 in 2286. Gold's reading (T1 default); no gold value changes. Appended to the two lines, so no line number moves. Negatives conversions-null and revenue-null.

## C8 (V2)

Verifier port (PORTING.md) from the phase-2 audit audit_phase2_v1 (policy-v1.json, expected_v1.py, audit_v1.py and workflow_v1.py, kind 'paid'; collect_v3.py and run_audit_v3.py), each file's sha256 checked against contract.yaml. Expected rows come from the audit's own derivation (expected_v1.py, unchanged) over the start database's RAW_GA.SESSIONS and RAW_GA.EVENTS, whose two projections equal the audited capture row for row (verifier/audited_raw.json, from paid-original-input-v1.json cf1e1dee...); derive.py also recomputes the rows itself and asserts they are the audit's. rpt_paid_search_attribution_fixed: a TABLE in ANALYTICS from models/marts/marketing/rpt_paid_search_attribution_fixed.sql (L6, L64, L67), key date/channel/medium/campaign, the 8 columns non-NULL, extra columns allowed. Types per our review's type ruling (our decision log, 2026-11-25, "Declared types"): DATE, any string type, any integer type, and any DECIMAL for revenue and rate (NUMERIC is the bare SQL type name; DOUBLE fails, where the audit accepted it); their 2 and 4 decimals are prose, a value rule (round_places, the tie rule; no value is halfway here). The rebuild runs deps, the model with its ancestors, then the stated `dbt run --select rpt_paid_search_attribution_fixed` again (L68, PORTING rule 6), with the project's own profile. checks.py holds the workflow rules the instruction states, each citing its line: the printed generate_schema_name macro in macros/utils/generate_schema_name.sql (L49, whitespace aside; the audit's rule held with nothing done), schema='ANALYTICS' (L64), the profile name and path (L38, the verifier package's profile rule, with "path" since 2026-12-01), no clock function in the model's lineage of project models (L18, sql_forbidden), and the revenue read from stg_ga__events (L22; the data has no purchase event, so the values cannot show it). Both lineage checks read each ancestor's compiled SQL from the newest rebuild command that compiled it (the package's project_rules._manifest, af2b99340265; since 2026-12-01 in place of checks.py's own built_manifest, our review's request): the rebuild ends with the stated rerun of the mart alone (L68), whose target/manifest.json holds no compiled SQL for the ancestors. cases-1 on build-3 found the gap: the equivalent revenue-via-helper-model scored 0 on revenue_source (out/verifier-pilot/deb__dbt-fix-paid-search-attribution/cases-1.NOT-RECORDED.txt); our review accepted the fix and asked our review for the same rule in the package, which this record uses. 42 cases plus the oracle, all as expected: the witness, 10 equivalents, the 13 mutated old mechanical cases ported as old-* (case.json fetched in the original validation runs, sha256 in port.json ported_from.old_cases; the unmutated one is the witness), and 18 port negatives, among them clock-in-helper-model (a clock call in an ancestor model). Every negative names its expected failure (case.json expect_failed). The recorded run, cases-4 on build-5 with 5 jobs, was at normal load (run_cases.py rules; max 1-minute load 40.2 on 64 cores). The previous record, cases-3 on build-4, used checks.py's own manifest and path checks; cases-2 on build-4 (43/43 as expected) ran at high load (70.97) and is not recorded (out/verifier-pilot/deb__dbt-fix-paid-search-attribution/cases-2.NOT-RECORDED.txt).
2026-12-02 (the deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7; rulings in decisions.md 2026-12-02, third batch (2) and fifth batch; evidence/review-2026-12-02.json): sessions and conversions now take INTEGER, BIGINT, UINTEGER or UBIGINT, the types native's check passes (test_outputs.py L275-282; flag B1: HUGEINT, SMALLINT and TINYINT passed the port and failed native), with the negative conversions-hugeint; conversion_rate's tie rule is recorded with no change (flag A2: native ROUNDs a DECIMAL half away from zero, L522-526, and the data has no exact half); the empty-sum sentence C9 with conversions-null; C1 attribution-date-timestamp and C2 sessions-double. This port's record is the re-check's new pilot and run (decisions.md 2026-12-02, the review process); the pilot and cases summary above are its 2026-12-01 record, before these changes. Check run, not a record: out/review-fixes/deb__dbt-fix-paid-search-attribution/run-1. Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-fix-paid-search-attribution/pilot-2 (port-record.json d8bdd96958db), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, g6, from the lanes that ran them (the oracle in g1; the shared nop group left out): 47 cases, every one as expected at normal load (highest 1-minute load 51.1 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-fix-paid-search-attribution/build-5 and out/verifier-pilot/deb__dbt-fix-paid-search-attribution/cases-4/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-9b6cea39cc463241`; archive `deb__dbt-fix-paid-search-attribution--next-v2-9b6cea39cc463241.tar.gz` (sha256 671b3bc7d82c). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before); `allow_internet = true` removed under `[environment]`: the task uses DuckDB only and needs no network; deploy sets network_mode (tools/deploy_task.py, LAYOUT 3.3), which an allow_internet flag would only contradict.
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 31f84a1527ba). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 d8bdd96958db, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 1089183d734a), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-07b6be01eae636c1`; archive `deb__dbt-fix-paid-search-attribution--next-v2-07b6be01eae636c1.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/task.json` |
| v2.1-4 | V2 | `tests/next-v2/checks.py` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/task.json`: the profile may also be in ~/.dbt/profiles.yml when the project has none; the project's own file still comes first.

The instruction asks for a profiles.yml but leaves its place open, so the verifier now also finds the profile in dbt's home location (~/.dbt/profiles.yml) when the project has none. A profiles.yml in the project still comes first, and the profile's name, type, path and schema rules are unchanged.

### v2.1-4 (V2)

`tests/next-v2/checks.py`: no_clock bans clock functions in the filter and join predicates of the model's own lineage instead of anywhere in its SQL.

Line 18 asks for a window relative to the most recent session date rather than CURRENT_DATE. The rule banned any clock function anywhere in the model's lineage, so an extra load-time column such as current_timestamp as loaded_at failed although the window and the values follow line 18. A clock is now banned where it limits the data: in a WHERE, HAVING or QUALIFY clause, a join condition or an aggregate filter of the model's own lineage. A clock in the window filter, in a helper model's filter or in a join condition still fails.
