# Changes in next-v2: ade__ade-bench-f1011

Base: original original-b7b3f9487964586e (tree b7b3f9487964). change.json sha256 07d04c8c8e9b. v2.1: task version `next-v2-29fb482a41633763`, archive `ade__ade-bench-f1011--next-v2-29fb482a41633763.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | E4 | env/duckdb |
| C2 | E4 | env/clock-pin |
| C3 | V2 | verifier |
| C4 | T1 | instruction.md |
| C5 | E4 | env/clock-pin/README.md, env/duckdb/f1.duckdb.json, env/env.json |

## C1 (E4)

Start-state determinism (our review 2026-11-25, item b). The build-time dbt run re-cuts a tie at limit 20 in most_retirements, most_wins, most_fastest_laps, so every build gave a different start DB. The start DB is now the ARM file of today's validated image, as pinned bytes, on both arches. No deliverable of this task has such a cutoff, so the instruction is unchanged.

## C2 (E4)

Run-date dependence (our review 2026-11-25, item a). dbt runs with the wall clock pinned at 2026-11-08T12:00:00Z (our review's dbt-only LD_PRELOAD shim): the date of the qualifying record's reference runs (both reproduction trials finished 2026-11-08 UTC; f1009's clock capture reads current_date 2026-11-08, Etc/UTC). Only processes started through dbt see the pinned date.

## C3 (V2)

Port of the validated f1-v1 audit (phase3_f1_audit_v1.py 330c9bb1fd13, diagnosis branch; workflow.py 7952703c7031) to the next-v2 added layer. Native is weak: it accepts a duplicated answer, an empty answer, an extra column and an unsupported option letter. The port checks the interface (one text column 'answer', non-null) through the audited table checks, and in checks.py exactly one answer row whose letters, upper-cased, are a nonempty subset of A-F with A, D and E selected and B, C and F not (the engine's option_scope). The audit's 8 cases all score as expected, and the shipped oracle scores 1. Re-recorded with named failures (verifier/case-expectations.json) at normal load.

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from e361e7287ec2 to 90990f33981f; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## C5 (E4)

The aarch64 clock shim is recorded, and the environment notes are reworded (our review's ruling of 2026-12-02 18:38:09Z). The aarch64 build of libpinclock.so (sha256 0da2ff4a3b3095238cde85c1a5404fef711b7ac4b6cc298025cdd9e33995eae0, in the inputs store) was built from the same pinclock.c, in the same compiler image (its arm64 variant) and with the same command as the x86_64 one (1c30f416c44c413c1b9141987962e8f50837d89896415d45b952ef2b53b561ce): two builds gave the same bytes, and `date` under the shim gave the pinned hour. env/env.json records it beside the x86_64 shim. env/clock-pin/README.md records both shims by sha256 and no longer names build hosts or internal roles (only L3 and the build lines L45-48 change). env/duckdb/f1.duckdb.json names its sources, the validated ARM image and the run manifest that gives that image's sha256, in neutral words with their sha256; the start DB itself is unchanged. env/env.json's schema id is next-v2-env/1. Nothing the dbt project or the tests read changes. The image family's recipe reads the clock-pin folder and the shim, so the task's image is rebuilt (new env_id).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-c5dd9b2f11132027`; archive `ade__ade-bench-f1011--next-v2-c5dd9b2f11132027.tar.gz` (sha256 6b6803ba5ce5). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-f1011-2cdcdd56e2a2"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-f1011-2cdcdd56e2a2` (family `ade-f1011`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 65a3ca75788f, verifier `next-v2-verifier-a32771c7829d`): 16 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (2 files). They come from the aarch64 facts (sha256 f684a87ca28a), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-29fb482a41633763`; archive `ade__ade-bench-f1011--next-v2-29fb482a41633763.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
