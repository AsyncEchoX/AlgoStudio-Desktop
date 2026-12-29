-- 用户评分次数统计全表，电影平均分只统计闰年二月。名次相同时按名字升序选取。
-- 即使用户名与片名相同，UNION ALL 也会保留两行。
WITH reviewer AS (
    SELECT u.name
    FROM Users AS u JOIN MovieRating AS r ON u.user_id = r.user_id
    GROUP BY u.user_id, u.name
    ORDER BY COUNT(*) DESC, u.name LIMIT 1
), film AS (
    SELECT m.title
    FROM Movies AS m JOIN MovieRating AS r ON m.movie_id = r.movie_id
    WHERE r.created_at >= '2020-02-01' AND r.created_at < '2020-03-01'
    GROUP BY m.movie_id, m.title
    ORDER BY AVG(r.rating) DESC, m.title LIMIT 1
)
SELECT results FROM (
    SELECT 1 AS seq, name AS results FROM reviewer
    UNION ALL
    SELECT 2, title FROM film
) ORDER BY seq;
