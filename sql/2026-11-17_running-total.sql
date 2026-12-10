-- Practice: Running total
-- Date sequence: 17 November 2026 (learning-plan order; not a historical commit claim).

SELECT order_id, order_date, amount,
       SUM(amount) OVER (ORDER BY order_date, order_id) AS running_total
FROM orders;
