-- 工资严格小于全表最高值才能参加第二次取最大值。没有候选行时 MAX 返回 NULL。
SELECT MAX(salary) AS SecondHighestSalary
FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);
