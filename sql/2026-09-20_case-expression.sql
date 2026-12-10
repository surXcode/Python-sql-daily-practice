-- Practice: CASE expression
-- Date sequence: 20 September 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name, salary,
       CASE WHEN salary >= 50000 THEN 'High'
            WHEN salary >= 40000 THEN 'Medium'
            ELSE 'Entry' END AS salary_band
FROM employees;
