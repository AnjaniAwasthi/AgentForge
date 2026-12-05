import json 

student = {
    "name": "Anjani",
    "age" : 21,
    "course": "AIML"
}

#convert pythin dictionary to json
data = json.dumps(student)
print(data)
print(type(data))

new_data = json.loads(data)
print(new_data)
print(type(new_data))