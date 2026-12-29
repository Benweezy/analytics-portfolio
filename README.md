# Adrian Benoit
**Data analytics · Data engineering · Financial analysis**

I build reporting tools that let people trace a result back to its source. At Loyola Marymount University, I connected pitch records to video so baseball coaches could investigate individual plays. At Beimel Elite Athletics, I standardized athlete assessments so coaches could compare results across testing sessions.

[LinkedIn](https://www.linkedin.com/in/adrian-benoit-467b28189/) · [Tableau Public](https://public.tableau.com/app/profile/adrian.benoit/vizzes)

## Independent projects

Each case study documents the question, my contribution, a reproducible result and one limitation. Projects are organized by the business problem they address.

### [Evaluating pitcher improvement · R and statistical power](projects/2026-12-29-strike-rate-power/)

I used simulation and exact binomial tests to plan a pitching evaluation. **160 pitches give 82.9% power** to detect a rise from 60% to 70% under the model. [Power curve](projects/2026-12-29-strike-rate-power/power.svg) · [R source](projects/2026-12-29-strike-rate-power/analysis.R)

### [Plant cost reconciliation · SQL and Python](projects/2026-12-25-plant-cost-reconciliation/)

Two reports each counted eight tickets. One included a duplicate and lost a different load. I traced **$84 in duplicate charges** and **six unpriced tons** to their source records in a guided exercise with synthetic data. My recommendation was to release South’s corrected report and hold North’s until its missing price could be verified.

[Case study](projects/2026-12-25-plant-cost-reconciliation/README.md) · [SQL](projects/2026-12-25-plant-cost-reconciliation/solution.sql) · [Results](projects/2026-12-25-plant-cost-reconciliation/results.txt)

## Featured demo · Does a discount pay for itself?

A 5% discount with 10% more units sold adds **$4,938.30 in revenue** but cuts **gross profit by $1,976.70**. Only Partner clears its break-even point. A small pilot there would test whether the assumed growth is realistic.

[Download the interactive pricing lab](https://github.com/Benweezy/analytics-portfolio/raw/refs/heads/main/examples/pricing/pricing-lab.html) and open it in a browser. No installation or data upload is required. Keep the discount at 5% and raise unit growth to 15%. Which segment turns profitable on the offer? Export the scenario to check the numbers in Excel.

| Segment | Volume growth needed to break even | Change in gross profit |
| --- | ---: | ---: |
| Partner | 9.1% | +$120.50 |
| Retail | 14.3% | −$711.00 |
| Employer | 36.4% | −$1,386.20 |

[Explore the analysis](examples/pricing/README.md) · [SQL](examples/pricing/analysis.sql) · [Python](examples/pricing/model.py)

This AI-generated practice example uses synthetic transactions. It illustrates the project format and is separate from my completed work.
