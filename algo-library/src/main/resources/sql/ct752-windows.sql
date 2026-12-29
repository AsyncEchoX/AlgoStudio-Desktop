-- 日志编号从 1 连续递增。用三张表的别名对齐每个长度为三的窗口。
SELECT DISTINCT a.num AS ConsecutiveNums
FROM Logs AS a
JOIN Logs AS b ON b.id = a.id + 1 AND b.num = a.num
JOIN Logs AS c ON c.id = a.id + 2 AND c.num = a.num
ORDER BY ConsecutiveNums;
