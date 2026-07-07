import requests

endpoint = 'http://localhost:8000/api/product/1/'

data = {
    'name': 'ananas',
    'price': 3000,
    'description': 'fruit',
    'email': 'donald5@gmail.com'
}

response = requests.put(endpoint, json=data)

print(response.json())
print(response.status_code)