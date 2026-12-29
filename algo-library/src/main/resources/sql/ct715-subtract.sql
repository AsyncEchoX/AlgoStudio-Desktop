-- 三条边均为正整数。移项后，每个差值都能放入有符号 32 位整数。
SELECT x, y, z,
       CASE WHEN y > x - z AND z > y - x AND x > z - y
            THEN 'Yes' ELSE 'No' END AS triangle
FROM Triangle;
