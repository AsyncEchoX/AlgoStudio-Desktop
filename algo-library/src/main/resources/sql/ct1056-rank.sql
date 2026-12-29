-- 将 :n 绑定到题目指定的正整数。并列工资属于同一档。
WITH ranked AS (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS position
    FROM Employee
)
SELECT MAX(salary) AS NthHighestSalary
FROM ranked
WHERE position = :n;
