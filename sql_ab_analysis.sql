-- SQLite-compatible analysis of the synthetic experiment dataset.

-- 1. Conversion rate by experiment group
SELECT
    ab_test_group,
    COUNT(*) AS users,
    SUM(converted) AS conversions,
    ROUND(100.0 * SUM(converted) / COUNT(*), 2) AS conversion_rate_pct,
    ROUND(SUM(revenue_generated), 2) AS revenue_generated
FROM ab_test_experiments
GROUP BY ab_test_group
ORDER BY conversion_rate_pct DESC;

-- 2. Risk distribution by experiment group
SELECT
    ab_test_group,
    ml_prediction AS risk_category,
    COUNT(*) AS users,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (PARTITION BY ab_test_group), 2) AS pct_of_group
FROM ab_test_experiments
GROUP BY ab_test_group, ml_prediction
ORDER BY ab_test_group, users DESC;

-- 3. Revenue at risk proxy: monthly spend from high-risk users
SELECT
    ab_test_group,
    ROUND(SUM(monthly_spend), 2) AS monthly_spend_at_risk
FROM ab_test_experiments
WHERE ml_prediction = 'High Risk'
GROUP BY ab_test_group
ORDER BY monthly_spend_at_risk DESC;
