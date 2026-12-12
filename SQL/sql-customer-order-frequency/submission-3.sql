-- Write your query below
SELECT
    o.customer_id,
    c.name
FROM orders o
JOIN product p ON o.product_id = p.product_id
JOIN customers c ON o.customer_id = c.customer_id
WHERE EXTRACT(YEAR FROM o.order_date) = 2020 
GROUP BY o.customer_id, c.name
HAVING 
    SUM(CASE WHEN EXTRACT(MONTH FROM o.order_date) = 6 THEN o.quantity * p.price END) >= 100
    AND
    SUM(CASE WHEN EXTRACT(MONTH FROM o.order_date) = 7 THEN o.quantity * p.price END) >= 100