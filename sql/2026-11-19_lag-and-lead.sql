-- Practice: LAG and LEAD
-- Date sequence: 19 November 2026 (learning-plan order; not a historical commit claim).

SELECT order_id, order_date, amount,
       LAG(amount) OVER (ORDER BY order_date) AS previous_amount,
       LEAD(amount) OVER (ORDER BY order_date) AS next_amount
FROM orders;
