# Changes in next-v2: ade__ade-bench-intercom002

Base: variant phase3-instruction-05e5d7c98773753f (tree 192a9477124d). change.json sha256 81ec691c8fd4. v2.1: task version `next-v2-b131870cd94ea499`, archive `ade__ade-bench-intercom002--next-v2-b131870cd94ea499.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | V3 | tests/AUTO_intercom__threads_equality.sql, tests/AUTO_intercom__conversation_metrics_equality.sql |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |

## C1 (V2)

Port of the validated intercom-v1 audit (intercom_phase3_audit_v1.py, policy.json and workflow.py per model) to the next-v2 added layer. Deliverables: intercom__threads, intercom__conversation_metrics, keyed by conversation_id, with extra columns allowed. Expected rows come from the start DB's raw conversation history, with the audit's assertions. In the pinned input no conversation part belongs to a listed conversation, so each conversation has its created_at, zero totals, and NULL event timestamps and durations. The old cases and the shipped oracle all score as expected. extra-column is relabelled equivalent in verifier/cases (the C2 V3 overlay lets native accept it). Re-recorded with named failures (verifier/case-expectations.json) at normal load. Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json 5dd6d741fd4d (plan 766b2ffb79f2), groups g1 (lane C3), g2 (lane A1): 17 cases with the oracle, all as expected at normal load (highest 1-min load 46.08 on 64 cores), image next-v2-ade-intercom002-4df899e0bcab (x86_64 build). The previous record (cases-summary-1.json 7a7fb604291d, cases-summary-2.json 37bcf497385b, port-record.json 2f839c5d53ee) is kept in out/superseded-evidence/intercom002-rerecord-1202/.

## C2 (V3)

Native rejects an answer the instruction allows (PORTING rule 5). The instruction lists the columns to include and excludes no others, and extra output columns are harmless unless the instruction excludes them (our review, 2026-11-25). Native's equality test(s) compare all columns (dbt_utils.test_equality with cols_to_include empty), so a correct build with one extra column scores native 0 (case extra-column). C2 sets only cols_to_include, above 'DO NOT EDIT BELOW THIS LINE', to the columns of native's own seed. The test code, the seeds, the existence tests and test.sh are unchanged. Every required column is still compared, by native and by the port.

## C3 (T1)

ADE equality class (our review's rulings of 2026-12-02 through our review, quoted in evidence/verifier/ade-type-1202.json). Native's tests/AUTO_<model>_equality.sql run dbt_utils.test_equality, an EXCEPT, and DuckDB casts both sides to a common type first, so native accepts a number given as text digits and a date given as text (our review's probe, copied into the evidence). The port checks types (sql_types); accepting text would need a package change, so a short T1 sentence per model, at the end of instruction.md, states gold's type for each natively compared column the text left silent: 'In `intercom__conversation_metrics`, `conversation_id`, `total_reopens`, `total_conversation_parts`, `total_assignments`, `time_to_first_assignment_minutes`, `time_to_first_response_minutes`, `time_to_first_close_minutes` and `time_to_last_close_minutes` are numbers, not text.' 'In `intercom__threads`, `conversation_id`, `total_conversation_parts`, `total_assignments` and `total_reopens` are numbers, not text.' Every column a sentence names is one the agent sees by name at the start: listed under that model in a yml of the start project (environment/project after environment/setup.sh's rm and cp steps) or named for that model in instruction.md (research/recheck/ade_type_visibility.py). Classes from research/recheck/ade_type_class.py. Package unchanged; the shipped instruction.md changes. Re-assembled and re-piloted by our review; the final re-check run on the new pilot is the record (our review, 2026-12-02).

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 5d0d21c8f35c to 749535a3c7ec; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-a944e86fe7b8a210`; archive `ade__ade-bench-intercom002--next-v2-a944e86fe7b8a210.tar.gz` (sha256 cfb8e598f76f). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-intercom002-4df899e0bcab"`, the environment's id (was `task.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-intercom002-4df899e0bcab` (family `ade-intercom002`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 78c630bad2ae, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 af642613677a), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-b131870cd94ea499`; archive `ade__ade-bench-intercom002--next-v2-b131870cd94ea499.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | T1 | `instruction.md` |

### v2.1-1 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-2 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-3 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-4 (T1)

`instruction.md` L43: a clause states that `conversation_created_at` in `intercom__conversation_metrics` and `intercom__threads` is a TIMESTAMP, not text, as the reference already holds it; answers with text timestamps there are still rejected, now on a stated rule.

The instruction now adds to its two model sentences that conversation_created_at is a TIMESTAMP, not text, as the reference holds it and the verifier already required; answers with text timestamps there are still rejected, now on a stated rule.
