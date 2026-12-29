-- 只保留以前从未登录的用户，同一人同一天多次登录仍然只计一次。
SELECT t.activity_date AS login_date, COUNT(DISTINCT t.user_id) AS user_count
FROM Traffic AS t
WHERE t.activity = 'login'
  AND t.activity_date BETWEEN date('2019-06-30', '-90 days') AND '2019-06-30'
  AND NOT EXISTS (
      SELECT 1 FROM Traffic AS p
      WHERE p.user_id = t.user_id AND p.activity = 'login' AND p.activity_date < t.activity_date
  )
GROUP BY t.activity_date
ORDER BY t.activity_date;
