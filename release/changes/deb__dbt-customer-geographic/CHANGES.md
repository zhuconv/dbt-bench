# Changes in next-v2: deb__dbt-customer-geographic

Base: next-v1-archive next-v1-a8d63d3b0ddab613 (tree cf54a8d6d2eb). change.json sha256 b93426db6d81. v2.1: task version `next-v2-ef68a2559d69b75e`, archive `deb__dbt-customer-geographic--next-v2-ef68a2559d69b75e.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | V2 | verifier |
| C2 | V2 | verifier/port.json, verifier/cases/orders-per-customer-1-place |
| C3 | T1 | instruction.md |

## C1 (V2)

Port of the phase3-review-v1/deb geographic audit to the next-v2 added layer; the shipped oracle passes native and added. The audit's negatives ran as task variants in a native job in the original validation runs and are not runnable here, so under our review's workday002 rule the port's own cases count: verifier/cases, written by tools/make_cases.py from verifier/cases-spec.json (verifier/cases_spec.py), a negative for each enforced requirement (16) and 9 equivalents (staging-ephemeral and ratio-as-float added on 2026-12-01). R-backend is not enforced (DB_TYPE pinned). Expected values come from derive.py over the pinned start DB (CUSTOMER.CUSTOMER_ADDRESSES, ORDERS.ORDERS), with the audited arithmetic, instead of the audit's captured inputs. Rounding: our review's rule (2026-11-25) replaces the audit's exact cents: the three money columns hold exact values with round_places 2, and no cell is computed from them, so there are no ties. Types follow our review's type rule: the instruction declares no SQL type, so every column is checked on values only (text any type; counts integral; money and the ratio any numeric type). 'Round monetary values to 2 decimal places' (line 77) is a value rule. orders_per_customer stored as FLOAT/REAL passes within half a single-precision ULP of the exact quotient or of its rounding at 2 or more places, as the audit allowed (or_float32; our review's ruling of 2026-12-01; policy-v7.json, audit_v6.py L35-39). One audit detail changes: a missing SQL type, which the audit left pending, cannot occur on a live read. The audit's 'reads' of the address table becomes a stated rule (line 53). backend_before_code is dropped (DB_TYPE pinned: our review's DEB rule), and so are fresh_project and DBT_PROFILES_DIR (line 36), which the verifier's rebuild makes moot. Ephemeral staging, which the audit's build check allowed but its staging comparison could not capture (unknown), is accepted (our review's ruling of 2026-12-01): an ephemeral staging model is compared by running its compiled SQL read-only (package 0571935940fa). Instruction lines enforced: 35 and 39 (the profile rule), 49-53 (the source tables; line 53 the reads rule), 55-56 (the filters), 62-68 (staging models in models/staging/, sources in a YAML under models/), 70-78 (the final model in models/marts/, its join, grain, measures, rounding and table), 83-91 (the columns), 94-96 (no NULL, one row per state, non-negative), 100 (idempotence). Line 79 ('approximately 51 states') is evidence only. Not enforced: line 13 (echo $DB_TYPE), line 36, line 101. The 2026-12-02 review-rules fixes are entry C2 (port.json and new cases). Re-recorded on 2026-12-02 from the final re-check (our review; the re-check run on the current pilot is the record): pilot-2/port-record.json 59a5843ddbd9 (plan 766b2ffb79f2), groups g1 (lane D3), g2 (lane C1): 27 cases with the oracle, all as expected at normal load (highest 1-min load 59.87 on 64 cores), image next-v2-deb-base-8d2b889261b3 (x86_64 build). The previous record (cases-summary.json 93d248e7749d, port-record.json 04070cb2c976) is kept in out/superseded-evidence/customer-geographic-rerecord-1202/.

## C2 (V2)

A3 of our review's review-rules pass (reports/2026-12-02-review-rules-deep.md 561182f34405, by the checklist research/recheck/review-rules-checklist.md 6eee60018955), under our review's 2026-12-02 group-1 ruling (R1). fct_state_customers.orders_per_customer: native (tests/test_outputs.py L281-288) accepts any value within 0.1 of round(order_count / customer_count, 2). instruction.md L77 rounds monetary values only, and the ratio is a count ratio, so its places are open; no other cell derives from it. The port took round_places [2..38] with or_exact and or_float32, so a 1-place rounding (at most 0.055 off) failed the port while native accepted it. Now abs_tol 0.1 against the exact ratio (no round_places): on the 51 expected rows it gives native's verdict for every half-up, half-even, floor and ceiling rounding at 0, 1 and 2 places (612 candidates) but one ceiling, 0.8 for 101/144 = 0.70139, which native rejects only by float noise (|0.8 - 0.70| = 0.10000000000000009) and the port takes (0.0986 from the exact ratio): a non-rounding form, looser by float noise (evidence/verifier/review-rules-1202.json). The new equivalent case orders-per-customer-1-place is the reference solution with ROUND(x, 1). Package unchanged; the shipped tests/ change (port.json, so task.json). Recorded from the final re-check run on the new pilot.

## C3 (T1)

Deps sentence (LAYOUT 4.3; our review's ruling of 2026-12-02 on this sentence): instruction.md gets one last line, after a blank line: 'There is no network access.' The project uses no dbt packages, so it gets the variant LAYOUT 4.3 now names for that case; the task runs without network. The last line, after one blank line (the old text without its trailing newlines, a blank line, the sentence), so no earlier line moves. The 65 instructions that carry LAYOUT 4.3's sentence have no single place: the 30 Spider ones a bullet under Execution Requirements, 3 lines from the end; the 35 DEB ones mostly under dbt Profile Setup, 8-9 lines from the end (there it would move later lines, among them T1 sentences that change entries cite by line); ADE instructions have no such section. Our review's rule: 'If they have no fixed place, make it the last line, so no cited line moves.' The instruction's sha256 goes from adc6f69d39d3 to bf912047dcd1; every earlier line is unchanged. No check reads the instruction, so the verdicts stand; the task is re-assembled and piloted (oracle and nop).

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-31ff25972a796074`; archive `deb__dbt-customer-geographic--next-v2-31ff25972a796074.tar.gz` (sha256 ef2364c97b68). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `next-v1-deb-base-env-v4-f9368e4ec801.sif`); 1 measurement-only `[[verifier.collect]]` hook(s) removed (Q3; a measurement run adds its collector at deploy time).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 d1bbec8b9c36). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-3` (port record sha256 5852a898b916, verifier `next-v2-verifier-a32771c7829d`): 19 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 2973c0418774), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-ef68a2559d69b75e`; archive `deb__dbt-customer-geographic--next-v2-ef68a2559d69b75e.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The expected file under `tests/next-v2/expected/` that they add or replace was made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/fct_state_customers__rounded_total.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/fct_state_customers__rounded_total.jsonl` (new): fct_state_customers' reference rows with revenue_per_customer computed from the 2-place total_revenue.

L89 lists revenue_per_customer under L76's sums and averages, and L77 rounds money to 2 places, but no line says whether the average divides the exact revenue sum or the 2-place total_revenue. Dividing the rounded total_revenue by customer_count is a reasonable reading, and the original tests compute the column that way. It differs from the reference at 2 places in NE (888.26 / 4 = 222.065, rounded up 222.07 against 222.06) and WI (5460.35 / 10 = 546.035, rounded up 546.04 against 546.03). This file is that reading. Seven of its quotients (AR, KS, MS, ND, NE, NM, WI) are exact half cents, where the 2-place rule accepts either cent, so the half-up, half-even and DOUBLE roundings of the reading all pass.

### v2.1-4 (V2)

`tests/next-v2/task.json`: fct_state_customers also accepts revenue_per_customer computed from the rounded total_revenue, round(total_revenue / customer_count, 2); the reference passes as before.

fct_state_customers now accepts revenue_per_customer from the exact revenue sum (the reference, tried first, passes as before) or from the 2-place total_revenue, each rounded to 2 places. avg_order_value keeps its one reading (L76, L88 state it), and every other column is judged as before. An answer a cent off both readings, or truncated, is still rejected.
