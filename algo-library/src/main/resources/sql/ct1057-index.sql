-- 每名员工至多对应一名经理。子查询找不到经理时返回 NULL，比较条件不成立。
SELECT e.name AS Employee
FROM Employee AS e
WHERE e.salary > (SELECT m.salary FROM Employee AS m WHERE m.id = e.managerId)
ORDER BY e.id;
