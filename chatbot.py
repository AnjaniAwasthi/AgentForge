import time
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
    exit()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Create chat session
chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

print("Welcome to AgentForge!")
print("Type 'exit' to stop the chatbot.")

# Start conversation
while True:

    user_message = input("\nYou: ")

    if user_message.lower() == "exit":
        print("AgentForge: Goodbye!")
        break
       
    for attempt in range(3):
        try:
            response = chat.send_message(user_message)
            print("\nAgentForge:", response.text)
            break

        except Exception as e:
            print("\nAttempt", attempt + 1, "failed:", e)

            if attempt < 2:
                print("Retrying in 5 seconds...")
                time.sleep(5)
            else:
                 print("AgentForge: I'm temporarily unavailable. Please try again later.")
    

    # Send message to Gemini
    #response = chat.send_message(user_message)
    #try:
       ## print("\nAgentForge:", response.text)

    #except Exception as e:
       # print("\nSomething went wrong:", e)

    # Display response
    #print("\nAgentForge:", response.text)
    