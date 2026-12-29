-- 按上车次序累计体重。体重均为正数，达到上限后不会再次回落。
WITH boarded AS (
    SELECT person_name, turn,
           SUM(weight) OVER (ORDER BY turn ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS total
    FROM Queue
)
SELECT person_name
FROM boarded
WHERE total <= 1000
ORDER BY turn DESC
LIMIT 1;
