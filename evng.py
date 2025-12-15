import json
import requests

sampledata = {
    "id": 1,
    "Batch": 2025,
    "place": "Dayton"
}

with open ("example.json", "w") as f :
    json.dump(sampledata , f, indent= 4)

with open ("example.json", "r") as f:
    json.load(f)

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
print(response.json()[:3])

def par_json(users):

    extract = []

    for user in users:
        extract.append({
            "id" : user.get("id"),
            "Batch": user.get("Batch")}
        )

    for row in extract:

        print(row)

    return extract

par_json(response.json())







