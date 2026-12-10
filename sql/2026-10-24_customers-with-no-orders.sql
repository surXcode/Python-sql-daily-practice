-- Practice: Customers with no orders
-- Date sequence: 24 October 2026 (learning-plan order; not a historical commit claim).

SELECT c.customer_name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
