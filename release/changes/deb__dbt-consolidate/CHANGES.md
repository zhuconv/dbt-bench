# Changes in next-v2: deb__dbt-consolidate

Base: original original-c82a5f7300935e02 (tree c82a5f730093). change.json sha256 914b4a7faf50. v2.1: task version `next-v2-07cb13fa1797144e`, archive `deb__dbt-consolidate--next-v2-07cb13fa1797144e.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | E1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T2 | solution/ |
| C6 | T1 | instruction.md |
| C8 | T1 | instruction.md |
| C7 | V2 | verifier |

## C1 (T1)

The dual-backend boilerplate pointed at /app/dbt_models_duckdb|_snowflake ("the verifier only checks the project matching the live $DB_TYPE"); this task never uses them and the verifier checks the new /app/dbt_consolidate. Sentence replaced.

## C2 (T1)

The boilerplate named $DUCKDB_PATH (retail.duckdb) as the database; the profile section and the verifier use /app/consolidate.duckdb, which dbt creates. Line replaced.

## C3 (E1)

Adapted deps sentence: "Install dbt-utils package and run dbt deps" needs the network. The new project must declare dbt-utils itself, so the sentence names the preinstalled local package (/opt/dbt-bench/dbt-packages/dbt_utils-1.3.3) with its packages.yml local entry and says dbt deps works offline. The original reference (hub dbt_utils 1.2.0) scores 0 offline on the next-v2 image; with only that line made local it scores 1.

## C4 (T1)

int__ads_unified column order written (source, ad_date, clicks, impressions, views, conversions): the text lists only the staging columns. Gold puts source first; the blind solution put it last (otherwise 0 differing cells, native and audit 1 either way). Gold reading. Changed 2026-12-02 (our review's ruling (b) on the deep review-rules pass, decisions.md 2026-12-02 fourth batch): "in this order" dropped, because the sentence added an order that neither native nor the original text requires (native reads the columns by name, test_outputs.py L368-382; unified-source-last scored native 1, port 0). L99 now reads "`int__ads_unified` has these columns: `source, ad_date, clicks, impressions, views, conversions`." The column set stays; checks.py's int_column_order is gone, and unified-source-last is an equivalent.

## C5 (T2)

Verdict T2 (no reference that passes): new reference written blind from the instruction and inputs, with source moved first in the three union branches (C4). echo $DB_TYPE is the first command; local dbt-utils entry, offline dbt deps, seed, run, test.

### Replaced reference (C5, T2): the original solution

- **What:** `solution/solve.sh` (5974768aa4c4); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-consolidate/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 0.0; port verdict fail (database, rebuild, workflow:int__ads_unified, workflow:stg__ads_googleads, workflow:stg__ads_metaads, workflow:stg__ads_tiktokads).
  - `analytics.stg__ads_googleads`: 10 of 10 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "10 rows" in gold.
  - `analytics.stg__ads_metaads`: 10 of 10 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "10 rows" in gold.
  - `analytics.stg__ads_tiktokads`: 10 of 10 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "10 rows" in gold.
  - `analytics.int__ads_unified`: 30 of 30 gold rows differ (0 cells; the original has 0 rows).
    - (table): `(relation)` is "absent" in the original, "30 rows" in gold.
- **Problem:** `original/solution/solve.sh` L107-111: packages.yml declares the hub package dbt-labs/dbt_utils 1.2.0, not the preinstalled local dbt-utils 1.3.3. With only that entry made local (the preinstalled dbt_utils 1.3.3; run consol-nv2b-origlocal-oracle-1, on next-v2's deb-base image, no network), the original builds every deliverable equal to gold (evidence)
- **Problem:** `original/solution/solve.sh` L216: `dbt deps` then needs hub.getdbt.com; with no network it fails and solve.sh stops (set -e, L4), so nothing is seeded, built or tested
- **Why not used:** contradicts instruction.md L44: "dbt-utils 1.3.3 is already installed at `/opt/dbt-bench/dbt-packages/dbt_utils-1.3.3`, and there is no network access. Declare it in the new project's `packages.yml` as a local package and run `dbt deps` in the project directory (it works offline):"; fails native: Offline (next-v2 has no network), `dbt deps` (L216) cannot reach hub.getdbt.com for the hub entry dbt_utils 1.2.0 (L107-111) and raises ConnectionError; solve.sh stops under set -e and builds nothing, so native fails and every deliverable is absent (result). No reference that passes offline ships with the task, so C5 replaces it..

## C6 (T1)

Count types written: "In all four models, clicks, impressions, views, conversions are integers, as in the CSVs." The text gave none. Native compares str(value) with "10", so DOUBLE or scaled-DECIMAL counts fail it, while the phase-2 audit (without native) accepted any integral numeric; its old case decimal-counts scores native 0 on next-v2. This is gold's reading (T1 default), and no gold value changes. The port's count sql_types are an integer type; DECIMAL(p,0), which native also accepts ("10"), fails the port (case counts-decimal-scale-0; C7; decisions.md 2026-11-25, "Type words and decimal(n)"). (Corrected 2026-12-02: the sentence said the port accepts DECIMAL(p,0), which port.json, C7 and that ruling contradict; the deep review-rules pass, record item 1.)

## C8 (T1)

ad_date's type (2026-12-02; the deep review-rules pass, flag D1; our review's R4 sentence, decisions.md 2026-12-02 fifth batch): L101 now ends "`ad_date` is a DATE in all four models, as `dbt seed` loads it (ISO text `YYYY-MM-DD` also matches), not a TIMESTAMP." The text never typed ad_date (L38-40 and L80-81 name it; L101 typed only the counts). Native compares str(value) with its hardcoded "2025-12-01" (test_outputs.py L368-382, L390-391, L438), so only a DATE or its ISO text passes, and a TIMESTAMP ("2025-12-01 00:00:00") fails. Gold's type is DATE (the seeds). The port's rule (DATE, or the ISO text through its expected alternatives) is unchanged, so the sentence adds no requirement native lacks. Appended to L101, so no line number moves. Negatives ad-date-timestamp and ad-date-us-text.

## C7 (V2)

Verifier port (PORTING.md, template pendo001) from the phase-2 audit (audit_v1.py, expected_v1.py, workflow_v1.py, policy-v1.json); start_database absent. Expected rows come from the audit's own derivation over the image's three CSVs, as DATE or ISO-text dates (ad_date declares no type: values only), with the counts of any integer type: L101 says they "are integers", read as the integer family under our review's type ruling (our decision log, 2026-11-25, "Declared types"), so DECIMAL(p,0), which native accepts, fails. The four relations are compared as multisets with exact column sets; the staging models are VIEWs and the int model a TABLE. The rebuild runs deps, then build, with the project's own profile. checks.py holds the workflow rules the instruction states, each citing its line: paths, project name, the profile through the verifier package's shared rule (L55-56) plus the path (L59), local dbt_utils, seeds equal to the CSVs, the yaml files and unique test, a passing dbt test, QUALIFY ROW_NUMBER over the whole row, UNION ALL, and the C4 column order. 8 new cases (counts-decimal-scale-0 is the type ruling's negative) and the 15 old validation cases run through a wrapper over the original reference (case.json), plus the oracle, all as expected. Old decimal-counts now expects 0 (C6). Every negative names its expected failure: case.json expect_failed, and for the 15 audit cases verifier/case-expectations.json. The recorded run was at normal load (run_cases.py rules).
2026-12-02 (the deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7; our review's rulings in decisions.md 2026-12-02, fourth and fifth batches; evidence/review-2026-12-02.json): the column order is dropped (ruling (b)): checks.py's int_column_order goes, L99 names the columns without an order (C4 changed), and unified-source-last becomes an equivalent. ad_date's type is stated (C8), with ad-date-timestamp and ad-date-us-text; C2 unified-null-cell and C3 counts-double are new. port.json's ported_from.project_rules sha256 now names the installed package's project_rules.py (af2b99340265, which the re-check runs; was ef233c7978c2 of 2026-11-25). This port's record is the re-check's new pilot and run; the pilot and summary above are its 2026-12-01 record, before these changes. Check run, not a record: out/review-fixes/deb__dbt-consolidate/run-1. Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-consolidate/pilot-2 (port-record.json 3980d92f38eb), and the cases summaries are the summary.json of the groups g1, g2, from the lanes that ran them (the oracle in g1; the shared nop group left out): 28 cases, every one as expected at normal load (highest 1-minute load 51.1 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-consolidate/build-6 and out/verifier-pilot/deb__dbt-consolidate/cases-7/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-2276dbbd1d672237`; archive `deb__dbt-consolidate--next-v2-2276dbbd1d672237.tar.gz` (sha256 5d2559b19573). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-consolidate-4e85bc9ff025"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-consolidate-4e85bc9ff025` (family `deb-consolidate`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 d1bbec8b9c36). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 3980d92f38eb, verifier `next-v2-verifier-a32771c7829d`): 26 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 4fd15f817a64), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-07cb13fa1797144e`; archive `deb__dbt-consolidate--next-v2-07cb13fa1797144e.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

`tests/next-v2/checks.py`: the metaads dedup may partition by views_1 + views_2, QUALIFY may keep row_number() <= 1 or < 2, and staging.yml and int.yml are found by name under the model paths.

Lines 72-73 and 85 combine views_1 and views_2 into views and then keep one row per group of rows with identical content. A single select that partitions by ad_date, clicks, impressions, views_1 + views_2 and conversions groups the same rows, and row_number() <= 1 or < 2 are other plain ways to keep one row per group, so these forms are now accepted. Line 104 names the files staging.yml and int.yml but not their folders, and dbt reads YAML anywhere under the model paths, so each file is now found by its name there (exactly one of each). A partition by ad_date only, DISTINCT instead of QUALIFY, UNION instead of UNION ALL, a missing staging.yml and a wrong configured test still fail.
