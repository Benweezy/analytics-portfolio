# How many pitches should a coach evaluate?

After a mechanical change, a pitcher throws 72 strikes in 100 pitches. A coach wants to know whether to keep the change. I would keep monitoring it and check whether the extra strikes came at the expense of pitch quality.

## What I found

In a synthetic example, 540 strikes in 900 pitches before the change and 72 in 100 after it combine to give 61.2%. That season average hides the recent performance. I kept the periods separate.

Against a fixed 60% baseline, the one-sided exact binomial test for 72 or more strikes in 100 pitches gives **p = 0.00843**. The result supports a higher strike probability under the model. It cannot establish what caused the change.

For a future evaluation, I would plan **160 comparable pitches across outings** in advance. With a genuine increase from 60% to 70%, this test detects the change about 83% of the time. At 100 pitches it detects about 63%. These are sample sizes for analysis, not workload recommendations.

![Exact power from 1 to 500 pitches](power.svg)

| Pitches | Strikes needed to reject the baseline | Power if the true rate is 70% |
|---:|---:|---:|
| 100 | 69 | 63.31% |
| 143 | 96 | 80.04% |
| 150 | 101 | 78.99% |
| 160 | 107 | 82.90% |
| 300 | 195 | 97.33% |

At each sample size I used the smallest whole strike count with an upper-tail probability at most 5% under the baseline. A jump in that cutoff can briefly lower power. This explains the sawtooth pattern and why the first crossing at 143 does not guarantee 80% power at 150. Testing after every pitch would require a different design.

## Simulation check

How often would a 60% pitcher reach at least 70% in one sample? Each run uses 10,000 synthetic samples per size.

| Pitches | Original RStudio run | Reproducible script, seed 42 | Exact |
|---:|---:|---:|---:|
| 30 | 18.56% | 18.56% | 17.63% |
| 150 | 0.62% | 0.57% | 0.71% |

Random draws vary with the sequence of calls. The script reproduces the seeded column. This fixed 70% threshold answers a different question from the significance cutoffs in the power table.

## What I would check next

Compare similar pitch types, counts and opponents across outings. Review velocity and movement alongside strike rate, then check whether the pitcher gets outs efficiently. Compare actual location with intended targets when available to assess command. The model assumes independent pitches and a known 60% baseline. A real study should account for uncertainty in the historical estimate and clustering within games.

## Reproduce

From this directory run `Rscript analysis.R` in base R. It prints both tables' key values, runs [checks](checks.R) and regenerates the chart. [Source](analysis.R). All inputs are synthetic. No team records or player data are used.

**Contribution.** I ran and interpreted the simulations, plotted the distributions and power curve in RStudio, checked the hypothesis test, and proposed the coaching follow-up. AI assisted with instruction, code, validation and preparation of this case study.
