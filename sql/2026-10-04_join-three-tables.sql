-- Practice: Join three tables
-- Date sequence: 04 October 2026 (learning-plan order; not a historical commit claim).

SELECT e.employee_name, d.department_name
FROM employees e
JOIN departments d ON e.department = d.department_name
WHERE d.department_name <> 'HR';
