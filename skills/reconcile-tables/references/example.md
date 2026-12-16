# Worked example · Compare two inventory snapshots

These fictional inputs and expected results illustrate a notebook the agent could generate. Each section can become a cell or a group of cells. Adapt the layout, checks and output to the request.

## 1. Scope and schema

Both snapshots cover the same closing date and all sites. One row should identify one product at one site. Use the complete key in the order shown below. `NULL` denotes a missing value. Compare text exactly and prices as decimals. Show up to 10 sample rows per differing column.

| New | New type | Reference | Reference type | Decision |
| --- | --- | --- | --- | --- |
| site | STRING | branch | STRING | First key component |
| code | STRING | sku | STRING | Second key component |
| state | STRING | status | STRING | Confirmed rename |
| price | DECIMAL(8,2) | price | DECIMAL(8,2) | Exact match required |
| units | INT | units | BIGINT | Approved widening of new values to BIGINT |
| — | — | note | STRING | Reference only, excluded from comparison |

### New snapshot

| site | code | state | price | units |
| --- | --- | --- | ---: | ---: |
| A | P1 | live | 10.00 | 4 |
| A | P2 | NULL | 12.00 | 3 |
| A | P3 | NULL | 7.50 | 8 |
| B | P1 | live | 5.80 | 2 |
| B | P2 | hold | 9.00 | 5 |
| B | P3 | live | 2.00 | 1 |
| C | P1 | live | 3.00 | 4 |
| C | P1 | hold | 3.00 | 4 |
| NULL | P4 | live | 1.00 | 3 |

### Reference snapshot

| branch | sku | status | price | units | note |
| --- | --- | --- | ---: | ---: | --- |
| A | P1 | live | 10.00 | 4 | regular |
| A | P2 | NULL | 12.00 | 3 | regular |
| A | P3 | live | 7.50 | 8 | regular |
| B | P1 | NULL | 5.50 | 2 | seasonal |
| B | P2 | live | 9.00 | 5 | regular |
| C | P1 | live | 3.00 | 4 | regular |
| D | P1 | live | 4.00 | 2 | seasonal |
| D | P2 | hold | 6.00 | 3 | regular |

## 2. Key quality

| Side | Rows | Incomplete key rows | Distinct complete keys | Duplicate groups | Rows in duplicate groups |
| --- | ---: | ---: | ---: | ---: | ---: |
| New | 9 | 1 | 7 | 1 | 2 |
| Reference | 8 | 0 | 8 | 0 | 0 |

On the new side, `(NULL, P4)` has no site and `(C, P1)` has two conflicting states. Exclude incomplete keys from coverage. Keep the duplicate group as one distinct key for coverage.

## 3. Coverage in both directions

| Starting side | Distinct keys | Shared | Found on other side | Only here | Missing on other side | Examples only here |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| New | 7 | 6 | 85.71% | 1 | 14.29% | (B, P3) |
| Reference | 8 | 6 | 75.00% | 2 | 25.00% | (D, P1), (D, P2) |

Of the six shared keys, `(C, P1)` occurs twice on the new side and once on the reference side. That leaves **five one-to-one keys** for value comparisons. A direct join would count both candidate rows.

## 4. Values by column

| Column | Compared | Matched | Match % | Different | Diff % | Both null | New null only | Reference null only | Unequal populated | Match % excluding both null |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| state | 5 | 2 | 40.00% | 3 | 60.00% | 1 | 1 | 1 | 1 | 25.00% |
| price | 5 | 4 | 80.00% | 1 | 20.00% | 0 | 0 | 0 | 1 | 80.00% |
| units | 5 | 5 | 100.00% | 0 | 0.00% | 0 | 0 | 0 | 0 | 100.00% |

The two state matches are `(A, P1)` with equal values and `(A, P2)` with both values missing. Excluding the latter leaves one match in four comparisons. If a column is entirely null on both sides, its adjusted rate is `N/A`.

## 5. Values by key

Two of five comparable keys match on all three fields (40%). Three have at least one difference (60%).

| site | code | Different fields | Names |
| --- | --- | ---: | --- |
| B | P1 | 2 | price, state |
| A | P3 | 1 | state |
| B | P2 | 1 | state |
| A | P1 | 0 | — |
| A | P2 | 0 | — |

## 6. Examples by differing column

| site | code | Column | New value | Reference value | Reason |
| --- | --- | --- | --- | --- | --- |
| A | P3 | state | NULL | live | New null only |
| B | P1 | state | live | NULL | Reference null only |
| B | P2 | state | hold | live | Unequal populated |
| B | P1 | price | 5.80 | 5.50 | Unequal populated |

All four differences fit within the sample limit. With a limit of one per column, display the first state difference and the price difference. The totals remain **four differences across three keys**. The column counts (3 + 1 + 0) and key counts (2 + 1 + 1 + 0 + 0) agree.

## Same inputs, different question

Suppose the request is simply to check total units at site B across all products. Filter each snapshot to site B and sum units independently, including products present on just one side.

| Site | New units | Reference units | New minus reference |
| --- | ---: | ---: | ---: |
| B | 8 | 7 | +1 |

The one extra unit belongs to `(B, P3)`. Restricting this check to shared keys would produce 7 on each side and hide the discrepancy. The 100% match for units in section 4 was valid for its narrower population.
