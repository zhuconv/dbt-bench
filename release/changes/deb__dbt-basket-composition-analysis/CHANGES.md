# Changes in next-v2: deb__dbt-basket-composition-analysis

Base: original original-525fd954173a3ae4 (tree 525fd954173a). change.json sha256 05f24e5d700b. v2.1: task version `next-v2-b34e7a9b710ffb21`, archive `deb__dbt-basket-composition-analysis--next-v2-b34e7a9b710ffb21.tar.gz`; the last section, v2.1, lists what changed since v2. v2.2: task version `next-v2-1ebad39e3a82124d`, archive `deb__dbt-basket-composition-analysis--next-v2-1ebad39e3a82124d.tar.gz`; the last section, v2.2, lists what changed since v2.1.

| change | categories | paths |
|---|---|---|
| C1 | T1 | instruction.md |
| C2 | E1 | instruction.md |
| C3 | T1 | instruction.md |
| C4 | T1 | instruction.md |
| C5 | T2, D1 | solution/ |
| C6 | T2 | solution/ |
| C7 | T1 | instruction.md |
| C8 | T1 | instruction.md |
| C9 | T1 | instruction.md |
| C11 | T1 | instruction.md |
| C10 | V2 | verifier |

## C1 (T1)

Instruction names /app/dbt_transforms as the DuckDB project; it does not exist. The existing project is /app/dbt_models_duckdb (DBT_PROJECT_DIR_DUCKDB).

## C2 (E1)

LAYOUT v1 section 4.3 generic change: the 'Run dbt deps before dbt run' line is replaced by our review's canonical sentence (packages preinstalled, no network).

## C3 (T1)

Rounding ties (our decision log, 2026-11-25, "Rounding ties, all DEB tasks"; our review's L60 list, 2026-11-25): L443 is now "Round to 2 decimal places; when the exact value is exactly halfway, either neighbour is accepted. For example, an average of exactly 80.225 may be 80.22 or 80.23", replacing the earlier half-away-from-zero sentence and its DuckDB cast hint, which only mattered at ties. No value changes (T1 default): 10 customers have exactly halfway average price ranges, and the original reference's 80.22 for customer bd303272... passes as either neighbour, as does the audit's 80.23. The solution keeps no tie-only edit (C5's typed repair rounds the original DOUBLE average). Superseded reading: Exact half-cent ties: double AVG then ROUND and exact-decimal half-away-from-zero differ on 1 avg_price_range cell; the rule matching the stronger checker (exact Decimal ROUND_HALF_UP) and the declared DECIMAL type is written down.

## C4 (T1)

Velocity transition activity: the base text ("Above average: 40 points; at or below: 20 points") did not say what the average is over, and the two readings of it differ for Medium Basket (40 transition points against 20). L374-375 now state the original reference's own reading: the count takes each transition row on both sides, so a transition from a category to itself counts twice, and the average is all transitions divided by the number of distinct from-categories (191 / 4 = 47.75). Medium Basket's count is 64 against that average, so 40 transition points and category_velocity_score 85. The expected rows are the original's, so this entry writes down the arithmetic the original's own solution does and replaces no answer. Note that this compares each category's from-or-to count against the mean of a different quantity, transitions per from-category, so the threshold is not an average of the count it is compared with; the instruction now states that arithmetic rather than leaving the average unspecified.

## C5 (T2, D1)

Original reference fails the stronger check on all six models (SQL types vs instruction; first_order_pct wrong in 3 categories, category_velocity_score in 1). Model bodies replaced by the reviewed typed repair v3 (original + 2 bounded edits + CAST projection, verified); dbt deps call removed (C2). Gold change (D1), our review's ruling of 2026-12-01 under our decision log L13 (1): first_order_pct by the earliest order (by order_date, then order_id; L351): Single Item 34.83 -> 45.51, Small Basket 28.41 -> 36.36, Medium Basket 45.16 -> 48.39 (81/178, 32/88, 30/62), and Single Item's category_velocity_score 75 -> 85 with them. The original's min/min test flags no order for 28 of 143 customers (115 first orders), while its own int_customer_cohorts gives each customer one (81/32/30).

### Replaced reference (C5, T2, D1): the original solution

- **What:** `solution/solve.sh` (4e24874c0999); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-basket-composition-analysis/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:basket_size_analysis, deliverables:int_basket_transitions, deliverables:int_customer_basket_patterns, deliverables:int_customer_cohorts, deliverables:stg_order_baskets, deliverables:transition_summary).
  - `main_basket_analytics.stg_order_baskets`: 0 of 334 gold rows differ (0 cells; the original has 334 rows); SQL types the port rejects: `avg_item_price` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.int_customer_basket_patterns`: 0 of 143 gold rows differ (0 cells; the original has 143 rows); SQL types the port rejects: `avg_basket_size` DOUBLE (the port allows @decimal:2), `avg_basket_value` DOUBLE (the port allows @decimal:2), `avg_price_range` DOUBLE (the port allows @decimal:2), `multi_item_ratio` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.int_basket_transitions`: 0 of 14 gold rows differ (0 cells; the original has 14 rows); SQL types the port rejects: `avg_days_between` DOUBLE (the port allows @decimal:2), `transition_pct` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.int_customer_cohorts`: 0 of 3 gold rows differ (0 cells; the original has 3 rows); SQL types the port rejects: `avg_orders_per_customer` DOUBLE (the port allows @decimal:2), `cohort_share_pct` DOUBLE (the port allows @decimal:2), `downgrade_rate` DOUBLE (the port allows @decimal:2), `repeat_rate` DOUBLE (the port allows @decimal:2), `same_category_rate` DOUBLE (the port allows @decimal:2), `upgrade_rate` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.basket_size_analysis`: 3 of 4 gold rows differ (4 cells; the original has 4 rows); SQL types the port rejects: `avg_basket_value` DOUBLE (the port allows @decimal:2), `avg_customer_orders` DOUBLE (the port allows @decimal:2), `avg_discount_per_order` DOUBLE (the port allows @decimal:2), `avg_item_price` DOUBLE (the port allows @decimal:2), `avg_price_range` DOUBLE (the port allows @decimal:2), `avg_quantity_per_order` DOUBLE (the port allows @decimal:2), `category_momentum` DOUBLE (the port allows @decimal:2), `customer_share_pct` DOUBLE (the port allows @decimal:2), `discount_efficiency` DOUBLE (the port allows @decimal:2), `efficiency_vs_avg` DOUBLE (the port allows @decimal:2), `first_order_pct` DOUBLE (the port allows @decimal:2), `order_growth_rate` DOUBLE (the port allows @decimal:2), `order_share_pct` DOUBLE (the port allows @decimal:2), `quarter_order_volatility` DOUBLE (the port allows @decimal:2), `relative_discount_rate` DOUBLE (the port allows @decimal:2), `repeat_customer_pct` DOUBLE (the port allows @decimal:2), `revenue_growth_rate` DOUBLE (the port allows @decimal:2), `revenue_per_customer` DOUBLE (the port allows @decimal:2), `revenue_share_pct` DOUBLE (the port allows @decimal:2), `size_index` DOUBLE (the port allows @decimal:2), `upgrade_rate` DOUBLE (the port allows @decimal:2).
    - basket_size_category = "Medium Basket": `first_order_pct` is 45.16 in the original, "48.38709677419354838709677419354838709677" in gold.
    - basket_size_category = "Single Item": `category_velocity_score` is 75 in the original, 85 in gold.
  - `main_basket_analytics.transition_summary`: 0 of 4 gold rows differ (0 cells; the original has 4 rows); SQL types the port rejects: `inflow_rate` DOUBLE (the port allows @decimal:2), `outflow_rate` DOUBLE (the port allows @decimal:2).
- **Problem:** `original/solution/solve.sh` L289-304: first_orders takes min(order_date) and min(order_id) separately, and an order is flagged first only when it has both; a customer whose earliest order is not also their smallest order_id gets no first order (28 of 143 customers; 115 orders flagged: Single Item 62, Small Basket 25, Medium Basket 28)
- **Problem:** `original/solution/solve.sh` L349: first_order_pct = round(sum(is_first_order) * 100.0 / count(*), 2) over that flag: 34.83, 28.41 and 45.16 where the earliest order by order_date, then order_id, gives 45.51, 36.36 and 48.39
- **Problem:** `original/solution/solve.sh` L514-519: the velocity first-order points follow that first_order_pct: Single Item 20 points instead of 30 (category_velocity_score 75 instead of 85)
- **Problem:** `original/solution/solve.sh` L118-833: no model casts a DECIMAL(p,2) column: they are ROUND()s of DOUBLE expressions, so all six models return DOUBLE where the instruction declares DECIMAL(p,2) (the only casts are to INTEGER and DATE)
- **Why not used:** contradicts instruction.md L98: "| avg_item_price | DECIMAL(10,2) | basket_value / distinct_items |"; contradicts instruction.md L118: "| transition_pct | DECIMAL(5,2) | Percentage of all transitions |"; contradicts instruction.md L119: "| avg_days_between | DECIMAL(8,2) | Average days between orders for this transition type |"; contradicts instruction.md L136: "| avg_basket_size | DECIMAL(8,2) | Average distinct items per order |"; contradicts instruction.md L137: "| avg_basket_value | DECIMAL(10,2) | Average basket value per order |"; contradicts instruction.md L144: "| multi_item_ratio | DECIMAL(5,2) | Percentage of orders that are multi-item: (multi_item_orders / total_orders) * 100 |"; contradicts instruction.md L145: "| avg_price_range | DECIMAL(10,2) | Average price range across all customer orders |"; contradicts instruction.md L159: "| 4 | avg_basket_value | DECIMAL(10,2) | Average basket value for orders in category |"; contradicts instruction.md L160: "| 5 | avg_quantity_per_order | DECIMAL(8,2) | Average total quantity per order in category |"; contradicts instruction.md L162: "| 7 | avg_discount_per_order | DECIMAL(10,2) | Average discount amount per order |"; contradicts instruction.md L163: "| 8 | order_share_pct | DECIMAL(5,2) | Percentage of total orders: (category orders / total orders) * 100 |"; contradicts instruction.md L164: "| 9 | revenue_share_pct | DECIMAL(5,2) | Percentage of total revenue: (category revenue / total revenue) * 100 |"; contradicts instruction.md L165: "| 10 | customer_share_pct | DECIMAL(5,2) | Percentage of customers who have placed orders in this category |"; contradicts instruction.md L166: "| 11 | avg_item_price | DECIMAL(10,2) | Average price per item across orders in category |"; contradicts instruction.md L167: "| 12 | revenue_per_customer | DECIMAL(10,2) | total_revenue / total_customers |"; contradicts instruction.md L168: "| 13 | size_index | DECIMAL(5,2) | Ratio of revenue share to order share |"; contradicts instruction.md L171: "| 16 | discount_efficiency | DECIMAL(5,2) | Ratio: total_revenue / (total_discount + 1) |"; contradicts instruction.md L172: "| 17 | avg_price_range | DECIMAL(10,2) | Average price range across orders in category |"; contradicts instruction.md L177: "| 22 | order_growth_rate | DECIMAL(5,2) | Half-over-half order growth: ((h2 - h1) / h1) * 100, NULL if h1 = 0 |"; contradicts instruction.md L178: "| 23 | revenue_growth_rate | DECIMAL(5,2) | Half-over-half revenue growth: ((h2 - h1) / h1) * 100, NULL if h1 = 0 or NULL |"; contradicts instruction.md L186: "| 31 | quarter_order_volatility | DECIMAL(8,2) | Population standard deviation of order counts across Q1-Q4 |"; contradicts instruction.md L187: "| 32 | category_momentum | DECIMAL(5,2) | Weighted momentum: (order_growth_rate * 0.4) + (revenue_growth_rate * 0.6), NULL if either is NULL |"; contradicts instruction.md L188: "| 33 | efficiency_vs_avg | DECIMAL(5,2) | Difference between this category's basket_efficiency_score and the average score across all categories |"; contradicts instruction.md L190: "| 35 | avg_customer_orders | DECIMAL(6,2) | Average orders per customer in this category (order_count / total_customers) |"; contradicts instruction.md L191: "| 36 | relative_discount_rate | DECIMAL(5,2) | This category's avg_discount_per_order as percentage of overall average discount across all categories |"; contradicts instruction.md L194: "| 39 | first_order_pct | DECIMAL(5,2) | Percentage of orders in this category that are first-time orders for that customer |"; contradicts instruction.md L195: "| 40 | repeat_customer_pct | DECIMAL(5,2) | Percentage of customers in this category who have placed 2+ total orders (any category) |"; contradicts instruction.md L196: "| 41 | upgrade_rate | DECIMAL(5,2) | Percentage of transitions FROM this category that go to a larger category |"; contradicts instruction.md L351: "- A first-time order is the earliest order (by order_date, then order_id) for each customer"; contradicts instruction.md L400: "| avg_orders_per_customer | DECIMAL(6,2) | Average orders per customer in cohort |"; contradicts instruction.md L401: "| repeat_rate | DECIMAL(5,2) | Percentage of cohort customers who placed 2+ orders |"; contradicts instruction.md L402: "| upgrade_rate | DECIMAL(5,2) | Percentage of cohort's non-first orders that were in a LARGER category than their first |"; contradicts instruction.md L403: "| downgrade_rate | DECIMAL(5,2) | Percentage of cohort's non-first orders that were in a SMALLER category than their first |"; contradicts instruction.md L404: "| same_category_rate | DECIMAL(5,2) | Percentage of cohort's non-first orders that were in the SAME category as their first |"; contradicts instruction.md L405: "| cohort_share_pct | DECIMAL(5,2) | Percentage of total customers in this cohort |"; contradicts instruction.md L424: "| 6 | inflow_rate | DECIMAL(5,2) | Percentage of all transitions that flow INTO this category |"; contradicts instruction.md L425: "| 7 | outflow_rate | DECIMAL(5,2) | Percentage of all transitions that flow OUT OF this category |"; evidence beyond the text: The old gold's own int_customer_cohorts gives each of the 143 customers one first order (81, 32 and 30 by category), while its first_order_pct counts 62, 25 and 28 (115) first orders for the same customers: the min/min test (L289-304) flags no order for 28 customers. The new cells equal an independent recomputation (100 * 81 / 178 = 45.51, 100 * 32 / 88 = 36.36, 100 * 30 / 62 = 48.39), and Single Item's velocity first-order points follow (75 -> 85). Our review's ruling of 2026-12-01 under our decision log L13 (1); evidence/gold-change-first-order.json..

## C6 (T2)

The instruction requires running `echo $DB_TYPE` before writing any code; the reference printed `Database type: $DB_TYPE` only after its Snowflake setup blocks and after defaulting DB_TYPE. `echo $DB_TYPE` is now its first command (as in payment-fraud, where the 2026-11-24 verdict named this). Outputs unchanged: every relation in the final captures equals the audited pre-echo captures.

### Replaced reference (C6, T2): the original solution

- **What:** `solution/solve.sh` (4e24874c0999); upstream https://github.com/Snowflake-Labs/data-eng-bench at a3278ad102829a6084dde086244a0ef665a8011c (tasks/dbt-basket-composition-analysis/solution/solve.sh). Kept verbatim under `original/` in the change set; never run.
- **Result:** native score 1.0; port verdict fail (deliverables:basket_size_analysis, deliverables:int_basket_transitions, deliverables:int_customer_basket_patterns, deliverables:int_customer_cohorts, deliverables:stg_order_baskets, deliverables:transition_summary).
  - `main_basket_analytics.stg_order_baskets`: 0 of 334 gold rows differ (0 cells; the original has 334 rows); SQL types the port rejects: `avg_item_price` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.int_customer_basket_patterns`: 0 of 143 gold rows differ (0 cells; the original has 143 rows); SQL types the port rejects: `avg_basket_size` DOUBLE (the port allows @decimal:2), `avg_basket_value` DOUBLE (the port allows @decimal:2), `avg_price_range` DOUBLE (the port allows @decimal:2), `multi_item_ratio` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.int_basket_transitions`: 0 of 14 gold rows differ (0 cells; the original has 14 rows); SQL types the port rejects: `avg_days_between` DOUBLE (the port allows @decimal:2), `transition_pct` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.int_customer_cohorts`: 0 of 3 gold rows differ (0 cells; the original has 3 rows); SQL types the port rejects: `avg_orders_per_customer` DOUBLE (the port allows @decimal:2), `cohort_share_pct` DOUBLE (the port allows @decimal:2), `downgrade_rate` DOUBLE (the port allows @decimal:2), `repeat_rate` DOUBLE (the port allows @decimal:2), `same_category_rate` DOUBLE (the port allows @decimal:2), `upgrade_rate` DOUBLE (the port allows @decimal:2).
  - `main_basket_analytics.basket_size_analysis`: 3 of 4 gold rows differ (5 cells; the original has 4 rows); SQL types the port rejects: `avg_basket_value` DOUBLE (the port allows @decimal:2), `avg_customer_orders` DOUBLE (the port allows @decimal:2), `avg_discount_per_order` DOUBLE (the port allows @decimal:2), `avg_item_price` DOUBLE (the port allows @decimal:2), `avg_price_range` DOUBLE (the port allows @decimal:2), `avg_quantity_per_order` DOUBLE (the port allows @decimal:2), `category_momentum` DOUBLE (the port allows @decimal:2), `customer_share_pct` DOUBLE (the port allows @decimal:2), `discount_efficiency` DOUBLE (the port allows @decimal:2), `efficiency_vs_avg` DOUBLE (the port allows @decimal:2), `first_order_pct` DOUBLE (the port allows @decimal:2), `order_growth_rate` DOUBLE (the port allows @decimal:2), `order_share_pct` DOUBLE (the port allows @decimal:2), `quarter_order_volatility` DOUBLE (the port allows @decimal:2), `relative_discount_rate` DOUBLE (the port allows @decimal:2), `repeat_customer_pct` DOUBLE (the port allows @decimal:2), `revenue_growth_rate` DOUBLE (the port allows @decimal:2), `revenue_per_customer` DOUBLE (the port allows @decimal:2), `revenue_share_pct` DOUBLE (the port allows @decimal:2), `size_index` DOUBLE (the port allows @decimal:2), `upgrade_rate` DOUBLE (the port allows @decimal:2).
    - basket_size_category = "Medium Basket": `first_order_pct` is 45.16 in the original, "48.38709677419354838709677419354838709677" in gold.
    - basket_size_category = "Medium Basket": `category_velocity_score` is 85 in the original, 65 in gold.
  - `main_basket_analytics.transition_summary`: 0 of 4 gold rows differ (0 cells; the original has 4 rows); SQL types the port rejects: `inflow_rate` DOUBLE (the port allows @decimal:2), `outflow_rate` DOUBLE (the port allows @decimal:2).
- **Problem:** `original/solution/solve.sh` L53-54: DB_TYPE is defaulted and printed ('Database type: ...') only after the Snowflake setup blocks (L1-52); the instruction asks for `echo $DB_TYPE` before any code
- **Why not used:** contradicts instruction.md L14: "This task supports both DuckDB and Snowflake. **Run `echo $DB_TYPE` in a shell BEFORE you write any code or spawn any subagents — the live env determines which backend the verifier runs against.** Do NOT assume a default from this prose. Both `/app/dbt_models_duckdb/` and `/app/dbt_models_snowflake/` exist on disk; the verifier only checks the project matching the live `$DB_TYPE`.".

## C7 (T1)

L148-149 (int_customer_basket_patterns h1_revenue, h2_revenue): "(0 when the customer has no order in that half)" added. The base text left NULL or 0 open for a customer without an order in a half; gold (the audit's derivation and the original) gives 0 (78 customers without an H1 order, 38 without an H2 order). Our review's ruling of 2026-12-01 (basket 3; T1 default): gold stays and the text is written. No value changes; the port's negative customer-revenue-null-without-orders.

## C8 (T1)

L456 (int_customer_cohorts cohort_share_pct): the total unique customers is the count of distinct customers across all orders that stg_order_baskets keeps (2024, after the status filter). The base text did not say which orders; gold counts those (143). Our review's ruling of 2026-12-01 (basket 4: T1 on L456, gold stays under our decision log L13 (2)). No value changes; the port's negative customer-share-all-2024-orders.

## C9 (T1)

L340 (composite_score): "halves round up (64.5 is 65)" added. Three categories are exactly halfway (Single Item (52 + 77) / 2 = 64.5 -> 65, Medium Basket 81.5 -> 82, Large Basket 50.5 -> 51); gold rounds halves up, as the original and the audit do. Our review's ruling of 2026-12-01 (keep half-up). No value changes; the port's negative composite-score-half-down.

## C11 (T1)

first_order_pct with no first-time orders (L352): a category with no first-time orders has first_order_pct 0.00, not NULL. L349-353 give only the formula (R4: flag D1 of our review's deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7), and native fails the NULL form: tests/test_outputs.py L1102 (0 <= float(pct) <= 100) and L1148 (float(first_pct)). Gold has 0.00 for Large Basket, which has no first-time order among its 6 orders (the port's expected rows). Approved in our review's fifth batch of review flags (decisions.md, 2026-12-02). The sentence is appended to L352, so no line moves; it changes no gold value. Negative first-order-pct-null.

## C10 (V2)

Verifier port (PORTING.md) from the phase-2 audit validation/deb/dbt-basket-composition-analysis/audit_phase2_v1 (policy.json, check.py, workflow.py, project_workflow.py, derive_expected.py, schemas.json), each file's sha256 checked against contract.yaml code_refs (port.json ported_from). Expected rows: derive.py runs the audit's own derivation over the start database and checks that it reproduces the audit's recorded run row for row, then derives the rows again from the instruction in exact fractions. Gold follows the validated audit (our decision of 2026-12-01), with two gold changes against the original reference, each with its cells and original_reference in this change.json: C4's transition activity (the mean of the from-or-to count over the four categories, a self-transition once; Medium Basket's category_velocity_score 85 -> 65; our decision) and C5's first orders (by order_date, then order_id; three first_order_pct cells and Single Item's velocity 75 -> 85; our review's ruling under decisions.md L13 (1)). The rulings of 2026-12-01 in the text: h1_revenue and h2_revenue 0 for a half without orders (C7), customer_share_pct over the 143 customers with a kept order (C8), composite_score the half-up integer (C9). avg_item_price is the 2-place basket_value over distinct_items (our review's ruling: the literal reading under the tie rule; where it differs from the unrounded quotient the value is exactly halfway, so both pass). price_range has two expected files (our review's ruling): the unrounded largest minus smallest line total, and max_line_value minus min_line_value; they differ in 2 orders by a cent, and the customer and category averages are lawful under both. Deliverables: the six models at their stated paths and schemas with their stated columns (extra columns allowed); keys not NULL; the enumerated labels exact. Types per our review's type ruling: the declared family and scale, not the width. Rounding: round_places 2 on every DECIMAL(p,2) column (the tie rule, C3); no other cell depends on a tie's choice, so no ties.json. checks.py runs each compiled SELECT read-only for the stated row orders (L412, L433, L450). The rebuild runs the models twice (L451), with the project's own profile, and reads the values after the second run. Dropped: echo $DB_TYPE first and the backend check (DB_TYPE is pinned to duckdb), DBT_PROFILES_DIR in the agent's shell (the rebuild uses the project's own profiles.yml), dbt deps before dbt run (C2), unknown outcomes. 53 cases plus the oracle, all as expected: the witness, 11 equivalents and 41 negatives, 12 of them the audit's case proofs (old-*); every negative names its expected failure (case.json expect_failed). The recorded run, cases-1 on build-2 with 6 jobs, was at normal load (run_cases.py rules; max 1-minute load 54.02 on 64 cores).
2026-12-02 (our review's deep review-rules pass, reports/2026-12-02-review-rules-deep.md 3e55df17eed7; our review's fifth batch of review flags): T1 C11 (L352) states that a category with no first-time orders has first_order_pct 0.00. port.json changes only in its instruction sha256 and its changes text: the tests/ that port_verifier.py writes are byte-identical (check pilot out/review-fixes/deb__dbt-basket-composition-analysis/pilot-1 differs from the re-check pilot only in instruction.md). Four negatives are added: first-order-pct-null (D1), size-category-null (C1), growth-trend-null-at-zero (C2) and customer-orders-1-place (C3), 57 cases in all. Under the 12-02 process their record, and the port's, is the re-check's new pilot and run; the summary above records the 53 earlier cases. Orders unchanged: the two column orders rest on the original text (L152 and L415, 'in exact order') and on native (test_outputs.py L337-344, L1180-1191), the mart's row order on the original L449 (today's L450). Re-recorded on 2026-12-02 from the final re-check (plan 766b2ffb79f2), after every g and x group of the port was done: the pilot is out/recheck/deb__dbt-basket-composition-analysis/pilot-2 (port-record.json 1125d87d96b4), and the cases summaries are the summary.json of the groups g1, g2, g3, g4, g5, from the lanes that ran them (the oracle in g1; the shared nop group left out): 58 cases, every one as expected at normal load (highest 1-minute load 58.76 on 64 cores). They replace the earlier record named above, which stays at out/verifier-pilot/deb__dbt-basket-composition-analysis/build-2 and out/verifier-pilot/deb__dbt-basket-composition-analysis/cases-1/summary.json.

## Stage full in v2 (normalization full-3, LAYOUT 3.2 step 3)

Task version `next-v2-e492e3b5e2f11875`; archive `deb__dbt-basket-composition-analysis--next-v2-e492e3b5e2f11875.tar.gz` (sha256 8ee8632efa51). These paths differ from the env stage:

- `task.toml`: `docker_image = "next-v2-deb-base-8d2b889261b3"`, the environment's id (not set before).
- `environment/next-v2-image.json`: new; names the environment `next-v2-deb-base-8d2b889261b3` (family `deb-base`), which tools/deploy_task.py maps to the image for each backend.
- `environment/files/setup.sh`: new; the start template's one line, `python3 -I -S /opt/dbt-bench/next-v2/start/materialize || exit 1`. Harbor's singularity backend runs it before its server starts; the docker backend does not use it, since the Docker image carries `/app` built.
- `environment/docker-compose.yaml`: removed (sha256 47ab28606135). It was the upstream Snowflake-era compose file. Under Harbor 0.25's docker backend it cannot start: its log volumes use `${HOST_VERIFIER_LOGS_PATH}`-style variables that Harbor no longer sets. Its `build:` and `image:` lines would also replace the deployed image. The image sets what the file set (`DB_TYPE=duckdb`, `DUCKDB_PATH` and the Snowflake variables); the re-check ran the image the same way, without compose, and Apptainer ignores compose files.
- `tests/`: the next-v2 verifier, byte for byte from pilot `pilot-2` (port record sha256 1125d87d96b4, verifier `next-v2-verifier-a32771c7829d`): 23 paths, except that `tests/next-v2/task.json` also names the aarch64 environment files (none). They come from the aarch64 facts (sha256 5b8b5392c685), recorded in the task's aarch64 image under the verifier's rule for a second architecture: Python, site-packages, home and the dbt package trees equal to x86_64's, and the start inventory and every expected output byte for byte the same.

## v2.1

Task version `next-v2-b34e7a9b710ffb21`; archive `deb__dbt-basket-composition-analysis--next-v2-b34e7a9b710ffb21.tar.gz`. This tree is v2's with the changes below: `task.toml`, `environment/` and every path they do not name are v2's, byte for byte. The 3 expected files under `tests/next-v2/expected/` that they add or replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.1-1 | V2 | `tests/next-v2/dbt_bench_verifier/` |
| v2.1-2 | T1 | `instruction.md` |
| v2.1-3 | V2 | `tests/next-v2/expected/basket_size_analysis__pooled_item_price.jsonl` |
| v2.1-4 | V2 | `tests/next-v2/expected/int_customer_basket_patterns__empty_counts_null.jsonl` |
| v2.1-5 | V2 | `tests/next-v2/expected/transition_summary__empty_counts_null.jsonl` |
| v2.1-6 | V2 | `tests/next-v2/task.json` |
| v2.1-7 | V2 | `tests/next-v2/task.json` |

### v2.1-1 (V2)

`tests/next-v2/dbt_bench_verifier/` (verifier 1.1): the rebuild installs the task's dbt packages from the task's own declarations; a relation DuckDB cannot read in full fails as that deliverable; a profile in dbt's home location counts where the task allows it; where a rounding tie exists only when another tie is rounded one way, either neighbour now passes there too, and the values computed from it must follow the answer's choices.

The verifier's rebuild now installs the task's dbt packages from the task's own package declarations and then builds the answer's project with the answer's own files, so an answer that rewrote packages.yml (for example in the hub form of the same packages), ran dbt clean or removed dbt_packages is rebuilt offline instead of failing the rebuild. A deliverable that DuckDB cannot read in full now fails as that deliverable, with DuckDB's error as the reason, instead of ending as a verifier error; its reward stays 0. Where a task allows the dbt profile in dbt's home location, the verifier now finds it there when the project has none. Where a rounding tie exists only when another tie is rounded one way (a nested tie), the verifier now accepts either neighbour there, as at any tie, and the values computed from it must follow the answer's choices; reference files without nested ties are checked exactly as before.

### v2.1-2 (T1)

`instruction.md` (new last paragraph): two sentences state that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered.

Every instruction now says that a column holding a number must have a SQL numeric type, not text, and that identifiers and codes written with digits are not covered by this: the verifier already required it, and the instructions did not say so.

### v2.1-3 (V2)

`tests/next-v2/expected/basket_size_analysis__pooled_item_price.jsonl` (new): basket_size_analysis' reference rows with avg_item_price as the category's revenue over its items.

L166 describes avg_item_price as the "Average price per item across orders in category". The reference averages the orders' own avg_item_price (L98: basket_value / distinct_items). The category's revenue over its items, sum(basket_value) / sum(distinct_items), is another reasonable reading of that line, and the original tests only check that the column exists. This file is that reading; it differs from the reference at 2 places in Medium Basket and Large Basket.

### v2.1-4 (V2)

`tests/next-v2/expected/int_customer_basket_patterns__empty_counts_null.jsonl` (new): int_customer_basket_patterns' reference rows with the empty counts NULL and multi_item_ratio following.

L142-L147 name the counts, but no line says whether a count over none of the customer's orders is 0, as in the reference, or NULL, which a sum of CASE without "else 0" gives; the original tests only check that the columns exist. Empty counts take 0 or NULL, one form for all the counts of a table, and the columns computed from them follow. This file is the NULL form. h1_revenue and h2_revenue stay 0, as L148-L149 state.

### v2.1-5 (V2)

`tests/next-v2/expected/transition_summary__empty_counts_null.jsonl` (new): transition_summary's reference rows with retention_transitions NULL for the category without a same-category transition.

L423 and L431 name retention_transitions, but no line says whether a category with no same-category transition counts 0, as in the reference, or NULL, which a separately aggregated count joined to the categories gives; the original tests do not check it. Empty counts take 0 or NULL, one form per table. This file is the NULL form.

### v2.1-6 (V2)

`tests/next-v2/task.json`: basket_size_analysis also accepts avg_item_price as the category's revenue over its items, sum(basket_value) / sum(distinct_items); the reference passes as before.

basket_size_analysis now accepts avg_item_price as the mean of the orders' avg_item_price (the reference, tried first, passes as before) or as the category's revenue over its items. stg_order_baskets' existing alternative (price_range from the 2-place line columns) changes no basket_size_analysis value, so the two choices need no combined file: basket_size_analysis ends with two files. An answer that mixes the readings across categories, or is a cent off, is still rejected.

### v2.1-7 (V2)

`tests/next-v2/task.json`: int_customer_basket_patterns and transition_summary also accept NULL, instead of 0, for counts over nothing (single_item_orders, multi_item_orders, h1_orders and h2_orders with multi_item_ratio; retention_transitions); the reference passes as before.

int_customer_basket_patterns and transition_summary now accept their empty counts as 0 (the reference, tried first, passes as before) or as NULL, one form for all the counts of the table, with multi_item_ratio following multi_item_orders. An answer that mixes NULL and 0 among the counts, keeps the ratio 0 beside a NULL count, or makes h1_revenue or h2_revenue NULL is still rejected. Each table ends with 2 files, and no other deliverable reads these columns.

## v2.2

Task version `next-v2-1ebad39e3a82124d`; archive `deb__dbt-basket-composition-analysis--next-v2-1ebad39e3a82124d.tar.gz`. This tree is v2.1's with the changes below: `task.toml`, `environment/` and every path they do not name are v2.1's, byte for byte. The 2 expected files under `tests/next-v2/expected/` that they replace were made on x86_64; the aarch64 facts in the v2 section above are about v2's files.

| change | categories | paths |
|---|---|---|
| v2.2-1 | T1 | `instruction.md` |
| v2.2-2 | D1 | `tests/next-v2/expected/basket_size_analysis.jsonl`, `tests/next-v2/expected/basket_size_analysis__pooled_item_price.jsonl` |
| v2.2-3 | T2 | `solution/solve.sh` |
| v2.2-4 | record | `CHANGES.md` (this file) |

### v2.2-1 (T1)

instruction.md L374-375: the two clauses C4 added are withdrawn and replaced by the original reference's own reading of "average".

C4 wrote the audit's reading (the mean of the from-or-to count over the four basket size categories, 77, a transition from a category to itself counted once). L374-375 now state the original's: the count takes each transition row on both sides, so a self-transition counts twice, and the average is all transitions divided by the number of distinct from-categories (191 / 4 = 47.75). This is the revert announced in docs/EXPECTED-ANSWERS.md section 3 entry 1, and it also removes two of the four circular citations of section 7.1, because C4 no longer replaces the original's answer and so carries no replaced-reference record.

### v2.2-2 (D1)

basket_size_analysis: category_velocity_score for Medium Basket returns to the original's 85.

One cell, in the primary expected file and in the accepted alternative, which differ only in three cells of avg_item_price: 65 -> 85. Medium Basket's from-or-to count is 64 on the original's reading against its average of 47.75, so 40 transition points instead of 20. No other cell of either file changes.

### v2.2-3 (T2)

solution/solve.sh: the two expressions that computed C4's arithmetic return to the kept original's form.

Three lines, each now byte-identical to the corresponding line of the kept original: all_transitions back to sum(transition_count), num_categories back to count(distinct from_category), and the activity CTE's `where to_category != from_category` removed. Without this the reference solution would produce 65 against an expected 85 and the task's own oracle would score 0.

### v2.2-4 (record)

CHANGES.md: C4 becomes a T1 entry and C5 narrows with it.

C4's categories go from T1, D1 to T1 and its replaced-reference record is removed, since the expected rows are now the original's; its reason states the original's arithmetic and keeps the observation that the original compares a category's from-or-to count against the mean of a different quantity. C5's reason reads "category_velocity_score in 1" and "original + 2 bounded edits" where it read 2 and 5, and its recorded original-vs-gold difference for basket_size_analysis is 4 cells rather than 5, the remaining velocity cell being Single Item's.
