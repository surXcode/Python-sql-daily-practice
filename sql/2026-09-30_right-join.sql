-- Practice: RIGHT JOIN
-- Date sequence: 30 September 2026 (learning-plan order; not a historical commit claim).

SELECT e.employee_name, d.department_name
FROM employees e
RIGHT JOIN departments d
  ON e.department = d.department_name;
