-- Practice: Rollback example
-- Date sequence: 03 December 2026 (learning-plan order; not a historical commit claim).

START TRANSACTION;
UPDATE employees SET salary = salary + 5000 WHERE employee_id = 2;
-- Use ROLLBACK if the change is incorrect.
ROLLBACK;
