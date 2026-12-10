-- Practice: GROUP BY
-- Date sequence: 16 September 2026 (learning-plan order; not a historical commit claim).

SELECT department, COUNT(*) AS headcount
FROM employees
GROUP BY department;
