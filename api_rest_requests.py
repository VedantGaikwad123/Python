import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json()
print(type(data))

for user in data:
    print(user['name'])
    print(user['email'])
    print(user['address']['city'])
    print('--------')