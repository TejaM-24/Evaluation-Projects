CREATE TABLE employees (
    emp_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    department VARCHAR(50),
    salary DECIMAL(10,2),
    city VARCHAR(50)
);

INSERT INTO employees (emp_id, first_name, last_name, department, salary, city)
VALUES
(101, 'John', 'Doe', 'IT', 75000, 'New York'),
(102, 'Alice', 'Smith', 'HR', 60000, 'Chicago'),
(103, 'Bob', 'Brown', 'Finance', 68000, 'Dallas'),
(104, 'Emma', 'Johnson', 'IT', 72000, 'San Francisco'),
(105, 'David', 'Lee', 'Marketing', 65000, 'Boston'),
(106, 'Sophia', 'Davis', 'Finance', 70000, 'New York');

select * from employees