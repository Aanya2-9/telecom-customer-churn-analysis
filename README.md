# Customer Retention A/B Testing

A personal project I built to practice A/B testing, customer segmentation, and SQL analysis on a simulated retention dataset.

### What I looked at

- Compared conversion rates between the A/B test groups.
- Used a Chi-square test of independence to check whether the conversion difference was statistically significant.
- Recalculated a simple customer risk category from tenure, monthly spend, and session activity.
- Used SQL to break down conversion, risk groups, and monthly spend associated with high-risk customers.

### Files

- `ab_testing_model.py` — runs the statistical analysis and risk-score calculation.
- `sql_ab_analysis.sql` — SQL analysis of the experiment data.
- `ab_test_ml_results.csv` — simulated source data.
- `ab_testing_analytics.db` — SQLite copy of the data.

### Important

The experiment outcomes and risk-related fields are simulated. I did **not** train a churn ML model in this repository; the separate churn project contains the Random Forest model.

This is an independent portfolio project and is not WNS or client work.
