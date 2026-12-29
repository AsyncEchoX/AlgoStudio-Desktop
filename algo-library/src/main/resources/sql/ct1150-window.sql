-- 同一公司按工资、编号依次排列。奇数人保留中间一行，偶数人保留中间两行。
WITH ordered AS (
    SELECT id, company, salary,
           ROW_NUMBER() OVER (PARTITION BY company ORDER BY salary, id) AS pos,
           COUNT(*) OVER (PARTITION BY company) AS n
    FROM Employee
)
SELECT id, company, salary
FROM ordered
WHERE 2 * pos BETWEEN n AND n + 2
ORDER BY company, salary, id;
