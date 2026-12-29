-- 按类型划分窗口，同一窗口内每行都能直接读取该类型的平均次数。
WITH compared AS (
    SELECT business_id, occurrences, AVG(occurrences) OVER (PARTITION BY event_type) AS mean_count
    FROM Events
)
SELECT business_id
FROM compared
GROUP BY business_id
HAVING SUM(CASE WHEN occurrences > mean_count THEN 1 ELSE 0 END) >= 2
ORDER BY business_id;
