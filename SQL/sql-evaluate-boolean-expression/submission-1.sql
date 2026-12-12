-- Write your query below
SELECT
    e.left_operand,
    e.operator,
    e.right_operand,
    CASE
        WHEN e.operator = '>' AND vl.value > vr.value THEN 'true'
        WHEN e.operator = '<' AND vl.value < vr.value THEN 'true'
        WHEN e.operator = '=' AND vl.value = vr.value THEN 'true'
        ELSE 'false'
    END AS value
FROM expressions e
LEFT JOIN variables vl on e.left_operand = vl.name
LEFT JOIN variables vr on e.right_operand = vr.name