-- Practice: Self join
-- Date sequence: 02 October 2026 (learning-plan order; not a historical commit claim).

SELECT a.employee_name AS employee,
       b.employee_name AS colleague
FROM employees a
JOIN employees b
  ON a.department = b.department
 AND a.employee_id < b.employee_id;
