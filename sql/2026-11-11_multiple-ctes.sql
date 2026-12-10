-- Practice: Multiple CTEs
-- Date sequence: 11 November 2026 (learning-plan order; not a historical commit claim).

WITH dept_avg AS (
    SELECT department, AVG(salary) AS avg_salary
    FROM employees GROUP BY department
), high_paid AS (
    SELECT e.* FROM employees e
    JOIN dept_avg d ON e.department = d.department
    WHERE e.salary > d.avg_salary
)
SELECT * FROM high_paid;
