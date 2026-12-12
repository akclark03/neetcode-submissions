-- Write your query below
SELECT DISTINCT c.title
FROM tv_program tv
JOIN content c on tv.content_id = c.content_id
WHERE EXTRACT(YEAR FROM tv.program_date::timestamp) = 2020
    AND EXTRACT(MONTH FROM tv.program_date::timestamp) = 6
    AND c.kids_content = 'Y'
    AND c.content_type = 'Movies'