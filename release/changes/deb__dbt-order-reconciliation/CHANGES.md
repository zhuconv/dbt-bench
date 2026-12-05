# Changes in next-v2: deb__dbt-order-reconciliation

Base: original original-bb4496ddc872ef9c (tree bb4496ddc872). change.json sha256 f37473dbfbb9. v2.1: task version `next-v2-1da550442af18fc3`, archive `deb__dbt-order-reconciliation--next-v2-1da550442af18fc3.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | V2 | verifier/port.json, verifier/cases/avg-order-value-2-places, verifier/cases/variance-pct-0-places |
| C3 | T1 | instruction.md |

## C1 (V2)

Port of the phase3-review-v1/deb reconciliation audit (audit_v4, run_audit_v5, workflow_v3) to the next-v2 added layer; the shipped oracle passes native and added. The audit's negatives ran as task variants in a native job in the original validation runs and are not runnable here, so under our review's workday002 rule the port's own cases count: verifier/cases, written by tools/make_cases.py from verifier/cases-spec.json (verifier/cases_spec.py), 19 negatives covering every enforced requirement (R-workflow, R-staging, R-linegrain, R-totals, R-source, R-variance; the audit's 6 named negatives among them) and 9 equivalents. R-backend is not enforced (DB_TYPE pinned). Two variants are not observable on the pinned data and have no case (cases_spec.py says why). Expected values come from derive.py over the pinned start DB (ORDERS.ORDERS, ORDER_LINES, ORDER_CANCELLATIONS), with the audited arithmetic, instead of the audit's captured inputs. Types follow our review's type rule: the instruction declares no SQL type, so every column is checked on values only; flags ('1 if ..., 0 otherwise') and counts are integral in any numeric type, so a BOOLEAN flag fails, as in the audit. A staging model with another projection, which the audit left unknown, passes here without a comparison: the instruction leaves the projection open, and the marts carry the values. A percentage rounded to 0 places as a DOUBLE, which the audit read at 1 place from Python's float repr ('12.0'), passes here as it did there as a DECIMAL or an integer. The 4-ULP bound on avg_order_value is stated as rel_tol 4 * 2^-52, at most 2x looser than the audit's 4 ULPs of the expected value. The profile rule now also checks the path (line 57). backend_before_code is dropped (DB_TYPE pinned: our review's DEB rule). The instruction states no idempotence, so the rebuild runs once. Instruction lines enforced: 42-46 (the source tables), 53-57 (the project, its profiles.yml and the database path), 60-136 (the seven models, their grains, columns and scopes), 141-142 (the exact schemas), 150-152 (NULL as 0, orphan lines, zero division). Not enforced: line 6 (echo $DB_TYPE first); line 153 ('rounded appropriately', which the percentages' any-places rule covers). The 2026-12-02 review-rules fixes are entry C2 (port.json and new cases). Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json 6cf818e0649d (plan 766b2ffb79f2), groups g1 (lane B1), g2 (lane B3): 31 cases with the oracle, all as expected at normal load (highest 1-min load 45.61 on 64 cores), image next-v2-deb-base-8d2b889261b3 (x86_64 build). The previous record (cases-summary.json 5af10e0c48b4, port-record.json cff8cb926e65) is kept in out/superseded-evidence/order-reconciliation-rerecord-1202/.

## C2 (V2)

A4 and A5 of our review's review-rules pass (reports/2026-12-02-review-rules-deep.md 561182f34405, by the checklist research/recheck/review-rules-checklist.md 6eee60018955), under our review's 2026-12-02 rulings. Native compares with _approx_equal (tests/test_outputs.py L200-205: abs(a - b) <= tol). A4 (group 1, R1): mart_revenue_by_source.avg_order_value, which native accepts within 0.01 of total_revenue / order_count (L614-622); the text states no rounding for it (L153 is about percentages) and no other cell derives from it. The port compared it exactly (rel_tol 8.9e-16), so a 2-place rounding failed the port while native accepted it. Now abs_tol 0.01; the new equivalent case avg-order-value-2-places is the reference solution with ROUND(total_revenue / order_count, 2). A5 (group 3, R2): mart_variance_details.subtotal_variance_pct and tax_variance_pct, which native accepts within 0.1 of (variance / header) * 100 (L650-660). L153 ('Percentage calculations should be rounded appropriately') leaves the places open, so the ruling narrows the port only as far as native's 0.1, and nothing native accepts fails. The port took round_places [0..38] with or_exact 4, so a whole number up to 0.5 off passed. Now abs_tol 0.1; the new negative variance-pct-0-places (expect_failed deliverables:mart_variance_details) rounds both to 0 places, more than 0.1 off on 829 and 1671 of the 2037 expected rows (evidence/verifier/review-rules-1202.json). Package unchanged; the shipped tests/ change (port.json, so task.json). Recorded from the final re-check run on the new pilot.

## C3 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'There is no network access.' The project uses no dbt packages, so it gets the variant LAYOUT 4.3 now names for that case; the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from a719283074bb to 9821ef452099; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-41d180900257ef73`; archive `deb__dbt-order-reconciliation--next-v2-41d180900257ef73.tar.gz` (sha256 a7ba55b4a46d). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 11586bb12b45, verifier `next-v2-verifier-a32771c7829d`): 20 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 5fc0ca2f11c8), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-1da550442af18fc3`; archive `deb__dbt-order-reconciliation--next-v2-1da550442af18fc3.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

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
