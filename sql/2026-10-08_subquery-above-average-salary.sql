-- Practice: Subquery: above average salary
-- Date sequence: 08 October 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
