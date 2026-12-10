-- Practice: CTE
-- Date sequence: 09 November 2026 (learning-plan order; not a historical commit claim).

WITH department_payroll AS (
    SELECT department, SUM(salary) AS payroll
    FROM employees
    GROUP BY department
)
SELECT * FROM department_payroll
WHERE payroll > 40000;
