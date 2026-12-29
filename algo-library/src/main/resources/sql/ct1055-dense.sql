-- 题表的 score 已是两位小数。并列行保留相同名次，下一档只加一。
SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) AS "rank"
FROM Scores
ORDER BY score DESC;
