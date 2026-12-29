-- SQLite。对同一天的同一种产品只留一行，再按日期和产品排列后拼接。
-- MySQL 可直接在聚合中使用 GROUP_CONCAT(DISTINCT product ORDER BY product SEPARATOR ',')。
SELECT sell_date, COUNT(*) AS num_sold, GROUP_CONCAT(product, ',') AS products
FROM (
    SELECT DISTINCT sell_date, product
    FROM Activities
    ORDER BY sell_date, product
) AS unique_sales
GROUP BY sell_date
ORDER BY sell_date;
