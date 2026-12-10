-- Practice: EXISTS
-- Date sequence: 14 October 2026 (learning-plan order; not a historical commit claim).

SELECT d.department_name
FROM departments d
WHERE EXISTS (
    SELECT 1 FROM employees e
    WHERE e.department = d.department_name
);
