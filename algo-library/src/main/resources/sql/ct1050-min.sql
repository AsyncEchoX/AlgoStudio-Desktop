-- 只在临时练习表中运行。下面的 DELETE 会实际删除记录。
-- 每种邮箱只保留编号最小的行。主键 id 非空，因此子查询中不会有 NULL。
DELETE FROM Person
WHERE id NOT IN (
    SELECT MIN(id)
    FROM Person
    GROUP BY email
);
