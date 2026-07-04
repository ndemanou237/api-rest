import requests

endpoint = 'http://localhost:8000/api/?q=donaldprogrammeur'

response = requests.get(endpoint)
# print(response)
print(response.json())
print(response.status_code)