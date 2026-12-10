-- Practice: ROW_NUMBER window function
-- Date sequence: 13 November 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name, department, salary,
       ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS row_num
FROM employees;
