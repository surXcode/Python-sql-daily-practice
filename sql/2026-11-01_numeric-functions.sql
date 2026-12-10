-- Practice: Numeric functions
-- Date sequence: 01 November 2026 (learning-plan order; not a historical commit claim).

SELECT order_id, amount,
       ROUND(amount * 1.18, 2) AS amount_with_tax
FROM orders;
