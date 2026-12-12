-- Write your query below
WITH ranked AS (
    SELECT
        customer_number,
        RANK() OVER (ORDER BY COUNT(*) DESC) AS rnk
    FROM orders
    GROUP BY customer_number
) SELECT
    customer_number
FROM ranked
WHERE rnk = 1;