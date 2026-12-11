-- Write your query below
SELECT
    u.name,
    COALESCE(SUM(r.distance), 0) as travelled_distance
FROM rides r
FULL OUTER JOIN users u ON r.user_id = u.id
WHERE u.name IS NOT NULL
GROUP BY 1
ORDER BY 2 DESC, 1