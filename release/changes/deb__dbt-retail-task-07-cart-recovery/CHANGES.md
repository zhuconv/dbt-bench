# Changes in next-v2: deb__dbt-retail-task-07-cart-recovery

Base: variant phase3-instruction-01585e9bfa3892d6 (tree 772015f145f4). change.json sha256 7aaa0d412d43. v2.1: task version `next-v2-07ec4f1aa90846ee`, archive `deb__dbt-retail-task-07-cart-recovery--next-v2-07ec4f1aa90846ee.tar.gz`; the last section, v2.1, lists what changed since v2.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | T1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | E1 | instruction.md |
| C5 | T2 | solution/ |
| C6 | T2 | solution/ |
| C7 | T2, E1 | solution/ |
| C9 | T1 | instruction.md |
| C10 | T1 | instruction.md |
| C8 | V2 | verifier |

## C1 (T1)

Fractional vs hour-boundary hours differ on every row (cart_base 1500x2, fct 592x2 cells); gold reading (fractional) written.

## C2 (T1)

items_total added to the Final Output Columns list; the phase-3 sentence already requires it in the final table.

## C3 (T1)

'(see gold standard)' replaced by the reference's explicit tags for cart_base and customer_context (our review scan: unavailable_reference).

## C4 (E1)

Canonical deps sentence (LAYOUT 3.2/4.3).

## C5 (T2)

fct now carries items_total from cart_base (both branches); phase-3 derivation agrees on all 592 rows.

### Replaced reference (C5, T2): the original solution

- **What:** `solution/solve.sh` (7c529f678e7c); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-07-cart-recovery/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:fct_cart_recovery_priority).
  - `main.fct_cart_recovery_priority`: 530 of 592 gold rows differ (530 cells; the original has 592 rows); SQL types the port rejects: `items_total` None (the port allows @numeric).
    - cart_id = "0241500b-0f9b-4df6-a2fc-2fe975cdf7f7": `items_total` is NULL in the original, "1081.2800" in gold.
- **Problem:** `original/solution/solve.sh` L1101-1299: fct_cart_recovery_priority (the DuckDB branch; the Snowflake branch L901-1099 likewise) does not select items_total, which the cart base carries (L475, L569)
- **Why not used:** contradicts instruction.md L25: "The final mart must include **all** of the columns below (order not enforced):"; contradicts instruction.md L28: "- item_line_count, distinct_variants, total_quantity, items_total".

## C6 (T2)

echo $DB_TYPE is the first command.

### Replaced reference (C6, T2): the original solution

- **What:** `solution/solve.sh` (7c529f678e7c); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-07-cart-recovery/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:fct_cart_recovery_priority).
  - `main.fct_cart_recovery_priority`: 530 of 592 gold rows differ (530 cells; the original has 592 rows); SQL types the port rejects: `items_total` None (the port allows @numeric).
    - cart_id = "0241500b-0f9b-4df6-a2fc-2fe975cdf7f7": `items_total` is NULL in the original, "1081.2800" in gold.
- **Problem:** `original/solution/solve.sh` L54-55: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake setup blocks (L4-49); the instruction asks for `echo $DB_TYPE` before any code is written
- **Why not used:** contradicts instruction.md L318: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`.".

## C7 (T2, E1)

No dbt deps in the reference: offline dbt deps on a hub entry empties the preinstalled dbt_packages on the image this port was first run on (our review-base:1.0.0-amd64, _runs/cart-orig-oracle-1/meta.json). next-v2's images name the local dbt_utils 1.3.3, where the original's dbt deps installs it offline (orig-1, 2026-12-01), so there this entry changes no output.

### Replaced reference (C7, T2, E1): the original solution

- **What:** `solution/solve.sh` (7c529f678e7c); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-retail-task-07-cart-recovery/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:fct_cart_recovery_priority).
  - `main.fct_cart_recovery_priority`: 530 of 592 gold rows differ (530 cells; the original has 592 rows); SQL types the port rejects: `items_total` None (the port allows @numeric).
    - cart_id = "0241500b-0f9b-4df6-a2fc-2fe975cdf7f7": `items_total` is NULL in the original, "1081.2800" in gold.
- **Problem:** `original/solution/solve.sh` L1304: runs `dbt deps` although the packages are preinstalled and there is no network. On the image this entry was made on (our review-base:1.0.0-amd64, whose project packages.yml had a hub entry) an offline `dbt deps` emptied the preinstalled dbt_packages; on next-v2's image the packages.yml names the local dbt_utils 1.3.3, and the call installs it offline (the original's run in result; evidence), so it changes nothing there
- **Why not used:** evidence beyond the text: The original runs `dbt deps` (solve.sh L1304) although the task ships its packages installed with no network access; the original instruction says nothing about packages. What decides it is its rows: 530 of 592 gold rows differ and `items_total` is NULL where gold has a number, which the port rejects as a non-numeric type..

## C9 (T1)

cart_add_net has no formula in the text (only the column list, L64), and L201 forbids coalescing the event counts, so the plain add_to_cart_count - remove_from_cart_count gives NULL for the 4102 of 5029 sessions without events. Native reads both counts as 0 when NULL and requires their difference (test_outputs.py L741-744): 0 in all 100 sampled sessions. Gold (derive_expected.py L49) is coalesce(add, 0) - coalesce(remove, 0), 0 for those 4102 sessions. Appended to L206, no line added: 'Calculate `cart_add_net` as `coalesce(add_to_cart_count, 0) - coalesce(remove_from_cart_count, 0)`, so it is 0 for a session with no events.' Review D-1 (reports/2026-12-02-review-rules-deep.md), R4; approved by our review (our decision log 2026-12-02, fifth batch). Negative: cart-add-net-null.

## C10 (T1)

L201 ('Do not coalesce event counts in the final select; allow NULL when a session has no events') sits in the session model's section, and nothing states the final model's form for the four session counts it carries. Native requires them NULL where the session has no events (81 of its 100 sampled fct rows; the sample comparison), and gold carries the session values as they are (derive_expected.py L67; NULL in 472 of 592 fct rows). Appended to L201, no line added: 'This also holds in `fct_cart_recovery_priority`, which carries `checkout_event_count`, `payment_error_count`, `add_to_cart_count` and `remove_from_cart_count` from the session signals as they are: NULL when the session has no events.' Review D-2, R4; approved by our review (fifth batch: L201's 'allow NULL' also covers the final model's four session counts). Negative: final-session-counts-coalesced (also review C-4).

## C8 (V2)

Verifier port (PORTING.md, template pendo001) from the phase-2/3 audits. Expected rows come from the audit's own derivation over the start database; its ten raw inputs and profile equal the audit's capture. The five relations are checked for interface and values. checks.py holds the project and SQL-form rules the instruction states, each citing its line (our review's rule for DEB project checks, 2026-11-25): exactly five models, folders, tags, ref only and no source() or macros, relations via ref, no wall clock, the upstream limit, select * over sessions and events, MAX(CASE) consent flags, and the status filter in the join. The verifier package's project rule checks the profile name (L340), and profile_path the profile's database path (L345). Dropped: SUM(CASE) session counts without FILTER, because L192 is cross-DB advice that a pinned DB_TYPE makes moot; the shipped reference's count(*) filter passes. db_type_first is moot. 25 cases plus the oracle, all as expected. The 10 old local cases map to new ones (old-cases-mapping.json). Every negative names its expected failure (case.json expect_failed). The recorded run was at normal load (run_cases.py rules).
2026-12-02 (review-rules deep pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7; rulings our decision log 2026-12-02, third and fifth batches):
- A-1: the 15 non-integer numeric columns without a policy tolerance take abs_tol 1e-6, native's round(float(x), 6) band. The R1-exception check on gold came first (evidence/r1-exception-check.json): ROUND(x, 6) changes no gold value of these columns and no derived cell (cart_merch_value, the value score, priority_score, priority_tier, the recovery window, incentive_flag). Equivalent case: merch-value-double-sum.
- T1 C9 (cart_add_net, L206) and C10 (the final model's four session counts, L201), with the negatives cart-add-net-null and final-session-counts-coalesced.
- C negatives: session-counts-coalesced, ratio-zero-when-no-events and depth-no-else (C-1); consent-null-flags (C-2); final-item-rollups-coalesced and final-inventory-level-ok (C-3); final-session-counts-coalesced (C-4).
- 34 cases plus the oracle now. The recorded pilot (build-5) and run (cases-5) predate these changes; the changed port's record is the re-check's new pilot and run (decisions.md, the 12-02 process).
- Check, not a record: a pilot of the new port (out/review-fixes/deb__dbt-retail-task-07-cart-recovery/pilot-1) ran the oracle, the witness, the 9 new cases and the 3 cases that touch a relaxed column. 14 of 14 were as expected at normal load (evidence/check-run-2026-12-02.json), and every new negative failed native and its named deliverable.
- merch-value-double-sum on the current re-check pilot (the exact port): native 1, reward 0, its values failing in cart_base and fct (evidence/check-run-old-port-2026-12-02.json). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-retail-task-07-cart-recovery/pilot-2 (port-record.json 760f5a6510de), and the cases summaries are the summary.json of the groups g1, g2, g3, x1, from the lanes that ran them (the oracle in g1; the shared nop group left out): 35 cases, every one as expected at normal load (highest 1-minute load 55.56 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-retail-task-07-cart-recovery/build-5 and out/verifier-pilot/deb__dbt-retail-task-07-cart-recovery/cases-5/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-e8faeb3a2827f989`; archive `deb__dbt-retail-task-07-cart-recovery--next-v2-e8faeb3a2827f989.tar.gz` (sha256 a48bce415b66). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (was `deb-base-env-v4.sif`).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 760f5a6510de, verifier `next-v2-verifier-a32771c7829d`): 22 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 57b463d278d1), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-07ec4f1aa90846ee`; archive `deb__dbt-retail-task-07-cart-recovery--next-v2-07ec4f1aa90846ee.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/task.json` |
| v2.1-2 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-3 | T1 | `instruction.md` |
| v2.1-4 | V2 | `tests/next-v2/task.json` |
| v2.1-5 | V2 | `tests/next-v2/checks.py` |

### v2.1-1 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-2 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-3 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-4 (V2)

`tests/next-v2/task.json`: a column NULL in every row of the reference, whose type no line gives, may have any type.

These columns are NULL in every row of the reference, and the instruction gives them no SQL type, so their declared types only repeated the reference's own choice: an answer whose NULL column had another type, such as the INTEGER that an untyped NULL gets, matched every value and failed only the type check. Any SQL type is accepted now; the values check still requires NULL in every row.

### v2.1-5 (V2)

`tests/next-v2/checks.py`: consent_max_case accepts the max(case ...) form wherever the flag's alias is put (inside coalesce or a cast, or renamed in a later select).

Line 235 states the form of the consent flags, max(case ... then 1 else 0 end) with coalesce(..., 0), but not where the alias goes. The check required the alias on the max(...) itself, so coalesce(max(case ...), 0) as email_consent in one expression, a cast of max(case ...), or a pivot whose max(case ...) columns a later select renames to the flag failed although each builds the flag as line 235 says. These forms are now accepted; a flag built without max(case ...), such as bool_or, still fails.
