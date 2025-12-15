import pandas as pd 
import sqlite3

def extract_csv(path):
    df = pd.read_csv(path)
    return(df)

def transform_csv(df):
    df = df[df['Math'] > 50]
    return(df)

def load_csv(df):
    connection = sqlite3.connect("Marks.db")
    cursor = connection.cursor()
    df.to_sql('Student Marks',connection, if_exists = "replace")
    connection.commit()
    connection.close()

def run_the_etl(csv_path):

    df = extract_csv(csv_path)
    print("CSV file extracted successfully  !!!")
    print(df)

    df =transform_csv(df)
    print(" CSV Data Transformed Successfully!!")

    load_csv(df)
    print("Data Loaded successfully!!!")

    print("=====ETL Process successfully completed=====")



run_the_etl(r"C:\Users\tejar\Downloads\student_dataset.csv")