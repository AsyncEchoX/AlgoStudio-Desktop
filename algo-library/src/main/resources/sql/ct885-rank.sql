-- 同一部门的相同工资共享名次，名次之间没有空档。第三档并列时保留每一位员工。
WITH pay_grades AS (
    SELECT id, name, departmentId, salary,
           DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) AS grade
    FROM Employee
)
SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM pay_grades AS e
JOIN Department AS d ON d.id = e.departmentId
WHERE e.grade <= 3
ORDER BY d.id, e.id;
