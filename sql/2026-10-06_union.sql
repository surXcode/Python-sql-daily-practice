-- Practice: UNION
-- Date sequence: 06 October 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name AS person FROM employees
UNION
SELECT department_name FROM departments;
