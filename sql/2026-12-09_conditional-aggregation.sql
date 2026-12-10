-- Practice: Conditional aggregation
-- Date sequence: 09 December 2026 (learning-plan order; not a historical commit claim).

SELECT
  SUM(CASE WHEN department = 'IT' THEN 1 ELSE 0 END) AS it_count,
  SUM(CASE WHEN department = 'Finance' THEN 1 ELSE 0 END) AS finance_count
FROM employees;
