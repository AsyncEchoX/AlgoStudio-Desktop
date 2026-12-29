-- 先按经理编号统计直接下属，再回表取姓名。同名经理应分别计数。
SELECT e.name
FROM Employee AS e
JOIN (
    SELECT managerId
    FROM Employee
    WHERE managerId IS NOT NULL
    GROUP BY managerId
    HAVING COUNT(*) >= 5
) AS m ON e.id = m.managerId
ORDER BY e.id;
