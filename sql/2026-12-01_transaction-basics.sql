-- Practice: Transaction basics
-- Date sequence: 01 December 2026 (learning-plan order; not a historical commit claim).

START TRANSACTION;
UPDATE employees SET salary = salary + 1000 WHERE employee_id = 1;
-- Check the result before committing.
SELECT * FROM employees WHERE employee_id = 1;
COMMIT;
