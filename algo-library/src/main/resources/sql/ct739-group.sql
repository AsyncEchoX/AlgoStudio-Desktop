-- 先按部门编号聚合，再按编号和工资一起关联，留下所有并列的员工。
WITH top_salaries AS (
    SELECT departmentId, MAX(salary) AS top_salary
    FROM Employee
    GROUP BY departmentId
)
SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM Employee AS e
JOIN Department AS d ON d.id = e.departmentId
JOIN top_salaries AS t ON t.departmentId = e.departmentId AND t.top_salary = e.salary
ORDER BY d.id, e.id;
