-- 将 :n 绑定到题目指定的正整数。按工资降序去重，跳过前 n - 1 档。
-- 外层标量子查询保证没有第 n 档时仍然返回一行 NULL。
SELECT (
    SELECT DISTINCT salary
    FROM Employee
    ORDER BY salary DESC
    LIMIT 1 OFFSET (:n - 1)
) AS NthHighestSalary;
