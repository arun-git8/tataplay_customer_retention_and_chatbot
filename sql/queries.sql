--Q1:Revenue by plan

SELECT
    p.plan_name,
    p.monthly_price_inr,
    ROUND(100.0 * SUM(CASE WHEN s.churned = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct,
    ROUND(AVG(s.monthly_recharge_inr), 2) AS avg_monthly_recharge_inr,
    COUNT(DISTINCT subscriber_id) AS subscriber_count,
    DENSE_RANK() OVER (ORDER BY AVG(s.monthly_recharge_inr) DESC) AS spend_rank
FROM subscribers_table s
INNER JOIN plans_table p ON s.plan_id = p.plan_id
GROUP BY p.plan_name, p.monthly_price_inr
ORDER BY spend_rank;

--Q2:subscribers who never successfully recharged

SELECT
    s.tenure_months,
    COUNT(DISTINCT s.subscriber_id) AS subscriber_never_recharged_count
FROM recharges_table r
LEFT JOIN subscribers_table s ON s.subscriber_id = r.subscriber_id
WHERE r.status = 'success' AND s.tenure_months=0
GROUP BY r.status, s.tenure_months;

--Q3:ranking within a city)

SELECT
    s.city,
    COUNT(*) AS total_subscribers,
    SUM(CASE WHEN churned = 1 THEN 1 ELSE 0 END) AS churned_count,
    ROUND(100.0 * SUM(CASE WHEN churned = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct,
    RANK() OVER (
        ORDER BY 1.0 * SUM(CASE WHEN churned = 1 THEN 1 ELSE 0 END) / COUNT(*) DESC
    ) AS churn_rank
FROM subscribers_table s
GROUP BY s.city
ORDER BY churn_rate_pct DESC;

--Q4:running total for subscriber TP00010

SELECT
    subscriber_id,
    SUBSTR(recharge_date, 1, 7) AS recharge_month,
    COUNT(*) AS success_recharges,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr,
    ROUND(SUM(SUM(amount_inr)) OVER (ORDER BY SUBSTR(recharge_date, 1, 7)), 2) AS running_total_inr
FROM recharges_table r
WHERE r.subscriber_id in (
        SELECT
        s.subscriber_id FROM subscribers_table s WHERE s.subscriber_id='TP00010')
        AND r.status = 'success'
GROUP BY SUBSTR(recharge_date, 1, 7)
ORDER BY recharge_month,recharge_id;
