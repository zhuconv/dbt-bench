# Changes in next-v2: ade__ade-bench-f1010

Base: original original-94b200b2fa9003ad (tree 94b200b2fa90). change.json sha256 ac06f66af095. v2.1: task version `next-v2-3aa686d49bfc2fc5`, archive `ade__ade-bench-f1010--next-v2-3aa686d49bfc2fc5.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E4 | env/duckdb |
| C2 | V2 | verifier |
| C3 | T1 | instruction.md |
| C4 | V2 | verifier/port.json |
| C5 | T1 | instruction.md |
| C6 | E4 | env/duckdb/f1.duckdb.json, env/env.json |

## C1 (E4)

Start-state determinism (our review 2026-11-25, item b). The build-time dbt run re-cuts a tie at limit 20 in most_retirements, so every build gave a different start DB. The start DB is now the ARM file of today's validated image, as pinned bytes, on both arches. No deliverable of this task has such a cutoff, so the instruction is unchanged.

## C2 (V2)

Port of the validated f1-v1 audit (phase3_f1_audit_v1.py 330c9bb1fd13, workflow.py 7952703c7031, capture_inputs_v1.py 981b7cfbcfdb) to the next-v2 added layer. Native is weak: it accepts a duplicated row, the pit-excluded mean and an integral DOUBLE mean. Expected: the exact mean over all timed laps per (circuit name, race year), from the pinned start DB. avg_lap_time_in_ms passes when it is an integer within 0.5 of that mean, so either neighbour at an exact tie: our review's rounding rule of 2026-11-25 (the engine took half up). All 532 groups' sums and counts equal the audit's recorded capture (fetched, sha256 0a062f6fab07). The audit's 15 cases and the shipped oracle all score as expected. Re-recorded with named failures (verifier/case-expectations.json) at normal load. Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json 980d183d04eb (plan 766b2ffb79f2), groups g1 (lane B2): 16 cases with the oracle, all as expected at normal load (highest 1-min load 39.58 on 64 cores), image next-v2-ade-f1010-76de1662cc82 (x86_64 build). The previous record (cases-summary.json f8692bb14b07, port-record.json cc493458d187) is kept in out/superseded-evidence/f1010-rerecord-1202/. The verifier budget from the final re-check's floor table (2026-12-02) is entry C4 (port.json budget native 100 s / added 190 s).

## C3 (T1)

ADE equality class (our review's rulings of 2026-12-02 through our review, quoted in evidence/verifier/ade-type-1202.json). Native's tests/AUTO_<model>_equality.sql run dbt_utils.test_equality, an EXCEPT, and DuckDB casts both sides to a common type first, so native accepts a number given as text digits and a date given as text (our review's probe, copied into the evidence). The port checks types (sql_types); accepting text would need a package change, so a short T1 sentence per model, at the end of instruction.md, states gold's type for each natively compared column the text left silent: 'In `analysis__lap_times`, `race_year` is a number, not text.' Every column a sentence names is one the agent sees by name at the start: listed under that model in a yml of the start project (environment/project after environment/setup.sh's rm and cp steps) or named for that model in instruction.md (research/recheck/ade_type_visibility.py). Classes from research/recheck/ade_type_class.py. Package unchanged; the shipped instruction.md changes. Re-assembled and re-piloted by our review; the final re-check run on the new pilot is the record (our review, 2026-12-02).

## C4 (V2)

Verifier budget from the final re-check's floor table (research/budget/table-20261202T1359Z.md; our review's rule of 2026-12-02 applied again on the re-check's own times, and our review's ruling of 2026-12-02 quoted in evidence/verifier/budget.json: within the timeout the rule approves it, and there is no re-record, since no case timed out and a bigger budget can't change a finished verdict). port.json's budget goes from native 170 s + added 110 s to native 100 s + added 190 s. The rule: each side at least 3x its largest directly measured time in any normal-load run, witness or negative, on current code (native from the one-core runs; added from those runs and the recorded runs). The side below its floor was set by a stall in the re-check, which counts (our review: IO pressure is not part of normal load): added: mean-of-race-means at 44.0 s (out/recheck/ade__ade-bench-f1010/g1/summary.json, run 20261202T111741Z-3379617; its budget-run maximum 8.6 s), 1-min load 33.66, IO pressure (full avg10 max) 33.37%. Floors: native 3 x 23.1 -> 70 s (missing-group), added 3 x 44.0 -> 140 s (mean-of-race-means); ROOM 290 s (300 s timeout - 10). The two floors fit in ROOM, but each side at max(current, floor) does not, so ROOM is split in proportion to the one-core maxima (native rounded to 10 s, added the rest), each side at least its floor (rule 'split'). The budget gives native 100 s (4.33x) and added 190 s (4.32x). Package and timeout unchanged; the shipped tests (task.json's budget) change. Re-assembled and piloted by our review: the oracle and the slowest case at one CPU under the new budget (re-check record).

## C5 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from f1af04488572 to d9031e386251; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## C6 (E4)

The environment notes are reworded (our review's ruling of 2026-12-02 18:38:09Z). env/duckdb/f1.duckdb.json names its sources, the validated ARM image and the run manifest that gives that image's sha256, in neutral words with their sha256; the start DB itself is unchanged. env/env.json's schema id is next-v2-env/1. Nothing the image, the dbt project or the tests read changes.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-53128b3b27fed2b1`; archive `ade__ade-bench-f1010--next-v2-53128b3b27fed2b1.tar.gz` (sha256 65a09b58b174). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-f1010-76de1662cc82"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-f1010-76de1662cc82` (family `ade-f1010`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-5` (port record sha256 d1831a19b3ad, verifier `next-v2-verifier-a32771c7829d`): 16 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 1ce9c951d67c), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-3aa686d49bfc2fc5`; archive `ade__ade-bench-f1010--next-v2-3aa686d49bfc2fc5.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
