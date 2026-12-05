# Changes in next-v2: ade__ade-bench-ana-eng003

Base: original original-ac261daddd681974 (tree ac261daddd68). change.json sha256 def2a434d6f6. v2.1: task version `next-v2-cdbf62fe7852bbfa`, archive `ade__ade-bench-ana-eng003--next-v2-cdbf62fe7852bbfa.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V3 | tests/AUTO_dim_customer_equality.sql |
| C2 | V2 | verifier |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |

## C1 (V3)

Native rejects an answer the instruction allows (PORTING rule 5). The instruction asks for dim_customer to rename id to customer_id and make it a unique primary key. It sets no closed output-column set, and the validated phase-3 contract says harmless additional columns are allowed (R-output-interface). Native's AUTO_dim_customer_equality.sql compares all columns (dbt_utils.test_equality with cols_to_include empty), so a full, correct build with one extra column scores native 0. The audit's own native companion records exactly this: 'Actual full legal extra-column build preserves every required attribute/workflow, but unchanged native verifier returns 0' (native-overlay-v2.json). C1 sets only cols_to_include, in the block above 'DO NOT EDIT BELOW THIS LINE', to the 18 columns of native's own seed solution__dim_customer.csv. The test's code, the seed and test.sh are unchanged. Native then no longer rejects extra columns. It would therefore pass a build that keeps id next to customer_id, and the port rejects that by the v3 policy's forbidden column dim_customer.id (case keep-id-and-rename). Every required column is still compared, by native and by the port.

## C2 (V2)

Port of the validated northwind-v1 audit (northwind_phase3_audit_v3.py with policy-v3.json, and workflow.py per model) to the next-v2 added layer. Deliverables: dim_customer. derive.py computes the expected rows from the start DB with the audited derivation and assertions unchanged, and the column kinds come from the expected values by the engine's rule. checks.py: the v3 forbidden-column rules. Extra columns are allowed (v3 contract), and native's equality test is overlaid to compare only the required columns (C1, V3), so the port checks every required column and rejects forbidden ones. added-output-attribute (the same submission as extra-column) is relabelled equivalent in verifier/cases, per the v3 contract. Cases run as the audit's harness ran them (native reference first where the case asks for it). Re-recorded with named failures (verifier/case-expectations.json) at normal load. Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json 34804c62a5e1 (plan 766b2ffb79f2), groups g1 (lane D1), g2 (lane C1): 21 cases with the oracle, all as expected at normal load (highest 1-min load 46.19 on 64 cores), image next-v2-ade-ana-eng003-38ed1eff135d (x86_64 build). The previous record (cases-summary-1.json ae115b4cae4a, cases-summary-2.json e876caa0c5b2, port-record.json ea54a556644d) is kept in out/superseded-evidence/ana-eng003-rerecord-1202/.

## C3 (T1)

ADE equality class (our review's rulings of 2026-12-02 through our review, quoted in evidence/verifier/ade-type-1202.json). Native's tests/AUTO_<model>_equality.sql run dbt_utils.test_equality, an EXCEPT, and DuckDB casts both sides to a common type first, so native accepts a number given as text digits and a date given as text. The port checks types (sql_types); accepting text would need a package change, so a short T1 sentence per model, at the end of instruction.md, settles the form. A sentence names only columns the agent sees by name at the start (research/recheck/ade_type_visibility.py: yml of the start project after environment/setup.sh, or instruction.md); the columns it can't see by name (zip_postal_code) are covered by our review's no-column form: the other columns keep the types they have in the source (numbers and dates are not converted to text). Checked first that gold keeps each such column's source type: the start DuckDB's types (research/recheck/ade_source_types.py, one read-only probe of the port's image) against the pilot's compiled sql_types, all kept (zip_postal_code INTEGER -> numeric). Sentences: 'In `dim_customer`, `customer_id` is a number, not text, and the other columns keep the types they have in the source (numbers and dates are not converted to text).' Package unchanged; the shipped instruction.md changes. Re-assembled and re-piloted by our review; the final re-check run on the new pilot is the record (our review, 2026-12-02).

## C4 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'The dbt packages this project uses are already installed, and there is no network access.' The project declares dbt packages; they are installed in the image (LAYOUT 4.3: dbt deps works offline from the image's store), and the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from 2a8543a43ef5 to d6885ee7e3bb; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-287f3f98530554e8`; archive `ade__ade-bench-ana-eng003--next-v2-287f3f98530554e8.tar.gz` (sha256 a103e159ec0c). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-ade-ana-eng003-38ed1eff135d"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-ade-ana-eng003-38ed1eff135d` (family `ade-ana-eng003`), which tools/deploy_task.py maps to the image for each backend.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 1b578b1ad981, verifier `next-v2-verifier-a32771c7829d`): 17 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 38193968b9a8), recorded in the task's aarch64 image. As the verifier's rule for a second architecture requires, Python, site-packages, home and the dbt package trees equal x86_64's. Some files differ in bytes but not in content, which the release accepts for this task: the start inventory differs only in the database file's sha256 (each of its 39 relations has the same fingerprint). The expected output is byte for byte the same.

## v2.1

Task version `next-v2-cdbf62fe7852bbfa`; archive `ade__ade-bench-ana-eng003--next-v2-cdbf62fe7852bbfa.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
