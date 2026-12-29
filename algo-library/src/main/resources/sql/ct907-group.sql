-- 先按事件类型求平均，只保留严格超过相应平均值的记录。
-- 每个业务在每种事件上只有一条记录，所以统计行数就能判断是否至少有两种。
WITH type_stats AS (
    SELECT event_type, SUM(occurrences) AS total, COUNT(*) AS n
    FROM Events
    GROUP BY event_type
)
SELECT e.business_id
FROM Events AS e
JOIN type_stats AS s ON e.event_type = s.event_type
WHERE e.occurrences * s.n > s.total
GROUP BY e.business_id
HAVING COUNT(*) >= 2
ORDER BY e.business_id;
