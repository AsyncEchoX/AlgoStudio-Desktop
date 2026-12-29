-- 同一个值连续出现时，全局编号与该值的局部行号一起增加，二者的差不变。
WITH numbered AS (
    SELECT num, id - ROW_NUMBER() OVER (PARTITION BY num ORDER BY id) AS segment
    FROM Logs
)
SELECT DISTINCT num AS ConsecutiveNums
FROM numbered
GROUP BY num, segment
HAVING COUNT(*) >= 3
ORDER BY ConsecutiveNums;
