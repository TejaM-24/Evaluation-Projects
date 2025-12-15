import sqlite3
import pandas as pd
connection = sqlite3.connect('employee_data.db')
cursor = connection.cursor()

cursor.executescript("""
DROP TABLE IF EXISTS Employee_Data;
CREATE TABLE IF NOT EXISTS Employee_Data (
    EmployeeID INT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    Department VARCHAR(50),
    Salary DECIMAL(10, 2),
    HireDate DATE,
    LastPromotionDate TIMESTAMP,
    Email VARCHAR(100),
    PhoneNumber VARCHAR(20),
    IsActive BOOLEAN
);
""")

cursor.executescript("""
INSERT INTO Employee_Data VALUES
(1, 'John', 'Doe', 'IT', 70000.00, '2019-05-20', '2023-03-15 09:30:00', 'john.doe@example.com', '123-456-7890', TRUE),
(2, 'Jane', 'Smith', 'HR', 65000.00, '2018-07-10', '2022-12-01 14:00:00', 'jane.smith@example.com', '123-456-7891', TRUE),
(3, 'Michael', 'Brown', 'Finance', 72000.00, '2020-01-15', '2023-01-20 10:15:00', 'michael.brown@example.com', '123-456-7892', FALSE),
(4, 'Emily', 'Davis', 'Marketing', 68000.00, '2017-11-05', '2022-09-25 16:30:00', 'emily.davis@example.com', '123-456-7893', TRUE);
""")

connection.commit()

df = pd.read_sql_query("SELECT * FROM Employee_Data;", connection)
print(df)
connection.commit()