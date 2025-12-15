import os
import shutil
import pandas as pd

def cloud_etl ():

    source_folder = "source"
    processed_file = os.path.join("source_folder", "processed") 
    os.makedirs(processed_file, exist_ok = True)
     

    for filename in os.listdir(source_folder):
        if filename.endswith(".CSV"):
            filepath = os.path.join("source_folder", "filename")

            print(f" processing{filename}....")

            df = pd.read_csv(filepath)

            df = df.applymap(lambda x: x.upper() if isinstance(x,str) else x)
            processed_path = os.path.join("processed_file", "filename")
            df.to_csv(processed_path, index = False)
            print("etl Process Completed")


cloud_etl()
                             
