import json
import os

MEMORY_FILE = "memory.json"


# Load existing memory
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as file:
            return json.load(file)

    return {}


# Save memory
def save_memory(memory):
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)


# Remember new information
def remember(memory, key, value):
    memory[key] = value

def recall(memory, key):
    return memory.get(key, "I don't remember that yet!")

# Create memory
memory = load_memory()

# Add initial information
memory["name"] = "Anjani"
memory["language"] = "Python"
memory["college"] = "LNCT"
memory["project"] = "AgentForge"

# Ask the user for new information
key = input("What should I remember? ")
value = input("Tell me the information: ")

# Store and save
remember(memory, key, value)
save_memory(memory)

print("AgentForge: I'll remember that!")
print(memory)

search_key = input("What should I recall? ")

result = recall(memory, search_key)

print("AgentForge:", result)