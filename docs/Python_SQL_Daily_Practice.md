# Python + SQL Daily Code Practice

**Practice period:** 2 August 2026 -- 9 December 2026\
**Coverage:** 130 dated entries\
**Purpose:** A reconstructed, date-wise practice collection for learning
and GitHub portfolio use.

> **Transparency:** These are newly organized practice examples, not a
> claim that every snippet was originally written or committed on its
> listed date. Use the dates as a learning-plan sequence. Test each
> example in your own environment before publishing.

## How to use

-   Python examples: save as `.py` files or run in VS Code / Jupyter.
-   SQL examples: run in MySQL Workbench or another SQL client. The SQL
    path uses MySQL 8+ syntax in some examples.
-   Some Python days use optional libraries such as `numpy`, `pandas`,
    `openpyxl`, `Pillow`, `opencv-python`, and `easyocr`. Install only
    the package needed for that day's example.
-   SQL examples build on the `employees`, `departments`, `customers`,
    and `orders` tables introduced earlier. Run setup/insert examples
    before dependent queries.
-   Do not upload private invoices, credentials, API keys, customer
    information, or generated personal data to a public repository.

## Daily practice

### 02 August 2026 --- PYTHON: Python setup and first program

Run with Python 3. Install any required third-party package before
running its example.

``` python
print("Hello, Python!")
print("Date: 2 August 2026")
```

### 03 August 2026 --- SQL: Create a database

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE DATABASE practice_db;
USE practice_db;
```

### 04 August 2026 --- PYTHON: Variables and data types

Run with Python 3. Install any required third-party package before
running its example.

``` python
name = "Suraj"
age = 24
height = 1.72
is_learning = True
print(name, age, height, is_learning)
```

### 05 August 2026 --- SQL: Create an employees table

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    joining_date DATE
);
```

### 06 August 2026 --- PYTHON: Type conversion

Run with Python 3. Install any required third-party package before
running its example.

``` python
price = "499"
quantity = 3
total = int(price) * quantity
print("Total:", total)
```

### 07 August 2026 --- SQL: Insert records

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
INSERT INTO employees (employee_id, employee_name, department, salary, joining_date)
VALUES
(1, 'Asha', 'IT', 45000, '2025-01-10'),
(2, 'Ravi', 'Finance', 38000, '2025-03-15'),
(3, 'Neha', 'IT', 52000, '2024-11-01');
```

### 08 August 2026 --- PYTHON: Arithmetic operators

Run with Python 3. Install any required third-party package before
running its example.

``` python
a, b = 17, 5
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)
```

### 09 August 2026 --- SQL: Select all rows

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees;
```

### 10 August 2026 --- PYTHON: Strings and formatting

Run with Python 3. Install any required third-party package before
running its example.

``` python
first = "Python"
level = "Beginner"
print(f"I am learning {first} at {level} level.")
```

### 11 August 2026 --- SQL: Select chosen columns

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, salary FROM employees;
```

### 12 August 2026 --- PYTHON: String methods

Run with Python 3. Install any required third-party package before
running its example.

``` python
text = "  invoice OCR project  "
print(text.strip().title())
print(text.replace("OCR", "Automation"))
```

### 13 August 2026 --- SQL: WHERE filter

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE department = 'IT';
```

### 14 August 2026 --- PYTHON: Input and output

Run with Python 3. Install any required third-party package before
running its example.

``` python
name = input("Enter your name: ")
city = input("Enter your city: ")
print(f"Hello {name} from {city}!")
```

### 15 August 2026 --- SQL: Comparison filters

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE salary >= 40000;
```

### 16 August 2026 --- PYTHON: Comparison operators

Run with Python 3. Install any required third-party package before
running its example.

``` python
marks = 78
print(marks >= 40)
print(marks == 100)
print(marks != 0)
```

### 17 August 2026 --- SQL: AND / OR conditions

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE department = 'IT' AND salary > 45000;
```

### 18 August 2026 --- PYTHON: If / else

Run with Python 3. Install any required third-party package before
running its example.

``` python
amount = 1250
if amount >= 1000:
    print("High value")
else:
    print("Regular value")
```

### 19 August 2026 --- SQL: ORDER BY

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, salary
FROM employees
ORDER BY salary DESC;
```

### 20 August 2026 --- PYTHON: If / elif / else

Run with Python 3. Install any required third-party package before
running its example.

``` python
score = 82
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"
print(grade)
```

### 21 August 2026 --- SQL: LIMIT

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
ORDER BY joining_date DESC
LIMIT 5;
```

### 22 August 2026 --- PYTHON: Logical operators

Run with Python 3. Install any required third-party package before
running its example.

``` python
age = 22
has_id = True
print(age >= 18 and has_id)
print(age < 18 or not has_id)
```

### 23 August 2026 --- SQL: DISTINCT

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT DISTINCT department
FROM employees;
```

### 24 August 2026 --- PYTHON: For loop

Run with Python 3. Install any required third-party package before
running its example.

``` python
for number in range(1, 6):
    print(number, number ** 2)
```

### 25 August 2026 --- SQL: LIKE pattern

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE employee_name LIKE 'A%';
```

### 26 August 2026 --- PYTHON: While loop

Run with Python 3. Install any required third-party package before
running its example.

``` python
count = 1
while count <= 5:
    print("Attempt", count)
    count += 1
```

### 27 August 2026 --- SQL: BETWEEN

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE salary BETWEEN 35000 AND 50000;
```

### 28 August 2026 --- PYTHON: Break and continue

Run with Python 3. Install any required third-party package before
running its example.

``` python
for number in range(1, 8):
    if number == 3:
        continue
    if number == 6:
        break
    print(number)
```

### 29 August 2026 --- SQL: IN operator

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE department IN ('IT', 'Finance');
```

### 30 August 2026 --- PYTHON: Lists

Run with Python 3. Install any required third-party package before
running its example.

``` python
items = ["Paper", "Toner", "Keyboard"]
items.append("Mouse")
print(items)
print(items[0], items[-1])
```

### 31 August 2026 --- SQL: IS NULL

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM employees
WHERE joining_date IS NULL;
```

### 01 September 2026 --- PYTHON: List slicing

Run with Python 3. Install any required third-party package before
running its example.

``` python
numbers = [10, 20, 30, 40, 50, 60]
print(numbers[1:4])
print(numbers[::-1])
```

### 02 September 2026 --- SQL: UPDATE rows

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
UPDATE employees
SET salary = 48000
WHERE employee_id = 1;
```

### 03 September 2026 --- PYTHON: List methods

Run with Python 3. Install any required third-party package before
running its example.

``` python
marks = [65, 82, 74]
marks.append(91)
marks.sort()
print(marks)
print("Maximum:", max(marks))
```

### 04 September 2026 --- SQL: DELETE a row

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
DELETE FROM employees
WHERE employee_id = 3;
```

### 05 September 2026 --- PYTHON: Tuples

Run with Python 3. Install any required third-party package before
running its example.

``` python
invoice_key = ("INV-101", "2026-08-19")
print(invoice_key[0])
print("Count:", len(invoice_key))
```

### 06 September 2026 --- SQL: Add a column

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
ALTER TABLE employees
ADD email VARCHAR(120);
```

### 07 September 2026 --- PYTHON: Sets

Run with Python 3. Install any required third-party package before
running its example.

``` python
skills = {"Python", "SQL", "Python", "Excel"}
skills.add("Power BI")
print(sorted(skills))
```

### 08 September 2026 --- SQL: Rename a column (MySQL 8+)

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
ALTER TABLE employees
RENAME COLUMN email TO work_email;
```

### 09 September 2026 --- PYTHON: Dictionaries

Run with Python 3. Install any required third-party package before
running its example.

``` python
invoice = {"number": "INV-101", "subtotal": 6600, "tax": 1188}
invoice["total"] = invoice["subtotal"] + invoice["tax"]
print(invoice)
```

### 10 September 2026 --- SQL: Aggregate COUNT

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT COUNT(*) AS employee_count
FROM employees;
```

### 11 September 2026 --- PYTHON: Dictionary iteration

Run with Python 3. Install any required third-party package before
running its example.

``` python
scores = {"Python": 85, "SQL": 78, "Excel": 90}
for subject, score in scores.items():
    print(subject, score)
```

### 12 September 2026 --- SQL: SUM and AVG

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT SUM(salary) AS payroll,
       AVG(salary) AS average_salary
FROM employees;
```

### 13 September 2026 --- PYTHON: List comprehension

Run with Python 3. Install any required third-party package before
running its example.

``` python
squares = [n * n for n in range(1, 11) if n % 2 == 0]
print(squares)
```

### 14 September 2026 --- SQL: MIN and MAX

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT MIN(salary) AS lowest_salary,
       MAX(salary) AS highest_salary
FROM employees;
```

### 15 September 2026 --- PYTHON: Functions

Run with Python 3. Install any required third-party package before
running its example.

``` python
def calculate_total(subtotal, tax):
    return subtotal + tax

print(calculate_total(6600, 1188))
```

### 16 September 2026 --- SQL: GROUP BY

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT department, COUNT(*) AS headcount
FROM employees
GROUP BY department;
```

### 17 September 2026 --- PYTHON: Default arguments

Run with Python 3. Install any required third-party package before
running its example.

``` python
def greet(name, language="English"):
    return f"Hello {name} ({language})"

print(greet("Suraj"))
print(greet("Amit", "Hindi"))
```

### 18 September 2026 --- SQL: HAVING

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 40000;
```

### 19 September 2026 --- PYTHON: Keyword and positional arguments

Run with Python 3. Install any required third-party package before
running its example.

``` python
def create_user(name, city, role):
    print(name, city, role)

create_user("Asha", city="Pune", role="Analyst")
```

### 20 September 2026 --- SQL: CASE expression

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, salary,
       CASE WHEN salary >= 50000 THEN 'High'
            WHEN salary >= 40000 THEN 'Medium'
            ELSE 'Entry' END AS salary_band
FROM employees;
```

### 21 September 2026 --- PYTHON: Return multiple values

Run with Python 3. Install any required third-party package before
running its example.

``` python
def stats(values):
    return min(values), max(values), sum(values) / len(values)

low, high, average = stats([10, 20, 30, 40])
print(low, high, average)
```

### 22 September 2026 --- SQL: Create departments table

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
);
```

### 23 September 2026 --- PYTHON: Lambda functions

Run with Python 3. Install any required third-party package before
running its example.

``` python
prices = [120, 80, 250]
with_tax = list(map(lambda p: round(p * 1.18, 2), prices))
print(with_tax)
```

### 24 September 2026 --- SQL: Insert departments

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
INSERT INTO departments VALUES
(10, 'IT'), (20, 'Finance'), (30, 'HR');
```

### 25 September 2026 --- PYTHON: Map and filter

Run with Python 3. Install any required third-party package before
running its example.

``` python
values = [12, 5, 18, 7, 24, 9]
print(list(map(lambda x: x * 2, values)))
print(list(filter(lambda x: x >= 10, values)))
```

### 26 September 2026 --- SQL: INNER JOIN

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT e.employee_name, e.salary, d.department_name
FROM employees e
INNER JOIN departments d
  ON e.department = d.department_name;
```

### 27 September 2026 --- PYTHON: Enumerate and zip

Run with Python 3. Install any required third-party package before
running its example.

``` python
names = ["Asha", "Ravi", "Neha"]
marks = [88, 76, 91]
for index, (name, mark) in enumerate(zip(names, marks), start=1):
    print(index, name, mark)
```

### 28 September 2026 --- SQL: LEFT JOIN

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT d.department_name, e.employee_name
FROM departments d
LEFT JOIN employees e
  ON d.department_name = e.department;
```

### 29 September 2026 --- PYTHON: Exception handling

Run with Python 3. Install any required third-party package before
running its example.

``` python
try:
    number = int("12x")
except ValueError as error:
    print("Invalid number:", error)
else:
    print(number)
```

### 30 September 2026 --- SQL: RIGHT JOIN

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT e.employee_name, d.department_name
FROM employees e
RIGHT JOIN departments d
  ON e.department = d.department_name;
```

### 01 October 2026 --- PYTHON: Raise an exception

Run with Python 3. Install any required third-party package before
running its example.

``` python
def validate_amount(amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return amount

print(validate_amount(250))
```

### 02 October 2026 --- SQL: Self join

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT a.employee_name AS employee,
       b.employee_name AS colleague
FROM employees a
JOIN employees b
  ON a.department = b.department
 AND a.employee_id < b.employee_id;
```

### 03 October 2026 --- PYTHON: Working with dates

Run with Python 3. Install any required third-party package before
running its example.

``` python
from datetime import date, timedelta
invoice_date = date(2026, 8, 31)
due_date = invoice_date + timedelta(days=15)
print(invoice_date, due_date)
```

### 04 October 2026 --- SQL: Join three tables

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT e.employee_name, d.department_name
FROM employees e
JOIN departments d ON e.department = d.department_name
WHERE d.department_name <> 'HR';
```

### 05 October 2026 --- PYTHON: Modules and imports

Run with Python 3. Install any required third-party package before
running its example.

``` python
import math
from statistics import mean
print(math.sqrt(144))
print(mean([70, 80, 90]))
```

### 06 October 2026 --- SQL: UNION

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name AS person FROM employees
UNION
SELECT department_name FROM departments;
```

### 07 October 2026 --- PYTHON: Random values

Run with Python 3. Install any required third-party package before
running its example.

``` python
import random
random.seed(7)
print(random.randint(1, 100))
print(random.choice(["Python", "SQL", "Excel"]))
```

### 08 October 2026 --- SQL: Subquery: above average salary

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

### 09 October 2026 --- PYTHON: File writing

Run with Python 3. Install any required third-party package before
running its example.

``` python
from pathlib import Path
path = Path("practice_notes.txt")
path.write_text("Python file handling practice", encoding="utf-8")
print("Saved:", path.resolve())
```

### 10 October 2026 --- SQL: Subquery with IN

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name
FROM employees
WHERE department IN (
    SELECT department_name FROM departments
);
```

### 11 October 2026 --- PYTHON: File reading

Run with Python 3. Install any required third-party package before
running its example.

``` python
from pathlib import Path
path = Path("practice_notes.txt")
if path.exists():
    print(path.read_text(encoding="utf-8"))
```

### 12 October 2026 --- SQL: Correlated subquery

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT e.employee_name, e.salary
FROM employees e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employees e2
    WHERE e2.department = e.department
);
```

### 13 October 2026 --- PYTHON: CSV with csv module

Run with Python 3. Install any required third-party package before
running its example.

``` python
import csv
rows = [{"name": "Asha", "score": 88}, {"name": "Ravi", "score": 76}]
with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(rows)
```

### 14 October 2026 --- SQL: EXISTS

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT d.department_name
FROM departments d
WHERE EXISTS (
    SELECT 1 FROM employees e
    WHERE e.department = d.department_name
);
```

### 15 October 2026 --- PYTHON: JSON serialization

Run with Python 3. Install any required third-party package before
running its example.

``` python
import json
invoice = {"invoice_no": "INV-105", "total": 7788}
text = json.dumps(invoice, indent=2)
print(text)
print(json.loads(text)["total"])
```

### 16 October 2026 --- SQL: Create customers table

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    city VARCHAR(50)
);
```

### 17 October 2026 --- PYTHON: Regular expressions

Run with Python 3. Install any required third-party package before
running its example.

``` python
import re
text = "Invoice No: INV-2026-1042"
match = re.search(r"INV-\d{4}-\d+", text)
print(match.group() if match else "Not found")
```

### 18 October 2026 --- SQL: Create orders table

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount DECIMAL(10,2),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
```

### 19 October 2026 --- PYTHON: Object-oriented programming

Run with Python 3. Install any required third-party package before
running its example.

``` python
class Invoice:
    def __init__(self, number, total):
        self.number = number
        self.total = total

invoice = Invoice("INV-106", 7788)
print(invoice.number, invoice.total)
```

### 20 October 2026 --- SQL: Insert customers and orders

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
INSERT INTO customers VALUES (1, 'Amit', 'Pune'), (2, 'Priya', 'Mumbai');
INSERT INTO orders VALUES
(101, 1, '2026-10-01', 2500),
(102, 1, '2026-10-12', 1800),
(103, 2, '2026-10-15', 3200);
```

### 21 October 2026 --- PYTHON: Class methods and validation

Run with Python 3. Install any required third-party package before
running its example.

``` python
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

account = BankAccount(500)
account.deposit(250)
print(account.balance)
```

### 22 October 2026 --- SQL: Customer order totals

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT c.customer_name, SUM(o.amount) AS total_spend
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;
```

### 23 October 2026 --- PYTHON: Inheritance

Run with Python 3. Install any required third-party package before
running its example.

``` python
class Document:
    def __init__(self, filename):
        self.filename = filename

class InvoiceDocument(Document):
    def category(self):
        return "Invoice"

file = InvoiceDocument("bill.pdf")
print(file.filename, file.category())
```

### 24 October 2026 --- SQL: Customers with no orders

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT c.customer_name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

### 25 October 2026 --- PYTHON: Generators

Run with Python 3. Install any required third-party package before
running its example.

``` python
def even_numbers(limit):
    for number in range(0, limit + 1, 2):
        yield number

print(list(even_numbers(10)))
```

### 26 October 2026 --- SQL: Date filtering

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM orders
WHERE order_date >= '2026-10-01'
  AND order_date < '2026-11-01';
```

### 27 October 2026 --- PYTHON: Decorators

Run with Python 3. Install any required third-party package before
running its example.

``` python
def log_call(func):
    def wrapper(*args, **kwargs):
        print("Running:", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@log_call
def add(a, b):
    return a + b

print(add(4, 6))
```

### 28 October 2026 --- SQL: Extract year and month (MySQL)

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT YEAR(order_date) AS order_year,
       MONTH(order_date) AS order_month,
       SUM(amount) AS revenue
FROM orders
GROUP BY YEAR(order_date), MONTH(order_date);
```

### 29 October 2026 --- PYTHON: Sorting with key

Run with Python 3. Install any required third-party package before
running its example.

``` python
employees = [{"name": "Asha", "salary": 42000}, {"name": "Ravi", "salary": 38000}]
print(sorted(employees, key=lambda row: row["salary"], reverse=True))
```

### 30 October 2026 --- SQL: String functions

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT UPPER(customer_name),
       LENGTH(customer_name),
       CONCAT(customer_name, ' - ', city) AS customer_label
FROM customers;
```

### 31 October 2026 --- PYTHON: Searching in data

Run with Python 3. Install any required third-party package before
running its example.

``` python
invoices = [{"no": "A1", "total": 500}, {"no": "A2", "total": 900}]
result = next((row for row in invoices if row["no"] == "A2"), None)
print(result)
```

### 01 November 2026 --- SQL: Numeric functions

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT order_id, amount,
       ROUND(amount * 1.18, 2) AS amount_with_tax
FROM orders;
```

### 02 November 2026 --- PYTHON: Basic unit testing

Run with Python 3. Install any required third-party package before
running its example.

``` python
import unittest

def add(a, b):
    return a + b

class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```

### 03 November 2026 --- SQL: COALESCE

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT c.customer_name,
       COALESCE(SUM(o.amount), 0) AS total_spend
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;
```

### 04 November 2026 --- PYTHON: NumPy arrays

Run with Python 3. Install any required third-party package before
running its example.

``` python
import numpy as np
values = np.array([10, 20, 30, 40])
print(values.mean(), values.max(), values * 2)
```

### 05 November 2026 --- SQL: Create a view

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE VIEW customer_sales AS
SELECT c.customer_id, c.customer_name,
       COALESCE(SUM(o.amount), 0) AS total_spend
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.customer_name;
```

### 06 November 2026 --- PYTHON: Pandas Series and DataFrame

Run with Python 3. Install any required third-party package before
running its example.

``` python
import pandas as pd
df = pd.DataFrame({"name": ["Asha", "Ravi"], "sales": [1200, 900]})
print(df)
print(df["sales"].mean())
```

### 07 November 2026 --- SQL: Query a view

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT * FROM customer_sales
ORDER BY total_spend DESC;
```

### 08 November 2026 --- PYTHON: Pandas filtering

Run with Python 3. Install any required third-party package before
running its example.

``` python
import pandas as pd
df = pd.DataFrame({"name": ["Asha", "Ravi", "Neha"], "sales": [1200, 700, 1500]})
print(df[df["sales"] >= 1000])
```

### 09 November 2026 --- SQL: CTE

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
WITH department_payroll AS (
    SELECT department, SUM(salary) AS payroll
    FROM employees
    GROUP BY department
)
SELECT * FROM department_payroll
WHERE payroll > 40000;
```

### 10 November 2026 --- PYTHON: Pandas missing values

Run with Python 3. Install any required third-party package before
running its example.

``` python
import pandas as pd
df = pd.DataFrame({"name": ["Asha", "Ravi"], "sales": [1200, None]})
df["sales"] = df["sales"].fillna(0)
print(df)
```

### 11 November 2026 --- SQL: Multiple CTEs

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
WITH dept_avg AS (
    SELECT department, AVG(salary) AS avg_salary
    FROM employees GROUP BY department
), high_paid AS (
    SELECT e.* FROM employees e
    JOIN dept_avg d ON e.department = d.department
    WHERE e.salary > d.avg_salary
)
SELECT * FROM high_paid;
```

### 12 November 2026 --- PYTHON: Pandas groupby

Run with Python 3. Install any required third-party package before
running its example.

``` python
import pandas as pd
df = pd.DataFrame({"team": ["A", "A", "B"], "sales": [100, 150, 200]})
print(df.groupby("team")["sales"].sum())
```

### 13 November 2026 --- SQL: ROW_NUMBER window function

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, department, salary,
       ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS row_num
FROM employees;
```

### 14 November 2026 --- PYTHON: Pandas merge

Run with Python 3. Install any required third-party package before
running its example.

``` python
import pandas as pd
people = pd.DataFrame({"id": [1, 2], "name": ["Asha", "Ravi"]})
scores = pd.DataFrame({"id": [1, 2], "score": [88, 76]})
print(people.merge(scores, on="id"))
```

### 15 November 2026 --- SQL: RANK and DENSE_RANK

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, salary,
       RANK() OVER (ORDER BY salary DESC) AS salary_rank,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rank
FROM employees;
```

### 16 November 2026 --- PYTHON: Pandas export to Excel

Run with Python 3. Install any required third-party package before
running its example.

``` python
import pandas as pd
df = pd.DataFrame({"invoice": ["A1", "A2"], "total": [500, 900]})
df.to_excel("invoice_summary.xlsx", index=False)
```

### 17 November 2026 --- SQL: Running total

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT order_id, order_date, amount,
       SUM(amount) OVER (ORDER BY order_date, order_id) AS running_total
FROM orders;
```

### 18 November 2026 --- PYTHON: OpenPyXL workbook

Run with Python 3. Install any required third-party package before
running its example.

``` python
from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = "Summary"
ws.append(["Invoice", "Total"])
ws.append(["A1", 500])
wb.save("summary.xlsx")
```

### 19 November 2026 --- SQL: LAG and LEAD

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT order_id, order_date, amount,
       LAG(amount) OVER (ORDER BY order_date) AS previous_amount,
       LEAD(amount) OVER (ORDER BY order_date) AS next_amount
FROM orders;
```

### 20 November 2026 --- PYTHON: OpenPyXL formatting

Run with Python 3. Install any required third-party package before
running its example.

``` python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
wb = Workbook(); ws = wb.active
ws.append(["Invoice", "Total"])
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")
wb.save("formatted.xlsx")
```

### 21 November 2026 --- SQL: Top salary per department

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
WITH ranked AS (
    SELECT employee_name, department, salary,
           ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC) AS rn
    FROM employees
)
SELECT employee_name, department, salary
FROM ranked WHERE rn = 1;
```

### 22 November 2026 --- PYTHON: Image dimensions with Pillow

Run with Python 3. Install any required third-party package before
running its example.

``` python
from PIL import Image
# Replace sample.jpg with an image in your folder.
with Image.open("sample.jpg") as image:
    print(image.size, image.mode)
```

### 23 November 2026 --- SQL: Find duplicate values

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT department, COUNT(*) AS total
FROM employees
GROUP BY department
HAVING COUNT(*) > 1;
```

### 24 November 2026 --- PYTHON: OpenCV image loading

Run with Python 3. Install any required third-party package before
running its example.

``` python
import cv2
image = cv2.imread("sample.jpg")
if image is None:
    print("Image not found or unsupported")
else:
    print("Width:", image.shape[1], "Height:", image.shape[0])
```

### 25 November 2026 --- SQL: Remove duplicates safely: inspect first

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT employee_name, department, COUNT(*) AS copies
FROM employees
GROUP BY employee_name, department
HAVING COUNT(*) > 1;
```

### 26 November 2026 --- PYTHON: Grayscale preprocessing

Run with Python 3. Install any required third-party package before
running its example.

``` python
import cv2
image = cv2.imread("sample.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imwrite("gray_sample.jpg", gray)
```

### 27 November 2026 --- SQL: Primary and foreign keys

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE TABLE teams (
    team_id INT PRIMARY KEY,
    team_name VARCHAR(50) NOT NULL
);
CREATE TABLE team_members (
    member_id INT PRIMARY KEY,
    team_id INT NOT NULL,
    FOREIGN KEY (team_id) REFERENCES teams(team_id)
);
```

### 28 November 2026 --- PYTHON: Thresholding for OCR

Run with Python 3. Install any required third-party package before
running its example.

``` python
import cv2
image = cv2.imread("gray_sample.jpg", cv2.IMREAD_GRAYSCALE)
if image is not None:
    _, binary = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    cv2.imwrite("binary_sample.jpg", binary)
```

### 29 November 2026 --- SQL: NOT NULL and UNIQUE constraints

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    email VARCHAR(150) NOT NULL UNIQUE,
    full_name VARCHAR(100) NOT NULL
);
```

### 30 November 2026 --- PYTHON: OCR with EasyOCR

Run with Python 3. Install any required third-party package before
running its example.

``` python
import easyocr
reader = easyocr.Reader(["en"], gpu=False)
results = reader.readtext("sample.jpg")
for box, text, confidence in results:
    print(text, round(confidence, 3))
```

### 01 December 2026 --- SQL: Transaction basics

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
START TRANSACTION;
UPDATE employees SET salary = salary + 1000 WHERE employee_id = 1;
-- Check the result before committing.
SELECT * FROM employees WHERE employee_id = 1;
COMMIT;
```

### 02 December 2026 --- PYTHON: Extract invoice number with regex

Run with Python 3. Install any required third-party package before
running its example.

``` python
import re
ocr_text = "TAX INVOICE\nInvoice No: NOS/2026/1042"
match = re.search(r"Invoice\s*No\s*:?\s*([A-Z0-9/-]+)", ocr_text, re.I)
print(match.group(1) if match else "Not found")
```

### 03 December 2026 --- SQL: Rollback example

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
START TRANSACTION;
UPDATE employees SET salary = salary + 5000 WHERE employee_id = 2;
-- Use ROLLBACK if the change is incorrect.
ROLLBACK;
```

### 04 December 2026 --- PYTHON: Validate GSTIN format

Run with Python 3. Install any required third-party package before
running its example.

``` python
import re
gstin = "27ABCDE1234F1Z5"
pattern = r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$"
print(bool(re.fullmatch(pattern, gstin)))
```

### 05 December 2026 --- SQL: Create an index

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
CREATE INDEX idx_employee_department
ON employees(department);
```

### 06 December 2026 --- PYTHON: Create reusable OCR pipeline function

Run with Python 3. Install any required third-party package before
running its example.

``` python
def process_ocr_results(results):
    lines = []
    for box, text, confidence in results:
        lines.append({"text": text, "confidence": float(confidence)})
    return lines

sample = [([], "TAX INVOICE", 0.98)]
print(process_ocr_results(sample))
```

### 07 December 2026 --- SQL: Explain a query

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
EXPLAIN
SELECT * FROM employees
WHERE department = 'IT';
```

### 08 December 2026 --- PYTHON: End-to-end invoice totals

Run with Python 3. Install any required third-party package before
running its example.

``` python
subtotal = 6600.00
cgst = 594.00
sgst = 594.00
grand_total = subtotal + cgst + sgst
assert round(grand_total, 2) == 7788.00
print(f"Grand total: {grand_total:.2f}")
```

### 09 December 2026 --- SQL: Conditional aggregation

Run in MySQL 8+ (or adapt small syntax differences for your database).

``` sql
SELECT
  SUM(CASE WHEN department = 'IT' THEN 1 ELSE 0 END) AS it_count,
  SUM(CASE WHEN department = 'Finance' THEN 1 ELSE 0 END) AS finance_count
FROM employees;
```

## Suggested GitHub repository

**Repository name:** `python-sql-daily-practice`

Suggested repository description:
`Date-wise Python and SQL practice examples covering fundamentals, data analysis, databases, and invoice OCR basics.`

Suggested upload structure:

``` text
python-sql-daily-practice/
└── Python_SQL_Daily_Practice.md
```

## GitHub upload commands

``` bash
git init
git add Python_SQL_Daily_Practice.md
git commit -m "Add Python and SQL daily practice collection"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/python-sql-daily-practice.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If the repository
already exists locally, do not run `git init` again; add, commit, and
push the file instead.

## Practice checklist

-   [ ] Run all Python examples and correct any environment-specific
    paths.
-   [ ] Create the SQL practice database and execute the setup
    statements in order.
-   [ ] Add your own explanation or output screenshot for selected days.
-   [ ] Keep GitHub commit dates honest; uploading this file today
    creates a commit today, not historical commits for each listed date.
