-- Practice: Subquery with IN
-- Date sequence: 10 October 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name
FROM employees
WHERE department IN (
    SELECT department_name FROM departments
);
