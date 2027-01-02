# Hypothesis Testing

**Project:** The Cost of an Active Lifestyle  
**Study period:** December 26, 2025 – December 25, 2026  
**Sample:** 365 consecutive daily observations

The [hypothesis testing notebook](hypothesis_testing.ipynb) contains the complete Python implementation, conventional test results, the block-bootstrap tests, uncertainty intervals and sensitivity checks.

## Research hypotheses and method

- **H1:** Is daily step count associated with spending ranks? Null: Spearman correlation equals zero.
- **H2:** Is daily step count linearly associated with the occurrence of a recorded card purchase? Null: the purchase-probability slope equals zero.
- **H3:** Does mean daily card spending differ between weekdays and weekends? Null: the mean difference equals zero.

All tests are two-sided. Because consecutive days can be dependent and the spending distribution is skewed and zero-heavy, primary results use a paired circular moving-block bootstrap with seven-day blocks and 20,000 replications. The 95% intervals are individual basic bootstrap intervals. Holm correction adjusts the approximate bootstrap p-values across the three primary tests, at family-wise alpha = 0.05. Ordinary Spearman, Pearson, linear regression and Welch test results are included in the notebook as reference values, not primary decisions.

## Primary results

| Hypothesis | Effect estimate | Individual 95% CI | Unadjusted p | Holm-adjusted p | Decision |
|---|---:|---:|---:|---:|---|
| H1: Steps and spending ranks | 0.188 (Spearman rho) | [0.077, 0.301] | 0.0006 | 0.0018 | Reject H0 |
| H2: Steps and purchase occurrence | +2.56 pp per 1,000 steps | [0.02, 4.57] pp | 0.0485 | 0.0970 | Fail to reject H0 |
| H3: Weekend minus weekday | +25.35 spending-index points | [-28.11, 74.47] | 0.3252 | 0.3252 | Fail to reject H0 |

The spending index is the gross daily card purchase amount divided by the fixed observed mean over the study period, multiplied by 100. Index 100 represents the study-period daily average; zero means no qualifying recorded card purchase. Individual daily records and actual TRY amounts are private.

## Interpretation

H1 has statistical evidence of a **weak positive monotonic association** in this sample. Days with more steps tend to have higher spending ranks. The conventional Pearson correlation is only 0.076, so the positive rank association does not establish a strong linear relationship.

H2 has an estimated positive purchase-occurrence association, but it is not statistically significant after primary multiple-testing adjustment. H3 estimates higher weekend mean spending but also has substantial uncertainty; the findings do not establish a weekend effect. Failing to reject a null hypothesis is not evidence that the effect is exactly zero.

## Sensitivity analysis

| Hypothesis | 7-day blocks (primary) | 14-day blocks | 28-day blocks |
|---|---:|---:|---:|
| H1 | 0.001800 | 0.001800 | 0.001800 |
| H2 | 0.096995 | 0.094195 | 0.049998 |
| H3 | 0.325184 | 0.358682 | 0.381581 |

Values are Holm-adjusted p-values. H1 and H3 decisions are stable in the examined sensitivity analyses. H2 is sensitive to block length: the 28-day result lies essentially on the 0.05 boundary. It should not be interpreted as a robust significant finding.

## Limitations and next stage

This is an exploratory analysis of one person's recorded steps and one bank card, not all spending or a representative population. The hypotheses were developed after inspecting the EDA. Calendar effects and other unobserved factors may influence the relationships; the moving-block bootstrap is approximate, and seasonality can violate its approximate stationarity assumption. No causal interpretation or generalization is justified.

Next, evaluate predictive models on chronological holdout data, comparing calendar-only and calendar-plus-steps models to determine whether physical activity provides additional predictive information.
