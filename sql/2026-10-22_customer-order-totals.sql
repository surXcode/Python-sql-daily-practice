-- Practice: Customer order totals
-- Date sequence: 22 October 2026 (learning-plan order; not a historical commit claim).

SELECT c.customer_name, SUM(o.amount) AS total_spend
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;
