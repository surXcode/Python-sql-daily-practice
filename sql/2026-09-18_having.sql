-- Practice: HAVING
-- Date sequence: 18 September 2026 (learning-plan order; not a historical commit claim).

SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 40000;
