-- Practice: Extract year and month (MySQL)
-- Date sequence: 28 October 2026 (learning-plan order; not a historical commit claim).

SELECT YEAR(order_date) AS order_year,
       MONTH(order_date) AS order_month,
       SUM(amount) AS revenue
FROM orders
GROUP BY YEAR(order_date), MONTH(order_date);
