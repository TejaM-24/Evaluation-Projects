import json
import requests
import pandas as pd 
import sqlite3 

def sample_json_data():
    sampledata = {

        "id" : 1,
        "Name" : "Mark",
        "Dept" : "CSE"

    }

    with open("sample.json","w") as f:
        json.dump( sampledata , f, indent=4)

    with open("sample.json", 'r' ) as f:
        data = json.load(f)

        print(data)   
        return(data)
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print(response.json()[:2])

def json_pars(response_json):
    extracted = []

    for user in response_json:
        extracted.append({
            "id": user.get("id"),
            "name": user.get("name")
        })

    for row in extracted[:3]:   
        print(row)

    return extracted
sample_json_data()
json_pars(response.json())