-- Practice: RANK and DENSE_RANK
-- Date sequence: 15 November 2026 (learning-plan order; not a historical commit claim).

SELECT employee_name, salary,
       RANK() OVER (ORDER BY salary DESC) AS salary_rank,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rank
FROM employees;
