# Changes in next-v2: ade__ade-bench-ana-eng004

Base: variant phase3-instruction-eaca4eab1975e461 (tree 7565c3256899). change.json sha256 8ae3aef44285. v2.1: task version `next-v2-fe04f7551e7d47fa`, archive `ade__ade-bench-ana-eng004--next-v2-fe04f7551e7d47fa.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |

## C1 (V2)

Port of the validated northwind-v1 audit (northwind_phase3_audit_v3.py with policy-v3.json, and workflow.py per model) to the next-v2 added layer. Deliverables: obt_product_inventory. derive.py computes the expected rows from the start DB with the audited derivation and assertions unchanged, and the column kinds come from the expected values by the engine's rule. checks.py: the forbidden-column rules, and for ana-eng006 also the staging dependencies and unchanged staging SQL. Cases run as the audit's harness ran them (native reference first where the case asks for it). Two phase-2 cases (include-product-attachments, renamed-inventory-product-id) are relabelled negative in the change set's verifier/cases, as the current instruction and the v3 policy require. Re-recorded with named failures (verifier/case-expectations.json) at normal load. Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json edddf369a569 (plan 766b2ffb79f2), groups g1 (lane B2), g2 (lane C4): 14 cases with the oracle, all as expected at normal load (highest 1-min load 46.8 on 64 cores), image next-v2-ade-ana-eng004-2c0e8cbfa51d (x86_64 build). The previous record (cases-summary-1.json 6845d8a77467, cases-summary-2.json 4f184bf8829e, port-record.json 23d5141dab93) is kept in out/superseded-evidence/ana-eng004-rerecord-1202/.

## C2 (T1)

ADE equality class (our review's rulings of 2026-12-02 through our review, quoted in evidence/verifier/ade-type-1202.json). Native's tests/AUTO_<model>_equality.sql run dbt_utils.test_equality, an EXCEPT, and DuckDB casts both sides to a common type first, so native accepts a number given as text digits and a date given as text (our review's probe, copied into the evidence). The port checks types (sql_types); accepting text would need a package change, so a short T1 sentence per model, at the end of instruction.md, states gold's type for each natively compared column the text left silent: 'In `obt_product_inventory`, `product_id`, `ipd`, `inventory_id`, `transaction_type`, `quantity`, `standard_cost`, `list_price`, `reorder_level`, `target_level`, `discontinued` and `minimum_reorder_quantity` are numbers, not text, and `transaction_created_date` is a DATE.' Every column a sentence names is one the agent sees by name at the start: listed under that model in a yml of the start project (environment/project after environment/setup.sh's rm and cp steps) or named for that model in instruction.md (research/recheck/ade_type_visibility.py), or, by our review's ruling (a), named in the start project's SQL of the models the instruction builds from or has the agent edit. Classes from research/recheck/ade_type_class.py. Package unchanged; the shipped instruction.md changes. Re-assembled and re-piloted by our review; the final re-check run on the new pilot is the record (our review, 2026-12-02).

## C3 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 50620972301b to ad467f0776d3; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-a12f73fbdc8fd3a9`; archive `ade__ade-bench-ana-eng004--next-v2-a12f73fbdc8fd3a9.tar.gz` (sha256 09044761536c). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-ana-eng004-2c0e8cbfa51d"`, the environment's id (was `task.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-ana-eng004-2c0e8cbfa51d` (family `ade-ana-eng004`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 05da18ca8eb3, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 a59e080c93ec), recorded in the task's aarch64 image. As the verifier's rule for a second architecture requires, Python, site-packages, home and the dbt package trees equal x86_64's. Some files differ in bytes but not in content, which the release accepts for this task: the start inventory differs only in the database file's sha256 (each of its 46 relations has the same fingerprint); `obt_product_inventory.jsonl` (102 rows) holds the same rows in another order, and its check compares rows unordered.

## v2.1

Task version `next-v2-fe04f7551e7d47fa`; archive `ade__ade-bench-ana-eng004--next-v2-fe04f7551e7d47fa.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
