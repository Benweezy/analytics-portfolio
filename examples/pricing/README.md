# Which customers should receive a discount?

**Practice demo · Python and SQLite · 90 synthetic orders**

Test the discount in the Partner segment first. At 10% volume growth the model predicts an extra $120.50 in gross profit there. Applying it to all segments would reduce gross profit by $1,976.70.

## Reproduce the result

Run these commands from this directory with Python 3. No packages or network access are needed.

```sh
python model.py
python model.py --discount 5 --lift 15
python -m unittest -v
```

The script creates an in-memory SQLite database, loads 30 orders per segment and runs [the aggregation query](analysis.sql). The inputs are percentages. Compare the second run to the first to see which segment crosses break-even.

## Why it happens

A Retail unit sells for $100 and costs $60. A 5% discount cuts its contribution from $40 to $35. To recover the original gross profit, volume must rise by 40 / 35 − 1, or 14.3%. For Employer, the same discount cuts a $15 margin to $11, requiring 36.4% more volume.

**Limitation** · The model assumes constant unit costs and treats demand growth as an input. It cannot predict how customers will react. A randomized pilot could measure incremental gross profit against a control group before broad rollout.
