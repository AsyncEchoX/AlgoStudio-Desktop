-- 同部门中比当前员工工资更高的档位不足三个时，这位员工就在前三档。
SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM Employee AS e
JOIN Department AS d ON d.id = e.departmentId
WHERE (
    SELECT COUNT(DISTINCT other.salary)
    FROM Employee AS other
    WHERE other.departmentId = e.departmentId AND other.salary > e.salary
) < 3
ORDER BY d.id, e.id;
