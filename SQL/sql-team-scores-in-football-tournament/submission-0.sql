WITH m AS (
    SELECT match_id, host_team AS team_id, host_goals AS goals
    FROM matches
    UNION ALL
    SELECT match_id, guest_team AS team_id, guest_goals AS goals
    FROM matches
),
ranked AS (
    SELECT
        *,
        RANK() OVER (PARTITION BY match_id ORDER BY goals DESC) AS rnk,
        MAX(goals) OVER (PARTITION BY match_id) AS max_goals,
        MIN(goals) OVER (PARTITION BY match_id) AS min_goals
    FROM m
)
SELECT
    t.team_id,
    t.team_name,
    COALESCE(SUM(
        CASE
            WHEN r.rnk = 1 AND r.max_goals = r.min_goals THEN 1
            WHEN r.rnk = 1 THEN 3
            ELSE 0
        END
    ), 0) AS num_points
FROM teams t
LEFT JOIN ranked r ON t.team_id = r.team_id
GROUP BY t.team_id, t.team_name
ORDER BY num_points DESC, t.team_id;