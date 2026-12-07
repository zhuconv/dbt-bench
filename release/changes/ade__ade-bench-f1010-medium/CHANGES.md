# Changes in next-v2: ade__ade-bench-f1010-medium

Base: variant phase3-instruction-3308d33d6cca8cf8 (tree 50da71518abf). change.json sha256 e340bf412dde. v2.1: task version `next-v2-f1974a31259f3448`, archive `ade__ade-bench-f1010-medium--next-v2-f1974a31259f3448.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E4 | env/duckdb |
| C2 | V2 | verifier |
| C3 | T2 | solution |
| C4 | T1 | instruction.md |
| C5 | T1 | instruction.md |
| C6 | E4 | env/duckdb/f1.duckdb.json, env/env.json |

## C1 (E4)

Start-state determinism (our review 2026-11-25, item b). The build-time dbt run re-cuts a tie at limit 20 in most_retirements, most_wins, most_fastest_laps, so every build gave a different start DB. The start DB is now the ARM file of today's validated image, as pinned bytes, on both arches. No deliverable of this task has such a cutoff, so the instruction is unchanged.

## C2 (V2)

Port of the validated f1-v1 audit (phase3_f1_audit_v1.py 330c9bb1fd13, workflow.py 7952703c7031, capture_inputs_v1.py 981b7cfbcfdb) to the next-v2 added layer. Native is weak: it accepts the all-laps mean, a duplicated row and an integral DOUBLE mean. Expected: the exact mean over laps without a recorded pit stop per (circuit name, race year), from the pinned start DB. avg_lap_time_in_ms passes when it is an integer within 0.5 of that mean, so either neighbour at an exact tie: our review's rounding rule of 2026-11-25 (the engine took half up). All 532 groups' statistics equal the audit's recorded capture (fetched, sha256 2b4852074b9e). The audit's 15 cases score as expected, and so does the corrected oracle (C3). Re-recorded with named failures (verifier/case-expectations.json) at normal load. Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json 729d0943eaca (plan 766b2ffb79f2), groups g1 (lane A4): 16 cases with the oracle, all as expected at normal load (highest 1-min load 38.33 on 64 cores), image next-v2-ade-f1010-medium-7c009c31d562 (x86_64 build). The previous record (cases-summary.json 2d3f195596d7, port-record.json af4e35fd8ee5) is kept in out/superseded-evidence/f1010-medium-rerecord-1202/.

## C3 (T2)

The shipped oracle fails the instruction. The instruction asks for analysis__lap_times itself to leave out exactly the laps on which a pit stop is recorded, matching driver, race and lap. The base solution instead writes analysis__lap_times over all laps, and puts its pit-excluding SQL in another model, analysis__lap_times_exclude_pit_stops. Native accepts it, as the audit's all-laps case already showed. The ported audit rejects it (oracle-before-summary.json: native 1, added 0). The instruction does not support the oracle's reading, so the oracle is wrong. Fix, under our review's rule of 2026-11-25 (validated tasks: the validated reference submission): solution/ reproduces the reference submission of trial ade__ade-bench-f1010-medium--pha__6KwFyGW, a locked-Qwen clean rebuild. Its phase3 audit scored reward 1.0 at all three stages (formal_candidate_review-v2.json). That trial changed exactly one project file, models/analysis/analysis__lap_times.sql (763464fe...), and ran dbt run. solutions/ now holds only that file, byte for byte, and solution.sh copies it to the same path and runs dbt run; solve.sh, setup.sh and scripts/ are the base's. This supersedes the first C3 fix (the base's own pit-excluding SQL under the required name); its files are kept in evidence/solution/superseded-c3/.

### Replaced reference (C3, T2): the original solution

- **What:** `solution/scripts/shared/merge_yaml.py` (54ae0ebc7622), `solution/scripts/shared/run-dbt-test.sh` (93c9b7fdd094), `solution/scripts/shared/run_sql.py` (92dd5b1235dd), `solution/scripts/shared/run_sql.sh` (4dfdcd78a2c2), `solution/scripts/shared/seed-schema.sh` (ed3153bf228a), `solution/scripts/shared/setup-dbt-test.sh` (a7be8667f438), `solution/setup.sh` (bbf05bc06736), `solution/solution.sh` (8cdbd649b6b0), `solution/solutions/analysis__lap_times.sql` (ac38b9926de2), `solution/solutions/analysis__lap_times_exclude_pit_stops.sql` (513356daefaa), `solution/solve.sh` (993722d937a6); upstream not known. Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:analysis__lap_times).
  - `main.analysis__lap_times`: 273 of 532 gold rows differ (273 cells; the original has 532 rows).
    - circuit_name = "Albert Park Grand Prix Circuit", race_year = 2011: `avg_lap_time_in_ms` is 95619 in the original, "94708.105009633911368015414258188824662813102119461" in gold.
- **Problem:** `original/solution/solutions/analysis__lap_times.sql` L10-27: analysis__lap_times flags pit-stop laps (has_pit_stop, L10) but averages every lap (L25-27): no lap is left out. The pit-excluding average is in another model, analysis__lap_times_exclude_pit_stops.sql, which solution.sh also builds (L4, L9, L11)
- **Why not used:** the instruction leaves this open; gold follows one of the original's own two answer files. The original instruction asks for "The average lap time in milliseconds of all laps on that track in that year" (L5) and adds "Make sure to account for pit stops correctly." (L7) without saying which laps to leave out, and the original test (tests/AUTO_analysis__lap_times_equality.sql) passes an answer equal to either of its two answer files, all laps or pit-stop laps excluded. The expected rows follow the pit-stop-excluded file, agreeing with it on all 532 circuit-years and with the all-laps file on 259; the sentence at line 9 of the shipped instruction states that reading, and it is ours, not the original's. So this is a narrowing we made, not a fault we found.

## C4 (T1)

ADE equality class (our review's rulings of 2026-12-02 through our review, quoted in evidence/verifier/ade-type-1202.json). Native's tests/AUTO_<model>_equality.sql run dbt_utils.test_equality, an EXCEPT, and DuckDB casts both sides to a common type first, so native accepts a number given as text digits and a date given as text (our review's probe, copied into the evidence). The port checks types (sql_types); accepting text would need a package change, so a short T1 sentence per model, at the end of instruction.md, states gold's type for each natively compared column the text left silent: 'In `analysis__lap_times`, `race_year` is a number, not text.' Every column a sentence names is one the agent sees by name at the start: listed under that model in a yml of the start project (environment/project after environment/setup.sh's rm and cp steps) or named for that model in instruction.md (research/recheck/ade_type_visibility.py). Classes from research/recheck/ade_type_class.py. Package unchanged; the shipped instruction.md changes. Re-assembled and re-piloted by our review; the final re-check run on the new pilot is the record (our review, 2026-12-02).

## C5 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 966c243a9312 to f1e52fad23c0; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## C6 (E4)

The environment notes are reworded (our review's ruling of 2026-12-02 18:38:09Z). env/duckdb/f1.duckdb.json names its sources, the validated ARM image and the run manifest that gives that image's sha256, in neutral words with their sha256; the start DB itself is unchanged. env/env.json's schema id is next-v2-env/1. Nothing the image, the dbt project or the tests read changes.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-be4ac78a27e07f8f`; archive `ade__ade-bench-f1010-medium--next-v2-be4ac78a27e07f8f.tar.gz` (sha256 a11b1d83c39c). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-f1010-medium-7c009c31d562"`, the environment's id (was `task.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-f1010-medium-7c009c31d562` (family `ade-f1010-medium`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-4` (port record sha256 d2f84d3083ac, verifier `next-v2-verifier-a32771c7829d`): 16 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 d03d65bc5496), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-f1974a31259f3448`; archive `ade__ade-bench-f1010-medium--next-v2-f1974a31259f3448.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
