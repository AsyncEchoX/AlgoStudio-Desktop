-- 对每一名候选人单独数直接汇报给他的员工，下属的下属不参加计数。
SELECT e.name
FROM Employee AS e
WHERE (SELECT COUNT(*) FROM Employee AS s WHERE s.managerId = e.id) >= 5
ORDER BY e.id;
