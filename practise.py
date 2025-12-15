import pandas as pd 
import sqlite3

def extract_csv(csv_path):
    df = pd.read_csv(csv_path)
    print("CSV file Extracted")
    return df
    
def transform_csv(df):
    df =df[df['Physics'] > 50]
    return df
    
def load_csv(df):
    connection = sqlite3.connect('student marks.db')
    cursor = connection.cursor()
    df.to_sql("Category",connection, if_exists = "replace")
    connection.commit()
    connection.close()
    

def ETL_Pipeline(csv_path):

    df = extract_csv(csv_path)
    print("Dataframe Extracted")

    df = transform_csv(df)
    print("Dataframe Loaded successfully")

    load_csv(df)
    print("Data Loaded successfully to Database")

    print("ETL PROCESS SUCCESSFULLY COMPLETED")

ETL_Pipeline(r"C:\Users\tejar\Downloads\student_dataset.csv")