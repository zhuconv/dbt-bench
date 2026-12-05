# Changes in next-v2: ade__ade-bench-f1003-hard

Base: original original-55083114197af02c (tree 55083114197a). change.json sha256 871b4912c92e. v2.1: task version `next-v2-a02465517a5756f3`, archive `ade__ade-bench-f1003-hard--next-v2-a02465517a5756f3.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E4 | env/clock-pin |
| C2 | V2 | verifier |
| C3 | V2 | verifier/port.json |
| C4 | T1 | instruction.md |
| C5 | E4 | env/clock-pin/README.md, env/env.json |

## C1 (E4)

Run-date dependence (our review 2026-11-25, item a). dbt runs with the wall clock pinned at 2026-11-08T12:00:00Z (our review's dbt-only LD_PRELOAD shim): the date of the qualifying record's reference runs (both reproduction trials finished 2026-11-08 UTC; f1009's clock capture reads current_date 2026-11-08, Etc/UTC). Only processes started through dbt see the pinned date.

## C2 (V2)

Port of the validated f1-other-v1 audit (check.py b04077ec2dff, derive_expected.py 6cf8f4c24c96, workflow as in check.py) to the next-v2 added layer. The answer is analysis__answer, one VARCHAR column 'answer', keyed and non-null. derive.py computes the tied top-N models from the start DB's raw tables with the audited code unchanged, and its metrics equal the audit's expected.json. Exactly two answer sets are accepted, by our review's decision of 2026-11-25 (T1 default). One is the audit's 3 rows: most_retirements, most_wins, oldest_race_winners_in_modern_era. The other is those 3 plus the given most_fastest_laps, the upstream oracle's answer. The instruction supports both and native accepts both. No gold, native test or instruction changes. Everything scores as expected: the old cases, the shipped oracle, and the new cases (both sets as witnesses; as negatives, a wrong 4th, a stable model, wrong names, duplicates and nulls). Re-recorded with named failures (verifier/case-expectations.json) at normal load. The verifier budget from the final re-check's floor table (2026-12-02) is entry C3 (port.json budget native 80 s / added 210 s).

## C3 (V2)

Verifier budget from the final re-check's floor table (research/budget/table-20261202T1359Z.md; our review's rule of 2026-12-02 applied again on the re-check's own times, and our review's ruling of 2026-12-02 quoted in evidence/verifier/budget.json: within the timeout the rule approves it, and there is no re-record, since no case timed out and a bigger budget can't change a finished verdict). port.json's budget goes from native 170 s + added 110 s to native 80 s + added 210 s. The rule: each side at least 3x its largest directly measured time in any normal-load run, witness or negative, on current code (native from the one-core runs; added from those runs and the recorded runs). The side below its floor was set by a stall in the re-check, which counts (our review: IO pressure is not part of normal load): added: wrong-model-names at 43.3 s (out/recheck/ade__ade-bench-f1003-hard/g2/summary.json, run 20261202T120938Z-2059441; its budget-run maximum 8.1 s), 1-min load 38.35, IO pressure (full avg10 max) 41.18%. Floors: native 3 x 16.7 -> 60 s (wrong-model-names), added 3 x 43.3 -> 130 s (wrong-model-names); ROOM 290 s (300 s timeout - 10). The two floors fit in ROOM, but each side at max(current, floor) does not, so ROOM is split in proportion to the one-core maxima (native rounded to 10 s, added the rest), each side at least its floor (rule 'split'). The budget gives native 80 s (4.79x) and added 210 s (4.85x). Package and timeout unchanged; the shipped tests (task.json's budget) change. Re-assembled and piloted by our review: the oracle and the slowest case at one CPU under the new budget (re-check record).

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 5d2a87ac9357 to 0acd30794990; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## C5 (E4)

The aarch64 clock shim is recorded, and the environment notes are reworded (our review's ruling of 2026-12-02 18:38:09Z). The aarch64 build of libpinclock.so (sha256 0da2ff4a3b3095238cde85c1a5404fef711b7ac4b6cc298025cdd9e33995eae0, in the inputs store) was built from the same pinclock.c, in the same compiler image (its arm64 variant) and with the same command as the x86_64 one (1c30f416c44c413c1b9141987962e8f50837d89896415d45b952ef2b53b561ce): two builds gave the same bytes, and `date` under the shim gave the pinned hour. env/env.json records it beside the x86_64 shim. env/clock-pin/README.md records both shims by sha256 and no longer names build hosts or internal roles (only L3 and the build lines L45-48 change). env/env.json's schema id is next-v2-env/1. Nothing the dbt project or the tests read changes. The image family's recipe reads the clock-pin folder and the shim, so the task's image is rebuilt (new env_id).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-2ee4bd9c5196e483`; archive `ade__ade-bench-f1003-hard--next-v2-2ee4bd9c5196e483.tar.gz` (sha256 642383e6e1c8). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-f1003-hard-8767c8339e25"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-f1003-hard-8767c8339e25` (family `ade-f1003-hard`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-4` (port record sha256 b35d1da71018, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (2 files). They come from the aarch64 facts (sha256 3f5eb0f4426a), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-a02465517a5756f3`; archive `ade__ade-bench-f1003-hard--next-v2-a02465517a5756f3.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.
