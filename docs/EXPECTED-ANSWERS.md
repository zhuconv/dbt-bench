# Expected answers: where they come from, and where we chose

The expected answers in this release are not simply the original benchmarks' answers. This document says
which parts are ours, and lists every task where our expected answer follows a reading we chose over
another reading the task's own instruction allows.

## 1. What this is

There are three layers in what decides a score here.

- **The expected rows derive from the original reference solutions** where those solutions run on the
  shipped materials and agree with the instruction.
- **Where we changed an instruction or an expected value, that change is recorded per task** in
  `release/changes/<key>/CHANGES.md`, entry by entry, with what was changed and why.
- **The scoring layer under `tests/next-v2/` is entirely ours.** It has no counterpart in the original
  benchmarks: the column, type, key, materialization and project rules, the tolerances, and the expected
  files it compares against are all written by us.

## 2. What counts as ours

A change to a task exists for one of three reasons, and only the third is authorship.

1. **The shipped materials cannot produce the original's answer at all.** The reference solution does not
   run, or runs and produces something the task's own tests reject.
2. **The original's answer contradicts the task's own instruction.** The instruction states a rule and the
   answer breaks it.
3. **The original's answer rests on one of several readings the instruction leaves open.** The text does
   not settle the point; the original solution reads it one way, and our expected rows read it another.

The first two are defects we corrected. The third is a choice we made, and **every instance of it we have
confirmed is listed in section 3**; section 4 names the two we cannot state in full, and section 5 the two
that stood open and have since closed.

A reading we chose reaches a score through either of two doors, and section 3 lists both. Eleven of its
entries are a **change to the task**, recorded entry by entry in that task's `CHANGES.md`. The twelfth is
the **scoring layer itself**: we declared no tolerance on a column, so the only value accepted there is
the one our expected rows carry, and no change to the task was needed to make that so. The second door is
the one to watch, because nothing in `CHANGES.md` records it.

Two of the eleven were **withdrawn in v2.2** (Release `assets-v2.2-20261211`): entries 1 and 2 below. Ten
readings are in force. Both entries stay where they are, numbered as they were, because this document is
cited by entry number from records published at earlier tags; renumbering would leave those citations
pointing at a different task without appearing to break.

This matters for anyone comparing scores. An answer that follows a different reading of the same
instruction text can score **zero here while passing the original benchmark's own test**, and for several
of the tasks below we have measured exactly that: the answer under the original reading scores 1.0 on the
original tests and 0 under ours.

## 3. The twelve

One entry per task, each stating the reading our expected rows follow, the reading the original's answer
follows, and where the derivation and the expected rows are. Eleven name the change they come from; the
twelfth names none, because it comes from the scoring layer rather than from a change.

Entries 1 and 2 were withdrawn in v2.2 and are kept here as the record of a reading this project once
imposed. Ten are in force.

Line numbers follow one convention throughout these entries: a number marked `shipped` is a line of the
released instruction in the task archive, and an unqualified number is a line of the original benchmark's
instruction, whose numbering our own added lines have since shifted. So `shipped L107` and `L107` in the
same entry are two different lines in two different files.

### 1. deb__dbt-basket-composition-analysis C4

**Withdrawn in v2.2** (Release `assets-v2.2-20261211`, task version `next-v2-1ebad39e3a82124d`). The instruction, the expected rows and the reference solution now follow the original's reading: Medium Basket's category_velocity_score is 85. The entry below describes what v2 and v2.1 shipped.

In basket_size_analysis, category_velocity_score gives a basket size category 40 transition points when the number of transitions involving it (as from or to, a transition from a category to itself counted once) is above the mean of that number over the four basket size categories, and 20 points otherwise; our change C4 added both clauses to the instruction (shipped L374-375).

The original instruction reads "Count total transitions involving this category (as from OR to)" and "Above average: 40 points; at or below: 20 points" (L374-375), which leaves open what the average is over; the original solution counts a transition once for each side it is on (a self-transition twice) and takes as the average all transitions divided by the number of distinct from-categories (191 / 4 = 47.75).

The two readings differ in one cell: Medium Basket's category_velocity_score is 65 in the expected rows (59 transitions against a mean of 77) and 85 under the original reading (64 against 47.75). The two counts differ because the readings count a self-transition differently: 59 counts it once, 64 counts it on both sides.

The derivation is entry C4 in release/changes/deb__dbt-basket-composition-analysis/CHANGES.md, and the expected rows ship in the task archive as tests/next-v2/expected/basket_size_analysis.jsonl; the evidence files that entry cites are internal records, not part of the release.

### 2. deb__dbt-customer-cohort-retention C8

**Withdrawn in v2.2** (Release `assets-v2.2-20261211`, task version `next-v2-ba816488e470dc7a`). The instruction, the expected rows and the reference solution now follow the original's reading: those 16 cells are NULL, so the column pair holds 34 NULLs of 48. The entry below describes what v2 and v2.1 shipped.

In cohort_summary, retention_month_6 and retention_month_12 are 0.00 when the month 6 (12) months after the cohort month is inside the data (up to December 2024) and no customer of the cohort ordered in it, and NULL only when that month is after December 2024; our change C8 added this to the instruction (shipped L107-108).

The original instruction says only "Retention rate at 6 months (NULL if insufficient data)", and the same for 12 months (L106-107), which leaves this open; the original solution takes the value from the cohort's cohort_retention row for month 6 (12), which exists only when a customer of the cohort ordered in that month, so a month inside the data in which nobody ordered is NULL as well.

The two readings differ in 16 cells (11 of retention_month_6, 5 of retention_month_12), which are 0.00 in the expected rows and NULL under the original reading; the other 18 NULLs are NULL under both.

The derivation is entry C8 in release/changes/deb__dbt-customer-cohort-retention/CHANGES.md, and the expected rows ship in the task archive as tests/next-v2/expected/cohort_summary.jsonl; the evidence files that entry cites are internal records, not part of the release.

### 3. ade__ade-bench-f1010-medium C3

analysis__lap_times.avg_lap_time_in_ms averages a circuit-year's laps after leaving out exactly the laps on which a pit stop is recorded (matching driver, race and lap in pit_stops), and averages all laps of a circuit-year with no pit-stop data; line 9 of the shipped instruction states this, and the original instruction has no such line.

The original instruction defines the column as "The average lap time in milliseconds of all laps on that track in that year" (L5) and adds "Make sure to account for pit stops correctly." (L7); the original task's test passes an answer equal to either of its two answer files, the average over all laps (tests/seeds/solution__analysis__lap_times.csv) or the average without the pit-stop laps (tests/seeds/solution__analysis__lap_times_exclude_pit_stops.csv).

The expected rows agree with the second file on all 532 circuit-years (to the whole millisecond that file holds) and with the all-laps file on 259 of them.

The derivation is entry C3 in release/changes/ade__ade-bench-f1010-medium/CHANGES.md; the expected rows (tests/next-v2/expected/analysis__lap_times.jsonl) and both original answer files ship in the task archive, and the evidence files that entry cites are internal records, not part of the release.

### 4. deb__dbt-hr-analytics C8

total_team_size, in int_hr__manager_spans, mart_org_structure and mart_manager_effectiveness, counts every employee reached by following employees.manager_id down from the manager, any status; our change C8 added that definition to the instruction (shipped L122-123).

The original instruction says "count of all employees in hierarchy under this manager, including indirect reports" (L122) and also defines a staging model of the organizational hierarchy, stg_hr__org_hierarchy ("Current organizational structure only", with columns "hierarchy_id, employee_id, manager_id, level, path", L84-85); the same count taken over that model's manager_id instead of employees.manager_id is the other reading of "in hierarchy".

That count differs from the expected one for all 40 managers in int_hr__manager_spans and in mart_manager_effectiveness, and in 38 rows of mart_org_structure; the original solution's value, which equals direct_reports for all 40 managers, differs from the expected one in 12, 11 and 12 cells of those three tables.

The derivation is entry C8 in release/changes/deb__dbt-hr-analytics/CHANGES.md, and the expected rows ship in the task archive as tests/next-v2/expected/int_hr__manager_spans.jsonl, mart_org_structure.jsonl and mart_manager_effectiveness.jsonl, with the hierarchy rows in stg_hr__org_hierarchy.jsonl; the comparison of the two counts and the other evidence that entry cites are internal records, not part of the release.

### 5. spider2__quickbooks001 C5

The expected quickbooks__general_ledger keeps the cents the source payments carry (8324.1, 15702.37 and 403.25 for payments 5936, 16541 and 20997), which no instruction line states, and gives every line the account's balance at the end of its transaction date (per account, class and source), which the sentence our change C2 added states (shipped L7).

The original instruction asks to "create a table that unions all records from each model within the double_entry_transactions directory" (L5) and says nothing about amount types or running balances, which leaves both open; the original expected file follows fivetran/dbt_quickbooks 0.14.1's general-ledger model, whose union gives the amounts the INTEGER type of the first model it unions (those payments carry 8324, 15702 and 403) and whose running balances accumulate line by line in transaction_date order within account, class and source.

Under that reading the balances of lines that share a date depend on an order that no column fixes: two runs of the unchanged model differed in 5 of the 76 rows, one of them differed from the original file in 6, and none of 19 tie-break rules tried reproduced the original file.

The derivation is entries C2, C4 and C5 in release/changes/spider2__quickbooks001/CHANGES.md, and the expected table ships in the task archive as tests/gold.duckdb; the evidence files those entries cite are internal records, not part of the release.

### 6. deb__dbt-coupon-effectiveness C1

The expected rows come from joining coupon usage, coupons and promotions on their ids after trimming them, so all 59 valid redemptions are kept; since v2.1 the check also accepts the type codes and ids written as the start data stores them, one reading per expected file, but ids are still trimmed for the joins.

The original instruction says nothing about trimming ids, which leaves it open, and the original solution joins on the ids as stored: staging pads 12 coupon ids, 6 promotion ids and 43 redemption ids with spaces, its inner joins drop 9 of the 59 valid redemptions, and 4 promotions get no coupon_effectiveness row (23 of 27).

The derivation is entries C1 and v2.1-14 in release/changes/deb__dbt-coupon-effectiveness/CHANGES.md, and the expected rows ship in the task archive under tests/next-v2/expected/; the evidence files those entries cite are internal records, not part of the release.

### 7. deb__dbt-customer-churn-cohorts C2

customer_cohorts.signup_to_first_purchase_days is the signed number of days from signup to first purchase, negative when the first purchase came before signup, as the sentence our change C3 added to the instruction states (shipped L97).

The original instruction says "days between signup and first purchase (integer, 0 if same day)" (L93), which leaves a first purchase before signup open; the original solution clamps the lag at 0 (greatest(0, ...)).

On the shipped data 656 of the 774 customers made their first purchase before signing up, so the two readings differ in those 656 values: negative in the expected rows, 0 under the original reading.

The derivation is entries C2 and C3 in release/changes/deb__dbt-customer-churn-cohorts/CHANGES.md, and the expected rows ship in the task archive as tests/next-v2/expected/customer_cohorts.jsonl; the evidence files those entries cite are internal records, not part of the release.

### 8. deb__dbt-customer-lifetime-value C2

In clv_segments, a customer who matches none of the lifecycle conditions has lifecycle_stage "Declining", and the coefficient of variation in the engagement score divides by the unrounded mean of the gaps between orders; our change C3 added both sentences to the instruction (shipped L207 and L181).

The original instruction names no default stage ("Evaluate conditions in the order shown (first matching condition wins).", L203; "No NULL values (use appropriate defaults).", L249) and gives "coefficient_of_variation = stddev(days_between_orders) / avg(days_between_orders)" (L179) next to "**Important**: Use rounded values from previous calculations in subsequent calculations." (L87), which leaves both open; the original solution reads them as "Mature" for those customers and the rounded avg_days_between_orders as the divisor.

On the shipped data 40 of the 79 customers match no condition, so the default decides 40 lifecycle_stage values, and the divisor changes one engagement_score: 84.1 in the expected rows and 84.2 under the original reading (customer 05e238d5-82ac-4683-baa3-b649026efd25).

The derivation is entries C2 and C3 in release/changes/deb__dbt-customer-lifetime-value/CHANGES.md, and the expected rows ship in the task archive as tests/next-v2/expected/clv_segments.jsonl; the evidence files those entries cite are internal records, not part of the release.

### 9. deb__dbt-inventory-stockout-risk C2

In fct_stockout_risk, quantity_on_hand, quantity_available and quantity_incoming are the sums of a position's INVENTORY.INVENTORY_LEVELS rows, where 404 (variant, warehouse) positions have several rows; no instruction line states the sum.

The original instruction gives "Current inventory levels by variant and location" (L50) and "Grain: one row per `(warehouse_id, variant_id)` combination" (L185), which leaves open how several rows of one position combine; the original solution keeps one row per position, chosen by a ROW_NUMBER() ordered by the partition columns themselves, an order that leaves the row undefined, and its quantity_on_hand differs from the sum at 364 positions, quantity_available at 363 and quantity_incoming at 137.

For any other reading, basis cannot be stated from the record: it names no rule that picks one of a position's rows, and it does not show which row the original solution keeps.

The derivation is entry C2 in release/changes/deb__dbt-inventory-stockout-risk/CHANGES.md, and the expected rows ship in the task archive as tests/next-v2/expected/fct_stockout_risk.jsonl; the evidence files that entry cites are internal records, not part of the release.

### 10. deb__dbt-fulfillment-sla C2

The expected rows come from joining shipments, ship methods and warehouses on their ids after trimming them, so the shipments of the two warehouses and two ship methods whose ids carry trailing spaces in the staging views are kept (int_shipment_times has 96 rows); no instruction line states the trimming.

The original instruction says "Use INNER JOINs between orders, shipments, ship_methods, warehouses, and carriers to ensure all required fields are present. This naturally filters out records with NULL foreign keys." (L77) and nothing about trimming, which leaves it open; the original solution joins on the ids as stored, so those shipments drop out at the inner joins (int_shipment_times keeps 44 of the 96 rows, fulfillment_sla 43 of 93).

The original solution's carrier_performance, warehouse_performance and fulfillment_summary differ from the expected rows in all 7, 5 and 9 of their rows.

The derivation is entry C2 in release/changes/deb__dbt-fulfillment-sla/CHANGES.md, and the expected rows ship in the task archive under tests/next-v2/expected/; the evidence files that entry cites are internal records, not part of the release.

### 11. deb__dbt-price-elasticity C2

product_elasticity prices a month at the average PRICE of the product's PRODUCT.PRICE_HISTORY entries dated in that month and counts the net QUANTITY_ORDERED of the lines of orders that exist, are not CANCELLED, are not test orders and are not flagged EXCLUDE_FROM_REPORTING (returned, internal and sample orders count), as the sentence our change C3 added to the instruction states (shipped L62); it skips a comparison only when the price is unchanged, which no instruction line states.

The original instruction says "Explore the database to find tables containing price history and order/sales data." (L54), "Use midpoint formula: elasticity = (% change quantity) / (% change price)" (L58) and "Exclude months with zero sales or zero/negative prices" (L60), which leaves the price source, the orders that count and any smallest price move open; the original solution prices a month at the mean unit_price of its order lines, leaves out CANCELLED, RETURNED and FAILED orders but counts test and excluded-from-reporting orders, drops lines with QUANTITY_ORDERED <= 0, and skips comparisons whose price moves by 0.001% or less.

Applied one at a time to our reference solution, the order-line price, counting test orders, counting excluded-from-reporting orders, leaving out RETURNED orders and dropping lines with a negative quantity each change the rows, while the original task's test passes each; the record does not show whether any comparison in the data moves its price by more than 0% and at most 0.001%.

The original solution's rounding (the coefficient to 4 places, the two means to 2) passes since v2.1; the derivation is entries C1, C2, C3 and v2.1-4 in release/changes/deb__dbt-price-elasticity/CHANGES.md, the expected rows ship in the task archive as tests/next-v2/expected/product_elasticity.jsonl, and the evidence files those entries cite are internal records, not part of the release.

### 12. deb__dbt-order-reconciliation

In int_orders_enriched, mart_order_totals, mart_revenue_by_source and mart_variance_details, the money columns line_subtotal, line_tax, subtotal_variance, tax_variance and total_revenue are compared with no tolerance declared, so an answer must match the expected values exactly, and those values carry four decimal places.

The instruction states each of these columns as a plain sum or difference and fixes no precision for money: "line_subtotal (SUM of LINE_TOTAL from order_lines for this order)" (shipped L87), "subtotal_variance (header_subtotal - line_subtotal)" (L105), "total_revenue (sum of GRAND_TOTAL)" (L118); its only line about precision concerns percentages, "Percentage calculations should be rounded appropriately" (L153), and its type rule requires "a SQL numeric type, not text" without naming which. Rounding currency to two decimal places is a reading of that text.

The original test compares these columns within 0.01 for each row, and within 1.0 on the revenue column's sum, so it accepts the cent-rounded answer: run on 2026-12-07, that answer scores 1.0 on the original suite, with 47 tests passed and none failed, and 0 under ours, differing from the expected rows in up to 1921 of 2037 rows while every structural check still passes.

The expected rows ship in the task archive as tests/next-v2/expected/mart_order_totals.jsonl and its three siblings, and the per-column tolerances, here their absence, in tests/next-v2/task.json; the comparison reported above was run for this audit and is not part of the release.

## 4. Two of these we cannot state in full

For ten of the twelve, both readings and the difference between them can be stated. **For two, the other
reading cannot be stated in full:** `deb__dbt-inventory-stockout-risk` C2 and `deb__dbt-price-elasticity`
C2. Each names the missing part in its own text above. For the first, no other reading can be named at
all, because nothing in our records names a rule for which of a position's rows to keep. For the second,
whether the original's 0.001% minimum price move changes any row of this data is not recorded.

## 5. What stood open here, and how it closed

Both items that stood in this section are closed, and neither needed a run.

- **`spider2__shopify_holistic_reporting001`** carried one untested reading: summing the Klaviyo revenue
  metrics without the cast that makes the compared values three-decimal-grained, where our layer declares
  no tolerance. It is closed on reading the task's own starting materials. The cast is not a choice any
  reference solution made: the model that computes those sums, `int__daily_klaviyo_user_metrics`, ships
  **in the agent's starting project**, and the cast is what the installed `fivetran_utils.try_cast` macro
  expands to on this backend. The instruction asks the agent to complete or fix that project's models,
  with the packages already installed and no network access; an answer that recomputes those sums by hand
  without the macro is not following a reading of the instruction, it is replacing a model the task
  supplies. An earlier version of this section called the cast one "the reference solution applies, which
  the instruction does not ask for" — both halves of that were wrong, and together they made a closed item
  look open.
- The second pattern that stood here, a task-wide rounding rule reaching a column we compare exactly, has
  since been measured over all 97 tasks. It is no longer open and no longer two tasks: it is section 7.2.

Both things this section once listed as queued have shipped, in v2.2 (Release `assets-v2.2-20261211`): the
two reverts named in section 3, and section 7.2's one sentence per task. What remains genuinely incomplete
is named in section 4, and section 7.3 names what this document has reported and not fixed.

## 6. The other direction: where our layer is stricter

A one-sided disclosure would not be an honest one. Our scoring layer is also stricter than the originals'
tests in ways that are corrections rather than narrowings, and the clearest case is row identity.

The original Spider2-DBT check sorts each column independently and pairs the values by position. It
therefore compares each column's values as a set and never tests whether a row's values belong together:
an answer that keeps every column's values but attaches them to the wrong rows passes it. Our layer
compares rows.

This is not only an argument from the code. Our port cases include answers built to rotate one column's
values against the others, so that every column still holds the same set of values and only the pairing
changes, and **28 of them pass the task's own test and fail ours**: 14 in Spider2-DBT, 10 in DEB and 4 in
ADE-bench.

A second case is a requirement a task states that its own test cannot fail.
`ade__ade-bench-f1010-medium`'s instruction says "Make sure to account for pit stops correctly." (L7), and
its own test accepts either of its two answer files, the average over all laps and the average without the
pit-stop laps, so an answer that ignores pit stops entirely passes it. Our layer accepts only the second.
That is the same task as entry 3 in section 3, where the same fact appears as a narrowing of what the
original accepts. Both readings of it are true, and that is why **the two lists in this document must not
be added together**: section 3 counts where we narrowed what the original accepts, this section counts
where the original accepts what its own instruction rules out, and one task can be in both.

The answers behind these figures are our own recorded port cases, written and scored as each task was
ported rather than re-run for this document; the one measurement made for this document is the run
reported in entry 12. **1,120 recorded answers scored 1.0 on the original tests and zero here**, measured
against the original test files alone. That figure describes the original tests' verdicts on those
answers; it is not a statement about the bytes of our own layer at the time each answer was recorded.

## 7. Defects this document has reported

Both defects below were reported here before they were fixed, and both were fixed in v2.2. They are kept
with their original text because a disclosure that deletes what it got wrong is worth less than one that
shows it. Section 7.3 names what is still open.

### 7.1 Four circular citations — fixed in v2.2

Four `contradicts instruction.md L<n>` citations quote instruction text this project itself added, so they
cite our own sentence as the authority the original's answer contradicts. All four are in the two entries
named in section 3 as being reverted:

- `deb__dbt-basket-composition-analysis` C4, citing L374 and L375;
- `deb__dbt-customer-cohort-retention` C8, citing L107 and L108.

**Fixed in v2.2.** All four went with the withdrawal of C4 and C8: neither change replaces the original's
answer any more, so neither carries a replaced-reference record, and neither cites a line this project
wrote. `release/changes/REPLACED-REFERENCES.md` lost both rows.

### 7.2 A rounding rule that reaches a column we compare exactly — fixed in v2.2

**Fixed in v2.2** (Release `assets-v2.2-20261211`). Each of the five tasks named below — the four confirmed
and the one arguable — now says in its instruction that the column in question is the source value, not
rounded, in the phrasing the seven tasks quoted further down already used. No expected value changed.

Two facts about it that this section did not have when it was written. **The defect was in v2 as well as
v2.1**: in v2's own shipped trees the column carries no tolerance key, the expected rows carry more than
two decimals, and the same task-wide sentence sits at the same line number, so scores recorded against
either release carry it. And the defect did not fail every answer. An answer that **ignored** the stated
rule on that column matched it and could pass, so these five separated answers by whether they followed an
instruction rather than by whether they were right — which is worse than a task nobody can pass, because a
task nobody passes looks hard and this one looked discriminating.

Four tasks state that monetary values are rounded to 2 decimal places, and then compare a staging or
intermediate money column **exactly** against expected rows that carry four decimal places. An answer that
applies the stated rule to that column fails that deliverable, and the verifier is conjunctive, so the task
scores zero.

| task | the sentence | the column compared exactly | expected rows it changes |
|---|---|---|---|
| `deb__dbt-rfm-customer-segmentation` | shipped L143, under `## Guidelines` | `stg_orders__orders.grand_total` | 1,956 of 2,037, and 709 of 740 in the accepted alternative |
| `deb__dbt-fulfillment-sla` | shipped L357, under `### Rounding Rules` | `int_shipment_times.grand_total` | 96 of 96 |
| `deb__dbt-weekly-sales-growth` | shipped L119, under `## Output Requirements` | `stg_orders__weekly.grand_total` | 127 of 131 |
| `deb__dbt-product-performance-metrics` | shipped L220, under `## Output Requirements` | `stg_order_lines__products.line_total` | 177 of 605 |

How far the sentence reaches is not the same in all four, and the difference is worth stating rather than
flattening. In the first two nothing in the surrounding text pulls it towards one model: `## Guidelines` is
a top-level section of four operational bullets, and `### Rounding Rules` is a dedicated section naming
four *kinds* of value — day metrics, percentages, monetary, scores — and no column. In the other two the
sentence is item 4, "Data Types", of `## Output Requirements`, and the other items in that same list do
name mart-only columns, so context pulls mart-ward even though the sentence's own words do not.

A fifth, `deb__dbt-customer-lifetime-value` (shipped L82; `int_clv_customer_orders.grand_total`, 480 of
481 rows), is arguable rather than confirmed: its heading, `### CLV Calculations`, names a group of
computations rather than the whole task.

None of that changes the fix, because the one sentence removes the ambiguity in every case; and none of it
changes the defect, because an agent reading the stated rule and the column's own definition is given
nothing that resolves the two against each other.

This is unlike the twelve in section 3 in two ways. It is not a narrowing of the original benchmark: the
sentence is the original's, but what contradicts it is our own expected rows, so the original's test does
not enter the question at all. And it is fixable without changing one expected value, because **seven
other tasks in this release already carry a sentence of this kind**, among them:

- `deb__dbt-order-interval-metrics`, shipped L66: "`grand_total` (the source value, not rounded)"
- `deb__dbt-exchange-rate-settlement-date`, shipped L62: "`fx_rate` keeps every decimal place of the
  dimension's rate."
- `deb__dbt-inventory-stockout-risk`, shipped L191: "`reorder_point` and `safety_stock_quantity` are not
  rounded."

One sentence of that kind per task closes it, and that shipped in v2.2.

How the four were found, so that the count can be checked rather than taken: over all 97 shipped tasks,
every instruction line stating a number of decimal places, against every deliverable column of kind
`numeric` or `exact` that declares no `round_places`, `abs_tol` or `rel_tol`, counting the expected rows
whose value changes when rounded to the stated places — in the primary expected file and in every accepted
alternative. 38 of the 97 tasks state a precision, and they hold 113 such columns. Four of the 113 cannot
be measured this way, because their deliverable's expected rows are not a row file: they are `charge_id`,
`source_index`, `customer_id` and `address_id` of `spider2__recharge001`'s
`recharge__charge_line_item_history`. All four are identifiers, which no rounding rule reaches, so the
part of the scan that could not be measured holds nothing.

Three further tasks matched that search and were excluded on reading the text, two of them because they
are the examples quoted above. The third is `deb__dbt-customer-geographic`, whose sentence sits at shipped
L77 under `### Final Model (models/marts/)` and so does not reach its staging column.

That search skips every column declaring a tolerance, and the exclusion is not free: those 38 tasks hold
606 numeric columns, so it looked at 113 and passed over 493 of them. A tolerance only excuses a column if
it can absorb the rounding error, and almost none of these can — 62 declare `abs_tol` 1e-12 and 58 declare
0. So the scan was run again with the exclusion lifted, which leaves 3 columns excused and 603 tested,
counting a declared `round_places` as a conflict only where it differs from the precision the sentence
states. It matches 21 tasks. **All thirteen beyond the eight above are the same artefact**: the precision that breaks the column
comes from a sentence naming a different column. The largest, `deb__dbt-coupon-effectiveness`, is the
clearest — it declares each output column's precision in its own table, `decimal(1)` for every percentage
and `decimal(2)` for every amount, and every hit is a percentage column tested against the monetary rule's
two places. So the four stand, and the part the first scan passed over holds nothing.

### 7.3 What this document has reported and not fixed

- **`ade__ade-bench-f1010-medium`'s unfailable requirement**, in section 6: the instruction states a rule
  its own test cannot fail. Our layer enforces it. Nothing about it changed in v2.2.
- **`deb__dbt-customer-lifetime-value`'s citation line numbers**: six citations in its `CHANGES.md` were
  renumbered against the current instruction some time after v2, so the published numbers are the correct
  ones and the internal record behind them is stale. The public file is right; the record is not.
- Section 4's two entries, where the other reading cannot be stated in full.

### 7.4 One adjacent class, measured and empty

7.2 is a column whose text says one thing and whose expected rows require another. The neighbouring
question is a column whose required precision the text never states at all, and it was worth closing
rather than leaving for a reader to wonder about.

Over all 97 tasks, the 425 columns that declare a required precision were checked against every line of
their own instruction stating a number of decimal places, by four forms: `N decimal places`, a
`DECIMAL(p,s)` or `NUMERIC(p,s)` type, `round(x, n)`, and the nearest cent. Sixteen columns in six tasks
came out, and reading each one: six accept every precision from 0 to 38, which is no requirement at all;
seven are stated in `deb__dbt-supplier-scorecard` at shipped L143, "may be exact or rounded to 4 or more
decimal places"; one in `deb__dbt-loyalty-points-analysis` at shipped L103 and L105, "(integer)" and
"rounded to the nearest integer"; and two in the f1010 pair at shipped L5, "(INTEGER)". **No column in the
release requires a precision its instruction fails to state.**

The three phrasings the search could not parse — "N or more decimal places", "nearest integer", and a bare
"(INTEGER)" type — are limits of the search, not gaps in the tasks, and each made it over-report rather
than under-report. One residue to state plainly: the test asks whether **some** line of the task states
the precision, not whether that line is about that column. A column requiring a number that another
column's rule happens to state would not have been flagged.

## 8. What ships and what does not

The derivation code and the evidence files cited in `CHANGES.md` are internal records and are not part of
the release. The README states this under **Versions and provenance** (L273-274):

> The `evidence/` paths and sha256 hashes cited in `CHANGES.md` name our internal records, which are not
> part of the release.

What ships is the `CHANGES.md` text and the expected rows in each task archive.
