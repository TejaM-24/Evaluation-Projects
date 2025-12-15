import sqlite3
import pandas as pd
connection = sqlite3.connect('sample.db')
cursor = connection.cursor()

cursor.executescript(""" 
                     
                     
create TABLE IF NOT EXISTS sample(
                     emp_name int Primary key
);      """
    
)