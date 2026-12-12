-- Write your query below
WITH apples AS (
    SELECT
        sale_date,
        sold_num
    FROM sales
    WHERE fruit = 'apples'
),
oranges AS(
        SELECT
        sale_date,
        sold_num
    FROM sales
    WHERE fruit = 'oranges'
) SELECT
    a.sale_date,
    a.sold_num - o.sold_num AS diff
FROM apples a
LEFT JOIN oranges o on a.sale_date = o.sale_date
ORDER BY a.sale_date;
