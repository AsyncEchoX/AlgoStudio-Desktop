-- 只统计严格高于当前分数的不同分值。相同分值的多行在外层照常输出。
SELECT s.score,
       1 + (SELECT COUNT(DISTINCT t.score) FROM Scores AS t WHERE t.score > s.score) AS "rank"
FROM Scores AS s
ORDER BY s.score DESC;
