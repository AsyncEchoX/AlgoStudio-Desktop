-- 每场比赛生成主客两条计分记录。用 UNION ALL 保留不同场次产生的相同得分。
WITH points AS (
    SELECT host_team AS team_id,
           CASE WHEN host_goals > guest_goals THEN 3 WHEN host_goals = guest_goals THEN 1 ELSE 0 END AS score
    FROM Matches
    UNION ALL
    SELECT guest_team,
           CASE WHEN guest_goals > host_goals THEN 3 WHEN guest_goals = host_goals THEN 1 ELSE 0 END
    FROM Matches
)
SELECT t.team_id, t.team_name, COALESCE(SUM(p.score), 0) AS num_points
FROM Teams AS t
LEFT JOIN points AS p ON p.team_id = t.team_id
GROUP BY t.team_id, t.team_name
ORDER BY num_points DESC, t.team_id;
