# Changes in next-v2: ade__ade-bench-airbnb005

Base: original original-96a808223fa49807 (tree 96a808223fa4). change.json sha256 b5f90670ba9f. v2.1: task version `next-v2-452e38718da7c7f2`, archive `ade__ade-bench-airbnb005--next-v2-452e38718da7c7f2.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | V2 | verifier/port.json, verifier/cases/nps-unrounded |
| C3 | V2 | verifier/port.json |
| C4 | T1 | instruction.md |

## C1 (V2)

Port of the validated airbnb-v1 audit (derive_phase3_v2.py, table_checks_phase3_v1.py and airbnb_phase3_audit_v2.py with policy-v2.json, and workflow.py per model) to the next-v2 added layer. derive.py computes the expected rows from the start DB raw tables, with the audited arithmetic unchanged. NPS scores are exact and declare round_places per the audit precision policy (our review rounding rule). Materializations as models/schema.yml states them (table at lines 9, 23, 36, 47 and 63, incremental at line 85). Deliverables: daily_agg_nps_reviews, listing_agg_nps_reviews. New negative case daily-as-view (verifier/cases): the daily aggregate as a view, where the instruction asks for tables (instruction.md line 1). The old cases, the shipped oracle and the new case all score as expected. Re-recorded with named failures (verifier/case-expectations.json) at normal load. The 2026-12-02 review-rules fixes are entry C2 (port.json and new cases). Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json c5b3790aaeaf (plan 766b2ffb79f2), groups g1 (lane A3), g2 (lane A4): 4 cases with the oracle, all as expected at normal load (highest 1-min load 41.27 on 64 cores), image next-v2-ade-airbnb005-52d9341f950f (x86_64 build). The previous record (cases-summary-1.json f184fd5dc76c, cases-summary-2.json 003c7fdbc540, port-record.json 379594276a30) is kept in out/superseded-evidence/airbnb005-rerecord-1202/. The verifier budget from the final re-check's floor table (2026-12-02) is entry C3 (port.json budget native 170 s / added 120 s).

## C2 (V2)

A1 of our review's review-rules pass (reports/2026-12-02-review-rules-deep.md 561182f34405, by the checklist research/recheck/review-rules-checklist.md 6eee60018955), under our review's 2026-12-02 group-1 ruling (R1: a port stricter than native where the text is silent matches native's tolerance, with no instruction change). Native's two tolerance tests (daily_agg_nps_reviews_equality_with_tolerance.sql and listing_agg_nps_reviews_equality_with_tolerance.sql) compare only each column's SUM and AVG within 1%, instruction.md states no rounding for the scores, and no other cell derives from a score (nps_28d comes from the 28-day counts), so R1's exception doesn't apply. The port accepted only 0- or 2-place roundings (round_places [0, 2] without or_exact), so the exact score failed the port while native accepted it. Now nps_daily, nps_28d and nps_total take round_places [0..38] with or_exact 128: any lawful rounding at 0 to 38 places, or the exact score as a float within 128 ULPs. 128 covers the float error of a percentage-difference formula ((p/n - d/n) * 100 errs by about (p+d)/(2|p-d|) <= 50/|nps| ULPs; at most 40.5 on this data, evidence/verifier/review-rules-1202.json). The new equivalent case nps-unrounded is the reference solution with round(x * 100, 0) replaced by x * 100 in both models. Package unchanged; the shipped tests/ change (port.json, so task.json). Recorded from the final re-check run on the new pilot (our review, 2026-12-02).

## C3 (V2)

Verifier budget from the final re-check's floor table (research/budget/table-20261202T1359Z.md; our review's rule of 2026-12-02 applied again on the re-check's own times, and our review's ruling of 2026-12-02 quoted in evidence/verifier/budget.json: within the timeout the rule approves it, and there is no re-record, since no case timed out and a bigger budget can't change a finished verdict). port.json's budget goes from native 170 s + added 110 s to native 170 s + added 120 s. The rule: each side at least 3x its largest directly measured time in any normal-load run, witness or negative, on current code (native from the one-core runs; added from those runs and the recorded runs). The side below its floor was set by a stall in the re-check, which counts (our review: IO pressure is not part of normal load): added: daily-as-view at 39.4 s (out/recheck/ade__ade-bench-airbnb005/g1/summary.json, run 20261202T121316Z-2277489; its budget-run maximum 17.1 s), 1-min load 38.87, IO pressure (full avg10 max) 35.65%. Floors: native 3 x 14.1 -> 50 s (daily-as-view), added 3 x 39.4 -> 120 s (daily-as-view); ROOM 290 s (300 s timeout - 10). Each side goes to max(current, floor), within ROOM (rule 'raise'). The budget gives native 170 s (12.06x) and added 120 s (3.05x). Package and timeout unchanged; the shipped tests (task.json's budget) change. Re-assembled and piloted by our review: the oracle and the slowest case at one CPU under the new budget (re-check record).

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 5594e67005c6 to 723640c7c876; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-476b7cb3e9c0c1e9`; archive `ade__ade-bench-airbnb005--next-v2-476b7cb3e9c0c1e9.tar.gz` (sha256 c745d1f36be7). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-airbnb005-52d9341f950f"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-airbnb005-52d9341f950f` (family `ade-airbnb005`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-4` (port record sha256 97a15e41bc54, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 1c1738906e38), recorded in the task's aarch64 image. As the verifier's rule for a second architecture requires, Python, site-packages, home and the dbt package trees equal x86_64's. Some files differ in bytes but not in content, which the release accepts for this task: the start inventory differs only in the database file's sha256 (each of its 15 relations has the same fingerprint). The 2 expected outputs are byte for byte the same.

## v2.1

Task version `next-v2-452e38718da7c7f2`; archive `ade__ade-bench-airbnb005--next-v2-452e38718da7c7f2.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/task.json` |
| v2.1-4 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/task.json`: the two NPS models may be table or incremental.

The instruction asks for tables, and an incremental model builds a table, so both NPS models may now be materialized incremental as well as table; a view still fails.

### v2.1-4 (T1)

`instruction.md` L17: a new sentence states that `daily_agg_nps_reviews`.`review_date` is a DATE or TIMESTAMP value, not text, as the reference already holds it; answers with text dates there are still rejected, now on a stated rule.

The instruction now states that daily_agg_nps_reviews.review_date is a DATE or TIMESTAMP value, not text, as the reference holds it and the verifier already required; answers with text dates there are still rejected, now on a stated rule.
