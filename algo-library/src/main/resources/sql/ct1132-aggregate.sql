-- 分别算出用户和电影的指标，按类型分区，在每个分区中取第一行。
WITH stats AS (
    SELECT 1 AS seq, u.name AS results, COUNT(*) AS score
    FROM Users AS u JOIN MovieRating AS r ON u.user_id = r.user_id
    GROUP BY u.user_id, u.name
    UNION ALL
    SELECT 2, m.title, AVG(r.rating)
    FROM Movies AS m JOIN MovieRating AS r ON m.movie_id = r.movie_id
    WHERE r.created_at >= '2020-02-01' AND r.created_at < '2020-03-01'
    GROUP BY m.movie_id, m.title
), placed AS (
    SELECT seq, results, ROW_NUMBER() OVER (PARTITION BY seq ORDER BY score DESC, results) AS pos
    FROM stats
)
SELECT results FROM placed WHERE pos = 1 ORDER BY seq;
