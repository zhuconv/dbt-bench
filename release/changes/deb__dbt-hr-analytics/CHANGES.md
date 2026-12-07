# Changes in next-v2: deb__dbt-hr-analytics

Base: original original-48e8b58700e8ca2f (tree 48e8b58700e8). change.json sha256 98f795efa071. v2.1: task version `next-v2-8ce85e52488716dd`, archive `deb__dbt-hr-analytics--next-v2-8ce85e52488716dd.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | E1 | instruction.md |
| C7 | T2 | solution/ |
| C8 | T1, T2, D1 | instruction.md, solution/ |
| C10 | T1 | instruction.md |
| C9 | V2 | verifier |

## C1 (T1)

total_annual_comp: literal SALARY+ANNUAL vs gold (ANNUAL x1 + MONTHLY x12, else 0) differ in 79 cells; gold reading written.

## C2 (T1)

hourly_rate: largest HOURLY amount (gold MAX); differs from SUM in 1 cell.

## C3 (T1)

Warehouse productivity: NULL warehouse orders left out (12 rows + 6 trend cells) and shipments counted per order (60 cells); gold readings written.

## C4 (T1)

Department manager_name only for ACTIVE managers (1 cell); gold reading written.

## C5 (T1)

Manager effectiveness: ACTIVE manager record for department/position (2+2 cells), ACTIVE direct reports for tenure (16) and comp (2), 0 when none; gold readings written.

## C6 (E1)

'Install dependencies: dbt deps' replaced by the canonical deps sentence (LAYOUT 3.2/4.3).

## C7 (T2)

echo $DB_TYPE is the first command.

### Replaced reference (C7, T2): the original solution

- **What:** `solution/solve.sh` (62d917e45ef9); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-hr-analytics/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:int_hr__manager_spans, deliverables:mart_manager_effectiveness, deliverables:mart_org_structure).
  - `retail_intermediate.int_hr__manager_spans`: 12 of 40 gold rows differ (12 cells; the original has 40 rows).
    - manager_id = "00492a95-500b-43f8-9ccd-de547e94c599": `total_team_size` is 5 in the original, 184 in gold.
  - `retail_marts.mart_org_structure`: 11 of 163 gold rows differ (11 cells; the original has 163 rows).
    - employee_id = "00492a95-500b-43f8-9ccd-de547e94c599": `total_team_size` is 5 in the original, 184 in gold.
  - `retail_marts.mart_manager_effectiveness`: 12 of 40 gold rows differ (12 cells; the original has 40 rows).
    - manager_id = "00492a95-500b-43f8-9ccd-de547e94c599": `total_team_size` is 5 in the original, 184 in gold.
- **Problem:** `original/solution/solve.sh` L13-14: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake environment block (L6-10); the instruction asks for `echo $DB_TYPE` before any code is written
- **Why not used:** contradicts instruction.md L244: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Reference dbt projects exist at `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` for inspection only. Write your dbt project at `/app/dbt_project` — outputs in the reference directories are not graded.".

## C8 (T1, T2, D1)

R6 total_team_size, option A, staged on 2026-11-25 and pending a decision (our decision log, "Pending a decision" (a); our review recommends following the explicit text, and the verifier port follows it). The text says "count of all employees in hierarchy under this manager, including indirect reports", but the reference counted direct reports only (total_team_size = direct_reports on all 40 managers). L122-123 now add "every employee reached by following employees.manager_id down from the manager, any status", and solve.sh computes that closure (a recursive CTE with a depth guard). Values change in 12 int_hr__manager_spans, 11 mart_org_structure and 12 mart_manager_effectiveness cells; the largest team goes from 5 to 184. Every other cell is unchanged. It is the audit derivation's own employee-graph closure. If option B is chosen, C8 is reverted (variant-r6/ vs the backups) and the port's total_team_size goes back to direct reports. Final (our decision, 2026-12-01: option A; our decision log L13 (1)): the old gold's total_team_size equals direct_reports on all 40 managers, so it does not count the indirect reports the column names. Gold change (D1): 12 int_hr__manager_spans, 11 mart_org_structure and 12 mart_manager_effectiveness cells; the new values equal an independent closure over the derivation's staging rows (evidence/r6-team-size.json); the port's negative team-size-direct-only.

### Replaced reference (C8, T1, T2, D1): the original solution

- **What:** `solution/solve.sh` (62d917e45ef9); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-hr-analytics/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:int_hr__manager_spans, deliverables:mart_manager_effectiveness, deliverables:mart_org_structure).
  - `retail_intermediate.int_hr__manager_spans`: 12 of 40 gold rows differ (12 cells; the original has 40 rows).
    - manager_id = "00492a95-500b-43f8-9ccd-de547e94c599": `total_team_size` is 5 in the original, 184 in gold.
  - `retail_marts.mart_org_structure`: 11 of 163 gold rows differ (11 cells; the original has 163 rows).
    - employee_id = "00492a95-500b-43f8-9ccd-de547e94c599": `total_team_size` is 5 in the original, 184 in gold.
  - `retail_marts.mart_manager_effectiveness`: 12 of 40 gold rows differ (12 cells; the original has 40 rows).
    - manager_id = "00492a95-500b-43f8-9ccd-de547e94c599": `total_team_size` is 5 in the original, 184 in gold.
- **Problem:** `original/solution/solve.sh` L338-345: team_sizes joins hierarchy rows that share the manager (h2.manager_id = h1.manager_id), so it counts the manager's direct reports again, not the employees below them
- **Problem:** `original/solution/solve.sh` L352: total_team_size = COALESCE(team size, direct_reports): equal to direct_reports on all 40 managers (largest 5, where the closure reaches 184)
- **Why not used:** evidence beyond the text: The original instruction's own line for the column (its L122) reads "- total_team_size (count of all employees in hierarchy under this manager, including indirect reports)", so the rule is the original's; change C8 appended the closure wording to that line, which is why the shipped line reads differently. The old gold's total_team_size equals direct_reports on all 40 managers, so it does not count the indirect reports the column names ("including indirect reports"). The new values equal an independent closure over the derivation's staging rows (evidence/r6-team-size.json); 12 int_hr__manager_spans, 11 mart_org_structure and 12 mart_manager_effectiveness cells change, nothing else. Our decision of 2026-12-01: option A is final; our decision log L13 (1)..

## C10 (T1)

R8 (our review, 2026-12-01; gold stays, T1 default): L186 (base L180) extended on the same line: "the data's CONTRACT and TEMPORARY values are not CONTRACTOR, so they count in none of the three columns and not in total_employees". The data's employment types are FULL_TIME 47, PART_TIME 49, CONTRACT 43 and TEMPORARY 48 (no CONTRACTOR, no INTERN; L24 lists FULL_TIME, PART_TIME, CONTRACTOR and INTERN). Gold (the reference and the audit: "No CONTRACT->CONTRACTOR normalization invented") reads L186 literally: contractors is 0 and total_employees counts FULL_TIME and PART_TIME (L28, L192). No value changes; the port keeps the negative contract-as-contractor (48 cells).

## C9 (V2)

Verifier port (PORTING.md) from the phase-2 audit validation/deb/dbt-hr-analytics/audit_phase2_v1 (its six audit files, kind 'hr', with the engine shared_projects/test-orders-hr-v1/orders_hr_audit_v4.py and the source inspector), each file's sha256 checked against contract.yaml code_refs (port.json ported_from). Expected rows: derive.py runs the audit's derive_hr() over the start database and checks that it reproduces the audit's recorded run (verifier/audited.json: 18 relations and 8 sources). The audit's ambiguity notes list rows in source order, which the live database returns in another order, so their digest compares lists unordered (build-1 failed on it; shuffled and reversed replays give identical deliverables). derive.py then applies the change set's readings C1, C4 and C5 (100 cells against the audit); the audit already read C2 and C3 as written. The rulings of 2026-12-01: R6 option A is final (our decision; C8, a gold change with its original_reference), so total_team_size is the closure over employees.manager_id (L122-123), negative team-size-direct-only; and for R8 gold stays (our review): L186 now says that the data's CONTRACT and TEMPORARY values are not CONTRACTOR (C10), so contractors is 0 and total_employees counts FULL_TIME and PART_TIME (L28, L192), as the reference and the audit read it; the negative contract-as-contractor tests the other reading (48 cells). NULL or 0 (L227-228): the audit required NULL; the port also accepts 0, one choice per table (our review, 2026-12-01), through expected_alternatives: for the one division by zero (avg_comp_per_employee of the department with total_employees 0) and for mart_workforce_trends' two months without warehouse rows, where total_orders_processed, orders_per_employee and revenue_per_employee are all NULL or all 0 (six cells; a mix is the negative orders-sum-as-0-only); stated NULLs and stated 0s keep one value. Deliverables: the 18 models, the staging and intermediate ones views in retail_staging and retail_intermediate and the marts tables in retail_marts (L53-56, L72-73, L107, L152), with their required columns (extra columns allowed) and keys not NULL. Types per our review's type ruling: the instruction declares only position_level (VARCHAR, L30); otherwise values only (text any string type, dates DATE, timestamps TIMESTAMP, numbers any numeric type), the counts and 1/0 flags integral. The model paths are not checked (the instruction names no model file), and the schemas and materializations are judged as built. The rebuild runs deps, then the 18 models with their ancestors, once (the instruction promises no rerun), with the project's own profile in /app/dbt_project. checks.py holds the profile name hr_analytics (L266) and path (L270), the sources hr and orders through source() (L68-69), the eight sources declared in models/staging/_sources.yml (L68), and every read through source() or ref() (L69, L238-239). Dropped: echo $DB_TYPE first and the backend check (DB_TYPE is pinned), DBT_PROFILES_DIR in the agent's shell, deps before run (C6, L64), and unknown outcomes. The wall-clock column mart_employee_master.last_updated_at (CURRENT_TIMESTAMP, L165) is excluded (our review's rule). 65 cases plus the oracle, all as expected: the witness, 10 equivalents and 54 negatives (orders-sum-as-0-only became a negative on 2026-12-01); 37 of the cases port the audit's native case proofs (36 negatives, 1 equivalent). Not ported: late-echo and skip-dependencies (DB_TYPE is pinned; the packages are installed), wrong-update-timestamp (the wall-clock column), and original-control and R-department-manager (reversed by C1 and C4). Every negative names its expected failure (case.json expect_failed). old-model-ref-bypass applies the audit's bypass after the build and reruns the changed model with its descendants, as an agent's edit after a first build would: applied before the first build, the bypassed model could run before the view it reads existed, and the submission's own run failed (probe-1; probe-2 shows the fixed case). The recorded run, cases-3 on build-5 with 5 jobs, was at normal load (run_cases.py rules; max 1-minute load 26.31 on 64 cores). The previous record, cases-1 on build-3, predates the rulings of 2026-12-01. cases-2 on build-4 (65 cases plus the oracle, all as expected) was superseded the same day: an empty submission leaves no /app/dbt_project, and build-4's package ended its rebuild in a verifier error there (nop-1). Our review ruled that hr be re-recorded whole on build-5, whose package records a missing project directory as a failed rebuild, so that the record and its nop leg (C8) name one package. 2026-12-02 (the deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7): 4 new negatives, contractors-null-when-none, flags-as-text, master-null-employee-id, tenure-years-all-null, for C flags (forms native and the port both reject that no case exercised); the port itself is unchanged. They run as extra groups in the re-check on its current pilot, and that run is their record (our decision log, 2026-12-02 fifth batch). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-hr-analytics/pilot (port-record.json 12a704f290ff), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, from the lanes that ran them (the oracle in g1; the shared nop group left out): 70 cases, every one as expected at normal load (highest 1-minute load 58.76 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-hr-analytics/build-5 and out/verifier-pilot/deb__dbt-hr-analytics/cases-3/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-13e25c4a05395af4`; archive `deb__dbt-hr-analytics--next-v2-13e25c4a05395af4.tar.gz` (sha256 e0f8f40e3b6d). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot` (port record sha256 12a704f290ff, verifier `next-v2-verifier-a32771c7829d`): 36 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 b5bf0d88d853), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-8ce85e52488716dd`; archive `deb__dbt-hr-analytics--next-v2-8ce85e52488716dd.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 6 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |
| v2.1-5 | V2 | `tests/next-v2/expected/mart_department_capacity__counted_employees.jsonl` |
| v2.1-6 | V2 | `tests/next-v2/expected/mart_department_capacity__counted_employees_as_0.jsonl` |
| v2.1-7 | V2 | `tests/next-v2/expected/mart_department_capacity__counted_employees_comp_0.jsonl` |
| v2.1-8 | V2 | `tests/next-v2/expected/mart_department_capacity__counted_employees_payroll_0.jsonl` |
| v2.1-9 | V2 | `tests/next-v2/expected/mart_workforce_trends.as_0.R.jsonl` |
| v2.1-10 | V2 | `tests/next-v2/expected/mart_workforce_trends.as_0.TO.jsonl` |
| v2.1-11 | V2 | `tests/next-v2/task.json` |
| v2.1-12 | V2 | `tests/next-v2/task.json` |
| v2.1-13 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-2 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-3 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-4 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-5 (V2)

`tests/next-v2/expected/mart_department_capacity__counted_employees.jsonl` (new): mart_department_capacity with tenure, payroll and per-employee comp over the employees total_employees counts; NULL for a department with none.

L187 names avg_tenure_years without saying over whom, and L188 sums total_annual_comp without a population, while L186 keeps CONTRACT and TEMPORARY employees out of total_employees and L189 divides the payroll by total_employees. The reference takes all ACTIVE employees of the department; taking only the employees that total_employees counts is as reasonable a reading, and this file accepts it, with one population for the three columns.

### v2.1-6 (V2)

`tests/next-v2/expected/mart_department_capacity__counted_employees_as_0.jsonl` (new): the same reading with total_annual_payroll and avg_comp_per_employee 0 for a department with no counted employee.

For a department with no counted employee the payroll is an empty sum and avg_comp_per_employee a division by zero, which L227-L228 leave to the answer as NULL or 0. This file takes 0 for both; avg_tenure_years, an average of no values, stays NULL.

### v2.1-7 (V2)

`tests/next-v2/expected/mart_department_capacity__counted_employees_comp_0.jsonl` (new): the counted-employees reading with total_annual_payroll NULL and avg_comp_per_employee 0 for a department with no counted employee.

The other combination of the two independent choices (L227-L228): the empty payroll sum left NULL and the division by zero given as 0.

### v2.1-8 (V2)

`tests/next-v2/expected/mart_department_capacity__counted_employees_payroll_0.jsonl` (new): the counted-employees reading with total_annual_payroll 0 and avg_comp_per_employee NULL for a department with no counted employee.

For a department with no counted employee the payroll is an empty sum and avg_comp_per_employee a division by zero, and L227-L228 leave each to the answer as NULL or 0. The payroll is a sum and the per-employee comp a ratio, so the two choices are independent. This file is payroll 0 with a NULL ratio, the form the reference itself has for that department.

### v2.1-9 (V2)

`tests/next-v2/expected/mart_workforce_trends.as_0.R.jsonl` (new): mart_workforce_trends with total_orders_processed and orders_per_employee NULL and revenue_per_employee 0 in the months without warehouse rows.

The reverse of the other new file: in the months without warehouse productivity rows, NULL for the two order columns, which share one sum, and 0 for revenue_per_employee, which comes from another (L216-L217, L227-L228). This file accepts that answer.

### v2.1-10 (V2)

`tests/next-v2/expected/mart_workforce_trends.as_0.TO.jsonl` (new): mart_workforce_trends with total_orders_processed and orders_per_employee 0 and revenue_per_employee NULL in the months without warehouse rows.

In 2025-12 and 2026-01 there are no warehouse productivity rows, so total_orders_processed (L216, summed across warehouses) and revenue_per_employee (L217) come from empty sums, and L227-L228 leave NULL or 0 to the answer. The two order columns come from one sum and revenue_per_employee from another, so 0 for the orders with NULL revenue is a reasonable answer; this file accepts it.

### v2.1-11 (V2)

`tests/next-v2/task.json`: mart_workforce_trends also accepts (0, 0, NULL) and (NULL, NULL, 0) for (total_orders_processed, orders_per_employee, revenue_per_employee) in the months without warehouse rows; (0, NULL, NULL) is still rejected.

In the months without warehouse productivity rows, mart_workforce_trends accepted one NULL-or-0 choice for all three columns: all NULL, as in the reference, or all 0. It now also accepts 0 for total_orders_processed and orders_per_employee with NULL revenue_per_employee, and the reverse. The two order columns still take one choice together: 0 orders with a NULL orders_per_employee, from the same sum, is still rejected, as is a choice that differs between the two months.

### v2.1-12 (V2)

`tests/next-v2/task.json`: mart_department_capacity also accepts avg_tenure_years, total_annual_payroll and avg_comp_per_employee over the employees total_employees counts (FULL_TIME, PART_TIME, CONTRACTOR); mixing the two populations is still rejected.

mart_department_capacity accepted avg_tenure_years, total_annual_payroll and avg_comp_per_employee over all ACTIVE employees of the department only. It now also accepts the three over the employees that total_employees counts, all three on that population, with both NULL or both 0 for the payroll and the per-employee comp of a department that has none of them. A mix of the two populations across the three columns and a tenure of 0 are still rejected.

### v2.1-13 (V2)

`tests/next-v2/task.json`: in the counted-employees reading of mart_department_capacity, total_annual_payroll and avg_comp_per_employee of a department with no counted employee may each be NULL or 0; avg_tenure_years stays NULL.

For the counted-employees reading, the payroll and the per-employee comp of a department with no counted employee now take NULL or 0 independently, so all four combinations pass. avg_tenure_years stays NULL only: an average over no one is neither an empty sum nor a count. A tenure of 0 and a mix of the two populations across the three columns are still rejected.
