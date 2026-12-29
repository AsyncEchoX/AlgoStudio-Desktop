-- 每对点只取一次，按 x、y 的字典序选取起点，横坐标相同也不会漏掉。
-- 先取最小平方距离，最后只需开一次方。
SELECT ROUND(SQRT(MIN((a.x-b.x)*(a.x-b.x) + (a.y-b.y)*(a.y-b.y))), 2) AS shortest
FROM Point2D AS a
JOIN Point2D AS b ON a.x < b.x OR (a.x = b.x AND a.y < b.y);
