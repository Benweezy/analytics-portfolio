SELECT segment, SUM(units * price) AS revenue, SUM(units * cost) AS cost
FROM orders
GROUP BY segment
ORDER BY segment;
