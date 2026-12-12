-- Write your query below
SELECT
    u.name,
    SUM(amount) AS balance
FROM transactions t
RIGHT JOIN users u ON t.account = u.account
GROUP BY u.name
HAVING SUM(amount) > 10000;