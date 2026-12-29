-- 排序后取上一条记录。再核对日期，防止把缺测日两端的温度误作相邻天。
WITH daily AS (
    SELECT id, recordDate, temperature,
           LAG(recordDate) OVER (ORDER BY recordDate) AS last_date,
           LAG(temperature) OVER (ORDER BY recordDate) AS last_temp
    FROM Weather
)
SELECT id
FROM daily
WHERE last_date = date(recordDate, '-1 day') AND temperature > last_temp
ORDER BY id;
