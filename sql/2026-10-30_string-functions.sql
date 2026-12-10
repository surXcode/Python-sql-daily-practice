-- Practice: String functions
-- Date sequence: 30 October 2026 (learning-plan order; not a historical commit claim).

SELECT UPPER(customer_name),
       LENGTH(customer_name),
       CONCAT(customer_name, ' - ', city) AS customer_label
FROM customers;
