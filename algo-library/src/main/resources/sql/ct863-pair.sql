-- Activity 的时间单位是秒。每条开始记录必须配对同一机器、同一进程的结束记录。
-- 课件中的时间戳精确到毫秒。先还原整毫秒再求平均，避免浮点误差影响半毫秒的舍入。
SELECT a.machine_id,
       ROUND(AVG(ROUND(b.timestamp * 1000) - ROUND(a.timestamp * 1000))) / 1000.0 AS processing_time
FROM Activity AS a
JOIN Activity AS b
  ON b.machine_id = a.machine_id AND b.process_id = a.process_id
WHERE a.activity_type = 'start' AND b.activity_type = 'end'
GROUP BY a.machine_id
ORDER BY a.machine_id;
