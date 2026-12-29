-- 同一公司中，排在自己前后的人数之差至多为一时，当前员工处于中间位置。
-- 工资相同的员工用编号确定先后，员工本人贡献零。
SELECT e.id, e.company, e.salary
FROM Employee AS e
JOIN Employee AS peer ON peer.company = e.company
GROUP BY e.id, e.company, e.salary
HAVING ABS(SUM(CASE
    WHEN peer.salary < e.salary OR (peer.salary = e.salary AND peer.id < e.id) THEN -1
    WHEN peer.id = e.id THEN 0
    ELSE 1 END)) <= 1
ORDER BY e.company, e.salary, e.id;
