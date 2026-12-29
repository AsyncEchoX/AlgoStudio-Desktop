-- 先在全部登录历史上求每位用户的首次登录，再检查它是否落在给定日期及此前九十天内。
WITH first_visit AS (
    SELECT user_id, MIN(activity_date) AS login_date
    FROM Traffic
    WHERE activity = 'login'
    GROUP BY user_id
)
SELECT login_date, COUNT(*) AS user_count
FROM first_visit
WHERE login_date BETWEEN date('2019-06-30', '-90 days') AND '2019-06-30'
GROUP BY login_date
ORDER BY login_date;
