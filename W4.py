import pandas as pd
import sqlite3

def extract_csv(path):
    df = pd.read_csv(path)
    return df

def transform_data(df):
    df = df[df["Math"] > 80]
    df = df.rename(columns={
        "Student_Names": "Student FullName",
        "Math": "Math_score"
    })
    
    return df

def load_to_sqlite(df):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    df.to_sql("student_scores", connection, if_exists="replace", index=False)
    connection.commit()
    connection.close()
    print("Data loaded successfully into SQLite.")

def run_etl(csv_path):
    print("\n=== ETL Pipeline Started ===")

    df = extract_csv(csv_path)
    print("Extract step completed.")
    print(df)

    df = transform_data(df)
    print("Transform step completed.")

    load_to_sqlite(df)
    print("Load step completed.")

    print("=== ETL Pipeline Finished Successfully ===\n")

run_etl(r"C:\Users\tejar\Downloads\student_dataset.csv")

