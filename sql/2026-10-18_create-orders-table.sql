-- Practice: Create orders table
-- Date sequence: 18 October 2026 (learning-plan order; not a historical commit claim).

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount DECIMAL(10,2),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
