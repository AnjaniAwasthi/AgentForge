import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

if response.status_code == 200:
    
    data = response.json()
    print("USER INFORMATION")
    print("----------------")
    
    print("Name:", data["name"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])#nested dictionary
    print("Company:", data["company"]["name"])
    print("Username:", data["username"])
    print("Phone number:",data["phone"])
    print("website:", data["website"])
    print("Street:", data["address"]["street"])
    
else:
    print("Something went wrong!")