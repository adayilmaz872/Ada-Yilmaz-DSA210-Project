# Data Collection and Preparation

## Study period

The study uses a continuous period from December 26, 2025 through December 25, 2026 (365 complete calendar days). The bank statement covers December 26, 2025 through December 26, 2026, but was exported during December 26, 2026; that potentially incomplete final day was excluded. The Apple Health export contains a longer historical record, so only the matching period was used.

## Data sources and processing

1. **Apple Health:** The original XML export was filtered to step count records only. Records were aggregated by local start date. The selected period contains 8,467 unique step records, one source, no overlapping intervals, and step records on all 365 dates. The 36 records crossing midnight were assigned to their start date. Recent daily totals were cross-checked against the Health app.
2. **Bank statement:** The Excel statement was used as the transaction source. The PDF copy was not counted separately. Purchases were defined as negative transactions labeled `Alışveriş` (shopping/purchase). The absolute amounts were summed by date. Outgoing and incoming transfers, cash withdrawals, interest/fees, tax, and uncategorized entries were excluded.

## Preparation checks

| Check | Result |
|---|---:|
| Complete calendar days | 365 |
| Days with step data | 365 |
| Bank transaction rows in period | 511 |
| Card purchase transactions included | 225 |
| Other transaction rows excluded | 286 |
| Days with recorded card purchases | 140 |
| Days without recorded card purchases | 225 |

A day with no eligible card purchases is recorded as zero card spending. It does not imply that there was no spending through other payment methods. Missing step records, if present, must be treated as missing rather than as zero.

## Daily dataset

| Variable | Description |
|---|---|
| date | Calendar date (YYYY-MM-DD) |
| daily_steps | Total recorded steps assigned to the date |
| daily_card_spending_try | Gross purchases on the selected bank card, in TRY |
| card_purchase_count | Number of eligible card purchases on the date |
| day_of_week | Day name |
| weekend | 1 for Saturday/Sunday; 0 otherwise |

## Limitations and privacy

The dataset represents a single person and one bank card, not all spending. Refunds and uncategorized transactions are not netted into the gross purchase measure. Step records are an activity proxy and may miss steps if the phone was not carried; cross-midnight assignment follows the start date. Card purchases and activity may both depend on day of week, seasonality and other factors; an association would not imply causation.

The raw bank statement, full health export, and personal daily dataset are kept private. Only the processing code and this methodological summary are intended for the public repository at this stage.

## Next step

Exploratory data analysis: examine daily distributions, monthly patterns, weekday/weekend differences, and the relationship between steps and card spending before selecting statistical tests and predictive models.
