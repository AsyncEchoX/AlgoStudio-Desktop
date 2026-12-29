-- SQLite。窗口必须包含整天的记录，否则每一行只会拼接到当前产品。
WITH unique_sales AS (
    SELECT sell_date, product
    FROM Activities
    GROUP BY sell_date, product
)
SELECT DISTINCT sell_date,
       COUNT(*) OVER (PARTITION BY sell_date) AS num_sold,
       GROUP_CONCAT(product, ',') OVER (
           PARTITION BY sell_date ORDER BY product
           ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
       ) AS products
FROM unique_sales
ORDER BY sell_date;
