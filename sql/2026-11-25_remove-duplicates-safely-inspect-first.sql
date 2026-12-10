-- Practice: Remove duplicates safely: inspect first
-- Date sequence: 25 November 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name, department, COUNT(*) AS copies
FROM employees
GROUP BY employee_name, department
HAVING COUNT(*) > 1;
