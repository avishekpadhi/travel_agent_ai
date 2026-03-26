import os
from google import genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Fetch API key from environment variable
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY environment variable not set.")
    exit(1)

# Initialize the Gemini Client
client = genai.Client(api_key=api_key)

print("Listing available models...")
try:
    models = client.models.list()
    for model in models:
        print(model)
        print("-" * 20)
except Exception as e:
    print(f"An error occurred: {e}")
