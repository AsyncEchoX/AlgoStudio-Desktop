-- 逐点查找最近的另一个点，再取所有局部最短距离的最小值。
SELECT ROUND(SQRT(MIN((
    SELECT MIN((a.x-b.x)*(a.x-b.x) + (a.y-b.y)*(a.y-b.y))
    FROM Point2D AS b
    WHERE a.x <> b.x OR a.y <> b.y
))), 2) AS shortest
FROM Point2D AS a;
