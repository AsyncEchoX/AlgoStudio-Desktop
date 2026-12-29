-- 用同一张表匹配员工与其直属经理。没有经理的员工在内连接时排除。
SELECT e.name AS Employee
FROM Employee AS e
JOIN Employee AS m ON e.managerId = m.id
WHERE e.salary > m.salary
ORDER BY e.id;
