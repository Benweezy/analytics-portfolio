# Eight tickets, two errors

**Release South’s corrected $270 report. Hold North’s report.** North has $306 in known handling costs, but six tons of material C have no price. Finance needs the applicable rate before it can close the week.

[Interactive dashboard](https://github.com/Benweezy/analytics-portfolio/raw/refs/heads/main/projects/2026-12-25-plant-cost-reconciliation/dashboard.html) · [Reconciliation SQL](solution.sql) · [Verified output](results.txt) · [Tests](test_report.py)

## How could both reports count eight tickets?

Two plants sent nine rows across [export A](loads_a.csv) and [export B](loads_b.csv). Each ticket represents one physical load. The [original query](starter.sql) counted ticket 103 twice and lost ticket 104 when it joined to the [rate sheet](rates.csv). Checking only the total number of tickets would have missed both errors.

| Plant | Original tickets → corrected | Corrected tons | Original charges | Known charges | Decision |
| --- | ---: | ---: | ---: | ---: | --- |
| South | 5 → 4 | 19 | $354 | $270 | Release |
| North | 3 → 4 | 29 | $306 | $306 plus 6 unpriced tons | Hold |
| Both | 8 → 8 | 48 | $660 | $576 plus 6 unpriced tons | Incomplete |

## What changed

1. [Group by ticket](duplicates.sql) and inspect repeated records. Both copies of 103 have the same plant, material and weight. Counting seven tons at $12 twice overstated South by **$84**.
2. [Check for missing prices](missing.sql) with a left join. Ticket 104 survived this join even though the price for C was missing. An unknown price is different from a confirmed zero.
3. Remove exact retries, sum known charges in integer cents and report unpriced tons separately using conditional aggregation. The Python runner rejects conflicting ticket versions and duplicate price keys before reporting.

**Sensitivity check.** At an illustrative $15 per ton, North would add $90 and the combined estimate would reach $666. That is just $6 above the original report. At $14 per ton even the dollar totals would match, while the costs would still be allocated to the wrong plants.

## My contribution

I identified the duplicate and the missing ticket, calculated the $84 overstatement, checked the $576 subtotal and $666 scenario, and recommended which report to release. In guided SQL practice I wrote and revised queries for duplicate detection and plant totals, then supplied the missing-rate filter, cost expression and conditional weight calculation.

An AI assistant generated the synthetic inputs, provided SQL scaffolding and feedback, and assembled the final queries, Python runner, dashboard, tests and documentation. I reviewed the results during the exercise.

## Reproduce the analysis

Download the dashboard above and open it locally. Switch to **Reconciled** and try $14 and $15 per ton. The browser uses embedded synthetic data and JavaScript. It does not run SQL or send data anywhere.

For the SQLite analysis, use Python 3.9 or later with its standard library. Run these commands from this project folder. On Windows, substitute `py` for `python` if needed.

```sh
python run.py starter.sql
python run.py duplicates.sql
python run.py missing.sql
python run.py solution.sql
python run.py solution.sql --c-cents 1500
python -m unittest -v
```

## Scope and limitations

This is a guided independent exercise using fictional tickets and prices. It measures handling charges only. The example assumes one ticket per physical load, whole tons and a single rate per material. In production, confirm the transaction key and effective dates against source records before removing duplicates or pricing loads.
