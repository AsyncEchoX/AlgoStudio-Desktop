-- 日期为 ISO 格式。按日历的前一天连接，不能假定编号连续。
SELECT today.id
FROM Weather AS today
JOIN Weather AS yesterday ON yesterday.recordDate = date(today.recordDate, '-1 day')
WHERE today.temperature > yesterday.temperature
ORDER BY today.id;
