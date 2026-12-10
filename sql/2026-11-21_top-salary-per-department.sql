-- Practice: Top salary per department
-- Date sequence: 21 November 2026 (learning-plan order; not a historical commit claim).

WITH ranked AS (
    SELECT employee_name, department, salary,
           ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rn
    FROM employees
)
SELECT employee_name, department, salary
FROM ranked WHERE rn = 1;
