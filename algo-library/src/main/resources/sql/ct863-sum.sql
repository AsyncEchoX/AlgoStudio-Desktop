-- 每个进程恰有一条开始和一条结束记录。结束时刻减开始时刻，分母只数结束记录。
WITH intervals AS (
    SELECT machine_id,
           SUM(CASE WHEN activity_type = 'end' THEN ROUND(timestamp * 1000)
                    ELSE -ROUND(timestamp * 1000) END) AS total_ms,
           SUM(CASE WHEN activity_type = 'end' THEN 1 ELSE 0 END) AS finished
    FROM Activity
    GROUP BY machine_id
)
SELECT machine_id, ROUND(1.0 * total_ms / finished) / 1000.0 AS processing_time
FROM intervals
ORDER BY machine_id;
