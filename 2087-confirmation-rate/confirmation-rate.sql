WITH Rates AS (
    SELECT
        user_id,
        ROUND(
            AVG(CASE WHEN action = 'confirmed' THEN 1.0 ELSE 0.0 END),
            2
        ) AS confirmation_rate
    FROM Confirmations
    GROUP BY user_id
)
SELECT
    s.user_id,
    COALESCE(r.confirmation_rate, 0.00) AS confirmation_rate
FROM Signups AS s
LEFT JOIN Rates AS r
  ON s.user_id = r.user_id;