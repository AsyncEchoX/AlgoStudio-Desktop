-- 只需比较最长边与其余两边之和。用总和减去最长边处理并列。
WITH sides AS (
    SELECT x, y, z,
           CASE WHEN x >= y AND x >= z THEN x
                WHEN y >= z THEN y ELSE z END AS longest
    FROM Triangle
)
SELECT x, y, z,
       CASE WHEN 1.0 * x + y + z - longest > longest
            THEN 'Yes' ELSE 'No' END AS triangle
FROM sides;
