-- 去重后按降序跳过第一档。标量子查询没有结果时，外层仍返回一行 NULL。
SELECT (
    SELECT DISTINCT salary
    FROM Employee
    ORDER BY salary DESC
    LIMIT 1 OFFSET 1
) AS SecondHighestSalary;
