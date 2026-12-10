-- Practice: Find duplicate values
-- Date sequence: 23 November 2026 (learning-plan order; not a historical commit claim).

SELECT department, COUNT(*) AS total
FROM employees
GROUP BY department
HAVING COUNT(*) > 1;
