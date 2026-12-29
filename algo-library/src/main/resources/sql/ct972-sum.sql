-- 对每位乘客分别统计排在自己前面的人和自己的总重量，再取仍能上车的最后一人。
SELECT q.person_name
FROM Queue AS q
WHERE (
    SELECT SUM(p.weight)
    FROM Queue AS p
    WHERE p.turn <= q.turn
) <= 1000
ORDER BY q.turn DESC
LIMIT 1;
