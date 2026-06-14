import requests

# This is the JSON data you are sending to your API
data = {
    "title": "Grocery Shopping",
    "amount": 500.0,
    "category": "Food"
}

# This sends the JSON to your running server
response = requests.post("http://127.0.0.1:5000/add", json=data)

print(response.json())