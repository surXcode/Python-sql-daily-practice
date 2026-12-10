-- Practice: INNER JOIN
-- Date sequence: 26 September 2026 (learning-plan order; not a historical commit claim).

SELECT e.employee_name, e.salary, d.department_name
FROM employees e
INNER JOIN departments d
  ON e.department = d.department_name;
