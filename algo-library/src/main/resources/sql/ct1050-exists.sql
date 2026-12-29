-- 只在临时练习表中运行。下面的 DELETE 会实际删除记录。
-- 若能找到同邮箱且编号更小的行，就删除当前行。编号最小的那一行始终保留。
DELETE FROM Person
WHERE EXISTS (
    SELECT 1
    FROM Person AS other
    WHERE other.email = Person.email AND other.id < Person.id
);
