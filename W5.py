import requests

url = "https://randomuser.me/api/"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(" This is the response from the URL provided in json Format:",data)

else :
    print("Failed to Fetch the Data. status code:",response.status_code)