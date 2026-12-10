-- Practice: LEFT JOIN
-- Date sequence: 28 September 2026 (learning-plan order; not a historical commit claim).

SELECT d.department_name, e.employee_name
FROM departments d
LEFT JOIN employees e
  ON d.department_name = e.department;
