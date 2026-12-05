import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=15)

    print("Status Code:", response.status_code)

    data = response.json()

    print("API Response:")
    print(data)

except requests.exceptions.RequestException as e:
    print("Connection Error:", e)