-- 只排除同部门存在更高工资的记录。相同工资不会互相排除。
SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM Employee AS e
JOIN Department AS d ON d.id = e.departmentId
WHERE NOT EXISTS (
    SELECT 1
    FROM Employee AS other
    WHERE other.departmentId = e.departmentId AND other.salary > e.salary
)
ORDER BY d.id, e.id;
