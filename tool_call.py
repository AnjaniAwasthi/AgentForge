import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Our first Python tool
def add_numbers(a: float, b: float) -> float:
    """Adds two numbers and returns their sum."""
    return a + b

def mul_numbers(a: float, b: float) -> float:
    """multiplies two numbers and returns their sum."""
    return a * b


# Ask Gemini to use our tool
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What is 250 + 450 and then multiply 25 by 4? Use the appropriate tool.",
    config=types.GenerateContentConfig(
        tools=[add_numbers, mul_numbers]
    )
)

print("AgentForge:")
print(response.text)

client.close()