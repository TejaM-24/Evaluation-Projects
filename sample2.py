import sqlite3
import pandas as pd

connection = sqlite3.connect('sample1.db')
cursor = connection.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS sample2 (
    Student_name VARCHAR(10),
    student_id INT,
    Department VARCHAR(10)
);

INSERT INTO sample2 VALUES ('Ramu', 1, 'cse');
INSERT INTO sample2 VALUES ('Raghu', 2, 'ece');
INSERT INTO sample2 VALUES ('Shyam', 3, 'Civil');
""")

connection.commit()

df = pd.read_sql_query("SELECT * FROM sample2 WHERE Department = 'cse';", connection)

print(df)
