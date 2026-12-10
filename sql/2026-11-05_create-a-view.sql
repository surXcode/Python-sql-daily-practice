-- Practice: Create a view
-- Date sequence: 05 November 2026 (learning-plan order; not a historical commit claim).

CREATE VIEW customer_sales AS
SELECT c.customer_id, c.customer_name,
       COALESCE(SUM(o.amount), 0) AS total_spend
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;
