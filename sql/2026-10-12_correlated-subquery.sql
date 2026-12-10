-- Practice: Correlated subquery
-- Date sequence: 12 October 2026 (learning-plan order; not a historical commit claim).

SELECT e.employee_name, e.salary
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department = e.department
);
