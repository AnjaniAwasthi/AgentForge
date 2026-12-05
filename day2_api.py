#GET = Request information from an API.
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print("Status code:", response.status_code)

print("Response:")
print(response.json())

#POST = Send information to an API.
#Note: JSONPlaceholder is a testing API. It simulates creating a post rather than permanently saving it.

url_1 = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "AgentForge",
    "body": "My first API project",
    "userId": 1
}

response = requests.post(url_1, json=data)

print("Status Code:", response.status_code)

print("Response:")
print(response.json())