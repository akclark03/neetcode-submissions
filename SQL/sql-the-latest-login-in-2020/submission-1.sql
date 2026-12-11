-- Write your query below
SELECT DISTINCT ON (user_id)
    user_id,
    time_stamp AS "last_stamp"
FROM logins
WHERE time_stamp like '2020%'
ORDER BY user_id, time_stamp DESC;