-- Practice: NOT NULL and UNIQUE constraints
-- Date sequence: 29 November 2026 (learning-plan order; not a historical commit claim).

CREATE TABLE users (
    user_id INT PRIMARY KEY,
    email VARCHAR(150) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL
);
