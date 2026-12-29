-- 从球队表出发，左连接所有主场或客场比赛。没有比赛的球队也要出现，积分为零。
SELECT t.team_id, t.team_name,
       SUM(CASE WHEN m.host_goals = m.guest_goals THEN 1
                WHEN m.host_team = t.team_id AND m.host_goals > m.guest_goals THEN 3
                WHEN m.guest_team = t.team_id AND m.guest_goals > m.host_goals THEN 3
                ELSE 0 END) AS num_points
FROM Teams AS t
LEFT JOIN Matches AS m ON m.host_team = t.team_id OR m.guest_team = t.team_id
GROUP BY t.team_id, t.team_name
ORDER BY num_points DESC, t.team_id;
