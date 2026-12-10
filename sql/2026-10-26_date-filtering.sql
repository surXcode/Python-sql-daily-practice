-- Practice: Date filtering
-- Date sequence: 26 October 2026 (learning-plan order; not a historical commit claim).

SELECT * FROM orders
WHERE order_date >= '2026-10-01'
  AND order_date < '2026-11-01';
