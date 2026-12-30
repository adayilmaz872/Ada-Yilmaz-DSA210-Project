# Exploratory Data Analysis (EDA)

**Project:** The Cost of an Active Lifestyle  
**Period:** December 26, 2025 – December 25, 2026  
**Observations:** 365 complete calendar days

The executed [EDA notebook](eda_analysis.ipynb) contains the Python code, figures and exploratory findings. The raw daily records are kept private. Spending is reported as an index, with the mean daily card spending across all study days set to 100.

## Main findings

| Measure | Result |
|---|---:|
| Mean daily steps | 4,487 |
| Median daily steps | 4,195 |
| Days with recorded card purchases | 140 (38.4%) |
| Days without recorded card purchases | 225 (61.6%) |
| Mean spending index, weekdays | 92.8 |
| Mean spending index, weekends | 118.1 |
| Pearson correlation (steps vs. spending) | 0.076 |
| Spearman correlation (steps vs. spending) | 0.188 |

## Activity and purchasing

| Daily step quartile | Days | Mean spending index | Days with a card purchase |
|---|---:|---:|---:|
| Q1 (lowest activity) | 92 | 84.3 | 20.7% |
| Q2 | 91 | 85.3 | 38.5% |
| Q3 | 91 | 98.4 | 46.2% |
| Q4 (highest activity) | 91 | 132.2 | 48.4% |

The highest-activity group has a higher mean spending index and a greater share of days with recorded purchases than the lowest-activity group. Nevertheless, the overall Pearson and Spearman correlations are weakly positive. The relationship could also reflect daily routines, seasonality or other confounding factors.

## Implications for the next stage

The spending distribution is zero-heavy and right-skewed. Five high-spending days account for 18.7% of gross recorded card purchases. Formal inference should account for this distribution and potential dependence between consecutive days. We will evaluate whether daily steps add useful information beyond calendar-related variables, without treating these preliminary results as causal evidence.

The study concerns one person's recorded activity and purchases on one particular bank card, not all personal spending. The monetary index removes absolute TRY amounts from the public outputs. Individual daily records are not published.
