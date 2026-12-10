-- Practice: Create an employees table
-- Date sequence: 05 August 2026 (learning-plan order; not a historical commit claim).

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    joining_date DATE
);
