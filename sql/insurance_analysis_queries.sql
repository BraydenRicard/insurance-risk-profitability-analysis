-- Loss ratio by region
SELECT
    p.region,
    COUNT(DISTINCT p.policy_id) AS policies,
    SUM(p.annual_premium) AS premium,
    COALESCE(SUM(c.claim_amount), 0) AS claims,
    COALESCE(SUM(c.claim_amount), 0) / SUM(p.annual_premium) AS loss_ratio
FROM policies p
LEFT JOIN claims c
    ON p.policy_id = c.policy_id
GROUP BY p.region
ORDER BY loss_ratio DESC;