# Changes in next-v2: ade__ade-bench-ana-eng006

Base: variant phase3-instruction-fc0fa264c68accbc (tree 7287bd84f32e). change.json sha256 8567d10883e6. v2.1: task version `next-v2-7345032ab16ca36a`, archive `ade__ade-bench-ana-eng006--next-v2-7345032ab16ca36a.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |

## C1 (V2)

Port of the validated northwind-v1 audit (northwind_phase3_audit_v3.py with policy-v3.json, and workflow.py per model) to the next-v2 added layer. Deliverables: fact_inventory, dim_products, obt_product_inventory. derive.py computes the expected rows from the start DB with the audited derivation and assertions unchanged, and the column kinds come from the expected values by the engine's rule. checks.py: the v3 forbidden columns, plus the stated staging rule (instruction.md line 3: 'Build these models on the existing staging models without changing them'). Each model must derive through its declared staging models in the trusted rebuild's manifest, and every original staging SQL file must be kept byte for byte with none added. Negative cases modify-staging and staging-by-name each score native 1 and are rejected by the added layer. Two phase-2 cases (include-product-attachments, renamed-inventory-product-id) are relabelled negative in the change set's verifier/cases, as the current instruction and the v3 policy require. Cases run as the audit's harness ran them. Re-recorded with named failures (verifier/case-expectations.json) at normal load. Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json c3f2e4f178ee (plan 766b2ffb79f2), groups g1 (lane C4), g2 (lane B2): 18 cases with the oracle, all as expected at normal load (highest 1-min load 46.8 on 64 cores), image next-v2-ade-ana-eng006-411a96c9b0a2 (x86_64 build). The previous record (cases-summary-1.json a6b6cc429709, cases-summary-2.json 86d8fc137ced, port-record.json 48abc396f822) is kept in out/superseded-evidence/ana-eng006-rerecord-1202/.

## C2 (T1)

ADE equality class (our review's rulings of 2026-12-02 through our review, quoted in evidence/verifier/ade-type-1202.json). Native's tests/AUTO_<model>_equality.sql run dbt_utils.test_equality, an EXCEPT, and DuckDB casts both sides to a common type first, so native accepts a number given as text digits and a date given as text. The port checks types (sql_types); accepting text would need a package change, so a short T1 sentence per model, at the end of instruction.md, settles the form. A sentence names only columns the agent sees by name at the start (research/recheck/ade_type_visibility.py: yml of the start project after environment/setup.sh, or instruction.md); the columns it can't see by name (the six product columns of dim_products, transaction_type and quantity) are covered by our review's no-column form: the other columns keep the types they have in the source (numbers and dates are not converted to text). Checked first that gold keeps each such column's source type: the start DuckDB's types (research/recheck/ade_source_types.py, one read-only probe of the port's image) against the pilot's compiled sql_types, all kept (products and inventory_transactions; the OBT's columns equal their dim_products and fact_inventory columns, so its sentence names those two models, where transaction_created_date is already the DATE the instruction asks for; fact_inventory gets no sentence: the instruction already says 'keep the other columns as stored'). Sentences: 'In `dim_products`, the columns keep the types they have in the source (numbers and dates are not converted to text).' 'In `obt_product_inventory`, `inventory_id` is a number, not text, and the other columns keep the types they have in `dim_products` and `fact_inventory` (numbers and dates are not converted to text).' Package unchanged; the shipped instruction.md changes. Re-assembled and re-piloted by our review; the final re-check run on the new pilot is the record (our review, 2026-12-02).

## C3 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 905ad0e761db to 0a00086580a5; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-c6a9f9dd74088693`; archive `ade__ade-bench-ana-eng006--next-v2-c6a9f9dd74088693.tar.gz` (sha256 74539daa00b2). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-ana-eng006-411a96c9b0a2"`, the environment's id (was `task.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-ana-eng006-411a96c9b0a2` (family `ade-ana-eng006`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 eb7626e6434f, verifier `next-v2-verifier-a32771c7829d`): 19 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 6f7571a469fb), recorded in the task's aarch64 image. As the verifier's rule for a second architecture requires, Python, site-packages, home and the dbt package trees equal x86_64's. Some files differ in bytes but not in content, which the release accepts for this task: the start inventory differs only in the database file's sha256 (each of its 43 relations has the same fingerprint). The 3 expected outputs are byte for byte the same.

## v2.1

Task version `next-v2-7345032ab16ca36a`; archive `ade__ade-bench-ana-eng006--next-v2-7345032ab16ca36a.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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

`tests/next-v2/checks.py`: added staging files are allowed; the original ones must stay unchanged.

The instruction asks to leave the staging models as they are; adding a staging model does not change them, so it is now allowed. Every original staging file must still be present and unchanged.
